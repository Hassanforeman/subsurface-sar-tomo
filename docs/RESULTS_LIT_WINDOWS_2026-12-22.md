# Results: tests S, U and T on the lit faces of the pyramids (22 December 2026)

Rules: docs/PREREGISTRATION_LIT_WINDOWS_2026-12-22.md, with its addendum. Code: src/tests_lit_windows.py, src/followup_lit_khafre.py.

- **Test U (fixed pair):** no excess in nine windows. Smallest p 0.028 (Menkaure, 2023-02-07, stacked); 0.50 after Holm over 18.
- **Test S, cross-correlation:** no excess. Smallest p 0.196.
- **Test S, phase correlation:** one excess, Khafre 2023-02-08, p = 0.004, 0.036 after Holm over nine. All others 0.10 or more.
- **Test T:** cross-correlation returns 0.037 (Khafre, 2023-03-08) and 0.122 (Khufu, 2023-02-07) of an imposed motion in the accumulated pipeline, against 0.052 and 0.129 about the scene centres. A four-cycle motion is placed at its depth in at least 80% of draws from 4 px (Khafre) and 1 px (Khufu).

## Follow-up of the excess
| Part | Draws | p or rank |
|---|---|---|
| Fresh motion-free surrogates | 1,999 | 0.0075 |
| Y1, stationary points (62 points, 1% of the power) | 999 | 0.004 |
| Y2, points with changing brightness | 999 | 0.010 |
| Rows 0 to 7 of the window | 499 each | 0.13, 0.60, 0.38, 0.26, 0.60, 0.80, 0.93, 0.16 |

By the rules: confirmed as a p-value below 0.01; incompatible with both stationary families; not present in the rest of the window. The peak is at 1.75 cells, below the two-cell limit, so no depth is claimed. With the fresh p-value the Holm-adjusted figure would be 0.068.

*Deviation.* The addendum speaks of seven other rows. The row read by test S starts between two rows of the regular grid and overlaps rows 3 and 4 by half, so all eight rows were run.

## Speckle at separation 0.20, repeated through the phase-history simulator
6,400 fresh patches per geometry, 1 px, 1 to 3 cycles (runs/explore_speckle_phase_history.json): median gain -0.05 to 0.12 with motion, -0.03 to 0.12 at rest; mean difference within 1.3 standard errors of zero in all six cases. The earlier check (runs/explore_speckle_invariance.json) had used the image-domain operator of test T.
