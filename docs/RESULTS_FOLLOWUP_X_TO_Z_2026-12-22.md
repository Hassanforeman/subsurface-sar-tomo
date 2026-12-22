# Results — follow-up tests X, Y, Z — 22 Dec 2026

Rules: docs/PREREGISTRATION_FOLLOWUP_X_TO_Z_2026-12-22.md. Code: src/test_x_phase_history.py, src/tests_y_z.py. Raw output: runs/test_X_*, test_Y_*, test_Ycal_*, test_Z_*.

## Test X — phase-history simulation
**X1, agreement with test T.** Conditions (c = 1-4, D = 1 and 4 px, three schemes, two trackers; 48 per ground and geometry) that pass both bounds:

| Ground | 02-07 as registered | 03-08 as registered | 02-07 phase removed | 03-08 phase removed |
|---|---|---|---|---|
| one point | 11 | 41 | 43 | 41 |
| sparse points, weak clutter | 28 | 46 | 48 | 46 |
| sparse points, strong clutter | 35 | 45 | 47 | 45 |
| textured speckle | 44 | 48 | 48 | 48 |
| homogeneous speckle | 32 | 40 | 41 | 40 |

The global rule (every cell) fails as registered, and still fails after the correction because of phase correlation and of the 0.20 pair on homogeneous speckle.
With the phase removed, every cross-correlation cell on points and on textured ground passes.
*Deviation.* Back-projection leaves the phase exp(i 2 pi x^2/(lambda R)) in the image; a scatterer at x has its spectrum displaced by x/(V T) of the band, 2% at 200 m in the 02-07 geometry.
Removing it (environment variable SAR_DESKEW=1; files *_deskew.json) was decided after the registered run had been read.

**X2, homogeneous speckle.** Accumulated pipeline and pair 0.05: every median within 0.02 of zero, either tracker. Pair 0.20: inconclusive in 512 patches (cross-correlation medians -0.09 to 0.74, wide intervals).
Exploratory, 6,400 fresh patches, 1 px, cross-correlation, pair 0.20: gain 0.031, 0.010, 0.050 at 1, 2, 3 cycles; every 90% interval includes 0 (runs/explore_speckle_invariance.json).
The paired difference (moving minus still, same ground) has median 0.29-0.32 but mean 0.08, 0.02, 0.01 (standard errors 0.06, 0.04, 0.08): the two series are coupled, their distributions are the same.

**X3, 10-100 Hz, 0.01 and 0.1 m/s.** The expected series is below 0.001 D in every scheme, so no gain is defined; r.m.s. of the measured series is at its level for near-still ground (0.003-0.009 px).

**X4, velocity sweep, sparse points, 40 stacks.** Passing the rule: phase correlation, pair 0.05, c = 2 only (02-07: 1, 3 and 10 mm/s; 03-08: 1 and 3 mm/s; failures above that).
Cross-correlation reaches 38-40 hits of 40 from 1 mm/s in the accumulated pipeline and at pair 0.05, but ground at rest scores 4-31 of 40 for the same targets, so it fails the rule.
At 4 um/s hits equal those of ground at rest in every scheme. The median gain over 1,280 patches is nevertheless above zero for cross-correlation in the 03-08 geometry at c = 2 (0.62, 0.73, 0.79): ideal, noise-free, waveform known.

**Independent implementation.** Written from the physics without sight of this code; results fixed before exchange. 03-08 geometry, c = 2, cross-correlation, 1 px / 4 px:

| Ground | Scheme | This code | Independent |
|---|---|---|---|
| one point | accumulated | 1.028 / 1.014 | 1.013 / 1.000 |
| one point | pair 0.05 | 0.997 / 0.919 | 0.998 / 0.924 |
| one point | pair 0.20 | 1.023 / 1.052 | 1.022 / 1.053 |
| two points, weak clutter, clear of patch borders | accumulated | 1.025 / 1.011 | 1.009 / 0.996 |
| same | pair 0.05 | 0.991 / 0.910 | 0.993 / 0.915 |
| same | pair 0.20 | 1.022 / 1.052 | 1.021 / 1.052 |
| homogeneous speckle | accumulated | see X2 | -0.025 / 0.003 |
| homogeneous speckle | pair 0.05 | see X2 | -0.001 / 0.002 |

