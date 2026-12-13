# Independent referee report | MH370 land seismometers

## Executive assessment

**Major revision.** I reproduce a non-detection for the specified 17-station statistic, with combined empirical p = 0.810316. The scan and its accounting for the grid and two bands work. The injection calculation also reproduces. Its 50% point of 4.475 is a label on a particular family of synthetic signals. Treating that number as a calibrated limit on real earthquakes or aircraft impacts would mislead readers.

The decisive weakness is the T phase. The model plants exactly timed bursts even across hundreds of kilometres of land. Peaks selected to set their amplitudes are common at deliberately wrong times. There is no demonstrated mapping from aircraft energy to those bursts. A 50% detection probability would in any case leave a 50% miss probability. Delete both the exclusion of sources above mb 4.5 and the categorical claim that the instrument network could never have seen the impact. The data provide no persuasive evidence for or against an impact.

I read the four design and result documents, all source and station files, all ten result JSONs, licensing, citation and environment files. I checked the eight cached Python modules against the source. Audit scripts and logs are in `_referee_audit/`. I ran Python serially via the supplied environment with `nice -n 15` and numerical thread limits of one. The OS denied the priority change while allowing execution. I used the supplied waveforms and catalogue, plus external reference geometry and literature. I did not repeat the full download or all 1,500 injections.

## (a) Chronology and adherence

TIMELINE gives 08:41:21 for the freeze and 08:42:13 for the first waveform. The supplied G.AIS March 1 file has mtime **08:41:43** and March 8 **08:41:56** local time. Its StationXML creation time is 13:41:40 UTC. The first waveform therefore appears 22 seconds after the claimed freeze, 30 seconds earlier than stated. FREEZE and source copies carry 09:23:39, consistent with copying. There is no independently timestamped protocol, hash, signed log or version history here. The discrepancy does not establish backdating. The original freeze order and time of first inspection are unverifiable.

The retained out/ times agree with selection at 09:12:11, calibration at 09:12:47, null at 09:13:10, main control at 09:13:24, injection fit at 09:19:48, validation at 09:20:28 and target at 09:20:41. Java and single-band results follow. I see no affirmative evidence of target tuning. These times cannot exclude earlier runs. A first formal score is different from first data access. Preprocessing, feature extraction, pooled medians/MADs and coverage checks already use March 8, as largely anticipated.

Channel substitutions, S1 exclusions, continuous downloads, SNR convention and a calibration blackout are disclosed. The deviation list is incomplete and there is no dated decision trail. In particular,

- Selection in search.py follows processing, using finite padded energy and ≥99.9% two-hour coverage. FREEZE says before processing and does not specify that tolerance. All retained stations have 100% target coverage. AUALB has 83.04% overall and 98.611% target. AUBUS has six raw gaps totalling 120 s in the target block, independently sufficient for exclusion. AUCAR is absent from the released station list.
- calib.py uses a regional catalogue, a 2° lower cutoff and usable March 1–15 interior times, omitting Feb 28 and edge times. It admits p and Pdiff as well as P/Pn. The published text omits the detailed filters and gap treatment. common.py fills missing noise energies with a global typical value, masks signal gaps and pads gaps by 5 s. Injection patches use local fill values and limited extents.
- search.py uses an 80 s T waveform with σ = 10 s where FREEZE specifies 40 s. The tails are small. The control uses zero source depth. The separate band fits are explicitly exploratory in code. Label these choices and their timing honestly. Describe a reported local freeze unless independent registration can be produced.

## (b) Geometry and arrival windows

