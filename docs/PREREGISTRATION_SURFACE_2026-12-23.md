# Pre-registration: are the hot spots of a depth map a picture of the surface? Twelve scenes drawn by lot

Final version, 23 December 2026. Nothing of the drawn scenes has been downloaded when this file is committed and time-stamped, headers included. Draft 1 was checked from outside and refused with five blocking and five minor faults; section 11 answers them. The corrected version was not sent for a second check.

## 1. Question
In exploratory work (`EXPLORATORY_WHY_THE_MAPS_LOOK_AS_THEY_DO_2026-12-23.md`) the brightest 2% of our depth maps lay on the 10% of the surface where a few bright points dominate in 47 to 78% of cases, in five crops at Giza. Plain noise gave 6 to 9%. Speckle that carried only the brightness of the surface, with no motion and no depth, did the same as the real scenes. The crops and the measure had been chosen that evening. Does it hold on scenes chosen by lot?

**What a positive answer would mean.** With this processing, bright patches in a depth map mark places where a few bright pixels or sharp contrasts of brightness dominate the tracking window, on ordinary ground anywhere, without any need for structure below. (It would not show that nothing is below.) Part of the link is built into the method, because one bright object fills the same window in both maps; that is the finding and not a side effect. It would not show how the published maps were made: their settings are not disclosed.

## 2. Processing and measure (`src/tests_surface.py`)
64 pairs of half-band Hann looks; shift at every pixel from the normalised cross-correlation at lags -1, 0 and 1 (parabola through the three) in a box window (48, 64 or 96 pixels square); separation 0.025, 0.05 or 0.1 of the band; azimuth shift or complex shift; straight line removed; Fourier transform; layers from 2 to 16 cycles, each divided by its mean, averaged into one map. 18 settings.

*Peakedness* of the surface: root mean square over mean of the power in the same window. It is large where a few points dominate.

A rim of 50 pixels is left out of everything that follows, which leaves 668 x 668.

*Share:* part of the brightest 2% of the depth map that lies on the most peaked 10% of the surface; median over the 18 settings. If the two are unrelated, 10% are expected.

*p, one-sided:* the surface is moved over the depth map by all 144 steps of a 32-pixel grid that are at least 150 pixels long in both directions (wrapping round), with the same median over settings. The smallest possible p is 1/145.

*Reported without a rule:* the share when peakedness is taken in a 16-pixel window, which weakens the built-in link; and the share when the surface is turned by 90 degrees.

## 3. Scenes (`src/fetch_surface.py`)
From the 986 spotlight SICD images in Capella's open catalogue as read on 23 December 2026 (`capella_spotlight_sicd_list_2026-12-23.json`), 40 are drawn with a fixed seed: one per one-degree cell, none within a degree of Giza or Cairo. In the order drawn, the central 768 x 768 pixels are downloaded. Four collects used before are excluded by their time stamp. Where the occupied azimuth band runs over the edge of the spectrum it is shifted to the middle. A crop is used if (a) it can be read as 16-bit complex integers, (b) fewer than 1% of its pixels are empty and (c) the 90th percentile of its peakedness (64-pixel window) is at least 2; plain speckle gives 1.43. Rule (c) leaves out open water and bare plains, where there are no bright points to test; it looks at the surface only and not at any depth map. The first 12 that pass are used. All others are listed with the reason. None is replaced later.

## 4. Primary test
**Confirmed** if p <= 0.05 in at least two thirds of the scenes and the median share over the scenes is at least 0.30. Otherwise **not confirmed**. Fewer than nine scenes: no conclusion.

## 5. Secondary
*Can the depth map be predicted from the surface alone?* For every scene nine motion-free images are made that carry its brightness (in 9 x 9 pixels) and spectrum. The mean of their depth maps is correlated by rank with the real depth map on a 32-pixel grid (window 64, six settings, median); p by the same shifts. **Predicted** if p <= 0.05 in at least two thirds of the scenes.

*Is there more in the real map than the surface explains?* Reported without a test: the real share beside the nine shares of the models.

