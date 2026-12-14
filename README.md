# MH370: public land seismometers, 7th arc, 00:19 to 00:35 UTC, 8 March 2014

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25210486.svg)](https://doi.org/10.5281/zenodo.25210486)

Latest version: [10.5281/zenodo.25210486](https://doi.org/10.5281/zenodo.25210486) · all versions: [10.5281/zenodo.25158775](https://doi.org/10.5281/zenodo.25158775)

## Changelog
- v1.1.0 (2026-12-14): prior-work additions after an independent re-review; results unchanged.
  - Added Anderson (2018 antipodal post, 2018 Java Anomaly post, 2019) and Iannello and Anderson (2026) to Prior work and PRIOR_ART.md, with a check of where Anderson's 2019 IU.CASY pick sits in our search.
  - Stead (2014) and the ATSB pages are one source: the ATSB report reprints Stead as Appendix J. v1.0.0 listed them as two.
  - Title no longer says "pre-registered": the design freeze was recorded by the author, with no independent registration.
  - Added a post-hoc, single-location check at the Java candidate site (8.36S 107.92E), outside the frozen grid: p = 0.64 at 00:27:04 UTC, not a detection. At Anderson's 01:15:18 UTC origin, outside our window, p = 0.018 at that single time and 0.22 with the 16-minute scan, both uncorrected for the choice of site and time. Not a detection, but close to the 0.008 of a real mb 4.1 nearby.
- v1.0.0 (2026-12-13): first release.

A search of 17 public land and island seismometers for an impulsive signal (P wave or T-phase). The design is author-reported as frozen before download (see TIMELINE.md), with no independent registration. The source grid is a 25-point approximation of the 7th Inmarsat arc from 20°S to 40°S (up to ~34 km off the reference arc), with origin times in the minutes after the last satellite message. Seismometer data only. Hydrophone and CTBTO hydroacoustic data are not used.

## Result
- **Non-detection for this frozen statistic.** The target p-value is 0.81 (P band 0.93, T-phase band 0.60), from 600 random 16-minute windows between 1 and 15 March 2014. The cost of searching 25 grid points, all origin times and both bands is included. The data give no evidence either way about an impact.
- **Injection midpoints are for synthetic signals only.** Planted synthetic signals on this grid are detected half the time at an mb-like 4.48 and 90% of the time at 4.66. Those numbers describe the specified synthetics and the approximate grid. They are not calibrated limits on real earthquakes or on an aircraft impact (see RESULT.md).
- **Energy is a scenario, not a bound.** A ~170 t aircraft at 200 to 300 m/s carries 3.4 to 7.65 GJ. Under assumed coupling efficiencies and an energy-magnitude substitution that is not a valid conversion for modern mb or acoustic sources, the scenario energies fall below the energy assigned to the 4.48 midpoint (about 1.66 decades below, for the largest scenario). That is arithmetic under a disclaimed substitution. It is not a margin and does not show that a detection was impossible.
- **T-phase timing is approximate.** The frozen model uses 1.48 km/s over the whole path, including long land legs at some mainland stations. A post-hoc check restricting T windows to short land legs (≤50 km) or to island stations gives target p = 0.40 and 0.71. Neither is a detection. The synthetic M50 rises to 4.62 and 4.79. The rises come from changing both the receivers and the empirical cutoff (the island cutoff rests on a repeated null extreme), so they are not a measured propagation loss (RESULT.md).

## Controls (frozen rules, all passed before the target was scored)
1. Planted signals at 4.66: 93 of 100 recovered (85 required), on background windows largely shared with the fit.
2. Null calibration: 300 held-out random windows, KS p = 0.58. Many held-out windows overlap calibration windows.
3. A real earthquake (USGS, 2014-03-04 23:14 UTC, 33.1°S 106.0°E, mb 4.6) is detected at p = 0.0017, with the best origin time about 5.2 s from the catalogue time.

## Prior work
Others have looked at public seismometers for this before. The closest:
- Anderson (2018), 370location.org, [Java Anomaly post](https://370location.org/2018/02/a-strong-anomalous-acoustic-event-on-the-seventh-arc-near-java/): located an uncatalogued event at 8.36S 107.92E on the 7th arc, origin 01:15:18 UTC, from P and S picks at several regional seismometers (six listed in his distance table, three of them ours: GE.CISI, AU.XMIS, II.COCO), after finding it on the H08 hydrophones. He put it near magnitude 4.5. It is outside our grid and our time window; see the post-hoc check below.
- Anderson (2018), 370location.org, [antipodal focusing post](https://370location.org/2018/05/antipodal-focusing-of-seismic-waves-for-locating-mh370/): checked the nearest public seismometers (G.AIS, G.PAF, G.CRZF, Cocos Island, Australian stations) for a 7th-arc impact at 00:19:37 UTC and saw no seismic signals. AIS, PAF, Cocos and the Australian stations are also in our set; CRZF is not.
- Anderson (2019), 370location.org, [Antarctic T-wave post](https://370location.org/2019/02/a-tentative-mh370-locus-from-t-wave-detections-on-the-antarctic-coast/): picked T-wave arrivals at IU.CASY (01:10:40), G.DRV (01:18:15) and AU.MAW (01:21:27) and triangulated them to about 25.9S 104.6E, about 300 km east of the arc, with low confidence. CASY is one of our stations. Under our T model his CASY pick maps to origins inside our window for grid points from 24.9S to 40S, and it is in our best T cell (CASY z = 10, the clip). But CASY's T-band z reaches 10 in 2.3% of all seconds of 1-15 March, so the empirical null already contains arrivals like it, and the target p stays at 0.81 (PRIOR_ART.md, `results/posthoc_casy2019.json`).
- Iannello and Anderson (10 March 2026), [radiantphysics.com post](https://mh370.radiantphysics.com/2026/03/10/a-candidate-site-for-mh370-that-can-be-searched-quickly-and-soon/): the same site, proposed for a seabed search, with the 01:15:18 event read as wreckage reaching the seabed, and a weaker event that Anderson puts at about 00:27:04 UTC in a comment there. The site is outside our 20-40S grid. See the post-hoc check below.

Earlier technical work: Stead (2014), *Seismic and hydroacoustic analysis relevant to MH370*, LANL LA-UR-14-24972, doi:10.2172/1136454, reprinted as Appendix J of the ATSB report *The Operational Search for MH370* (2017). He analysed the GEOSCOPE station AIS (also used here) and two IMS hydrophone arrays, and found nothing at AIS above the noise. That says little: AIS is noisy and its 20 sps sampling stops at 10 Hz, below the 10-20 Hz band he wanted, so the data could not have shown much. The results were inconclusive. The rest is in PRIOR_ART.md.

So the land-seismometer check itself is not new. What this release adds is the method: a statistic author-reported as frozen before download (see TIMELINE.md), a p-value from an empirical null of random windows, a sensitivity from planted signals, and a positive control on a real earthquake.

## Post-hoc check: the 2026 Java candidate
POST HOC. Outside the frozen grid. One site, scored at two times. It does not change the frozen result.

Source 8.36S 107.92E, depth 0, origin 2014-03-08 00:27:04 UTC. Same frozen code, features, station set, per-station timing tolerance (P ±3 s, T ±90 s) and combined p. Only the source and the origin time change. The statistic is evaluated at that one origin time, and its null is the same statistic at 600 random origin times from the frozen null draw (`code/posthoc_java.py`, `results/posthoc_java.json`).
- **Result: p = 0.64 (P band 0.40, T band 0.75). Not a detection.**
- Scanning the frozen 16-minute origin window centred on 00:27:04 instead gives p = 0.94.
- Sensitivity at this site, from 1,500 planted signals: detected half the time at an mb-like 3.94 and 90% of the time at 4.09. It is better than on the arc because three stations are close: GE.CISI (90 km), AU.XMIS (340 km) and GE.JAGI (690 km).
- Anderson's 2018 Java Anomaly time, 01:15:18 UTC, at the same site and against the same null: p = 0.018 at that single time (P band 0.010, T band 0.033), and p = 0.22 with the 16-minute scan (01:07:18-01:23:18). This p is uncorrected: the site and the time were chosen from Anderson's reading of the data, and two times (00:27:04 and 01:15:18) were scored at this site. His time and place also come from his picks on some of the same records, so this is not an independent test.
  - 0.018 is not a detection: it does not pass our 0.01 rule, and the scan gives 0.22.
  - It is not nothing either: it is close to the 0.008 of the real mb 4.1 nearby (next bullet).
  - Anderson put the event at close to magnitude 4.5. On our injection curve for this site, every planted signal at mb-like 4.25 and above (100 per level) reached p ≤ 0.01, so an event of 4.5 would be expected to give p well below 0.018.
- A real event nearby is detected. The USGS mb 4.1 of 2014-03-07 23:52 UTC (usc000nbj9, 9.674S 108.419E; our identification of the M4.1 reference quake Anderson mentions), about 155 km from the site, gives p = 0.008 with the same single-time statistic at its own epicentre and catalogue time. (With the frozen 16-minute scan it gave p = 0.11; `results/posctrl_java_result.json`.)

Limits. The amplitude scale was fitted at 2° to 40°. GE.CISI is at 0.8°, and G.PAF, G.RODM and IU.CASY are beyond 40°, so the injection numbers lean on an extrapolation, more than on the arc. The 1.48 km/s T model is crude at 90 km on land. Anderson reads the 00:27:04 event as a dense part reaching the seabed at about 3,400 m. Moving the source to 3.4 km depth changes the iasp91 P times by at most 0.55 s, inside the ±3 s tolerance. A seabed source may couple into T-phases differently from our synthetic one. His time is approximate: he says his detector may have had a delay.

## Files
- `FREEZE.md`: the design as frozen. `FREEZE_AMENDMENTS.md`: what was frozen, what changed while implementing it, and what was added afterwards.
- `RESULT.md`: full numbers, caveats and rerun instructions. `TIMELINE.md`: file-system times (no independent registration).
- `STATIONS.md` and `code/stations.txt`: final station and channel manifest. `PRIOR_ART.md`.
- `code/`: scripts. `results/`: results (JSON, plus CSV post-hoc tables). v1.1.0 adds `code/posthoc_casy2019.py`, `code/posthoc_java.py` and their JSON. `data/`: USGS catalogue snapshot, ISC record, Natural Earth coastline. `MANIFEST.md`: every released file with its SHA-256.

## Rerun
`bash code/run_all.sh` (stages: download, process, frozen, post) with Python 3.14 and `requirements.txt`. It checks its inputs first, then downloads about 1.5 GB of miniSEED from the EarthScope and GEOFON FDSN services. Network DOIs and data credits are in `LICENSE`.

## Status
Checked by a blind clean-room AI referee in two rounds (R1 REVISE with 3 fatal items, all fixed; R2 REVISE with no fatal items, non-fatal items addressed). Not peer-reviewed. Reports and responses are in `referee/`. Licence: CC BY 4.0 for code, text and derived tables. Third-party data keep their own terms (see `LICENSE`).
