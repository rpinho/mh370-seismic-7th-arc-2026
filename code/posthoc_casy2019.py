"""POST HOC diagnostic (v1.1.0): where Anderson's 2019 IU.CASY T-wave pick (01:10:40 UTC, 370location.org,
10 Feb 2019) sits in the frozen search. Reads the frozen features and travel times; changes nothing.
Reports, per grid point, the origin time the frozen T model (distance / 1.48 km/s) implies for an arrival
at CASY at 01:10:40; CASY's T-band z near the pick; how often CASY reaches that z over 1-15 March; and the
per-station T values in the released best T cell, to show CASY's share of the target T statistic.
Usage: python -I posthoc_casy2019.py   (writes out/posthoc_casy2019.json)"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from obspy import UTCDateTime
from common import OUT, WIN, T0_TARGET, TOL
from search import load_all
from grid import arc_tt

BASE = UTCDateTime(2014, 3, 1)
PICK = int(UTCDateTime(2014, 3, 8, 1, 10, 40) - BASE)


def main():
    stas, ZP, ZT, meta = load_all()
    tt = arc_tt(stas); k = stas.index("IU.CASY")
    f = np.load(f"{OUT}/feat_IU.CASY.npz")
    zraw = np.clip((f["RT"] - f["medT"]) / (1.4826 * f["madT"]), -3, 10)
    near = zraw[PICK - TOL["T"]:PICK + TOL["T"] + 1]
    zmax = float(np.nanmax(near)); allz = zraw[np.isfinite(zraw)]
    grid = []
    for s in range(tt["ttT"].shape[0]):
        t0 = PICK - tt["ttT"][s, k]
        grid.append(dict(lat=round(float(tt["pts"][s][0]), 3), lon=round(float(tt["pts"][s][1]), 3),
                         casy_dist_km=round(float(tt["dist_km"][s, k]), 1), casy_ttT_s=round(float(tt["ttT"][s, k]), 1),
                         implied_origin_utc=str(BASE + round(float(t0))),
                         inside_0019_0035_with_tolerance=bool(T0_TARGET - TOL["T"] <= t0 <= T0_TARGET + WIN + TOL["T"])))
    tgt = json.load(open(f"{OUT}/target_result.json")) if os.path.exists(f"{OUT}/target_result.json") else None
    best = None
    if tgt:
        b = tgt["bestT"]; s = int(np.argmin([abs(p[0] - b["lat"]) + abs(p[1] - b["lon"]) for p in tt["pts"]]))
        t0 = int(UTCDateTime(b["t0"]) - BASE)
        vals = {st: round(float(ZT[kk, int(t0 + round(tt["ttT"][s, kk]))]), 4) for kk, st in enumerate(stas)}
        x = np.array([v for v in vals.values()], float)
        best = dict(cell=b, per_station_T=vals, beam=round(float(np.nanmean(x)), 6),
                    beam_without_CASY=round(float(np.nanmean(np.delete(x, k))), 6))
    res = {"label": "POST HOC diagnostic of a published single-station pick; not a test",
           "pick_utc": str(BASE + PICK),
           "casy_raw_T_z_max_within_90s": round(zmax, 4),
           "casy_fraction_of_seconds_1_15_March_with_raw_T_z_at_least_that": round(float(np.mean(allz >= zmax)), 6),
           "grid": grid, "released_best_T_cell": best}
    json.dump(res, open(f"{OUT}/posthoc_casy2019.json", "w"), indent=1)
    print(json.dumps({k_: v for k_, v in res.items() if k_ != "grid"}, indent=1))


if __name__ == "__main__":
    main()
