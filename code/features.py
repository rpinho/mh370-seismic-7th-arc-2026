"""Per-station 1-s energy ratios R_P, R_T and robust z (tolerance-maxed) over all 15 days.
Usage: python -I features.py NET.STA [...]"""
import os
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from common import OUT, NSEC, DAYS, load_vel, energy_1s, ratio, ztol

M = 900


def station_energy(sta, band):
    e = np.full(NSEC, np.nan)
    for d in range(DAYS):
        v = load_vel(sta, d * 86400 - M, (d + 1) * 86400 + M)
        ed = energy_1s(v, band)
        e[d * 86400:(d + 1) * 86400] = ed[M:M + 86400]
    return e


def run(sta):
    res = {}
    for b in ("P", "T"):
        e = station_energy(sta, b)
        R = ratio(e, b)
        med = np.nanmedian(R)
        mad = np.nanmedian(np.abs(R - med))
        res[f"R{b}"] = R.astype(np.float32)
        res[f"Z{b}"] = ztol(R, med, mad, b)
        res[f"med{b}"] = med
        res[f"mad{b}"] = mad
        if b == "P":
            res["cov"] = np.isfinite(e).mean()
            t = 7 * 86400
            res["cov_target"] = np.isfinite(e[t:t + 7200]).mean()
    np.savez(f"{OUT}/feat_{sta}.npz", **res)
    print(sta, f"cov={res['cov']:.3f} cov_target={res['cov_target']:.3f}",
          f"medP={res['medP']:.3f} madP={res['madP']:.3f} medT={res['medT']:.3f} madT={res['madT']:.3f}",
          flush=True)


if __name__ == "__main__":
    for s in sys.argv[1:]:
        run(s)
