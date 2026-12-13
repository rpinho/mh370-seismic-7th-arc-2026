"""Travel times (P via TauP iasp91, T via great-circle/1.48 km/s) for source sets and stations."""
import os
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from obspy import read_inventory
from obspy.geodetics import gps2dist_azimuth, kilometers2degrees
from obspy.taup import TauPyModel
from common import RAW, OUT, VT, arc_points

_model = None


def sta_coords(sta):
    inv = read_inventory(f"{RAW}/{sta}/resp.xml")
    s = inv[0][0]
    return s.latitude, s.longitude


def p_time(dist_deg, depth_km=0.0):
    global _model
    if _model is None:
        _model = TauPyModel("iasp91")
    arr = _model.get_travel_times(source_depth_in_km=max(depth_km, 0.0), distance_in_degree=dist_deg,
                                  phase_list=["P", "p", "Pn", "Pdiff"])
    return min(a.time for a in arr) if arr else np.nan


def travel_times(sources, stas, depth_km=0.0):
    """sources: (S,2) lat,lon. Returns dict with ttP, ttT, dist_km (S,K)."""
    S, K = len(sources), len(stas)
    ttP = np.zeros((S, K)); ttT = np.zeros((S, K)); dk = np.zeros((S, K))
    sc = [sta_coords(s) for s in stas]
    for i, (la, lo) in enumerate(sources):
        for k, (sla, slo) in enumerate(sc):
            d = gps2dist_azimuth(la, lo, sla, slo)[0] / 1e3
            dk[i, k] = d
            ttP[i, k] = p_time(kilometers2degrees(d), depth_km)
            ttT[i, k] = d / VT
    return dict(ttP=ttP, ttT=ttT, dist_km=dk, coords=np.array(sc))


def arc_tt(stas):
    f = f"{OUT}/tt_arc.npz"
    if os.path.exists(f):
        z = np.load(f, allow_pickle=True)
        if list(z["stas"]) == list(stas):
            return dict(z)
    pts, _ = arc_points(25)
    tt = travel_times(pts, stas)
    tt["pts"] = pts; tt["stas"] = np.array(stas)
    np.savez(f, **tt)
    return tt
