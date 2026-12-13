"""POST-HOC diagnostic (after referee R2): effective marginal cutoffs of the combined rule and their
sensitivity to which days are in the calibration null. No refit of power.
For each T-set (frozen, leg50, island), the effective cutoff is the smallest band score that gives
p_comb <= 0.01 when the other band is uninformative. Block sensitivity: recompute with each
calendar day's calibration starts removed in turn (and with 15 March removed, as R2 did).
Usage: python -I posthoc_tail.py"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from search import Null, ALPHA
from common import OUT

SETS = {"frozen": "null_arc.npy", "leg50": "posthoc_leg50_null.npy", "island": "posthoc_island_null.npy"}


def cutoff(cal, band):
    """Smallest score in `band` (1=P, 2=T) with p_comb <= ALPHA when the other band has p = 1."""
    N = Null(np.vstack([cal, cal[:0]]), ncal=len(cal))
    vals = np.unique(cal[:, band])[::-1]
    best = None
    for v in vals:                     # descending: candidate thresholds just above each null score
        x = v + 1e-9
        pc = N.p(x, -1e9)[2] if band == 1 else N.p(-1e9, x)[2]
        if pc <= ALPHA:
            best = x
        else:
            break
    return None if best is None else float(best - 1e-9)


def top(cal, band, n=3):
    o = np.argsort(-cal[:, band])[:n]
    return [dict(start_s=int(cal[i, 0]), score=float(cal[i, band])) for i in o]


res = {"label": "POST-HOC diagnostic; cutoffs are the score of the null window at the boundary (target must be strictly above)"}
for name, f in SETS.items():
    arr = np.load(f"{OUT}/{f}")
    cal = arr[:600]
    r = dict(cutoff_P=cutoff(cal, 1), cutoff_T=cutoff(cal, 2), top3_T=top(cal, 2), top3_P=top(cal, 1))
    day = (cal[:, 0] // 86400).astype(int) + 1
    loo = {}
    for d in np.unique(day):
        c = cal[day != d]
        loo[int(d)] = dict(n=int(len(c)), cutoff_P=cutoff(c, 1), cutoff_T=cutoff(c, 2))
    r["drop_one_day"] = loo
    tvals = [v["cutoff_T"] for v in loo.values()]; pvals = [v["cutoff_P"] for v in loo.values()]
    r["drop_one_day_range"] = dict(T=[min(tvals), max(tvals)], P=[min(pvals), max(pvals)])
    res[name] = r
    print(name, "cutoff P %.4f T %.4f" % (r["cutoff_P"], r["cutoff_T"]),
          "drop-one-day T range", np.round(r["drop_one_day_range"]["T"], 3), "P range", np.round(r["drop_one_day_range"]["P"], 3),
          "drop 15 Mar T", loo[15]["cutoff_T"])
json.dump(res, open(f"{OUT}/posthoc_tail.json", "w"), indent=1)
