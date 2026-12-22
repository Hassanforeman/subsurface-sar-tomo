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