I compared every point against [Geoscience Australia's seventh arc](https://www.arcgis.com/home/item.html?id=4c94d33cfc144f7d8b78943dee56e29b) using nearest segments in local kilometre coordinates. See geo.py and geo.log for all 25. The latitude span is correct and spacing is 121.2–124.8 km. The four-vertex approximation cuts inside the curve. At 24.86°S it gives 101.69°E versus 102.08°E, about **34.3 km cross-track**. The winning P and T nodes are about 24 and 11 km from the reference. Both endpoints are within 2 km. This is an approximate segment. Neither the full seventh arc nor continuous coverage even on this segment was tested. The arc estimates aircraft position at the handshake, with additional uncertainty to impact ([ATSB maps](https://www.atsb.gov.au/maps)).

Recalculation from StationXML with Vincenty distances matched all 425 T predictions and fresh iasp91 P/Pn calls at the two ends and middle for all 17 stations matched cached P times. Ranges are 641–5,160 km, P 86.8–508.1 s and T 433–3,486 s. A surface first P is a reasonable proxy. Adjacent P predictions differ by up to 14.9 s, so a half-step can cost ~7 s in addition to 2.5 s time quantization, path heterogeneity and source error. The −2/+8 s integration helps, but ±3 s and perfect node injections do not establish uniform sensitivity. Test continuous positions and travel-time residuals.

**No water-path check exists.** grid.py divides the entire geodesic by 1.48 km/s, common.py includes every available station, and only lack of calibration terms suppresses some injected T signals. That speed and ±90 s are useful first approximations for open water. For a straight final land leg L at 6 km/s the prediction is late by L(1/1.48 − 1/6), about 92 s at 180 km. [Buehler and Shearer, 2015](https://doi.org/10.1002/2015GL064721) document inland T arrivals with crustal propagation after conversion.

I intersected spherical direct paths with the [Natural Earth 1:10m coastline](https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_10m_coastline.geojson). Approximate final land distances in paths.log are 14–15 km for CISI and 20–21 for JAGI. Java is plausible from the south. KLBR has 193–362 km and receives windows but no injected T. **MBWA has 380–761 km, median 743 km**, implying ~193–387 s error on this model, and gets a burst at every node. RKGY exceeds 180 km on 11/25 paths. These are coastline diagnostics, not ray tracing. Shelf conversion, bathymetric blockage, refraction and alternative coastal paths need investigation. Inland receivers can see converted energy. The present calculation cannot establish where or when. Use path-specific masks and conversion times in data, null and injections, and show an island-only sensitivity test.

## (c) Statistic and null

check.py imports no package analysis code. I regenerated the seed-20140308 schedule, scanned the stored station features at rounded delays for all 901 windows, and separately filtered processed velocity at both winning cells for **all 17 stations**. Direct means, medians, log ratios, supplied station normalization, clipping and tolerance maxima agree within 2.4 × 10⁻⁷ in z. All 900 null maxima agree within 6.4 × 10⁻⁷ using double precision summation.

| Band | Cells per window | Maximum | Zero-based node | Origin UTC | Calibration scores ≥ target | p |
|---|---:|---:|---:|---|---:|---:|
| P | 25 × 193 | 1.187474 | 8 | 00:25:30 | 560 | 561/601 |
| T | 25 × 33 | 2.749542 | 18 | 00:29:00 | 357 | 358/601 |

For each calibration row take the smaller of the two inclusive descending ranks divided by 600. Of these, 486 are ≤ 358/601. The plus-one combined probability is **487/601**. This empirical procedure pays for time, position and band selection for this fixed design. Discrete ranks, ties and the differing 600/601 denominators limit exact tail interpretation. It cannot pay for unrecorded design trials.

- The nearest null start is 13,987 s away. Even adding the window, maximum delay, tolerances and noise history leaves separation. Shared full-period normalization remains. Natural events belong in an unconditional background. The supplied regional M≥4 catalogue has 185 March 1–15 events, 5–22/day, 16 on March 8. These are short, clustered observations, with no guarantee of equal earthquake or station availability across windows. Retained overall coverage falls to 77.6% at NWAO.
- Six-hour UTC bins give T medians 3.09, 2.91, 2.68 and 2.80. Restricting calibration starts to ±2 h of the target clock time gives 93 windows and p_comb 0.904, ±1 h gives 43 and 0.886. The null conclusion survives this exploratory comparison.
- **190/300** holdout origin windows overlap a calibration origin window, and 299/300 have starts within 4,500 s of one. Separately drawn times can sample the same waveforms. The observed KS D = 0.04455, nominal p = 0.57519 and 2/300 below or at 0.01 reproduce. Non-rejection cannot certify uniformity. The continuous one-sample KS reference ignores discrete p-values and a shared estimated null. Validate on separated days with arrival and noise buffers, matched coverage and local time, and estimate tail uncertainty by blocks.

## (d) Controls and signal realism

A fresh search.py validate reproduced validate_rows.npy byte for byte. At 4.662858, **93/100 combined**, 35 P alone and 94 T alone cross 0.01. The frozen ≥85 rule passes. The 77 within 10 s count all P maxima, including subthreshold ones. There are 90 distinct validation starts and 94/100 draws reuse a start from the fit. New seed, locations, origin offsets and noise bursts test simulation repeatability on shared background. Recovery counts any significant maximum, without requiring location or time agreement.

The differentiated 1.5 Hz Ricker and shaped 2–6 Hz noise are useful test stimuli. All paths follow the detector's own moveout. There is no radiation pattern, event or site scatter in P, water-column response, variable duration, stochastic conversion or path dropout among the 12 assigned T stations. Applying calib.py's measurement to a unit injected P returns 0.867, due in part to discrete differentiation, integration and repeated filtering. T peak after filtering has median 0.955 in 100 unit trials (extra.log). Calibrate the end-to-end observable.

The fresh single-epicentre main control gives p_comb = 1/601, p_T = 0.02662. Its best P origin is 23:14:10 versus catalogue 23:14:15.170. This is a valid detection check with a smaller trials burden. The null decision does not use amplitude calibration. However, **7 of 121 fitted P pairs** are from this earthquake, out of 15 available, and zero of 15 pass T. Removing it gives a = 2.5790, b = 0.03254. It cannot independently validate the magnitude scale or the T-dominated arc sensitivity. Use multiple withheld events, with depth and geometry accounted for.

Java p_comb = 0.11148 does not establish absence of contamination. For example, the same nominal T model places its AIS arrival at 00:41:42 and PAF at 00:55:51, within the overall arrival interval. Phase identification and station-specific overlap checks would be needed. Remove the assurance.

## (e) Magnitude scale and uncertainty

I refit mb − log10 A versus degrees on retained P rows. The intercept 2.544864, slope 0.033761 and residual SD 0.426641 match. Only 121/1,052 pairs survive. Raising SNR from 3 to 10 leaves 44 and changes the intercept to 2.341 and slope to 0.03479. Selection on the dependent variable preferentially retains bright signals and noise excursions. Neither fitting all raw peaks nor assuming the selected median represents every source fixes this. Model censoring, station noise, distance, depth and shared event effects. Some grid distances reach 46.4°, outside calibration.

**T attribution is unproven.** In calcheck.py I reconstructed pair membership and reproduced the T SNRs from velocity. The same peak test at shifted predictions gives the following exploratory negative controls.

| Shift | SNR ≥ 3 / available | Fraction |
|---|---:|---:|
| −2 h | 51/1048 | 4.87% |
| −1 h | 24/1051 | 2.28% |
| 0 | 56/1038 | 5.39% |
| +1 h | 46/1030 | 4.47% |
| +2 h | 38/1014 | 3.75% |

These dependent counts cannot identify individual false peaks. They show why high peaks alone are inadequate. COCO's two log site estimates span −0.206 to 1.318, MBWA's six span −1.196 to 0.628. No ocean-source, phase coherence or bathymetry screen establishes a transferable cylindrical spreading law. At 4.50 the 100 injections give 56 combined detections, 62 T alone and just 3 P alone. Validate actual T arrivals before assigning this curve physical meaning.

The independent logistic refit gives 4.47534/4.66286. I reproduced the 200-resample percentile intervals. They measure conditional simulation variation. The quoted ±0.4 is unsupported. Even treating 0.427 and 0.3 as independent comparable deviations gives 0.52 in quadrature, itself an inappropriate estimate of network systematic error. Pair scatter, coefficient uncertainty, catalogue error and extrapolation are distinct. The code propagates none of these into the bootstrap. Repeat calibration and injection by event and day, include site and path uncertainty, report location-dependent power, and distinguish a P-only detector on joint injections from P-only sources. **4.5 is defensible only as a synthetic midpoint.**

## (f) Physics and claimed margin

For 170,000 kg, ½mv² gives 3.40 and 7.65 GJ at 200 and 300 m/s. [Malaysia's safety investigation report, aircraft weight table](https://www.mot.gov.my/en/AAIB%20Statistic%20%20Accident%20Report%20Document/A%200514%209M-MRO%20MH370.pdf#page=97) gives 174,369 kg zero-fuel weight. The mass is a reasonable approximation near fuel exhaustion. Speed is a scenario, with no measured impact velocity, angle, breakup state or stopping time in evidence.

Efficiencies of 10⁻⁶–10⁻³ are plausible sensitivity cases in the context of [solid-target impact studies](https://ntrs.nasa.gov/api/citations/20205003836/downloads/Daubar2018_Article_Impact-SeismicInvestigations_optimized.pdf?attachment=true#page=15) and [granular-target experiments](https://doi.org/10.1016/j.icarus.2015.07.032). I found no validation of that interval for aircraft entering deep water, or of 1% as a physical upper bound for sound. [Kadri (2024)](https://doi.org/10.1038/s41598-024-60529-1) investigates aircraft-related underwater pressure records. Those observations do not supply a conversion to this network's vertical land amplitudes. Waterborne sound, elastic radiation into the seabed, propagation in the ocean channel and conversion back to elastic waves require separate budgets and frequency-dependent transfer functions.

The joule arithmetic and inversions are internally correct. The scale substitution is unjustified. As reviewed in [GFZ's Manual of Seismological Observatory Practice, ch. 3](https://gfzpublic.gfz-potsdam.de/rest/items/item_108170_5/component/file_117049/content#page=176), log₁₀ E = 2.4m − 1.2 uses historical unified body-wave magnitude, and 1.5Ms + 4.8 is a surface-wave relation. Neither establishes a direct conversion for modern short-period USGS mb, especially for a non-earthquake or acoustic energy. Treating both scales as numerically identical does not yield calibrated bounds. The main event's own quoted mb 4.6 versus MS 3.65 illustrates the issue.

At fixed assumptions 3.474 × 10⁹ / 7.65 × 10⁷ = 45.4, or 1.657 decades. At 10⁻³ the gap is 2.657 decades. Lowering the midpoint by the authors' own 0.4 reduces the first gap to 0.697 decades, about fivefold. Required conversion at the nominal midpoint is 45–102% over the speed range. The arithmetic suggests weak sensitivity under those scenarios. It establishes neither a minimum margin nor impossibility. A 90% power point still permits misses, and p = 0.81 is not a source-size confidence limit.

## (g) Prior art

**Yes.** A web and publication search located Richard J. Stead (2014), [Seismic and hydroacoustic analysis relevant to MH370, LA-UR-14-24972](https://doi.org/10.2172/1136454). He examined GEOSCOPE AIS on Amsterdam Island, including waveform and polarization analysis, with strong noise limiting inference. See also [ATSB, The Operational Search for MH370, pp. 417–430 of the PDF](https://www.atsb.gov.au/sites/default/files/media/5773565/operational-search-for-mh370_final_3oct2017.pdf#page=427). This is direct published technical prior art and belongs in README.

Separately acknowledge public analyses of [the Curtin event with seismometers](https://370location.org/2017/09/mh370-locating-the-curtin-event-origin-with-seismometers/) and [a proposed Java event](https://370location.org/2018/02/a-strong-anomalous-acoustic-event-on-the-seventh-arc-near-java/), clearly labelled non-peer-reviewed, and distinguish hydrophone work such as Kadri's. I found no prior publication of this exact 17-station calibrated scan. That narrower observation is no priority guarantee.

## (h) Numerical reconciliation

All ten results/ JSONs match out/ byte for byte. I checked the README and RESULT numerical statements against the following groups.

| Record | Finding |
|---|---|
| stations_used, target_result, null_result | The 17 names, two scores, medians, three probabilities, both locations and times, 600/300 split, KS and 0.7% agree to displayed precision. |
| inject_result, validate_result, ponly | Combined 4.48/4.66, both 90% intervals, single-band 4.77/4.98 and 4.46/4.64, 93/100 and 77% agree. Approximate 4.5/4.7 descriptions are fit summaries. Empirical recovery at 4.50 is 56%. |
| calib | Coefficients, scatter, 121 pairs, 38 events, 4.1–5.3, rounded 2–40° and five missing T terms agree. The 2–10 range applies only to fitted stations. |
| posctrl_main and posctrl_java | Both p-values agree. Catalogue coordinates, magnitudes and depths agree with raw/catalog.csv. Timing qualification below. |
| physics | Both threshold energy pairs, kinetic and four scaled energy ranges, rounded magnitude examples and approximate gaps agree. The full first-relation range in the JSON field M_GR_energy is −0.846 to 2.056. Only mb_GR1956 gives 1.971–3.785, and its upper endpoint requires the extra 1% scenario. |

**Discrepancies and unsupported precision**

1. “Within 5 s” misses by 0.17 s against the unrounded catalogue. Say approximately 5.2 s. Java's 23:52:18.600 is truncated to :18, nearest second :19.
2. “At least 1.7” and “≥1.7” exceed 1.657 even at nominal values. Use approximately 1.66 for the stated scenario. The magnitude gaps 0.69 and 1.11 are consistent. “Near-total” overstates the high-speed fraction.
3. AUBUS “about 450 segments a day” is unrepresentative. ObsPy head-only daily counts span 26–700, median 221, with 449 on March 6. AUALB's 98.6% is correct. The timeline discrepancy is in (a).
4. The 85% gate, 0.01 and 0.05 cutoffs, 90% bootstrap coverage, time spans, date, 25 nodes, frequency bands, channel choices, physical inputs, ±0.3 and ±0.4, energy factors and file sizes are not all serialized results. Design and code support the scan settings. The assumed 0.4 gives factors 3.98 and 9.12 algebraically. The uncertainty itself has no supporting estimate. Disk usage is about 1.5G raw and 1.7G processed. Python 3.14 is consistent with the supplied environment. Runtime and the hypothetical download-volume comparison are not verified results.
5. README's “anywhere” omits the latitude restriction. RESULT lists three NPY arrays under a release-copy description but results/ contains JSON only. The listed results omit stations_used.json. The claimed referee directory is absent. No other material numerical transcription errors found.

## (i) Hygiene and reproducibility

I ran the unchanged code/search.py target, validate and posctrl in an audit copy linked to the original input arrays. Target and main-control JSON and validation rows match exactly. Reprocessing II.COCO March 8 from miniSEED and StationXML reproduced the velocity array including missingness. This supports the saved computation. A clean rebuild from the printed commands is less secure.

- stations.txt already has corrected COCO and RKGY settings, omits AUCAR and still schedules AUBUS. The scripts repeat some downloads, silently cache existing files including empty/error responses, and preprocessing skips existing days after channel changes. The printed loop tries AUBUS despite the stated resource failure. out/proc.log includes stale zero-coverage and incomplete runs. Supply a final channel/exclusion manifest, validated downloads and hashes, cache invalidation, a bounded-memory rebuild and a clean log. In zsh the quoted multiword PY variable does not split by default. Specify Bash or use a function. Archive the catalogue snapshot, identifiers per calibration row, grid, null starts, injection tables and software versions.
- I found no apparent credentials or private contacts in the release source/results. out/proc.log exposes an absolute local working path. Remove it and code/__pycache__ from publication. CITATION.cff and LICENSE deliberately contain author identity, ORCID or account details. Confirm intentional publication and anonymize for double-blind review. README must remove the premature passed-review implication.
- CC BY 4.0 and the third-party carve-out are clear for the original work. LICENSE says third-party data are absent, whereas raw/ is here. Separate the review package from a documented public file list and verify redistribution terms for any included data. Citing services alone is insufficient. Use operator citations and the StationXML network DOIs for [AU](https://doi.org/10.26186/144675), [G](https://doi.org/10.18715/GEOSCOPE.G), [GE](https://doi.org/10.14470/TR560404), [II](https://doi.org/10.7914/SN/II), [IU](https://doi.org/10.7914/SN/IU) and [S1](https://doi.org/10.7914/SN/S1) for the screened data, plus EarthScope, GEOFON and USGS ComCat with access dates.

## Required fixes

**FATAL** means the current release would mislead. A narrower computational result can survive without defending the stronger claims.

1. **FATAL** — Withdraw categorical aircraft invisibility, a guaranteed energy margin and exclusion of real mb ≥4.5 sources. Retain energy scenarios only with correct scales and explicit assumptions. A physical claim requires an independently validated source-to-receiver model.
2. **FATAL** — Restrict the power curve to the specified synthetics and approximate grid. To report real sensitivity, correct geometry and path feasibility, validate phase identity against time shifts and withheld sources, and propagate selection, timing, site and source uncertainty. Preserve the original run and label revisions as subsequent analyses.
3. **FATAL** — Correct the chronology and unsupported registration and passed-review status. Distinguish documented file times, author recollection and independent evidence.
4. **NON-FATAL** — Report overlap, matched-time sensitivity and conditional control performance. Add blocked validation for a calibrated false-alarm claim and remove the Java contamination assurance.
5. **NON-FATAL** — Cite Stead and related work in README, add dataset citations, reconcile the numerical and file-list discrepancies, and clean and test the public rebuild as detailed above.

VERDICT: REVISE
