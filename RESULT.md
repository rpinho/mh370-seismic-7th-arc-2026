# RESULT: land seismometers, 7th arc, 00:19 to 00:35 UTC, 8 March 2014
Run 2026-12-13 under FREEZE.md, an author-reported local freeze with no independent registration (see TIMELINE.md). Revised the same day after two rounds of blind AI referee review (R1 and R2, both REVISE; reports in referee/). Seismometer data only: no hydrophones, no CTBTO hydroacoustic data.

## What this is
A non-detection for one frozen statistic. On a 25-point approximation of the 7th arc from 20°S to 40°S (up to ~34 km off the reference arc) with origin times 00:19 to 00:35 UTC, the network-averaged P and T-phase energy statistic at the target is not unusual compared with random times: **p_comb = 0.81** (p_P = 0.93, p_T = 0.60; 600 random calibration windows). The data give no evidence either way about an impact.

The injection midpoints (mb-like 4.48 for 50% and 4.66 for 90% detection) describe the specified synthetic signals on this grid. They are not calibrated detection limits for real earthquakes or for an aircraft impact (reasons below). The energy comparison at the end is a scenario calculation under stated assumptions. It does not establish a margin or show that a detection was impossible.

## Numbers (frozen analysis)
| Item | Value |
|---|---|
| Stations (17) | G.AIS, G.PAF, G.RODM, II.COCO, AU.XMIS, II.DGAR, IU.NWAO, AU.MUN, AU.RKGY, AU.BLDU, AU.KLBR, AU.MORW, AU.GIRL, IU.MBWA, GE.CISI, GE.JAGI, IU.CASY (channels in STATIONS.md) |
| Target statistic | S_P = 1.187 (calibration median 1.45), S_T = 2.750 (median 2.90) |
| Target p-values | p_P = 561/601 = 0.93, p_T = 358/601 = 0.60, p_comb = 487/601 = 0.81 |
| Highest grid cells (not significant) | P: 27.7°S 99.8°E, 00:25:30; T: 36.1°S 91.3°E, 00:29:00 |
| Injection midpoints, combined | 50%: 4.48 (bootstrap 90% interval 4.45 to 4.50); 90%: 4.66 (4.62 to 4.70) |
| Empirical recovery at 4.50 | 56/100 (T band alone 62, P band alone 3) |
| Single-band midpoints (exploratory) | P band: 4.77 / 4.98; T band: 4.46 / 4.64 |

The bootstrap intervals only measure simulation scatter for this synthetic family. They do not include calibration, site, path or catalogue uncertainty.

## Controls (frozen rules; all passed before the target was scored)
1. **Injection recovery.** 100 new injections at 4.66: 93 detected (≥85 needed). The validation reuses background windows: 94 of 100 draws share a start time with the fit set (90 distinct starts). It tests repeatability of the simulation on shared background, not independent sensitivity. Recovery counts any significant maximum, without requiring the right place or time.
2. **Null uniformity.** 300 held-out random windows against the 600 calibration windows: KS D = 0.045, nominal p = 0.58; 2 of 300 at p ≤ 0.01. The held-out windows are not independent of the calibration set (190 of 300 overlap a calibration origin window), and the KS reference ignores that the p-values are discrete. Not rejecting uniformity does not certify it.
3. **Positive control.** USGS 2014-03-04 23:14:15.17 UTC, 33.09°S 105.96°E, mb 4.6 (ISC MS 3.65, ISC event 604091439; record in data/), searched with the epicentre as the only source point: p_comb = 1/601. Best P origin 23:14:10, about 5.2 s before the catalogue time. This event also supplied 7 of the 121 station-event pairs in the magnitude calibration, so it does not independently check the magnitude scale.

Informational: the USGS Java event of 2014-03-07 23:52:18.6 (mb 4.1, 34 km deep) gave p_comb = 0.11, not detected. Its predicted T arrivals at some stations (for example G.AIS 00:41:42, G.PAF 00:55:51 on the same 1.48 km/s model) fall inside the target arrival interval. We did not check station by station whether it contributes energy to the target windows.

Exploratory checks by the referees (not rerun here): restricting calibration windows to ±2 h of the target clock time gives 93 windows and p_comb 0.90; ±1 h gives 43 and 0.89 (R1, R2). Keeping only the 447 calibration windows with finite scores over every station's full arrival span gives p_comb 0.79 (R2).

Taper check (post-hoc, after R2): ObsPy's `remove_response` applies its own cosine taper (5% of the padded trace), which reaches about 1,305 s into each day despite the 900 s padding, so the first ~22 minutes of 8 March were processed with a gain ramp. Reprocessing 8 March for all 17 stations with that taper off and rescoring the target against the frozen null leaves the target unchanged at displayed precision: S_P = 1.187475 (was 1.187474), S_T = 2.749542 (same), p_comb = 487/601 = 0.81 (results/posthoc_taper_check.json). Individual z scores in 00:00-02:00 do change, by up to several z units at some stations, but the target maxima do not. The null windows were not reprocessed.

