"""Response removal to velocity (nm/s), 20 sps, one .npy per station-day (NaN in gaps).
Each day is processed with 15 min of the neighbouring days to avoid edge tapers at midnight.
Usage: python -I preprocess.py NET.STA [NET.STA ...]"""
import os
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from obspy import read, read_inventory, UTCDateTime, Stream
from common import RAW, PROC, FS, DAYS

PAD = 900


def proc_station(sta):
    d = f"{RAW}/{sta}"
    inv = read_inventory(f"{d}/resp.xml")
    os.makedirs(f"{PROC}/{sta}", exist_ok=True)
    for day in range(DAYS):
        outf = f"{PROC}/{sta}/2014-03-{day + 1:02d}.npy"
        if os.path.exists(outf):
            continue
        t1 = UTCDateTime(2014, 3, 1) + day * 86400
        st = Stream()
        for dd in (day - 1, day, day + 1):
            f = f"{d}/2014-03-{dd + 1:02d}.mseed"
            if 0 <= dd < DAYS and os.path.exists(f) and os.path.getsize(f) > 0:
                try:
                    st += read(f, starttime=t1 - PAD, endtime=t1 + 86400 + PAD)
                except Exception as e:
                    print(sta, day, "read error", e)
        n = int(86400 * FS)
        out = np.full(n, np.nan, dtype=np.float32)
        if len(st):
            for tr in st:   # some loggers report e.g. 99.99999 sps; snap to nominal
                sr = tr.stats.sampling_rate
                if abs(sr - round(sr)) < 1e-3:
                    tr.stats.sampling_rate = float(round(sr))
            st.merge(method=1)
            st = st.split()
            for tr in st:
                if tr.stats.npts / tr.stats.sampling_rate < 120:
                    continue
                tr.detrend("demean"); tr.detrend("linear")
                tr.taper(max_percentage=None, max_length=10)
                sr = tr.stats.sampling_rate
                if sr > FS:
                    fac = int(round(sr / FS))
                    tr.filter("lowpass", freq=8.0, corners=8, zerophase=True)
                    tr.decimate(fac, no_filter=True)
                tr.remove_response(inventory=inv, output="VEL",
                                   pre_filt=(0.3, 0.5, 8.5, 9.5), water_level=None)
                tr.taper(max_percentage=None, max_length=10)
                i0 = int(round((tr.stats.starttime - t1) * FS))
                x = tr.data.astype(np.float64) * 1e9
                lo = max(0, i0); hi = min(n, i0 + len(x))
                if hi > lo:
                    out[lo:hi] = x[lo - i0:hi - i0]
        np.save(outf, out)
        print(sta, day + 1, f"{np.isfinite(out).mean():.3f}", flush=True)


if __name__ == "__main__":
    for s in sys.argv[1:]:
        proc_station(s)
