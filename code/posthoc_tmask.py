"""POST-HOC sensitivity (not frozen; written after referee R1): restrict the T-phase band to
source-station paths whose final land leg is short, or to island stations only.
P band, null starts, injection seeds, detection rule and everything else are unchanged.

Final land leg: distance from the station back along the source-station great circle to the
nearest crossing of the Natural Earth 1:10m coastline (0 if no crossing is found).

Usage: python -I posthoc_tmask.py landlegs | run VARIANT [MAGS] [NPER]
   VARIANT: leg50 | island; MAGS comma-separated (default 4.0,4.25,4.5,4.75,5.0); NPER default 50.
The injection grid is smaller than the frozen run's (2.0-5.5 x 100) because the shared machine was
heavily loaded; the levels cover the frozen curve's transition."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import curve_fit
from common import ROOT, OUT, WIN, STEP, MINSTA, T0_TARGET
import search
from search import load_all, null_starts, Null, inject_once, ALPHA
from grid import arc_tt

COAST = f"{ROOT}/raw/coast/ne_10m_coastline.geojson"
ISLANDS = {"G.AIS", "G.PAF", "G.RODM", "II.COCO", "AU.XMIS", "II.DGAR"}


def xyz(latlon):
    la, lo = np.radians(np.asarray(latlon, float)).T
    return np.c_[np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)]


def landlegs():
    stas = json.load(open(f"{OUT}/stations_used.json"))
    tt = arc_tt(stas)
    feats = json.load(open(COAST))["features"]
    A, B = [], []
    for f in feats:
        g = f["geometry"]
        lines = [g["coordinates"]] if g["type"] == "LineString" else g["coordinates"]
        for c in lines:
            p = xyz(np.array(c)[:, ::-1])
            A.append(p[:-1]); B.append(p[1:])
    A = np.vstack(A); B = np.vstack(B)
    S, K = tt["ttT"].shape
    L = np.zeros((S, K)); NC = np.zeros((S, K), int)
    for k in range(K):
        x = xyz(tt["coords"][k:k + 1])[0]
        for s in range(S):
            y = xyz(tt["pts"][s:s + 1])[0]
            n = np.cross(x, y); n /= np.linalg.norm(n)
            a = A @ n; b = B @ n
            i = a * b < 0
            q = A[i] + (B[i] - A[i]) * (a[i] / (a[i] - b[i]))[:, None]
            q /= np.linalg.norm(q, axis=1)[:, None]
            c = x @ y
            on = (q @ x > c) & (q @ y > c)          # crossing lies on the minor arc between x and y
            d = 6371.0 * np.arccos(np.clip(q[on] @ x, -1, 1))
            L[s, k] = d.min() if d.size else 0.0   # 0 when no crossing is found: a default, not a measurement
            NC[s, k] = d.size
    np.savez(f"{OUT}/posthoc_landlegs.npz", L=L, ncross=NC, stas=np.array(stas))
    for k, sname in enumerate(stas):
        print(sname, np.round(np.percentile(L[:, k], [0, 50, 100])), int((L[:, k] <= 50).sum()), "/25 paths <=50 km")
    return L


def load_lean():
    """Like search.load_all, but the stacked z arrays are memory-mapped copy-on-write from
    out/Zstack_{P,T}.npy (built once from feat_*.npz), so the process footprint stays small
    on a shared machine. Values are identical to search.load_all."""
    stas = json.load(open(f"{OUT}/stations_used.json"))
    meta = {}
    key = [[s, os.path.getsize(f"{OUT}/feat_{s}.npz"), int(os.path.getmtime(f"{OUT}/feat_{s}.npz"))] for s in stas]
    kf = f"{OUT}/Zstack_key.json"
    stale = not os.path.exists(kf) or json.load(open(kf)) != key
    for b in ("P", "T"):
        f = f"{OUT}/Zstack_{b}.npy"
        if stale or not os.path.exists(f):
            first = np.load(f"{OUT}/feat_{stas[0]}.npz")[f"Z{b}"]
            mm = np.lib.format.open_memmap(f, mode="w+", dtype=np.float32, shape=(len(stas), first.size))
            for k, s in enumerate(stas):
                mm[k] = np.load(f"{OUT}/feat_{s}.npz")[f"Z{b}"]
            mm.flush(); del mm, first
    for s in stas:
        z = np.load(f"{OUT}/feat_{s}.npz")
        meta[s] = {q: float(z[q]) for q in ("medP", "madP", "medT", "madT")}
    if stale:
        json.dump(key, open(kf, "w"))
    ZP = np.load(f"{OUT}/Zstack_P.npy", mmap_mode="c")
    ZT = np.load(f"{OUT}/Zstack_T.npy", mmap_mode="c")
    return stas, ZP, ZT, meta


def tmask(variant, stas):
    L = np.load(f"{OUT}/posthoc_landlegs.npz")["L"]
    if variant == "none":          # frozen T set, for a like-for-like baseline on the reduced grid
        return np.ones_like(L, dtype=bool)
    if variant == "leg50":
        return L <= 50.0
    if variant == "island":
        return np.tile(np.array([s in ISLANDS for s in stas]), (L.shape[0], 1))
    raise ValueError(variant)


def beam_max_masked(Z, tt, w0, band, mask):
    step = STEP[band]
    t0s = w0 + np.arange(0, WIN + 1, step)
    idx = (t0s[None, :, None] + np.round(tt)[:, None, :]).astype(np.int64)
    K = Z.shape[0]
    idx = np.clip(idx, 0, Z.shape[1] - 1)
    vals = Z[np.arange(K)[None, None, :], idx]
    if mask is not None:
        vals = np.where(mask[:, None, :], vals, np.nan)
    n = np.isfinite(vals).sum(-1)
    with np.errstate(invalid="ignore", divide="ignore"):
        Bm = np.nansum(vals, -1) / n
    Bm[n < MINSTA[band]] = np.nan
    if not np.isfinite(Bm).any():
        return np.nan, -1, -1
    j = np.nanargmax(Bm)
    s, t = np.unravel_index(j, Bm.shape)
    return float(Bm[s, t]), int(s), int(t0s[t])


def run(variant, mags=(4.0, 4.25, 4.5, 4.75, 5.0), nper=50):
    stas, ZP, ZT, meta = load_lean()
    tt = arc_tt(stas)
    M = tmask(variant, stas)
    print(variant, "T paths kept per station:", dict(zip(stas, M.sum(0).tolist())))

    def stats_masked(ZP_, ZT_, tt_, w0):
        return (search.beam_max(ZP_, tt_["ttP"], w0, "P"), beam_max_masked(ZT_, tt_["ttT"], w0, "T", M))

    # null with the frozen candidate starts and redraw rule
    rows = []
    for w in null_starts(900):
        sp, st = stats_masked(ZP, ZT, tt, w)
        if np.isfinite(sp[0]) and np.isfinite(st[0]):
            rows.append((w, sp[0], st[0]))
        if len(rows) == 900:
            break
    arr = np.array(rows)
    N = Null(arr)
    from scipy.stats import kstest
    ph = np.array([N.p(r[1], r[2])[2] for r in N.hold])
    ks = kstest(ph, "uniform")
    # injections: same seeds and magnitudes as the frozen run; stats_at swapped for the masked one
    search.stats_at = stats_masked
    cal = json.load(open(f"{OUT}/calib.json"))
    rng = np.random.default_rng(1)
    mags = np.array(mags, float)
    # target first, saved before the slow injections
    (SP, sP, tPb), (ST, sT, tTb) = stats_masked(ZP, ZT, tt, T0_TARGET)
    pP, pT, pc = N.p(SP, ST)
    tgt = dict(SP=SP, ST=ST, pP=pP, pT=pT, pcomb=pc)
    json.dump(dict(variant=variant, target=tgt, null_ks_p=float(ks.pvalue)),
              open(f"{OUT}/posthoc_{variant}_target.json", "w"), indent=1)
    print(variant, "target", tgt, "KS p", ks.pvalue, flush=True)
    inj = []
    for m in mags:
        for i in range(nper):
            w0 = int(N.cal[rng.integers(len(N.cal)), 0])
            s = int(rng.integers(tt["ttP"].shape[0]))
            t0 = w0 + int(rng.integers(0, WIN + 1))
            (SP, _, _), (ST, _, _) = inject_once(ZP, ZT, stas, meta, tt, cal, w0, s, t0, m, rng)
            pP, pT, pc = N.p(SP, ST)
            inj.append((m, pP, pT, pc))
        r = np.array(inj); sel = r[:, 0] == m
        print(f"{variant} m={m:.2f} det={np.mean(r[sel, 3] <= ALPHA):.2f} detP={np.mean(r[sel, 1] <= ALPHA):.2f} "
              f"detT={np.mean(r[sel, 2] <= ALPHA):.2f}", flush=True)
    r = np.array(inj)
    f = lambda x, x0, k: 1 / (1 + np.exp(-(x - x0) / k))
    fits = {}
    for name, col in (("combined", 3), ("P_only", 1), ("T_only", 2)):
        det = (r[:, col] <= ALPHA).astype(float)
        (x0, k), _ = curve_fit(f, r[:, 0], det, p0=[4.5, 0.2], bounds=([0, 0.01], [8, 3]))
        fits[name] = dict(M50=float(x0), M90=float(x0 + k * np.log(9)))
    res = dict(variant=variant, label="POST-HOC sensitivity, not frozen",
               injection_grid=dict(mags=mags.tolist(), n_per_mag=nper, seed=1),
               T_paths_kept=dict(zip(stas, M.sum(0).tolist())),
               null_ks_p=float(ks.pvalue), target=tgt,
               injection_midpoints=fits,
               frac_by_mag={f"{m:.2f}": float(np.mean(r[r[:, 0] == m, 3] <= ALPHA)) for m in mags})
    json.dump(res, open(f"{OUT}/posthoc_{variant}.json", "w"), indent=1)
    np.save(f"{OUT}/posthoc_{variant}_null.npy", arr)
    np.savetxt(f"{OUT}/posthoc_{variant}_injections.csv", r, delimiter=",", fmt="%.10g",
               header="mag,p_P,p_T,p_comb", comments="")
    np.savetxt(f"{OUT}/posthoc_{variant}_null.csv", arr, delimiter=",", fmt="%.10g",
               header="window_start_s_since_2014-03-01,S_P,S_T", comments="")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    if sys.argv[1] == "landlegs":
        landlegs()
    else:
        mags = tuple(float(x) for x in sys.argv[3].split(",")) if len(sys.argv) > 3 else (4.0, 4.25, 4.5, 4.75, 5.0)
        nper = int(sys.argv[4]) if len(sys.argv) > 4 else 50
        run(sys.argv[2], mags, nper)
