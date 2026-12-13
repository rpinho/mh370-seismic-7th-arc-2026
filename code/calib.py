"""Empirical amplitude-magnitude calibration from USGS-catalogued events, same processing.
Usage: python -I calib.py /path/to/raw/catalog.csv"""
import os
import sys, json, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.signal import sosfiltfilt
from obspy import UTCDateTime
from obspy.geodetics import gps2dist_azimuth
from common import OUT, FS, SOS, VT, load_vel
from grid import sta_coords, p_time

BASE = UTCDateTime(2014, 3, 1)


def peak_disp(v):
    vb = sosfiltfilt(SOS["P"], np.nan_to_num(v.astype(np.float64)))
    return sosfiltfilt(SOS["P"], np.cumsum(vb) / FS)


def main(catf):
    stas = json.load(open(f"{OUT}/stations_used.json"))
    sc = {s: sta_coords(s) for s in stas}
    evs = []
    for r in csv.DictReader(open(catf)):
        if r["magType"] != "mb" or float(r["depth"]) > 200:
            continue
        t = UTCDateTime(r["time"]) - BASE
        if not (900 < t < 15 * 86400 - 3600):
            continue
        if 6 * 86400 + 22 * 3600 <= t <= 7 * 86400 + 4 * 3600:   # keep the target window unseen
            continue
        evs.append((r["id"], t, float(r["latitude"]), float(r["longitude"]), float(r["depth"]), float(r["mag"])))
    print("events", len(evs))
    rowsP, rowsT = [], []
    for eid, t, la, lo, dep, mb in evs:
        for s in stas:
            dkm = gps2dist_azimuth(la, lo, *sc[s])[0] / 1e3
            deg = dkm / 111.195
            if deg > 40 or deg < 2:
                continue
            tP = t + p_time(deg, dep)
            v = load_vel(s, tP - 200, tP + 100)
            if np.isfinite(v).mean() > 0.99:
                d = peak_disp(v)
                i0 = int(200 * FS)
                A = np.max(np.abs(d[i0 - 5 * 20:i0 + 5 * 20]))
                noise = np.median([np.max(np.abs(d[i0 - (15 + 10 * j + 10) * 20:i0 - (15 + 10 * j) * 20])) for j in range(5)])
                rowsP.append((mb, deg, A, A / noise, eid, s))
            tT = t + dkm / VT
            v = load_vel(s, tT - 900, tT + 200)
            if np.isfinite(v).mean() > 0.99:
                y = np.abs(sosfiltfilt(SOS["T"], np.nan_to_num(v.astype(np.float64))))
                i0 = int(900 * FS)
                A = np.max(y[i0 - 90 * 20:i0 + 90 * 20])
                noise = np.median([np.max(y[i0 - (90 + 180 * (j + 1)) * 20:i0 - (90 + 180 * j) * 20]) for j in range(3)])
                rowsT.append((mb, dkm, A, A / noise, eid, s))
    P = [r for r in rowsP if r[3] >= 3]
    mb = np.array([r[0] for r in P]); deg = np.array([r[1] for r in P]); A = np.array([r[2] for r in P])
    y = mb - np.log10(A)
    X = np.c_[np.ones_like(deg), deg]
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    res = y - X @ coef
    sig = float(np.std(res, ddof=2))
    cov = sig ** 2 * np.linalg.inv(X.T @ X)
    cT, nT = {}, {}
    for s in stas:
        rr = [r for r in rowsT if r[5] == s and r[3] >= 3]
        nT[s] = len(rr)
        if len(rr) >= 2:
            cT[s] = float(np.median([np.log10(r[2]) + 0.5 * np.log10(r[1]) - r[0] for r in rr]))
    out = dict(a=float(coef[0]), b=float(coef[1]), sigma=sig, cov=cov.tolist(), nP_used=len(P),
               nP_pairs=len(rowsP), n_events_used=len(set(r[4] for r in P)), deg_range=[float(deg.min()), float(deg.max())],
               mb_range=[float(mb.min()), float(mb.max())], cT=cT, nT=nT, n_events=len(evs))
    json.dump(out, open(f"{OUT}/calib.json", "w"), indent=1)
    np.save(f"{OUT}/calib_rowsP.npy", np.array([r[:4] for r in rowsP], dtype=float))
    np.save(f"{OUT}/calib_rowsT.npy", np.array([r[:4] for r in rowsT], dtype=float))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
