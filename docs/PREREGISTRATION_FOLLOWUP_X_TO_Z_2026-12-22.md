# Pre-registration — follow-up tests X, Y, Z — 22 Dec 2026

*DRAFT until committed. To be committed before any of these tests is run on satellite data or on the final simulation settings.
Same status as tests S-W: pre-specified follow-ups on scenes already analysed.*

## Test X — does the imposed displacement of test T represent a vibrating scatterer?
Test T multiplied the azimuth spectrum by exp(-i 2 pi cumsum(x)/N). Test X starts from the physics. For each range line,
s(t) = sum_j a_j exp{-i (4 pi / lambda) [sqrt(R^2 + (V t - x_j)^2) - u(t)]}, u(t) = line-of-sight displacement of the ground,
slow time t over the collect; image by the exact matched filter for stationary points (azimuth back-projection); then the unchanged
look formation, trackers and focusing.
Geometry: lambda = 0.0312 m; R, V, collect time T and pixel spacing of Giza 02-07 (1.27 s, 0.827 m) and 03-08 (5.04 s, 0.209 m).
Ground: (a) one scatterer; (b) sparse points, 2 per 64-px patch, clutter -20 dB; (c) fully developed speckle.
Motion: u(t) = A sin(2 pi f t); f = c/T with c = 1, 2, 3, 4, 6 cycles per collect, and f = 10, 30 and 100 Hz; peak velocity
v = 2 pi f A in {4e-6, 1e-4, 1e-3, 3e-3, 1e-2, 3e-2, 1e-1} m/s.
Pipelines: accumulated N = 11; fixed pair (half-band, separation 0.05 and 0.20, 32 steps); phase correlation and NCC.
Rules.
- X1 *Equivalence.* Predicted image displacement x(t) = (R/V) du/dt. Test T is a valid stand-in at (c, v) if the gain in X and the gain
  from the test-T operator with the same x(t) agree within 0.10 (absolute) on the same scatterers. Required for c <= 4 and |x| <= 4 px.
- X2 *Speckle.* The statement "speckle returns no motion" is supported if |gain| <= 0.05 for all (c <= 4, |x| >= 1 px), except the pair at
  separation 0.20, where the interval over 20 realisations must include 0.
- X3 *Fast vibration.* Reported: whether motion faster than the look sequence gives a depth peak at the aliased frequency, and at
  what velocity.
- X4 *Ambient level.* Reported: smallest v at which depth is recovered on points (hit rate >= 0.8, zero-motion rate <= 0.2).

## Test Y — do stationary bright scatterers explain the departures from speckle?
The surrogates of S and U contain no persistent scatterers. Two further families, stationary by construction:
- Y1: point scatterers extracted from the real crop (CLEAN: repeatedly take the brightest peak, subtract the product's own point response,
  stop at 4 x the local mean amplitude or 3,000 points), re-synthesised as ideal points, plus texture-matched speckle for the residual.
- Y2: as Y1, but each point keeps its own measured amplitude variation over the azimuth band (smoothed to 8 segments) with linear
  phase, that is, aspect-dependent brightness and no motion.
Statistics and corrections as in U (two-sided, 999 draws, primary configuration), plus the separation-0.20 phase-correlation configuration.
Rules. An excess is *explained by stationary scatterers* if the scene's Holm-adjusted p is < 0.05 against speckle and >= 0.05 against Y1 or Y2.
If Butte stays < 0.05 against both, it is reported as unexplained. If any Giza scene becomes < 0.05 against Y1 or Y2 in the
primary configuration, that is reported in the abstract.

## Test Z — test V with spatial blocks, surrogate covariance and whole-profile error
As V (N = 11 and 32; both trackers, reported separately), but the training and validation patches are opposite halves of a 4 x 4 checkerboard of
blocks (8 x 8 patches each). Covariances compared: independent errors; measured; measured on the scene's motion-free surrogate.
Reported: peak error (cells) and normalised r.m.s. error of the whole profile, after scaling to equal area.
Rules. *Statistical origin sufficient* if the surrogate covariance (no motion in it) predicts the peak within 0.25 cell in >= 6 of 7 scenes for
phase correlation at N = 11. A measured covariance alone cannot separate motion from error; that is stated whatever the result.
