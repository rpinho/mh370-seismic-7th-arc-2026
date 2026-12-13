# Round 2 referee report on the MH370 seismic search

## Executive assessment

**Revision required for a methods and non-detection paper.** I recover 487/601 for the specified search. The two subsequent restrictions also give unexceptional ranks. The evidence supports reporting that result. It cannot distinguish an impact from its absence, calibrate an aircraft magnitude, or exclude a class of real sources. The original claim in the review brief fails on those stronger points. The revised paper has largely withdrawn them.

The most important remaining problem is the interpretation of the new sensitivity experiment. Two overlapping windows with identical station scores set the island T cutoff. The experiment measures a change in both signal aggregation and the empirical detection criterion. It cannot isolate a physical cost of removing inland paths. There are also contradictions between the qualified prose, the energy output and the description of which sources could be seen. A clean release still needs work.

I read the design, amendments, timeline, results, prior art, R1, manifests, licensing and citation files, every code file and all 14 release JSONs. My scripts and working copies are under `_referee_audit/`. I used the supplied environment serially with numerical thread limits and `nice -n 15`. The OS denied the priority adjustment. I used cached observations, independently obtained the reference arc, reran target and validation, and checked the fits and nulls. I did not redownload the network, reprocess all raw traces or rerun the 1,500 training and 750 post-hoc injections.

## Disposition of R1 required items

| R1 item | Status | Basis |
|---|---|---|
| 1 FATAL, aircraft exclusion and energy margin | **Partly fixed** | The revised scientific conclusion appropriately withdraws exclusion. The released physics code and JSON still present a bound and a best case, and RESULT retains an absolute blind-spot claim. |
| 2 FATAL, real-source power | **Fixed** | The authors took the narrower option offered by R1. The curve is explicitly conditional on joint synthetics and a discrete approximate grid. The new diagnostics are labelled post-hoc. Real-source validation remains outside that claim. |
| 3 FATAL, chronology and review status | **Fixed** | The timeline and status now distinguish a local freeze, waveform access, scoring and review. Evidence for the author's chronology is necessarily limited. |
| 4 NON-FATAL, null and controls | **Fixed for the stated empirical comparison** | Overlap, clock matching, shared backgrounds and the Java caveat are reported. There is no independent blocked validation of a 1% false-alarm rate. Such a claim would still require it. |
| 5 NON-FATAL, literature, credits, numbers and rebuild | **Partly fixed** | The direct prior work and network credits are present. Remaining issues concern the new analysis, support for some numbers, and the public rebuild. |

## (a) Freeze and departures

The asserted 08:41:21 local freeze precedes the first G.AIS XML, first waveform and March 8 file mtimes by 19, 22 and 35 seconds. Those three mtimes check out. This copy of FREEZE has birth and modification times of 09:50:52. I cannot authenticate the earlier original, determine first human inspection, or date individual amendments. The retained outputs support selection at 09:12:11, calibration at 09:12:47, null and main control at 09:13:10 and 09:13:24, injection and validation at 09:19:48 and 09:20:28, target at 09:20:41 and Java at 09:20:53. All retained stations have full target coverage. The features, normalization and inclusion checks already used the target day. I see no affirmative evidence of tuning on its score. Describe the order as author-reported throughout, including the README opening.

FREEZE_AMENDMENTS covers the major procedural departures. It cannot establish that all decisions preceded scoring. Add the following remaining distinctions to the record.

- FREEZE's ±0.3 catalogue allowance and proposed energy bracket were abandoned in the interpretation. State when and why. Keep the original freeze intact.
- The T selection denominator in calib.py is the median of three adjacent 180 s peaks before the signal window. Document this as well as the P convention. The magnitude floor is implicit in the supplied CSV, with no explicit check in calib.py.
- Record the conditional meaning of independent validation and the actual amplitude normalization in the amendment ledger. The fitted response to a unit pulse differs from the nominal input. The main search also uses rounded delays and inclusive one-second bins (11/61 signal and 111/541 noise samples).
- The control gates are manual. A false pass flag does not stop run_all.sh from scoring the target. All three flags are true here.

