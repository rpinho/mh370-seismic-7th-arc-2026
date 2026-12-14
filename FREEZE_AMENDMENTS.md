# Frozen, as-run and post-hoc

FREEZE.md is kept unchanged as the historical document. Its freeze is author-reported: it was written, by the author's account, before any waveform download. It is a local freeze with no independent registration (see TIMELINE.md for what the file times can and cannot show). This file separates three things: the frozen analysis, choices made while implementing it that FREEZE.md does not state or states differently, and analyses added afterwards.

## 1. Frozen analysis
The statistic, bands, windows, source grid, origin times, null design (900 windows, seed 20140308, 600/300 split), detection rule (p_comb ≤ 0.01), injection design, the three controls and their pass rules are as in FREEZE.md. The headline numbers in RESULT.md (target p_comb = 0.81, controls, midpoints 4.48/4.66) come from this analysis.

## 2. Implementation choices and deviations (made before the target was scored, but not all written down at the time)
- Station selection ran after preprocessing, on finite padded energy, and required ≥99.9% coverage of 2014-03-08 00:00-02:00. FREEZE.md said "before any processing" and "covers" without a tolerance.
- Channel substitutions: II.COCO loc 10 instead of 00; AU.RKGY SHZ instead of HHZ; GE.CISI and GE.JAGI from GEOFON. S1.AUCAR, S1.AUBUS and S1.AUALB excluded (reasons in STATIONS.md).
- Continuous day files (1-15 March) were downloaded instead of separate windows.
- Calibration (calib.py): USGS events in the box 75°S-20°N, 30°E-170°E, magType mb, depth ≤ 200 km, origin times inside the usable 1-15 March interval (28 February events and edge times were not used); station distances 2° to 40°; the first of P, p, Pn or Pdiff from iasp91; SNR = peak in a 10 s window around the predicted P divided by the median of five preceding 10 s window peaks; events with origin between 2014-03-07 22:00 and 03-08 04:00 skipped so the target hour stayed unscored.
- Gaps: missing noise energies are filled with the station's typical value, signal windows touching a gap are masked, and gaps are padded by 5 s. In injections, z values are recomputed on local segments and patched over limited extents around each arrival.
- The T injection burst is an 80 s segment with a Gaussian envelope of σ = 10 s (FREEZE.md says "40 s Gaussian envelope, σ = 10 s"; the envelope is the same, the segment is longer).
- The positive control uses source depth 0 km, like the arc grid.
- The informational Java mb 4.1 control was run after the target because its predicted arrivals overlap the target hour.
- Single-band (P-only, T-only) injection midpoints (ponly.py) are exploratory and were not in FREEZE.md. They score the same joint P+T injections; they are not P-only or T-only sources.
- T calibration SNR: the peak 2-6 Hz velocity within ±90 s of the predicted T divided by the median of the peaks in the three adjacent 180 s windows before it. The mb ≥ 4.0 floor comes from the catalogue query (minmagnitude=4.0); calib.py does not check it again.
- Amplitude normalisation in injections: the P pulse is a 1.5 Hz Ricker displacement scaled so that its once-filtered (1-4 Hz) peak equals the target amplitude, then differentiated. calib.py integrates and filters again, so a unit injected P measures 0.867 after calib.py's processing. The T burst is peak-normalised before a further filter (median 0.955 for a unit burst). Both figures are R1's, for their test; they are not universal corrections.
- Discretisation: travel times are rounded to whole seconds; windows are inclusive 1 s bins (signal 11 / 61 samples for P / T, noise 111 / 541).
- Control gates were checked by hand in the original run; nothing stopped the target being scored if a control failed. All three passed. code/run_all.sh now enforces the gate (code/gate.py).
- Control 1 (injection recovery at M90) is conditional: it reuses background windows from the fit (94 of 100 draws) and counts any significant maximum.
- The response-removal taper: preprocess.py pads each day by 900 s, but ObsPy's remove_response applies its own 5% cosine taper (about 2,205 s per end of a padded day), which reaches about 1,305 s into each day. This was not noticed in the original run. See the taper check in section 3.

## 2b. Interpretation changes after review (not changes to the analysis)
- FREEZE.md planned to convert the injection midpoints to energy with two energy-magnitude relations and to allow ±0.3 mb for the catalogue. After R1 (2026-12-13) both were dropped from the interpretation. The relations are historical scales and are not valid conversions for modern mb or acoustic sources. The ±0.3 had no supporting estimate. The energy comparison is kept only as a labelled scenario (RESULT.md, physics.py).

## 3. Post-hoc analyses (after referee R1, 2026-12-13; not frozen)
**Why.** FREEZE.md predicts T arrivals as the whole source-station distance divided by 1.48 km/s and uses T windows at every station. There was no check of the water path. R1 found that several mainland stations sit far inland on the path: IU.MBWA has a final land leg of 380-761 km (median 743 km), AU.KLBR 193-362 km, and AU.RKGY more than 180 km on 11 of 25 paths. For a land leg L at ~6 km/s the 1.48 km/s prediction is late by about L(1/1.48 - 1/6), roughly 92 s at 180 km, which is outside the ±90 s tolerance.

