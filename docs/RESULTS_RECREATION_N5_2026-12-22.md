# Test N5: calibrated on one known shaft, tested on another (22 December 2026)

**Erratum (23 December 2026):** the tracker in `src/test_n5_known.py`, like `dense_shifts` in `src/test_n4_slices.py`, computes an unnormalised local covariance, not the normalised correlation stated in the plan. All comparisons within this test used the same tracker. The code is left as it was, because later plans quote its checksum.

Rules: third addendum of `PREREGISTRATION_RECREATION_2026-12-22.md`. Code: `src/test_n5_known.py`. The setting and depth scale that score best at Campbell's Tomb (of 1,800) are applied unchanged at the Osiris Shaft. p is the share of places that score at least as well as Osiris.

| Image | Places | Primary p, Osiris | Holm | Calibration p | Agreement p |
|---|---|---|---|---|---|
| Umbra 2023-02-07 | 924 | 0.44 | 0.89 | 0.07 | 0.44 |
| Umbra 2023-03-08 | 371 | 0.99 | 0.99 | 0.86 | 0.66 |
| Planted, 02-07 geometry | 924 | 0.001 | | 0.55 | 0.15 |
| Planted, 03-08 geometry | 371 | 0.003 | | 1.00 | 0.98 |
| Noise, 02-07 geometry (three) | 924 | 0.07, 0.79, 0.38 | | 0.86, 0.63, 0.50 | 0.40, 0.12, 0.17 |
| Noise, 03-08 geometry (three) | 371 | 0.65, 0.41, 0.36 | | 0.99, 1.00, 1.00 | 0.38, 0.62, 0.44 |

**Result.** In neither scene does Osiris stand out from unknown places after calibration at Campbell's Tomb. Both planted cases were found and no noise image reached 0.05.

**Calibration by itself carries no information.** In all ten images the median unknown place could be tuned to a score of 1.0 of 1.0 to three decimals, the same as the known shaft.

**Limits.** The planted oscillation was added to the measured shifts, after the tracker and on noise. The control therefore checks the scoring, and not whether real ground motion would get that far; tests T and X show that on most ground little of it does. The result says that this processing does not single out the Osiris Shaft. It does not say that nothing there moves. Campbell's Tomb is placed to about 15 m. The unknown places were not matched to the shafts in surface brightness or texture. The processing is a reconstruction, not Seyfzadeh's code, and the scenes are not his.
