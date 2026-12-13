# MH370: public land seismometers, 7th arc, 00:19 to 00:35 UTC, 8 March 2014

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25158776.svg)](https://doi.org/10.5281/zenodo.25158776)

A search of 17 public land and island seismometers for an impulsive signal (P wave or T-phase). The design freeze is author-reported: it was frozen locally before any waveform was downloaded, with no independent registration (TIMELINE.md). The source grid is a 25-point approximation of the 7th Inmarsat arc from 20°S to 40°S (up to ~34 km off the reference arc), with origin times in the minutes after the last satellite message. Seismometer data only. Hydrophone and CTBTO hydroacoustic data are not used.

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
Stead (2014), *Seismic and hydroacoustic analysis relevant to MH370*, LANL LA-UR-14-24972, doi:10.2172/1136454, analysed the GEOSCOPE station AIS (also used here) and two IMS hydrophone arrays. The results were inconclusive. See also the ATSB report *The Operational Search for MH370* (2017). Other public analyses, including non-peer-reviewed ones, are in PRIOR_ART.md.

## Files
- `FREEZE.md`: the design as frozen. `FREEZE_AMENDMENTS.md`: what was frozen, what changed while implementing it, and what was added afterwards.
- `RESULT.md`: full numbers, caveats and rerun instructions. `TIMELINE.md`: file-system times (no independent registration).
- `STATIONS.md` and `code/stations.txt`: final station and channel manifest. `PRIOR_ART.md`.
- `code/`: scripts. `results/`: results (JSON, plus CSV post-hoc tables). `data/`: USGS catalogue snapshot, ISC record, Natural Earth coastline. `MANIFEST.md`: every released file with its SHA-256.

## Rerun
`bash code/run_all.sh` (stages: download, process, frozen, post) with Python 3.14 and `requirements.txt`. It checks its inputs first, then downloads about 1.5 GB of miniSEED from the EarthScope and GEOFON FDSN services. Network DOIs and data credits are in `LICENSE`.

## Status
Checked by a blind clean-room AI referee in two rounds (R1 REVISE with 3 fatal items, all fixed; R2 REVISE with no fatal items, non-fatal items addressed). Not peer-reviewed. Reports and responses are in `referee/`. Licence: CC BY 4.0 for code, text and derived tables. Third-party data keep their own terms (see `LICENSE`).
