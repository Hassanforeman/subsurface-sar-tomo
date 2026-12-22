# Rules fixed before the run: tests S, U and T on the lit faces of the pyramids (22 December 2026)

**Why.** Tests S, U and Y used the 512 x 512-pixel centre crop of each scene. An amplitude check made after those tests shows that
- in 2023-03-08 (the primary scene) the crop lies almost wholly on the face of Khafre turned away from the radar, 3 to 4 dB darker than the surrounding ground;
- in 2023-02-07 it contains Khufu with its lit face, its dark face and the ground around it;
- in 2023-02-08 it does not contain a pyramid. The product's coordinates are displaced by about 156 m in range and 338 m in azimuth. The crop lies on ground east of Khufu.

A null from a dark face is weak evidence. The tests are therefore repeated where the radar sees the pyramids. The earlier results are kept.

**What has been seen.** All results of tests S to Z on the centre crops, and amplitude images of the new windows. No shift or depth profile has been computed on the new windows.

**Windows.** 512 x 512 pixels, centred on the point one third of the way up the middle of the face turned to the radar (west), for Khufu, Khafre and Menkaure in each scene: nine windows.
Positions come from the product geometry (2023-02-07, 2023-03-08) and, for 2023-02-08, from matching its amplitude to 2023-02-07.

| Scene | Khufu | Khafre | Menkaure |
|---|---|---|---|
| 2023-02-07 | 2686, 2649 | 2366, 2154 | 2251, 1631 |
| 2023-02-08 | 3252, 2335 | 2859, 1823 | 2718, 1282 |
| 2023-03-08 | 5504, 12020 | 4851, 10075 | 4607, 8010 |

(row, column of the centre)

**Tests.** Code of tests S, U (999 surrogates, primary configuration) and T unchanged; only the window moves.
- U: two-sided stacked and patch statistics, Holm over 9 x 2 p-values. An excess is an adjusted p below 0.05.
- S: maximum over 15 statistics, 499 surrogates, Holm over nine, phase correlation and cross-correlation separately, occupied band.
- T: 1,024-pixel crop about the Khafre window of 2023-03-08 and the Khufu window of 2023-02-07; gain and depth recovery as before.

**Reading.** An excess in any window is reported in the abstract. If it occurs, it is followed by test Y on that window. No excess is reported as a null for the lit faces, with the sensitivity measured by test T.

## Addendum, 22 December 2026, after the run and before its follow-up
**Result that calls for it.** Test S, phase correlation, Khafre on 2023-02-08: p = 0.004, 0.036 after Holm over nine. By the rule above this is an excess. It comes from 11 and 16 looks, at a peak of 1.75 to 1.77 cells. The same window gives p = 0.48 with cross-correlation and no excess in test U; Khafre gives 0.67 on 2023-02-07 and 0.52 on 2023-03-08.

**Follow-up, statistics unchanged (maximum over 15, phase correlation, occupied band).** Test Y as written uses the statistics of test U, which show no excess here, so its two families are applied to the statistic of test S.
1. *Fresh surrogates:* 1,999 new motion-free draws. Confirms the p-value if it stays below 0.01.
2. *Stationary scatterers:* 999 draws each of families Y1 and Y2 fitted to this window. A rank of 0.01 or less is incompatible, above 0.05 compatible.
3. *The rest of the window:* test S reads one row of patches. The same statistic on the seven other rows, 499 draws each, Holm over seven.

**Reading.** The excess stays in the abstract whatever the follow-up shows. Compatible with Y1 or Y2: bright stationary scatterers suffice. Incompatible: unexplained. In neither case is a depth claimed for a peak below two cells.
