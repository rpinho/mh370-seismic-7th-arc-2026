"""P-only and T-only detection thresholds from the injection rows (sensitivity, not frozen)."""
import os
import numpy as np, json
from scipy.optimize import curve_fit
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")
r = np.load(f"{OUT}/inject_rows.npy")
f = lambda x, x0, k: 1 / (1 + np.exp(-(x - x0) / k))
res = {}
for name, col in (("P_only", 6), ("T_only", 7)):
    det = (r[:, col] <= 0.01).astype(float)
    (x0, k), _ = curve_fit(f, r[:, 0], det, p0=[4.5, 0.2], bounds=([0, 0.01], [8, 3]))
    res[name] = dict(M50=float(x0), M90=float(x0 + k * np.log(9)))
json.dump(res, open(f"{OUT}/ponly.json", "w"), indent=1); print(res)
