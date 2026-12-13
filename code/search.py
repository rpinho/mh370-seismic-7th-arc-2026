"""Frozen search: station inclusion, null, injections, positive control, target.
Usage: python -I search.py {select|null|inject|validate|posctrl|target}"""
import os
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.signal import sosfiltfilt
from scipy.stats import kstest
from common import (OUT, FS, NSEC, WIN, T0_TARGET, SOS, stations, load_vel, energy_1s,
                    ratio, ztol, beam_max)
from grid import arc_tt, travel_times

ALPHA = 0.01


def sname(t):
    return f"{t[0]}.{t[1]}"


# ---------------------------------------------------------------- stations
def select():
    keep = []
    for t in stations():
        s = sname(t)
        f = f"{OUT}/feat_{s}.npz"
        if not os.path.exists(f):
            print(s, "no features"); continue
        z = np.load(f)
        ok = z["cov"] >= 0.70 and z["cov_target"] >= 0.999
        print(s, f"cov={float(z['cov']):.3f} cov_target={float(z['cov_target']):.3f}", "KEEP" if ok else "DROP")
        if ok:
            keep.append(s)
    json.dump(keep, open(f"{OUT}/stations_used.json", "w"))
    return keep


def load_all():
    stas = json.load(open(f"{OUT}/stations_used.json"))
    ZP = np.stack([np.load(f"{OUT}/feat_{s}.npz")["ZP"] for s in stas])
    ZT = np.stack([np.load(f"{OUT}/feat_{s}.npz")["ZT"] for s in stas])
    mm = {s: dict(np.load(f"{OUT}/feat_{s}.npz", allow_pickle=True)) for s in stas}
    meta = {s: {k: float(mm[s][k]) for k in ("medP", "madP", "medT", "madT")} for s in stas}
    return stas, ZP, ZT, meta


# ---------------------------------------------------------------- null
def null_starts(n=900, seed=20140308):
    rng = np.random.default_rng(seed)
    lo, hi = 3600, 14 * 86400 + 22 * 3600
    ex = (6 * 86400 + 21 * 3600, 7 * 86400 + 4 * 3600)
    out = []
    while len(out) < 3 * n:
        w = int(rng.integers(lo, hi))
        if not (ex[0] <= w <= ex[1]):
            out.append(w)
    return out  # extra candidates for redraws


def stats_at(ZP, ZT, tt, w0):
    sp = beam_max(ZP, tt["ttP"], w0, "P")
    st = beam_max(ZT, tt["ttT"], w0, "T")
    return sp, st


def compute_null(ZP, ZT, tt, n=900):
    cand = null_starts(n)
    rows = []
    for w in cand:
        sp, st = stats_at(ZP, ZT, tt, w)
        if np.isfinite(sp[0]) and np.isfinite(st[0]):
            rows.append((w, sp[0], st[0]))
        if len(rows) == n:
            break
    return np.array(rows)


def pv(x, ref):
    return (1 + np.sum(ref >= x)) / (1 + len(ref))


class Null:
    def __init__(self, arr, ncal=600):
        self.cal = arr[:ncal]; self.hold = arr[ncal:]
        SP, ST = self.cal[:, 1], self.cal[:, 2]
        # leave-one-out p-values inside the calibration set
        pP = np.array([np.sum(SP >= x) / len(SP) for x in SP])
        pT = np.array([np.sum(ST >= x) / len(ST) for x in ST])
        self.Scomb = np.minimum(pP, pT)

    def p(self, SPx, STx):
        pP = pv(SPx, self.cal[:, 1]); pT = pv(STx, self.cal[:, 2])
        s = min(pP, pT)
        pc = (1 + np.sum(self.Scomb <= s)) / (1 + len(self.Scomb))
        return pP, pT, pc


def run_null():
    stas, ZP, ZT, _ = load_all()
    tt = arc_tt(stas)
    arr = compute_null(ZP, ZT, tt)
    np.save(f"{OUT}/null_arc.npy", arr)
    N = Null(arr)
    ph = np.array([N.p(r[1], r[2])[2] for r in N.hold])
    ks = kstest(ph, "uniform")
    res = dict(n_cal=len(N.cal), n_hold=len(N.hold), ks_stat=float(ks.statistic), ks_p=float(ks.pvalue),
               frac_hold_p_le_alpha=float(np.mean(ph <= ALPHA)),
               SP_q=list(map(float, np.percentile(N.cal[:, 1], [50, 90, 99]))),
               ST_q=list(map(float, np.percentile(N.cal[:, 2], [50, 90, 99]))),
               control2_pass=bool(ks.pvalue > 0.05))
    json.dump(res, open(f"{OUT}/null_result.json", "w"), indent=1)
    print(json.dumps(res, indent=1))


