"""Energy SCENARIO for a ~170 t aircraft entering water, set beside the synthetic-injection midpoints.
Revised after referees R1/R2: this is a scenario calculation, not a bound.
- Efficiencies 1e-6..1e-3 come from solid- and granular-target impact studies; their transfer to an
  aircraft entering deep water is not validated. 1e-2 is an extra scenario, not a physical upper bound.
- Both energy-magnitude relations are historical: log10 E = 2.4 m - 1.2 uses the historical unified
  magnitude m; log10 E = 1.5 Ms + 4.8 is a surface-wave (Ms) relation. Applying either to this
  pipeline's mb-like scale (calibrated to modern USGS mb) is a substitution, not a valid conversion.
Usage: python -I physics.py"""
import os, json, numpy as np
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")

mass = 170e3
KE = {v: 0.5 * mass * v ** 2 for v in (200.0, 300.0)}
eff = {"1e-6": 1e-6, "1e-4": 1e-4, "1e-3": 1e-3, "1e-2 (extra scenario)": 1e-2}
REL = {"historical_unified_m (log10 E = 2.4 m - 1.2)": (2.4, -1.2),
       "historical_Ms (log10 E = 1.5 Ms + 4.8)": (1.5, 4.8)}


def m_from_E(E):
    return {k: (np.log10(E) - b) / a for k, (a, b) in REL.items()}


def E_from_m(m):
    return {k: 10 ** (a * m + b) for k, (a, b) in REL.items()}


res = dict(label="SCENARIO calculation, not a bound. Magnitude-energy relations are historical scales; "
                 "substituting this pipeline's mb-like midpoints into them is not a valid conversion.",
           assumptions=dict(mass_kg=mass, speeds_m_per_s=[200.0, 300.0],
                            efficiency_scenarios=list(eff.keys())),
           KE_J=KE, scenarios={})
for name, k in eff.items():
    lo, hi = KE[200.0] * k, KE[300.0] * k
    res["scenarios"][name] = dict(E_lo_J=lo, E_hi_J=hi, m_lo=m_from_E(lo), m_hi=m_from_E(hi))
try:
    inj = json.load(open(f"{OUT}/inject_result.json"))
    res["synthetic_midpoints_under_substitution"] = {q: dict(m=inj[q], E_J=E_from_m(inj[q])) for q in ("M50", "M90")}
    e50 = E_from_m(inj["M50"])["historical_unified_m (log10 E = 2.4 m - 1.2)"]
    res["ratios_under_substitution"] = {
        "note": "Ratio of the M50 energy (historical unified-m relation) to the top of each scenario. Arithmetic only; "
                "no margin or detection probability follows.",
        "decades_vs_1e-2_scenario_top": float(np.log10(e50 / (KE[300.0] * 1e-2))),
        "decades_vs_1e-3_scenario_top": float(np.log10(e50 / (KE[300.0] * 1e-3))),
        "efficiency_needed_for_M50_energy_300_200_m_per_s": [float(e50 / KE[300.0]), float(e50 / KE[200.0])]}
except FileNotFoundError:
    pass
json.dump(res, open(f"{OUT}/physics.json", "w"), indent=1)
print(json.dumps(res, indent=1))