## 6. Checks, each of which can fail and voids the run
- *Noise:* 20 fresh noise images. More than 3 with p <= 0.05: void.
- *Could the answer have been no?* In 10 fresh noise images eight squares of 64 pixels, at random places, oscillate by 0.1 pixel in the measured shifts, in step, at 3 to 10 cycles. This stands for structure that has nothing to do with the surface. In at least 8 of 10 half or more of the hot spots must lie on the squares themselves and the share must be 0.30 or less. Otherwise void. The same planted in the first five real crops is reported without a rule.

## 7. Development
Five Giza crops (used before) and seven scenes from other cells of the catalogue, not in the draw: share 0.44 to 0.98, median 0.72, p = 0.007 in 12 of 12. With the 16-pixel window 0.14 to 0.33, p <= 0.05 in 9 of 12. Surface turned: 0.00 to 0.30. Noise: 0 of 20 at p <= 0.05. Planted squares: 10 of 10 in noise pass section 6; in three real crops, where planted and surface signals compete, the squares held 0.06, 0.65 and 0.46 of the hot spots. Prediction from the surface, five scenes done at the time of locking: r = 0.17 to 0.67, p = 0.007 in 5 of 5. Real share above all nine models in one of five and below all in one.

## 8. Predictions
| | Analyst |
|---|---|
| Primary confirmed | 95% |
| Secondary: predicted | 90% |
| Void by a check | 2% |
| Fewer than nine usable scenes | 3% |

## 9. Limits
The tracker reads shifts below one pixel only and is not the undisclosed one of the published work. Rule (c) keeps scenes with strong points or contrasts, often towns, ports and works. One operator, one kind of image, one reconstruction. The centre of a tasked image is often a built-up place. Windows of 48 to 96 pixels cover different lengths on the ground from scene to scene. The planted squares are added to the measured shifts and not to the ground. The share looks at the hottest 2% only; much of the rest of a map is unrelated to peakedness.

## 10. Reporting
Order: `fetch_surface.py get`; `real`, `noise` (seeds 300 to 319), `plant noise` (seeds 300 to 309), `plant` on scenes 0 to 4 (seeds 400 to 404), `model`; `verdict`. After the run every crop is looked at with its hot spots drawn on the surface image, and the picture is published. All values and failures are reported. Changes after locking are listed.

## 11. Answers to the outside check of Draft 1
Wrapping at the border replaced by reflection, and a rim left out. Shifts of the surface must be long in both directions, so that straight quays and roads cannot tie with themselves. The meaning of a positive answer names contrasts as well as points, and the shared window is stated. Doppler offsets handled; other pixel types count as unreadable. The tracker is now a properly normalised correlation; Draft 1 used the unnormalised covariance of test N4 (correction in `RESULTS_LINEUP_AND_WINDOW_2026-12-23.md`). Planted squares are smaller in amplitude and judged on their own area. The widest separation, which ran into the one-pixel limit, is replaced by a narrower one. Turned surface, small window and geometry are reported.

Files (SHA-256):

    5822b10b4bdd2a47cc1741ea001b8245c4fe82075889e196c108fe6cc82ab8e4  src/tests_surface.py
    934d05c4a52a27938fb031fa4b66684967677c74c37061b60a2855f3405a3e39  src/fetch_surface.py
    5aa8a9ce8fc9d06cceb6a0b2958fc144d255bd2367eb637c0c098bee75aaaaeb  src/fetch_september.py
    2b19462fab2f987cb864d2c27e07306c89e203cd4ef4b58d032b25077fd6626e  src/fetch_new_scenes.py
    79b9b99afe51fbf53a44cc74f4187a3b5dace609f063fa9ade0c34dee3a17196  src/lookpair.py
    8f45a04e439e3a1735379bdc4f0ef8c0e10e1b2cc7408a1d74c2d50a963f6464  src/test_n4_slices.py
    e48f99ef9eb1f6a847e582089f5966915a4c66763b50be2166271cca4e3200ee  docs/capella_spotlight_sicd_list_2026-12-23.json