The registered sparse ground has a Poisson number of points anywhere in a patch; 14% of patches have none and most have one near a border. That lowers its gains (0.84 / 0.85, 0.96 / 0.69, 1.01 / 1.03) and explains the first difference found between the two codes (runs/explore_x_checks.json).

**Covariance condition of Proposition 2** (exploratory). ||DCD^H - C||/||C|| for homogeneous speckle in a 512-pixel crop: 0.02-0.03 at 1 px, 0.07-0.09 at 4 px, 0.13 at 8 px. It is an effect of the crop's edges, of order sqrt(D/512).

## Test Z — blocked validation of test V
N = 11, phase correlation, all patches, halo 4 patches, means over four quadrants:

| Model | Largest peak error, cells | Median E | E below independent errors in |
|---|---|---|---|
| independent, equal errors (nothing measured) | 0.11 | 0.12 | — |
| shared between consecutive pairs | 3.3 | 0.53 | 0 of 7 |
| measured on training quadrants | 0.22 | 0.16 | 3 of 7 |
| measured on motion-free surrogates | 0.12 | 0.27 | 3 of 7 |

Rule for "improves on independent errors": not met by any covariance. With cross-correlation: 0.19 (independent), 0.13 (measured, 5 of 7), 0.12 (surrogate, 6 of 7, reduction above 10%: met).
Wider halo, uncentred series and 32 looks do not change the picture. Leaving out patches with shifts above 8 px does for cross-correlation: the measured covariance then meets the rule (0.19 to 0.11, 6 of 7). Total power is not predicted in scenes with large shift outliers (ratios up to 72).

## Test Y — stationary bright scatterers
Two-sided conditional ranks, + above and - below the median of the draws (Y0 speckle 199 draws; Y1 and Y2 499):

| Scene | Points (power) | Primary stacked | Primary patches | Pair 0.20 phase corr., stacked | same, patches |
|---|---|---|---|---|---|
| giza_0308 | 35 (1%) | +0.790, +0.796, +0.880 | -0.690, -0.652, -0.744 | +0.130, +0.144, +0.112 | +0.030, +0.092, +0.108 |
| giza_0207 | 256 (18%) | -0.160, -0.016, -0.048 | -0.160, -0.076, -0.080 | -0.240, -0.264, -0.324 | +0.010, +0.016, +0.004 |
| giza_0208 | 353 (27%) | -0.070, -0.124, -0.736 | -0.010, -0.004, -0.004 | +0.920, +0.976, +0.972 | +0.030, +0.860, -0.732 |
| butte | 779 (44%) | +0.010, +0.004, +0.004 | +0.020, +0.076, +0.048 | +0.400, +0.548, +0.620 | +0.010, +0.924, +0.440 |
| komati | 735 (30%) | +0.060, +0.552, +0.380 | +1.000, -0.404, -0.592 | +0.040, +0.144, +0.208 | +0.010, +0.024, +0.032 |
| bingham | 96 (3%) | +0.680, +0.672, +0.732 | +0.320, +0.276, +0.332 | +0.420, +0.396, +0.408 | +0.080, +0.204, +0.256 |
| cairo | 422 (37%) | -0.020, -0.064, -0.116 | -0.010, -0.016, -0.008 | +0.180, +0.224, +0.272 | +0.080, +0.900, +0.652 |

By the rules: Butte's primary stacked excess is incompatible with both stationary families. No Giza scene shows an excess that meets the criterion in the primary configuration;
02-08 is incompatible on the low side (patch statistic). In the pair-0.20 phase-correlation patch statistic 02-07 is incompatible with Y2 and borderline with Y1; Butte, Cairo, Bingham Canyon, 02-08 and 03-08 are compatible; Komati is borderline.

**Calibration on Butte** (60 refitted pseudo-scenes, 59 draws each): share of upper ranks <= 0.05 is 0, 3, 3 and 7% for the four statistics (order as in the table).
**Absorption** (199 draws after refitting). Common motion of 3 cycles, 1 or 4 px: primary stacked statistic at the top rank against both families. Motion of 2 cycles (peak below the 2-cell limit): at the bottom rank or, for 4 px against Y2, at 0.055. Refitting does not absorb the motion, and a slow common component can produce an excess or a deficit.
Raw output: runs/test_Ycal_butte.json.