## (b) Geometry, P and T timing

I projected all points onto the nearest segment of [Geoscience Australia's seventh arc](https://www.arcgis.com/home/item.html?id=4c94d33cfc144f7d8b78943dee56e29b) in local kilometre coordinates (geo.py and geo.log). Latitude spans 20–40°S, spacing 121.2–124.8 km. The maximum offset is 34.34 km at 24.858°S, 101.688°E. These are approximate nodes. The handshake locus itself does not fix a later impact position.

From StationXML I reproduced all 425 distance/1.48 times and checked first iasp91 P/Pn at nodes 0, 12 and 24 for every receiver to better than a millisecond. P spans 86.76–508.05 s and T 433.01–3486.18 s. A surface first P and open-water speed near 1.5 km/s are defensible starting points. Adjacent delays change by up to 14.86 s P and 84.33 s T. P origin quantization alone costs up to 2.5 s. A ±3 s maximum plus finite integration offers partial tolerance. Off-node sources may still register. RESULT's “Could not” list mistakes untested power for zero power. Even off-window energy can enter a window.

**Water paths are not enforced.** The frozen statistic uses all 425 paths. With conversion to a 6 km/s land P at the final coast, 75 paths have a nominal timing correction exceeding 90 s, including all MBWA and KLBR paths. MBWA's median 743 km implies about 378 s. Java is more plausible, with one crossing each and final legs of 14–15 km at CISI and 20–21 km at JAGI. [Buehler and Shearer](https://igppweb.ucsd.edu/~shearer/mahi/PDF/2015/Buehler_Tphase_2015.pdf) show that converted T arrivals can propagate inland with altered timing.

I verified the coastline hash and independently intersected coastline segments with the path plane using signed along-track angles. All final distances agree within 0.001 km. The ≤50 km mask keeps 244 paths and the island mask 150. Six MUN paths have multiple coast crossings, including retained node 12 at 45.1, 62.4, 68.8, 70.1 and 71.3 km from the station. AIS, COCO and CASY have no mapped crossing in any direction tested. Zero here is a default, not a measured land distance. Preserve a missing-crossing flag. Neither mask guarantees an unobstructed ocean channel, accounts for shelf conversion or corrects the delays. The masks operate on the tested cell, while inject_once still plants bursts at all stations having terms. For these masks MUN, the only partly retained station, lacks a T term. Describe the experiment as receiver selection.

## (c) Independent statistic and null

check.py imports no study code. I regenerated the random schedule, scanned the stacked station features at all 901 starts for each configuration, and recomputed the two winning cells from 20 Hz velocity at all 17 stations by filtering, direct window means and medians, supplied normalization, clipping and tolerance maximization. Maximum absolute station errors were 4.7 × 10⁻⁸ P and 2.4 × 10⁻⁷ T or less. Null maxima agreed within 6.4 × 10⁻⁷.

| Search | Peak | Zero-based node and origin UTC | Band p | Combined p |
|---|---:|---|---:|---:|
| P, all variants | 1.187474 | 8, 00:25:30 | 561/601 | |
| T, frozen | 2.749542 | 18, 00:29:00 | 358/601 | 487/601 |
| T, leg50 | 3.520813 | 24, 00:31:30 | 148/601 | 243/601 |
| T, island | 2.967198 | 24, 00:31:00 | 304/601 | 429/601 |

Each null takes maxima over 25 × 193 P and 25 × 33 T cells. There are 560 and 357 frozen calibration scores at least as large as the target. For each calibration row use the smaller inclusive descending band rank divided by 600. Of these 486 are ≤358/601, yielding (486+1)/601. This pays for both bands, times and points within the design. The variants each use their own null. Selecting a best variant would need further correction.

The nearest null start is 13,987 s away, safely beyond arrival and noise overlap with the target. Shared normalization remains. The regional catalogue has 5–22 events/day, 16 on March 8. Including earthquakes suits the unconditional comparison, though a fortnight samples clustered activity poorly. Six-hour UTC bins have T medians 3.09, 2.91, 2.68, 2.80. I reproduce ±1 h and ±2 h ranks 0.886 and 0.904. In an additional check requiring finite tolerance scores throughout every station's possible arrival span in both bands, 447 calibration windows remain and p_comb is 0.788 (matched.py). The other 153 have higher median P/T maxima, 1.65/3.08 versus 1.41/2.83. The non-detection survives.

The frozen KS D is 0.04455, nominal p 0.57519, with 2/300 at or below 0.01. The two mask KS probabilities are 0.48194 and 0.69702 with 2 and 0 crossings. There are 190 overlapping holdout starts relative to calibration origin intervals. Shared waveforms, discrete ranks, differing internal and external denominators and a common estimated reference limit tail inference. Treat 0.01 as a decision rule.

**New tail diagnostic.** With P insufficient, the island combined rule requires T strictly above 6.480081. The second and third highest null scores are identical. Starts 1,242,986 and 1,243,819 s since March 1 select node 4 only seven seconds apart with identical six-component vectors (extra.py). Removing March 15 starts and recomputing the rank rule lowers this boundary to 5.275334 (tail.py). This diagnostic does not refit power. It shows why the change in midpoint cannot be attributed solely to mistimed paths. At 4.75, island T alone passes in 49/50 trials but combined passes in 18/50 (out/posthoc_island.log). The difference is possible because the combined test imposes a more stringent marginal rank. Report this dependence prominently.

## (d) Controls

An unchanged audit copy of search.py validate produced a byte-identical validate_rows.npy. I independently recovered every training and validation p-value from the saved maxima. At 4.662858, 93 combined, 35 P and 94 T detections out of 100 are genuine under the specified rule. None of the validation draws had a background already in the top three ranks of either band. There are 90 distinct starts and 94 draws reuse training starts. New seed and bursts check conditional repeatability. Any significant maximum counts, and the 77 P maxima within 10 s include nonsignificant ones.

The differentiated 1.5 Hz Ricker and 2–6 Hz shaped noise with 10 s envelope sigma test the implemented detector. They follow its own delays, with integer-second random origins between trial times. They lack observed impact spectra, radiation, duration variation, stochastic conversion, attenuation scatter and path failure. Calibration filters integrated P again, while pulse construction normalizes a once-filtered displacement before differentiation. T is peak-normalized before another filter. R1's 0.867 and median 0.955 document this mismatch for their test. They are not universal corrections. Only four of six islands receive synthetic T. Single-band curves score the same joint injections.

The main positive control's 490 s P offset from 23:06 gives 23:14:10, 5.17 s early. Its P and combined ranks are 1/601, T 16/601. A known-epicentre scan with its own null tests a smaller search. The rank decision does not use fitted amplitudes. Matching catalogue magnitude and station distances identifies 7 of 15 available P rows in the fit and 0 of 15 T. Removing this event gives a = 2.5790 and b = 0.03254. It cannot independently verify the magnitude mapping or T power. Java's 0.11148 leaves contamination open. I reproduce its nominal AIS and PAF times to the stated second.

## (e) Calibration and detection curve

My least-squares fit of mb − log₁₀ A on [1, Δ] gives 2.544864 and 0.0337607, residual SD 0.426641, conventional standard errors 0.09376 and 0.003928. These assume independent errors despite repeated events and stations. At SNR ≥10 the fit changes to 2.34086 and 0.034787 on 44 pairs versus 121/1,052 at 3. Truncation selects large responses and noise peaks, especially problematic for extrapolation to 46.4°. The unit magnitude coefficient is imposed. No ±0.4 mb systematic can be inferred.

I count 56/1,038 T passes. R1's shifted-window results, explicitly attributed in RESULT, reach 4.87% versus 5.39% nominal. I did not rerun those shifts. A high peak in 180 s does not identify a T arrival. The twelve fitted medians use only 2–10 peaks each, with no phase or water-path validation of the assumed inverse square-root spreading. At 4.50 the counts are 3 P, 62 T and 56 combined. T calibration uncertainty directly affects the headline.

Independent nonlinear least squares on the binary rows gives 4.47534/4.66286. Refitting equal-weight post-hoc fractions gives 4.46132/4.60984, 4.61757/4.88801 and 4.79372/4.96497. These are fitted quantiles of joint synthetic recovery. The 200-resample intervals condition on background, reference tail, model and calibration. The coarse post-hoc fits have only five levels with 50 trials each. Neither 4.5 nor a difference of a few tenths is a defensible physical sensitivity estimate.

## (f) Physics

At 170,000 kg, ½mv² gives 3.40 and 7.65 GJ. [Malaysia's Table 1.6E](https://www.mot.gov.my/en/Laporan%20MH%20370/Factual%20Information%20Safety%20Investigation%20For%20MH370.pdf#page=49) lists 174,369 kg zero-fuel weight. The assumed mass is reasonable near fuel exhaustion. Neither speed, entry geometry nor breakup is measured here.

[Daubar et al.](https://research-information.bris.ac.uk/files/210840282/ImpactsWG_prelanding_revising_181105_changesaccepted.pdf#page=72) and [granular experiments](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2017JF004296) motivate broad solid-target scenarios. [Water-entry experiments](https://doi.org/10.1155/2021/4345419) concern small low-speed objects. I found no support for transferring 10⁻⁶–10⁻³ to this aircraft or bounding underwater sound by 1%. Sound generation, ocean propagation, coupling into elastic waves and band-limited vertical motion require distinct transfer estimates.

The [GFZ observatory manual](https://gfzpublic.gfz-potsdam.de/rest/items/item_108170_5/component/file_117049/content#page=176) distinguishes historical unified m in log₁₀ E[J] = 2.4m − 1.2 and Ms in 1.5Ms + 4.8. Neither calibrates these labels to modern short-period mb or acoustic energy. Inverting the two equations across all four cases gives 1.971–3.785 and −0.846–2.056 respectively. Only the first reaches 3.785, using the additional 1% case. At the unrounded midpoint the first energy is 3.474 × 10⁹ J, 45.41 times 7.65 × 10⁷ J, or 1.657 decades. The arithmetic is sound. No physical margin or probability of aircraft recovery follows. Even “weakly sensitive” depends on a substitution the paper itself disclaims. Say simply that the assumed energy numbers fall below the substituted midpoint.

## (g) Prior art

Yes. The publication search confirms [Stead, LANL LA-UR-14-24972](https://www.osti.gov/biblio/1136454) examined AIS, alongside H01 and H08. The [ATSB report](https://www.atsb.gov.au/sites/default/files/media/5773565/operational-search-for-mh370_final_3oct2017.pdf#page=417) includes this analysis. These are not two independent confirmations. README now gives the essential credit. PRIOR_ART distinguishes public Java/Curtin analyses and [Kadri's hydrophone study](https://www.nature.com/articles/s41598-024-60529-1). I found no earlier publication of this exact scan. That search cannot establish priority.

## (h) README and RESULT numerical reconciliation

All 14 release JSONs match their out/ counterparts byte for byte. I found **no material transcription mismatch** for quantities present in both prose and JSON. The following separates checks from missing provenance.

| Group | Reconciliation |
|---|---|
| stations_used, target_result, null_result | All names, coordinates, UTC peaks, scores, medians, fractions, counts and KS summaries agree at printed precision. |
| inject_result, validate_result, ponly | Full-grid quantiles, 4.45–4.50 and 4.62–4.70 intervals, 56%, 93/100 and 4.77/4.98 and 4.46/4.64 agree. Validation used the unrounded M90. |
| posctrl results and calib | Probabilities, offsets, coefficients, covariance-derived errors, counts and fitted T support agree. Catalogue times, coordinates, magnitudes and Java depth agree with the CSV. |
| physics | Both midpoint energies, KE, scaled ranges, ratios, log gaps and 45–102% agree using the unrounded fit. The JSON's “generous acoustic bound”, “mb_GR1956” and “best_case” labels conflict with the stated interpretation. |
| posthoc_landlegs, none, leg50, island | Station counts, 19/25 MUN, levels, trials, probabilities, KS and all displayed fits agree. The M50 shifts are +0.15625 and +0.33240. “About 0.15” is close, but use 0.16 and 0.33. M90 shifts are +0.27818 and +0.35513. Specify M50 rather than “midpoints” for the first pair. |

The JSONs alone do not document every number. Design dates, bands, grid, thresholds, bootstrap coverage, pulse and speed settings come from text/code. Raw and processed review directories occupy about 1.5G and 1.7G. Actual fresh download volume was not measured. Arc error, adjacent delays, extrapolation, Java arrivals, clock subsets, overlaps, single-band counts at 4.50, SNR sensitivity and control membership were checked separately above. R1 is the source for the shifted controls and pulse measurements. The cited ISC MS 3.65 is absent from ComCat and the JSONs and remains unverified here. Supply the ISC event record. Archive these ancillary checks or an explicit source map. The revised RESULT contains no USGS query command despite the review brief. The snapshot matches raw/catalog.csv.

## (i) Release and reproducibility

The unchanged search.py target against linked out/ inputs produced byte-identical target JSON. Both shell scripts pass Bash syntax checks. The standalone public rebuild is incomplete.

- run_all.sh needs the archived CSV and a manually supplied coastline. It neither fetches nor verifies the latter before the expensive work. Provide a pinned [Natural Earth source](https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_10m_coastline.geojson), check the documented SHA-256 up front, and include posthoc_export.py in RESULT's file list.
- download.sh accepts existing nonempty files and can finish successfully after HTTP failures. A missing day can become a cached all-NaN processed day. Existing proc days, station-name-only travel caches and unkeyed post-hoc Zstack files can silently survive changed inputs. Require a fresh output tree or validate dependencies, station set and completeness. Archive expected coverage, data hashes, catalogue query, row identifiers, schedules and trial scores, including post-hoc band scores. The latter are needed to recompute power under perturbed cutoffs. Document that the release manifest reproduces selected stations only.
- preprocess.py's 900 s padding does not fully remove the default ObsPy response taper. In the supplied trace.py and invsim.py the 0.05 cosine taper spans 2.5% per end, about 2,205 s for a continuous padded day. Up to 1,305 s inside a day are affected. The earliest nominal P is about 1,227 s after midnight, with earlier noise samples. Ratios can partly cancel smooth gain. Document this and test longer padding or disable the extra taper in a labelled sensitivity check. I have no evidence it changes the verdict.
- I found no obvious credentials or private contact details in the intended code, docs and results. The CFF and licence contain public author identifiers, so this package is identifiable. The six network DOIs agree with StationXML, and service and ComCat credits are adequate. CC BY 4.0 and the data carve-out are clear. Publish an explicit file allowlist. The review tree contains raw data, metadata and local paths in out/proc.log despite absence statements for the public release. Exclude review-only data, logs and audit files. Anonymize author fields for a blinded submission.

## Required fixes for the revised scope

1. **NON-FATAL** — Align physics.py and physics.json with the scenario wording, label both historical scales and remove the bound and best-case semantics. Replace categorical “Could not” in RESULT with limits of tested coverage. Keep the freeze as a historical document.
2. **NON-FATAL** — Report the repeated island extreme, effective marginal cutoffs and their block sensitivity alongside the reduced fits. Separate the M50 and M90 shifts. Flag unresolved coast crossings and avoid interpreting mask differences as a measured propagation loss.
3. **NON-FATAL** — Complete the amendment and ancillary-number record, including the taper check, catalogue and ISC provenance. Qualify the freeze as author-reported at first mention.
4. **NON-FATAL** — Deliver a tested clean rebuild with coastline provisioning, input and cache checks, reproducible post-hoc rows and an explicit public manifest.

No remaining fatal defect invalidates the narrowed empirical result. Reinstating the original assertion of aircraft invisibility or a real mb exclusion would be **FATAL** without independent physical calibration.

VERDICT: REVISE
