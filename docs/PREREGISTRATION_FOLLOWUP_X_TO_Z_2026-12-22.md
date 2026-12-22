# Pre-registration — follow-up tests X, Y, Z — 22 Dec 2026

*Final rules, committed before X was run in its final form and before Y or Z was run at all. They replace the draft in commit eae6ae6, after
an external critique of that draft. Known at this point: a two-replicate smoke test of X on synthetic points (c = 2 and 4, 1 px). An
independent implementation of X, written by the reviewer without sight of this code, has been run; its results have not been read here.
All seven scenes were analysed before (tests S-W), so nothing below is confirmatory for them.*

## Test X — does the imposed displacement of test T represent a vibrating scatterer?
Model: narrowband, straight track, range migration corrected, stationary matched filter (exact back-projection in azimuth).
s(t) = sum_j a_j exp{-i (4 pi / lambda) [sqrt(R^2 + (V t - x_j)^2) - u(t)]}; u > 0 towards the radar; t centred on the collect.
lambda = 0.0312 m; R, V, T, pixel spacing dx of Giza 02-07 (635,756 m; 7,688 m/s; 1.2704 s; 0.827 m) and 03-08 (634,971 m; 7,676 m/s;
5.0405 s; 0.209 m). No receiver noise, no range migration: this is ideal numerical sensitivity, not a detection limit for a satellite product.
Ground: one point per patch; sparse points (mean 2 per 64-px patch) with clutter whose total power in a patch is 0.01 of the two points';
the same with clutter of 0.01 of a point's peak power in every pixel; textured speckle (log-intensity s.d. 1, correlation length 4 px); homogeneous speckle.
Motion: u'(t) = v cos(2 pi f t + phi). Main grid: c = f T = 1, 2, 3, 4, 6 cycles, image displacement D = v R/(V dx) = 1 and 4 px, phi = 0.
On sparse points also phi = 90, 180, 270 degrees (D = 4), f = 10, 30, 100 Hz at 0.01 and 0.1 m/s, and v = 4e-6 ... 1e-1 m/s at c = 2 and 4.
Test-T twin: the stationary image of the same ground with the test-T operator and x(t) = (R/V) u'(t)/dx.
Pipelines: accumulated N = 11; half-band fixed pair at separations 0.05 and 0.20, 32 steps; phase correlation and NCC.
Units: 64-px patches; 8 image replicates x 64 patches = 512 per cell (points: 512; one-point ground: 2 replicates). Velocity sweep: 20 replicates,
two disjoint stacks of 24 patches each = 40 stacks. Medians with distribution-free 90% intervals (order statistics).
Gain = regression of the detrended patch series on the expected series (mean of x over each look with the look's squared weights).
If the expected series has r.m.s. < 0.001 D (zeros of the look response, c = 6 for half-band looks) the gain is undefined and r.m.s. in pixels is given.
- X1 *Equivalence with test T*, c = 1-4, D = 1, 4: the whole 90% interval of the paired gain difference lies in (-0.10, 0.10), AND the upper end of the
  interval for the median residual (r.m.s. of X minus T series over r.m.s. of the expected series) is < 0.10. Global equivalence is stated only
  if every cell passes. Cells passing with negligible gain are labelled as such. Relative L2 image error is reported.
- X2 *Speckle*: "negligible median response" in a cell requires the whole 90% interval of the gain in (-0.05, 0.05). Gain minus the still-ground gain and
  the 50th and 90th percentiles of |gain| are reported. Wide intervals are inconclusive. Textured speckle is reported on its own.
- X3 *Fast vibration*: does the global peak fall within 0.5 cell of the peak of the expected (aliased) series? Reported; a match identifies a sampled frequency, not a depth.
- X4 *Velocity sweep*: a velocity counts as recovered if the exact one-sided lower bound of the hit rate is >= 0.8 and the upper bound of the still-ground hit
  rate for the same target is <= 0.2, each at 0.05/(2 x 7). All passing velocities and failures above the first pass are listed.

## Test Y — are the departures from speckle compatible with stationary bright scatterers?
Families, stationary by construction: Y0 texture- and spectrum-matched speckle (as U); Y1 = points extracted from the crop by CLEAN, re-synthesised as ideal
points, plus Y0-type speckle for the residual; Y2 = Y1 with each point's own amplitude over 8 azimuth segments and linear phase.
CLEAN: point response = the crop's smoothed amplitude spectrum with flat phase (an *estimated* response), 1/16-px interpolation, loop gain 1, local level =
r.m.s. in 65 x 65 px, stop at 4 x that level or 3,000 points; residual rescaled to its own power; circular edges.
Configurations: primary (half-band, separation 0.05, NCC) and separation 0.20 with phase correlation; statistics "stacked" and "patch", |z| >= 2 cells, both signs of z.
499 draws for Y1 and Y2, 199 for Y0. A full parametric bootstrap with refitting (some 10^7 pipeline runs) is out of reach, therefore only **conditional predictive ranks**
(upper and lower, observation included) are reported, with **no claim of calibrated significance** and no multiplicity correction. Calibration on Butte: 60 pseudo-scenes
from the fitted Y1, each refitted, 59 draws. Absorption check: motion of 1 and 4 px (2 and 3 cycles) put into a pseudo-scene and refitted.
- An observation is *incompatible* with a family if its two-sided rank min(1, 2 min(upper, lower)) is <= 0.01, *compatible* if > 0.05, else borderline.
- "Compatible with stationary bright scatterers" is said of a departure that is incompatible or borderline with Y0 and compatible with Y1 or Y2. This does not
  establish a cause: Y2 amplitudes may have absorbed motion. Every Giza incompatibility in the primary configuration, and Butte's status, is reported whatever it is.

## Test Z — can covariance without motion predict the depth profile?
2048 x 2048 crops, 32 x 32 patches. Four folds, each a contiguous 16 x 16 quadrant for validation; training = the rest outside a halo of 4 patches (256 px;
8 as sensitivity). Covariances: independent equal errors; error shared by consecutive pairs; measured on training patches; measured on 4 motion-free surrogates
of the scene at the training positions. The surrogates use the whole scene's texture and spectrum, so that comparison is transductive.
Primary: N = 11, phase correlation, all patches, series centred on their own mean; also uncentred with second moments, N = 32, NCC, and without patches having a shift > 8 px.
E = ||prediction - validation|| / ||validation|| for unit-sum profiles on 0...N/2; peak error; ratio of total power; averaged over folds.
- Peak within 0.25 cell in >= 6 of 7 scenes is *descriptive agreement* only: the constant 1.705 cells (independent errors) passes that too, on the results of test V.
- A covariance *improves on independent errors* only if E falls in >= 6 of 7 scenes and the median E falls by >= 10%.
- No outcome identifies the cause of the covariance or excludes motion.