**What.** `code/posthoc_tmask.py`. Final land leg = distance from the station back along the source-station great circle to the nearest crossing of the Natural Earth 1:10m coastline (GeoJSON `ne_10m_coastline.geojson`, sha256 6f75ae0e0de157b14946e2255eb1f5486d9a13819032e26d4610852d296788f6; the copy fetched by referee R1; 0 km if no crossing is found). This is a coastline diagnostic, not ray tracing: shelf conversion, bathymetric blocking and refraction are not modelled. Two T-band restrictions, with the P band, null start times, detection rule and injection code unchanged:
- `leg50`: a T window is used for a source-station pair only if the final land leg is ≤ 50 km. Kept: G.AIS, G.PAF, G.RODM, II.COCO, AU.XMIS, II.DGAR, GE.CISI, GE.JAGI, IU.CASY (all 25 paths) and AU.MUN (19 of 25). Dropped from T: IU.NWAO, AU.RKGY, AU.BLDU, AU.KLBR, AU.MORW, AU.GIRL (52-60 km), IU.MBWA.
- `island`: T windows only at the six island stations G.AIS, G.PAF, G.RODM, II.COCO, AU.XMIS, II.DGAR.
Each variant gets its own null (same 900 candidate starts and redraw rule) and its own target p-value. Injections use the same seed and code as the frozen run, on a smaller grid (mb 4.0, 4.25, 4.5, 4.75, 5.0, 50 injections each) because the shared machine was heavily loaded. The `none` variant (frozen T set, same reduced grid) is the like-for-like baseline.

Results are in RESULT.md ("Post-hoc T-path sensitivity") and results/posthoc_*.json. The masks select receivers for each tested cell. They do not re-time windows, and injections still plant T at every station with a calibration term, whether or not the mask uses it. G.AIS, II.COCO and IU.CASY have no mapped coastline crossing (0 km is a default). Six AU.MUN paths cross the coast several times. These are flagged in results/posthoc_landlegs.json.

Added after R2 (2026-12-13):
- `code/posthoc_tail.py`: the effective marginal cutoffs of the combined rule for each T set, and how they move when one calendar day of calibration windows is removed (results/posthoc_tail.json). No power refit.
- `code/taper_check.py`: 8 March reprocessed with remove_response(taper=False) for all 17 stations, target rescored against the frozen null (results/posthoc_taper_check.json). The null windows were not reprocessed. A full reprocessing of all 15 days with the taper off was not done.
- Post-hoc null scores and injection trials are now written as CSV (results/posthoc_*_null.csv, posthoc_*_injections.csv) by the clean rebuild.

Added in v1.1.0 (2026-12-14, after an independent re-review pointed to prior work):
- `code/posthoc_casy2019.py`: where Anderson's 2019 IU.CASY T-wave pick (01:10:40 UTC) sits in the frozen search: implied origin time per grid point, CASY's z near the pick and how often CASY reaches it, and the per-station values in the released best T cell (results/posthoc_casy2019.json). A diagnostic, not a test.
- `code/posthoc_java.py`: a single-location test at 8.36S 107.92E, origin 00:27:04 UTC, outside the 20-40S grid (results/posthoc_java.json). The frozen code is used unchanged except for the source, the origin time and, for the primary version, a single origin time instead of a 16-minute scan (common.WIN set to 0 at run time). It has its own 600-window null from the frozen null start times, its own injections (frozen grid and seeds) and a nearby catalogued event for context. The secondary version keeps the 16-minute scan. The same nulls also score Anderson's 2018 Java Anomaly origin, 01:15:18 UTC, outside our window. README section "Post-hoc check: the 2026 Java candidate".

## 4. Where the ancillary numbers come from
| Number | Source |
|---|---|
| Shifted-time T peak rates (2.3%-4.9% vs 5.4%), unit-pulse responses 0.867 / 0.955, SNR ≥ 10 refit (2.341, 0.0348), 46.4° maximum distance, 14.9 s adjacent P differences, 190/300 overlapping holdout windows, 94/100 reused validation starts, clock-matched p (0.90, 0.89), AUBUS segment counts | Referee R1 audit (referee/R1_REFEREE_REPORT.md) |
| 84 s adjacent T differences, the repeated island extreme (starts 1,242,986 and 1,243,819 s), 447-window matched null (p_comb 0.79), coastline-crossing counts (reproduced in posthoc_landlegs.json) | Referee R2 audit (referee/R2_REFEREE_REPORT.md) |
| ISC MS 3.65 for the positive control | ISC event 604091439, data/isc_event_604091439_2026-12-13.txt (query URL inside) |
| USGS mb, times and locations | data/usgs_comcat_snapshot_2026-12-13.csv (query URL in RESULT.md) |
| Coefficient standard errors 0.094 / 0.0039 | results/calib.json (covariance) |
| Effective cutoffs and drop-one-day ranges | results/posthoc_tail.json |
| Taper check | results/posthoc_taper_check.json |
| IU.CASY 2019 pick diagnostic (v1.1.0) | results/posthoc_casy2019.json |
| Java candidate post-hoc check (v1.1.0) | results/posthoc_java.json |
| Zero-fuel weight 174,369 kg | Malaysian safety investigation report, as cited by R1 and R2 |

## Release edit (after R2)
- The free-text `place` column of `data/usgs_comcat_snapshot_2026-12-13.csv` was blanked before release (a release-hygiene filter matched a place name). The code never reads that column. Each event keeps its USGS `id`, so the full record can be retrieved from ComCat. `calib.json` was regenerated from the edited file and is byte-identical. The hash in `code/run_all.sh` and `MANIFEST.md` was updated.
