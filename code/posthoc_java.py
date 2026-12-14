"""POST HOC, single hypothesis, outside the frozen grid (added in v1.1.0, after an independent
re-review pointed to Iannello and Anderson, 10 March 2026).

Source: 8.36S 107.92E (the 2026 Java candidate site), depth 0. Origin: 2014-03-08 00:27:04 UTC, the time
Anderson gives for a weak event in a comment on that post (16 March 2026). The site is north of the
frozen 20-40S grid, so this is not part of the frozen search and does not change its p-value.

Everything else is the frozen code in search.py and common.py, unchanged: features, per-station robust
z, the per-station timing tolerance (P +-3 s around the TauP first arrival, T +-90 s around distance /
1.48 km/s), the station mean, the band nulls and the combined p. Only the source and the origin time
change. Two versions of the origin-time search:
  primary   - one origin time, 00:27:04 (common.WIN set to 0 so beam_max evaluates t0 = w0 only).
              Its null is the same statistic at the first 600 frozen null start times (seed 20140308),
              one origin time each.
  secondary - the frozen 16-min origin scan (WIN unchanged), centred on 00:27:04 (00:19:04-00:35:04),
              with the frozen 600-window null for this source, as in the frozen Java positive control.
Sensitivity: frozen injections (search.inject_once, calib.json), at this source and the primary
statistic, magnitudes 2.0-5.5 in 0.25 steps, 100 per step, seed 1, logistic M50/M90 with 200
bootstrap refits (seed 3), as in search.run_inject.
Context: the same primary statistic at the catalogued USGS event of 2014-03-07 23:52:18 UTC, 9.674S
108.419E, mb 4.1 (about 155 km from the candidate site; our identification of the M4.1 reference quake in Anderson's 2018 post), with its own epicentre and origin time.
Also scored, at the same site and with the same nulls: Anderson's 2018 "Java Anomaly" origin time,
01:15:18 UTC (370location.org, 21 Feb 2018), located by him from P and S picks at several seismometers (six listed in his table) including
GE.CISI, AU.XMIS and II.COCO. This is outside the 00:19-00:35 window; it checks whether the frozen
statistic sees his event, not MH370.

Usage: python -I posthoc_java.py   (needs out/feat_*.npz, out/stations_used.json, out/calib.json,
proc/ and raw/*/resp.xml from the frozen run; writes out/posthoc_java.json)"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import curve_fit
import common
from common import OUT
import search
from search import load_all, compute_null, stats_at, Null, inject_once, ALPHA
from grid import travel_times
from obspy import UTCDateTime

BASE = UTCDateTime(2014, 3, 1)
SRC = (-8.36, 107.92)
T_CAND = int(UTCDateTime(2014, 3, 8, 0, 27, 4) - BASE)
T_ANOM = int(UTCDateTime(2014, 3, 8, 1, 15, 18) - BASE)
NEAR = ("usc000nbj9_mb4.1_2014-03-07", (-9.6744, 108.4193), int(UTCDateTime(2014, 3, 7, 23, 52, 18) - BASE))
WIN_FROZEN = common.WIN


def set_win(w):
    common.WIN = w          # beam_max reads common.WIN; search.WIN is used for injection origin draws
    search.WIN = w


def score(ZP, ZT, tt, w0, N):
    (SP, _, tP), (ST, _, tT) = stats_at(ZP, ZT, tt, w0)
    pP, pT, pc = N.p(SP, ST)
    return dict(SP=float(SP), ST=float(ST), t0P=str(BASE + tP), t0T=str(BASE + tT),
                pP=float(pP), pT=float(pT), pcomb=float(pc), detected=bool(pc <= ALPHA))


def injections(ZP, ZT, stas, meta, tt, N):
    cal = json.load(open(f"{OUT}/calib.json"))
    mags = np.arange(2.0, 5.51, 0.25); rng = np.random.default_rng(1)
    rows = []
    for m in mags:
        for i in range(100):
            w0 = int(N.cal[rng.integers(len(N.cal)), 0])
            t0 = w0 + int(rng.integers(0, search.WIN + 1))
            (SP, _, _), (ST, _, _) = inject_once(ZP, ZT, stas, meta, tt, cal, w0, 0, t0, m, rng)
            pP, pT, pc = N.p(SP, ST)
            rows.append((m, pP, pT, pc))
        r = np.array(rows); sel = r[:, 0] == m
        print(f"m={m:.2f} det={np.mean(r[sel, 3] <= ALPHA):.2f}", flush=True)
    r = np.array(rows)
    det = (r[:, 3] <= ALPHA).astype(float)
    f = lambda x, x0, k: 1 / (1 + np.exp(-(x - x0) / k))
    (x0, k), _ = curve_fit(f, r[:, 0], det, p0=[3.5, 0.2], bounds=([0, 0.01], [8, 3]))
    bs = []; brng = np.random.default_rng(3)
    for _ in range(200):
        j = brng.integers(len(r), size=len(r))
        try:
            (a_, b_), _ = curve_fit(f, r[j, 0], det[j], p0=[x0, k], bounds=([0, 0.01], [8, 3]))
            bs.append((a_, a_ + b_ * np.log(9)))
        except Exception:
            pass
    bs = np.array(bs)
    return dict(M50=round(float(x0), 4), M90=round(float(x0 + k * np.log(9)), 4),
                M50_ci90=[round(float(v), 4) for v in np.percentile(bs[:, 0], [5, 95])],
                M90_ci90=[round(float(v), 4) for v in np.percentile(bs[:, 1], [5, 95])],
                frac_detected={f"{m:.2f}": float(det[r[:, 0] == m].mean()) for m in mags},
                pP_detected={f"{m:.2f}": float(np.mean(r[r[:, 0] == m, 1] <= ALPHA)) for m in mags},
                pT_detected={f"{m:.2f}": float(np.mean(r[r[:, 0] == m, 2] <= ALPHA)) for m in mags})


def rnd(d):
    return {k: (round(v, 6) if isinstance(v, float) else v) for k, v in d.items()}


def main():
    stas, ZP, ZT, meta = load_all()
    tt = travel_times(np.array([SRC]), stas)
    cT = json.load(open(f"{OUT}/calib.json"))["cT"]
    res = {"label": "POST HOC, outside the frozen 20-40S grid, single hypothesis; not part of the frozen search",
           "source": dict(lat=SRC[0], lon=SRC[1], depth_km=0.0, origin_utc=str(BASE + T_CAND)),
           "stations": {s: dict(dist_km=round(float(tt["dist_km"][0, k]), 1),
                                ttP_s=round(float(tt["ttP"][0, k]), 2), ttT_s=round(float(tt["ttT"][0, k]), 1),
                                has_T_term=s in cT) for k, s in enumerate(stas)}}

    # primary: one origin time
    set_win(0)
    N1 = Null(compute_null(ZP, ZT, tt, n=600), ncal=600)
    res["primary_single_origin_time"] = rnd(score(ZP, ZT, tt, T_CAND, N1))
    res["primary_single_origin_time"]["null"] = dict(
        n=len(N1.cal), SP_q50_90_99=[round(float(v), 6) for v in np.percentile(N1.cal[:, 1], [50, 90, 99])],
        ST_q50_90_99=[round(float(v), 6) for v in np.percentile(N1.cal[:, 2], [50, 90, 99])])

    res["anomaly_2018_0115_single_origin_time"] = rnd(score(ZP, ZT, tt, T_ANOM, N1))

    # context: nearby catalogued mb 4.1, same primary statistic at its own epicentre and origin time
    name, (la, lo), tq = NEAR
    tq_tt = travel_times(np.array([[la, lo]]), stas)
    Nq = Null(compute_null(ZP, ZT, tq_tt, n=600), ncal=600)
    res["nearby_catalogued_event_same_statistic"] = dict(event=name, lat=la, lon=lo,
                                                         origin_utc=str(BASE + tq), **rnd(score(ZP, ZT, tq_tt, tq, Nq)))

    # sensitivity at this source, primary statistic
    res["injections_primary"] = injections(ZP, ZT, stas, meta, tt, N1)

    # secondary: frozen 16-min origin scan centred on the candidate time
    set_win(WIN_FROZEN)
    N2 = Null(compute_null(ZP, ZT, tt, n=600), ncal=600)
    res["secondary_16min_scan_0019_0035"] = rnd(score(ZP, ZT, tt, T_CAND - WIN_FROZEN // 2, N2))
    res["anomaly_2018_0115_16min_scan_0107_0123"] = rnd(score(ZP, ZT, tt, T_ANOM - WIN_FROZEN // 2, N2))

    json.dump(res, open(f"{OUT}/posthoc_java.json", "w"), indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != "stations"}, indent=1))


if __name__ == "__main__":
    main()
