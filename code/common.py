"""Shared definitions for the frozen seismic search (see ../FREEZE.md)."""
import os
import numpy as np
from scipy.signal import butter, sosfiltfilt
from scipy.ndimage import median_filter, uniform_filter1d, maximum_filter1d

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = f"{ROOT}/raw"
PROC = f"{ROOT}/proc"
OUT = f"{ROOT}/out"
FS = 20.0
DAYS = 15                      # 2014-03-01 .. 2014-03-15
NSEC = DAYS * 86400
T0_TARGET = 7 * 86400 + 19 * 60   # 2014-03-08 00:19:00 in s since 2014-03-01
WIN = 16 * 60                     # origin-time window length
STEP = {"P": 5, "T": 30}
VT = 1.48                         # km/s

SOS = {"P": butter(4, [1.0, 4.0], btype="band", fs=FS, output="sos"),
       "T": butter(4, [2.0, 6.0], btype="band", fs=FS, output="sos")}
# signal window [a,b], noise window [c,d] relative to t (s)
WINDOWS = {"P": ((-2, 8), (-120, -10)), "T": ((-30, 30), (-600, -60))}
TOL = {"P": 3, "T": 90}
MINSTA = {"P": 4, "T": 3}


def stations():
    out = []
    for line in open(f"{ROOT}/code/stations.txt"):
        p = line.split()
        if p:
            out.append(tuple(p))
    return out


def arc_points(n=25):
    from obspy.geodetics import gps2dist_azimuth
    verts = [(-20.0, 104.6), (-30.0, 98.3), (-35.0, 93.0), (-40.0, 84.4)]
    # densify each segment along the great circle, then resample equally in arc length
    pts = []
    for (la1, lo1), (la2, lo2) in zip(verts[:-1], verts[1:]):
        for f in np.linspace(0, 1, 400, endpoint=False):
            pts.append(_gc_interp(la1, lo1, la2, lo2, f))
    pts.append(verts[-1])
    pts = np.array(pts)
    d = [0.0]
    for i in range(1, len(pts)):
        d.append(d[-1] + gps2dist_azimuth(*pts[i - 1], *pts[i])[0] / 1e3)
    d = np.array(d)
    tgt = np.linspace(0, d[-1], n)
    idx = [int(np.argmin(abs(d - x))) for x in tgt]
    return pts[idx], tgt


def _gc_interp(la1, lo1, la2, lo2, f):
    p1 = np.radians([la1, lo1]); p2 = np.radians([la2, lo2])
    v1 = np.array([np.cos(p1[0]) * np.cos(p1[1]), np.cos(p1[0]) * np.sin(p1[1]), np.sin(p1[0])])
    v2 = np.array([np.cos(p2[0]) * np.cos(p2[1]), np.cos(p2[0]) * np.sin(p2[1]), np.sin(p2[0])])
    om = np.arccos(np.clip(v1 @ v2, -1, 1))
    v = (np.sin((1 - f) * om) * v1 + np.sin(f * om) * v2) / np.sin(om)
    return np.degrees(np.arcsin(v[2])), np.degrees(np.arctan2(v[1], v[0]))


def load_vel(sta, t1, t2):
    """20 sps velocity (nm/s) for absolute seconds [t1, t2) since 2014-03-01; NaN where missing."""
    n = int(round((t2 - t1) * FS))
    out = np.full(n, np.nan, dtype=np.float32)
    i1 = int(round(t1 * FS)); i2 = i1 + n
    spd = int(86400 * FS)
    for day in range(max(0, i1 // spd), min(DAYS, (i2 - 1) // spd + 1)):
        f = f"{PROC}/{sta}/2014-03-{day + 1:02d}.npy"
        if not os.path.exists(f):
            continue
        a = np.load(f, mmap_mode="r")
        lo = max(i1, day * spd); hi = min(i2, (day + 1) * spd)
        out[lo - i1:hi - i1] = a[lo - day * spd:hi - day * spd]
    return out


def energy_1s(vel, band):
    """1-s mean squared band-passed velocity; NaN for seconds touched by gaps (+-5 s)."""
    bad = ~np.isfinite(vel)
    x = np.where(bad, 0.0, vel).astype(np.float64)
    y = sosfiltfilt(SOS[band], x)
    ns = len(y) // int(FS)
    e = (y[:ns * int(FS)] ** 2).reshape(ns, int(FS)).mean(1)
    b = bad[:ns * int(FS)].reshape(ns, int(FS)).any(1)
    b = maximum_filter1d(b.astype(np.uint8), 11).astype(bool)
    e[b] = np.nan
    return e


def ratio(e, band):
    """R(t) = log10(mean e over signal window / median e over noise window), 1-s series."""
    (a, b), (c, d) = WINDOWS[band]
    le = np.log10(np.maximum(e, 1e-30))
    ok = np.isfinite(e)
    fill = np.nanmedian(le) if ok.any() else 0.0
    lef = np.where(ok, le, fill)
    ef = np.where(ok, e, 10 ** fill)
    # signal: mean over [t+a, t+b]
    L = b - a + 1
    sig = uniform_filter1d(ef, L, mode="nearest", origin=0)       # centred mean
    sig = np.roll(sig, -((a + b) // 2))
    # noise: median of log e over [t+c, t+d]
    Ln = d - c + 1
    nz = median_filter(lef, size=Ln, mode="nearest")
    nz = np.roll(nz, -((c + d) // 2))
    R = np.log10(sig) - nz
    # mask where any part of the signal window is missing
    miss = uniform_filter1d((~ok).astype(float), L, mode="nearest")
    miss = np.roll(miss, -((a + b) // 2))
    R[miss > 0] = np.nan
    return R


def ztol(R, med, mad, band):
    z = np.clip((R - med) / (1.4826 * mad), -3, 10)
    zz = np.where(np.isfinite(z), z, -99.0)
    zz = maximum_filter1d(zz, 2 * TOL[band] + 1, mode="nearest")
    zz[zz < -50] = np.nan
    return zz.astype(np.float32)


def beam_max(Z, tt, w0, band):
    """Z: (K, N) tolerance z arrays indexed by absolute s; tt: (S, K) travel times (s);
    w0: window start (abs s). Returns (max beam, s_index, t0)."""
    step = STEP[band]
    t0s = w0 + np.arange(0, WIN + 1, step)
    idx = (t0s[None, :, None] + np.round(tt)[:, None, :]).astype(np.int64)  # S,T,K
    K = Z.shape[0]
    idx = np.clip(idx, 0, Z.shape[1] - 1)
    vals = Z[np.arange(K)[None, None, :], idx]
    n = np.isfinite(vals).sum(-1)
    with np.errstate(invalid="ignore", divide="ignore"):
        B = np.nansum(vals, -1) / n
    B[n < MINSTA[band]] = np.nan
    if not np.isfinite(B).any():
        return np.nan, -1, -1
    j = np.nanargmax(B)
    s, t = np.unravel_index(j, B.shape)
    return float(B[s, t]), int(s), int(t0s[t])
