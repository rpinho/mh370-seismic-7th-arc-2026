"""Write the post-hoc final-land-leg table (out/posthoc_landlegs.npz) as JSON. Usage: python -I posthoc_export.py"""
import os, json, numpy as np
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")
z = np.load(f"{OUT}/posthoc_landlegs.npz")
L, NC, stas = z["L"], z["ncross"], [str(s) for s in z["stas"]]
res = {"label": "POST-HOC: final land leg (km) along source-station great circles, Natural Earth 1:10m coastline",
       "per_station": {s: dict(min=float(L[:, k].min()), median=float(np.median(L[:, k])), max=float(L[:, k].max()),
                               n_paths_le_50km=int((L[:, k] <= 50).sum()),
                               n_paths_no_coast_crossing=int((NC[:, k] == 0).sum()),
                               n_paths_multiple_crossings=int((NC[:, k] > 1).sum())) for k, s in enumerate(stas)},
       "note": "A path with no mapped coastline crossing gets 0 km by default; that is not a measured land distance.",
       "km_by_arc_point": {s: [round(float(x), 1) for x in L[:, k]] for k, s in enumerate(stas)},
       "n_crossings_by_arc_point": {s: [int(x) for x in NC[:, k]] for k, s in enumerate(stas)}}
json.dump(res, open(f"{OUT}/posthoc_landlegs.json", "w"), indent=1)
print("ok")
