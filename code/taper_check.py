"""POST-HOC check (after referee R2): obspy's remove_response applies its own cosine taper
(taper_fraction=0.05, i.e. 2.5% of the padded trace per end, ~2,205 s for a padded day), which reaches
~1,305 s into each day despite the 900 s padding. Reprocess 2014-03-08 for every used station with
remove_response(taper=False) (everything else identical), recompute that day's z scores with the
frozen per-station medians/MADs, and rescore the target against the frozen null.
Usage: python -I taper_check.py"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from obspy import read, read_inventory, UTCDateTime, Stream
from common import RAW, OUT, FS, T0_TARGET, energy_1s, ratio, ztol, load_vel
import search
from search import Null
from grid import arc_tt
from posthoc_tmask import load_lean

PAD = 900
DAY = 7  # 0-based index of 2014-03-08


def day_vel_notaper(sta):
    inv = read_inventory(f"{RAW}/{sta}/resp.xml")
    t1 = UTCDateTime(2014, 3, 1) + DAY * 86400
    st = Stream()
    for dd in (DAY - 1, DAY, DAY + 1):
        f = f"{RAW}/{sta}/2014-03-{dd + 1:02d}.mseed"
        if os.path.exists(f) and os.path.getsize(f) > 0:
            st += read(f, starttime=t1 - PAD, endtime=t1 + 86400 + PAD)
    n = int(86400 * FS)
    out = np.full(n, np.nan, dtype=np.float32)
    for tr in st:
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
            tr.filter("lowpass", freq=8.0, corners=8, zerophase=True)
            tr.decimate(int(round(sr / FS)), no_filter=True)
        tr.remove_response(inventory=inv, output="VEL", pre_filt=(0.3, 0.5, 8.5, 9.5),
                           water_level=None, taper=False)
        tr.taper(max_percentage=None, max_length=10)
        i0 = int(round((tr.stats.starttime - t1) * FS))
        x = tr.data.astype(np.float64) * 1e9
        lo = max(0, i0); hi = min(n, i0 + len(x))
        if hi > lo:
            out[lo:hi] = x[lo - i0:hi - i0]
    return out


def main():
    stas, ZP, ZT, meta = load_lean()
    tt = arc_tt(stas)
    N = Null(np.load(f"{OUT}/null_arc.npy"))
    d0 = DAY * 86400
    maxdiff = {}
    for k, s in enumerate(stas):
        v8 = day_vel_notaper(s)
        before = load_vel(s, d0 - 900, d0)
        after = load_vel(s, d0 + 86400, d0 + 86400 + 900)
        v = np.concatenate([before, v8, after])
        for band, Z in (("P", ZP), ("T", ZT)):
            z = ztol(ratio(energy_1s(v, band), band), meta[s][f"med{band}"], meta[s][f"mad{band}"], band)
            seg = z[900:900 + 86400]
            old = np.array(Z[k, d0:d0 + 86400])
            dd = np.nanmax(np.abs(seg[:7200] - old[:7200]))
            maxdiff[f"{s}.{band}"] = float(dd)
            Z[k, d0:d0 + 86400] = seg
        print(s, "max |dz| in 00:00-02:00:", maxdiff[f"{s}.P"], maxdiff[f"{s}.T"], flush=True)
    sp, st = search.beam_max(ZP, tt["ttP"], T0_TARGET, "P"), search.beam_max(ZT, tt["ttT"], T0_TARGET, "T")
    pP, pT, pc = N.p(sp[0], st[0])
    res = dict(label="POST-HOC taper check: 2014-03-08 reprocessed with remove_response(taper=False)",
               target=dict(SP=sp[0], ST=st[0], pP=pP, pT=pT, pcomb=pc),
               max_abs_dz_00_02h=maxdiff)
    json.dump(res, open(f"{OUT}/posthoc_taper_check.json", "w"), indent=1)
    print(json.dumps(res["target"]))


if __name__ == "__main__":
    main()
