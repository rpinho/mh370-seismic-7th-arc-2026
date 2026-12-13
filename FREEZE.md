# FREEZE: land-seismometer search for an impulsive source on the 7th arc, 00:19 to 00:35 UTC, 8 March 2014
Frozen 2026-12-13, before any waveform was downloaded. Disclosure: station metadata (EarthScope station service) and event catalogues (USGS, ISC) were read to choose stations and the positive control. No waveform of any time was looked at.

## Hypothesis
H1: an impulsive surface source on the 7th arc with origin time in 00:19:00 to 00:35:00 UTC produced P (or Pn) and/or T-phase energy on public land/island seismometers above the background rate. H0: the statistic at the target is drawn from the same distribution as at random times. Seismometers only (BH?/HH?/SH? vertical). No hydrophones, no CTBTO hydroacoustic data.

## Source grid
7th arc as a piecewise great circle through 20°S 104.6°E, 30°S 98.3°E, 35°S 93.0°E, 40°S 84.4°E; 25 points equally spaced in arc length, depth 0 km. Origin times 00:19:00 to 00:35:00 UTC: step 5 s for P, 30 s for T.

## Stations (vertical, response removed to ground velocity, decimated to 20 sps)
Candidates within ~4,000 km of the nearest arc point, on EarthScope FDSN:
G.AIS (Amsterdam Is.), G.PAF (Kerguelen), G.RODM (Rodrigues), II.COCO, AU.XMIS, II.DGAR, IU.NWAO, AU.MUN, AU.RKGY, AU.BLDU, AU.KLBR (SHZ, short period; fine in 1 to 6 Hz), AU.MORW, S1.AUBUS, S1.AUALB, AU.GIRL, S1.AUCAR, IU.MBWA, GE.CISI, GE.JAGI, IU.CASY.
Inclusion rule (mechanical, applied before any processing): the station returns data for ≥70% of 2014-03-01 to 2014-03-15 and covers 2014-03-08 00:00 to 02:00. Preferred channel: BHZ at 20 or 40 sps; HHZ only where no BHZ exists at ≥20 sps.

## Bands and per-station features (1 s resolution)
e_b(t) = 1 s mean of squared band-passed velocity (4-pole Butterworth, zero phase).
- P band 1 to 4 Hz. Signal = mean e over [t−2, t+8] s; noise = median e over [t−120, t−10] s. R_P = log10(signal/noise).
- T band 2 to 6 Hz. Signal = mean e over [t−30, t+30] s; noise = median e over [t−600, t−60] s. R_T = log10(signal/noise).
Each station's R is turned into a robust z score with the median and 1.4826·MAD of that station's R over all 15 days, then clipped to [−3, 10] (so one glitching station cannot dominate). Missing data → NaN.

## Predicted arrivals
P: obspy TauP iasp91, source depth 0, first arrival (P or Pn). Per-station tolerance: max of z over ±3 s around the prediction.
T: great-circle distance / 1.48 km/s. Per-station tolerance: max of z over ±90 s (covers the water-path approximation and the land leg to inland stations).

## Statistic
For band b, source point s and origin time t0: B_b(s,t0) = mean over stations with data of the tolerance-maxed z. Requires ≥4 stations (P) or ≥3 (T), else NaN. S_b = max over the grid (look-elsewhere built in). Combined: p_P and p_T from each band's null; S_comb = min(p_P, p_T), with its own p-value from the null distribution of S_comb (so the two bands are paid for).

## False-alarm calibration (null)
900 random 16-minute origin windows, start times uniform in 2014-03-01 01:00 to 2014-03-15 22:00, excluding any window that starts in 2014-03-07 21:00 to 2014-03-08 04:00 (seed 20140308). Windows where a band statistic is NaN are redrawn. The first 600 are the calibration set; the last 300 are held out. Natural earthquakes are left in: they are part of the background.

## Detection rule
Detected if p_comb ≤ 0.01 against the calibration set.

