# Results — follow-up tests S, T, U, V, W — 22 Dec 2026

**Plan:** `docs/PREREGISTRATION_FOLLOWUP_S_TO_W_2026-12-22.md` (committed `5e8754a` before any run on satellite data).
**Code:** `src/lookpair.py`, `src/tests_s_to_w.py`. **Outputs:** `runs/test_{S,T,U,U999,V,W,Wocc}_*.json`,
`runs/explore_*.json`. **Status:** pre-specified follow-ups on scenes already analysed, not independent confirmation.

## Verdicts by the registered rules
| Test | Verdict |
|---|---|
| S, accumulated pipeline against matched motion-free speckle | **Giza indistinguishable from motion-free speckle.** Scene p (phase correlation, occupied band): Giza 0.85 / 0.25 / 0.50 (03-08, 02-07, 02-08); Butte 0.99, Bingham 0.50, Komati 0.55, Cairo 0.55. All Holm-adjusted 1.00. Same with cross-correlation and with the published full-grid looks. |
| T, motion imposed before look formation | On speckle: depth never recovered, gain about 0. On Giza crops with the v6.3 pipeline: recovered at 4 px only on 02-07 (4 cycles), never on 03-08. The v6.3 nulls must be worded "the output carries no information about ground motion". |
| U, fixed master-slave pair | **Giza indistinguishable** (Holm 1.00 in all three). Butte differs (Holm 0.014 with 999 surrogates). |
| V, error covariance | **Mechanism supported.** Predicted peak within 0.08 cell in 7 of 7 scenes. Shared-look-error model excluded (4.95 cells). Weakly correlated errors fit slightly better than independent ones in 5 of 7, so "random walk" is amended to "running total of nearly independent errors". |
| W, test G with block intervals and pre-look motion | **Test G as published is insensitive** (imposed motion up to 8 px moves d by less than 0.2 in both primary scenes) and is not to be cited as a test of the shafts. With cross-correlation all intervals include zero; equivalence within 0.2 narrowly not shown on 03-08 (90 % interval -0.06 to 0.21). |

## Deviations
1. **U could not fire as registered.** With 199 surrogates the smallest Holm-adjusted p over seven scenes is 0.07. A run with 999
   fresh surrogates (primary configuration) was added after five of seven scenes had been read.
2. **U scanned half the spectrum** of a complex series. The 999-surrogate run reports the registered one-sided and a two-sided
   statistic; the verdict is the same with either.
3. **V:** the un-accumulated peak is also given without the leading zero of the increment series (inherited from the original
   pipeline). The conclusion does not change.
4. **W** was repeated on the occupied band. No interval excludes zero; the response to imposed motion is weaker (at most 0.16 on 03-08).
5. A restart of the computer interrupted some runs. They were repeated from the start with the same seeds.

## Exploratory additions (not registered)
- **Un-accumulated residual of paper v6.3, section 4.3.** Motion-free surrogates put the un-accumulated peak within two cells in 30, 28
  and 34 % of 1,000 draws (02-07, 02-08, 03-08): two or more of three with probability 0.23. The look-order shuffles used in
  test H had destroyed the correlation that overlap puts between neighbouring increments. The residual is no longer unexplained.
- **Butte excess in U.** Greatest at the two-cell edge of the statistic, below the surrogates' 95th percentile from three cells down;
  uncorrected p <= 0.05 in six of eight neighbouring crops, against none of eight at Giza 03-08. Cause not identified.

## Limits
Surrogates carry a scene's brightness map and spectrum but not its persistent scatterers. Fixed-pair settings are our reading of
an incomplete description. The imposed motion is common to the whole scene.