## Post-hoc T-path sensitivity (not frozen; FREEZE_AMENDMENTS.md §3)
The frozen T model divides the whole distance by 1.48 km/s and uses every station. Several mainland stations are far inland on the path, so their T windows are probably mistimed. Two restrictions of the T band, each with its own null:

| T set | T stations | Target p_T | Target p_comb | Null KS p | Midpoint 50% / 90% (combined) |
|---|---|---|---|---|---|
| Frozen (all 17) | all | 0.60 | 0.81 | 0.58 | 4.48 / 4.66 (frozen grid); 4.46 / 4.61 (reduced grid) |
| Final land leg ≤ 50 km | 6 islands + CISI, JAGI, CASY, MUN (19/25 paths) | 0.25 | 0.40 | 0.48 | 4.62 / 4.89 |
| Islands only | AIS, PAF, RODM, COCO, XMIS, DGAR | 0.51 | 0.71 | 0.70 | 4.79 / 4.96 |

The P band is unchanged (p_P = 0.93; P-band-only midpoints 4.75 / 4.95 on the reduced grid). Neither restriction produces a detection. Reduced injection grid: mb 4.0 to 5.0 in 0.25 steps, 50 per level, same seed and code. Five levels of 50 trials give coarse fits.

How to read the midpoint changes:
- Against the same-grid baseline (4.46 / 4.61), M50 moves by +0.16 (land leg ≤ 50 km) and +0.33 (islands only). M90 moves by +0.28 and +0.36.
- These shifts are not a measured propagation loss. Each restriction changes two things at once: which receivers enter the T average, and the empirical null that sets the detection cutoff. They are receiver-selection experiments. The windows are not re-timed, and no ocean channel or shelf conversion is modelled.
- Effective cutoffs (results/posthoc_tail.json). When the P band is uninformative, a detection needs the T statistic above 6.00 (frozen set), 5.33 (land leg ≤ 50 km) or 6.48 (islands only). The P cutoff is 5.27 in all three sets.
- The island cutoff is set by a repeated extreme. The second- and third-highest island null scores are identical: windows starting 1,242,986 s and 1,243,819 s after 1 March (on 15 March) select the same grid node 7 s apart with identical station scores (R2). Removing one calendar day of calibration windows at a time moves the T cutoff over 5.28 to 6.48 for the islands, 4.96 to 5.33 for land leg ≤ 50 km, and 5.95 to 6.00 for the frozen set. The island and ≤ 50 km cutoffs drop most when 15 March is removed.
- That dependence shows directly at mb 4.75 for the islands: T alone passes 49 of 50 injections but the combined rule passes 18 of 50.
- Coast crossings: G.AIS, II.COCO and IU.CASY have no mapped coastline crossing on any path, so their 0 km is a default, not a measured land leg (flagged in results/posthoc_landlegs.json). Six AU.MUN paths cross the coast several times. AU.MUN, the only partly retained mainland station, has no T calibration term, so it gets no injected T in any set.

## Magnitude scale: what the midpoints rest on
- Empirical, from this pipeline's band-passed P amplitudes: log10 A_P[nm] = mb - 2.545 - 0.0338·Δ°. The components, reported separately because there is no supported way to combine them into one systematic:
  - residual scatter of station-event pairs: σ = 0.43;
  - coefficient standard errors: intercept 0.094, slope 0.0039 per degree;
  - USGS mb catalogue error: not estimated here;
  - selection: only 121 of 1,052 pairs pass SNR ≥ 3, which keeps bright signals and noise peaks. R1 found that raising the cut to SNR ≥ 10 (44 pairs) moves the intercept to 2.341 and the slope to 0.0348;
  - extrapolation: some grid-station distances reach 46.4°, beyond the 40° calibration range.
- The T band carries most injected detections, and its station terms are weak. They come from peak amplitudes in a ±90 s window. R1 showed the same peak test at deliberately wrong times (±1 h, ±2 h) passes at similar rates (2.3% to 4.9% vs 5.4% at the predicted time), so T attribution is not established. Station terms rest on 2 to 10 events per station; five stations have none and get no injected T.
- The synthetic signals follow the detector's own travel-time model exactly, with no radiation pattern, site scatter, variable duration or path dropout. An injected unit P measures 0.867 after calib.py's processing (median 0.955 for the T burst; R1).
- 4.48 and 4.66 are therefore midpoints for these synthetics on this grid. They are not limits on real sources. A 50% (or 90%) detection point still allows misses, and p = 0.81 is not a source-size confidence limit.