## Amplitude to magnitude
Empirical, measured with this exact processing: for every USGS-catalogued event of 2014-02-28 to 2014-03-15 with mb ≥ 4.0, depth ≤ 200 km, within 40° of a station, measure the peak band-passed (1 to 4 Hz) displacement A_P (nm) within ±5 s of the predicted P. Fit log10 A_P = mb − a − b·Δ(deg) (least squares, events at SNR ≥ 3). Uncertainty: residual scatter and the parameter covariance, plus a ±0.3 mb systematic for the USGS mb itself. T band: per station, c_k = median over events with T SNR ≥ 3 of (log10 A_T + 0.5·log10 r_km − mb), with A_T the peak 2 to 6 Hz velocity (nm/s) within the T tolerance window; stations with fewer than 2 such events get no T signal in injections (conservative).
Energy: radiated seismic energy from magnitude with two standard relations to bracket it: log10 E[J] = 1.5·M + 4.8 (Gutenberg-Richter energy-magnitude, M≈mb at small M) and log10 E[J] = 2.4·mb − 1.2 (Gutenberg-Richter 1956). The span of the two is reported as the systematic range.

## Injection
Into real data at origin windows from the calibration set: a random arc point and origin time, a magnitude m. Per station: P = a zero-phase 1.5 Hz Ricker displacement pulse scaled so its 1 to 4 Hz band-passed peak equals 10^(m − a − bΔ), converted to velocity and added to the 20 sps velocity before filtering; T = a 2 to 6 Hz band-limited Gaussian noise burst (40 s Gaussian envelope, σ = 10 s) with peak velocity 10^(m + c_k − 0.5·log10 r), added at the predicted T time. Magnitudes 2.0 to 5.5 in 0.25 steps, 100 injections per step. M50 and M90 = magnitudes where a logistic fit of detection fraction vs m crosses 0.5 and 0.9.

## Controls (all must pass before the target counts)
1. Injection recovery: an independent set of 100 injections at M90 (new random times and arc points) is detected at ≥85%.
2. Null: p-values of the 300 held-out random windows against the 600 calibration windows are uniform (KS test p > 0.05) for S_comb.
3. Positive control: USGS event 2014-03-04 23:14:15 UTC, 33.09°S 105.96°E, mb 4.6 (ISC MS 3.65), ~700 km east of the arc. Run the same pipeline with the source grid replaced by the epicentre, origin window 23:06:00 to 23:22:00, against a null of 600 random windows computed with that same source grid. Pass if p_comb ≤ 0.01. Informational: USGS 2014-03-07 23:52:18, 9.67°S 108.42°E, mb 4.1.

## Physics context
Kinetic energy of ~170 t at 200 to 300 m/s: 3.4 to 7.7 GJ. Seismic coupling efficiency for impacts spans ~1e-6 to 1e-3 in the literature (rock and regolith impacts; water impacts are expected near or below the low end because the water absorbs most of the energy). As a deliberately generous upper bound for the T-phase path (acoustic energy in water), 1e-2 is also shown. Expected radiated energy and the equivalent magnitude from the same two relations are compared with M50 and M90.

## Reported regardless of outcome
Target p_P, p_T, p_comb, the best grid cell, M50/M90 in magnitude and energy, every control result.

## Changes from the suggested design, and why
- Added closer stations (G.AIS ~1,400 km from the southern arc; GE Java stations ~1,500 km from the northern end; coastal S1 stations): detection is set by the nearest stations.
- P band 1 to 4 Hz and T band 2 to 6 Hz (not 1 to 5 and 2 to 8): several channels are 20 sps (Nyquist 10 Hz, anti-alias roll-off above ~8 Hz), and teleseismic P above 4 Hz is mostly attenuated at 15° to 35°.
- Per-station robust z with clipping: a plain energy stack is dominated by the noisiest or glitching station.
- T timing tolerance ±90 s: the great-circle 1.48 km/s model ignores bathymetric blocking and the land leg.
- Magnitude calibration measured with this pipeline from catalogued events, not a textbook Q table: the amplitude definition here (band-passed peak displacement) is not the standard mb measurement.
- Injections are in magnitude units with per-station distance-scaled amplitudes, so the threshold is in magnitude directly.
- Positive control uses the epicentre as source grid: the arc grid's travel times would be wrong for an off-arc event by tens of seconds.
- The "≥85% at M90" control is run on an independent injection set (on the same set it is true by construction).