# ---------------------------------------------------------------- injection
def ricker_disp(f=1.5):
    t = np.arange(-4, 4, 1 / FS)
    a = (np.pi * f * t) ** 2
    return (1 - 2 * a) * np.exp(-a)


_RK = ricker_disp()
_RK_BPPEAK = np.max(np.abs(sosfiltfilt(SOS["P"], np.pad(_RK, 400))))


def p_pulse_vel(A_nm):
    d = _RK * (A_nm / _RK_BPPEAK)
    return np.gradient(d) * FS


def t_burst_vel(A, rng):
    n = int(80 * FS)
    t = (np.arange(n) - n / 2) / FS
    x = sosfiltfilt(SOS["T"], rng.standard_normal(n + 800))[400:400 + n]
    x *= np.exp(-0.5 * (t / 10.0) ** 2)
    return x * (A / np.max(np.abs(x)))


def inject_once(ZP, ZT, stas, meta, tt, cal, w0, s, t0, m, rng):
    """Plant P+T at stations, patch Z in place, return (SP, ST) and restore."""
    backups = []
    for k, sta in enumerate(stas):
        tP = t0 + tt["ttP"][s, k]; tT = t0 + tt["ttT"][s, k]
        d = tt["dist_km"][s, k]
        deg = d / 111.195
        A_P = 10 ** (m - cal["a"] - cal["b"] * deg)
        ck = cal["cT"].get(sta)
        a0 = int(np.floor(min(tP, tT) - 1600)); a1 = int(np.ceil(max(tP, tT) + 800))
        v = load_vel(sta, a0, a1).astype(np.float64)
        ip = int(round((tP - a0) * FS)); pp = p_pulse_vel(A_P)
        v[ip - len(pp) // 2: ip - len(pp) // 2 + len(pp)] += pp
        if ck is not None:
            A_T = 10 ** (m + ck - 0.5 * np.log10(d))
            it = int(round((tT - a0) * FS)); bt = t_burst_vel(A_T, rng)
            v[it - len(bt) // 2: it - len(bt) // 2 + len(bt)] += bt
        for band, Z in (("P", ZP), ("T", ZT)):
            e = energy_1s(v, band)
            zz = ztol(ratio(e, band), meta[sta][f"med{band}"], meta[sta][f"mad{band}"], band)
            for ta, h in ((tP, 200), (tT, 400)):
                lo = int(ta - h); hi = int(ta + h)
                backups.append((Z, k, lo, Z[k, lo:hi].copy()))
                Z[k, lo:hi] = zz[lo - a0:hi - a0]
    sp, st = stats_at(ZP, ZT, tt, w0)
    for Z, k, lo, old in reversed(backups):
        Z[k, lo:lo + len(old)] = old
    return sp, st


def run_inject(mode):
    stas, ZP, ZT, meta = load_all()
    tt = arc_tt(stas)
    cal = json.load(open(f"{OUT}/calib.json"))
    N = Null(np.load(f"{OUT}/null_arc.npy"))
    if mode == "inject":
        mags = np.arange(2.0, 5.51, 0.25); nper = 100; seed = 1
    else:
        curve = json.load(open(f"{OUT}/inject_result.json"))
        mags = np.array([curve["M90"]]); nper = 100; seed = 2
    rng = np.random.default_rng(seed)
    rows = []
    for m in mags:
        for i in range(nper):
            w0 = int(N.cal[rng.integers(len(N.cal)), 0])
            s = int(rng.integers(tt["ttP"].shape[0]))
            t0 = w0 + int(rng.integers(0, WIN + 1))
            (SP, sP, tPb), (ST, sT, tTb) = inject_once(ZP, ZT, stas, meta, tt, cal, w0, s, t0, m, rng)
            pP, pT, pc = N.p(SP, ST)
            rows.append((m, w0, s, t0, SP, ST, pP, pT, pc, sP, tPb))
        r = np.array(rows); sel = r[:, 0] == m
        print(f"m={m:.2f} det={np.mean(r[sel, 8] <= ALPHA):.2f} detP={np.mean(r[sel, 6] <= ALPHA):.2f} "
              f"detT={np.mean(r[sel, 7] <= ALPHA):.2f}", flush=True)
    r = np.array(rows)
    np.save(f"{OUT}/{mode}_rows.npy", r)
    det = (r[:, 8] <= ALPHA).astype(float)
    if mode == "inject":
        from scipy.optimize import curve_fit
        f = lambda x, x0, k: 1 / (1 + np.exp(-(x - x0) / k))
        (x0, k), cov = curve_fit(f, r[:, 0], det, p0=[3.5, 0.2], bounds=([0, 0.01], [8, 3]))
        M50 = x0; M90 = x0 + k * np.log(9)
        # bootstrap over injections for uncertainty
        bs = []
        brng = np.random.default_rng(3)
        for _ in range(200):
            j = brng.integers(len(r), size=len(r))
            try:
                (a_, b_), _ = curve_fit(f, r[j, 0], det[j], p0=[x0, k], bounds=([0, 0.01], [8, 3]))
                bs.append((a_, a_ + b_ * np.log(9)))
            except Exception:
                pass
        bs = np.array(bs)
        frac = {f"{m:.2f}": float(det[r[:, 0] == m].mean()) for m in mags}
        res = dict(M50=float(M50), M90=float(M90), k=float(k),
                   M50_ci=list(map(float, np.percentile(bs[:, 0], [5, 95]))),
                   M90_ci=list(map(float, np.percentile(bs[:, 1], [5, 95]))), frac=frac)
        json.dump(res, open(f"{OUT}/inject_result.json", "w"), indent=1)
    else:
        # timing check for P detections
        dP = np.abs(r[:, 10] - r[:, 3])
        res = dict(M90=float(mags[0]), n=len(r), recovered=float(det.mean()),
                   frac_P_t0_within_10s=float(np.mean(dP <= 10)),
                   control1_pass=bool(det.mean() >= 0.85))
        json.dump(res, open(f"{OUT}/validate_result.json", "w"), indent=1)
    print(json.dumps(res, indent=1))


# ---------------------------------------------------------------- positive control
EVENTS = {"main": ("usb000n195_mb4.6_2014-03-04", (-33.0931, 105.9573), 3 * 86400 + 23 * 3600 + 6 * 60),
          # informational; its arrivals overlap the target hour, so it is run after the target
          "java": ("usc000nbj9_mb4.1_2014-03-07", (-9.6744, 108.4193), 6 * 86400 + 23 * 3600 + 44 * 60)}


def run_posctrl(which="main"):
    stas, ZP, ZT, meta = load_all()
    out = {}
    for name, (la, lo), w0 in [EVENTS[which]]:
        tt = travel_times(np.array([[la, lo]]), stas)
        arr = compute_null(ZP, ZT, tt, n=600)
        N = Null(arr, ncal=600)
        sp, st = stats_at(ZP, ZT, tt, w0)
        pP, pT, pc = N.p(sp[0], st[0])
        out[name] = dict(SP=sp[0], ST=st[0], t0P=sp[2] - w0, t0T=st[2] - w0, pP=pP, pT=pT, pcomb=pc,
                         detected=bool(pc <= ALPHA))
    if which == "main":
        out["control3_pass"] = out[EVENTS["main"][0]]["detected"]
    json.dump(out, open(f"{OUT}/posctrl_{which}_result.json", "w"), indent=1)
    print(json.dumps(out, indent=1))


# ---------------------------------------------------------------- target
def run_target():
    stas, ZP, ZT, meta = load_all()
    tt = arc_tt(stas)
    N = Null(np.load(f"{OUT}/null_arc.npy"))
    (SP, sP, tP), (ST, sT, tT) = stats_at(ZP, ZT, tt, T0_TARGET)
    pP, pT, pc = N.p(SP, ST)
    pts = tt["pts"]
    from obspy import UTCDateTime
    base = UTCDateTime(2014, 3, 1)
    res = dict(SP=SP, ST=ST, pP=pP, pT=pT, pcomb=pc, detected=bool(pc <= ALPHA),
               bestP=dict(lat=float(pts[sP][0]), lon=float(pts[sP][1]), t0=str(base + tP)),
               bestT=dict(lat=float(pts[sT][0]), lon=float(pts[sT][1]), t0=str(base + tT)),
               stations=stas)
    json.dump(res, open(f"{OUT}/target_result.json", "w"), indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    cmd = sys.argv[1]
    {"select": select, "null": run_null, "inject": lambda: run_inject("inject"),
     "validate": lambda: run_inject("validate"), "posctrl": run_posctrl, "posctrl_java": lambda: run_posctrl("java"), "target": run_target}[cmd]()