## Energy scenario (assumptions stated; not a bound)
- Kinetic energy: ½·m·v² with m = 170 t and v = 200 to 300 m/s gives 3.4 to 7.65 GJ. The mass is near the published zero-fuel weight (174,369 kg). The speed is a scenario, not a measurement.
- Assumed seismic efficiency: 1e-6 to 1e-3, the range used for impacts into rock and granular targets. There is no validation of this range for an aircraft entering deep water. 1e-2 is shown as an extra scenario, not a physical upper bound for sound.
- Converting energy to a magnitude needs an energy-magnitude relation. The two used here are not valid conversions for this case: log10 E = 2.4·m - 1.2 is for the historical unified magnitude, and log10 E = 1.5·Ms + 4.8 is a surface-wave relation. Neither applies directly to modern short-period USGS mb, still less to an acoustic or non-earthquake source. The main control event illustrates the mismatch: mb 4.6 versus MS 3.65. The table below is an illustration under that substitution, not a calibrated comparison.

| Scenario (substitution m ≈ mb, labelled not valid) | Value |
|---|---|
| Energy at the 4.48 midpoint | 3.5e9 J (historical unified m, 2.4m - 1.2) or 3.3e11 J (historical Ms, 1.5Ms + 4.8) |
| Radiated energy at efficiency 1e-3 / 1e-2 | 3.4e6 to 7.65e6 J / 3.4e7 to 7.65e7 J |
| Ratio, midpoint energy (2.4m - 1.2) to 7.65e7 J | 45, i.e. ≈1.66 decades |
| Same at efficiency 1e-3 | ≈2.66 decades |
| Efficiency needed to reach the midpoint energy (2.4m - 1.2) | 45% to 102% over 300 to 200 m/s |

Under these assumptions the scenario energies fall below the energy that the substitution assigns to the synthetic midpoint. That is arithmetic under a substitution the paragraph above disclaims. It is not a margin, a detection probability, or evidence that an impact was undetectable. physics.py and results/physics.json use the same labels. FREEZE.md had proposed this energy bracket and a ±0.3 mb catalogue allowance. Both were dropped from the interpretation after R1 (FREEZE_AMENDMENTS.md).

## Limits of tested coverage
- Tested: injected synthetics (1.5 Hz Ricker P and 2-6 Hz shaped T bursts) placed exactly at the 25 grid nodes, at integer-second origin times within 00:19-00:35, following the detector's own travel times. The look-elsewhere cost of the grid and both bands is paid.
- Not tested, so sensitivity there is unknown rather than zero:
  - sources between nodes (adjacent P predictions differ by up to 14.9 s and T by up to 84 s, against ±3 s and ±90 s tolerances; R2);
  - sources off the arc segment, or with origin times outside the window (whose energy can still fall inside a window);
  - travel-time errors beyond the tolerances;
  - emergent rather than impulsive sources;
  - real source spectra, radiation patterns, durations and path dropout;
  - T phases whose real timing departs from the 1.48 km/s whole-path model.
- Signals recorded only by hydrophones are outside this study.

## Files
- FREEZE.md (design, unchanged), FREEZE_AMENDMENTS.md (frozen vs as-run vs post-hoc), TIMELINE.md, STATIONS.md, PRIOR_ART.md.
- MANIFEST.md lists every released file with its SHA-256 and role.
- code/: the scripts, stations.txt and expected_missing_days.txt.
- results/: JSON results of the frozen and post-hoc analyses, plus CSV tables of post-hoc null scores and injection trials (written by the clean rebuild).
- data/: the USGS catalogue snapshot, the ISC record for the control event, and the Natural Earth 1:10m coastline (public domain).
- referee/: the R1 and R2 reports and RESPONSE.md.
- Waveforms are not included. code/download.sh fetches them (about 1.5 GB; processed arrays about 1.7 GB).

## Rerun
With bash, Python 3.14 and `requirements.txt`:
```
bash code/run_all.sh            # all stages: download, process, frozen, post
bash code/run_all.sh post       # control gate, target, physics and post-hoc only (needs out/ from earlier stages)
```
Set `PYTHON=/path/to/python` to choose the interpreter. Everything runs with `python -I` from a neutral working directory, one process at a time.

Before any expensive step, the script:
- checks the SHA-256 of the catalogue snapshot and of the coastline (copied from data/, or downloaded from a pinned Natural Earth commit);
- checks that every station has StationXML and 15 day files (two NWAO days are empty upstream; code/expected_missing_days.txt);
- refuses to process into a non-empty proc/ or out/ unless REUSE=1;
- stops before the target if any frozen control failed.

The release reproduces the selected 17 stations only, not the full candidate screening.

The USGS catalogue query used (snapshot in data/):
`https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&starttime=2014-02-28&endtime=2014-03-16&minlatitude=-75&maxlatitude=20&minlongitude=30&maxlongitude=170&minmagnitude=4.0&orderby=time-asc`
