# Pre-registration: do separate bright spots on the Great Pyramid move in step? One unopened scene

Final version, 23 December 2026. Nothing of the scene has been downloaded when this file is committed and time-stamped: no header, no preview, no pixel. Draft 1 was checked from outside and refused, with seven blocking and six minor faults. All are answered here (section 12). The corrected version was not sent for a second check.

## 1. Change of use, stated openly
The plan of 22 December (`PREREGISTRATION_NEW_SCENES_2026-12-22.md`) kept the Capella collect of 16 September 2024 for repeating a positive result. That run was declared not confirmatory, because three of its checks failed (`RESULTS_NEW_SCENES_2026-12-22.md`), and it gave no positive result to repeat. The scene is now spent on a narrower question, thought of after the October results were known, with a new detector whose settings were all chosen on the October scene. It is not a repaired repeat of the earlier plan and says nothing about ordinary ground, where motion put in before the looks are formed is lost. It can be used once. The earlier plan named the CPHD product; the SICD image of the same collect is used here, as for October.

## 2. The idea
Bright spots on masonry wobble between looks although nothing moves, because each is several stones seen together whose echoes interfere differently as the satellite passes (glint). Glint differs from spot to spot. Motion of the building as a whole is shared by all spots. **So the question is whether separate spots wobble in step.**

## 3. Data
CAPELLA_C13_SP_SICD_HH_20240916215711_20240916215743 (Capella Space open data, CC BY 4.0). Prior exposure: none in this project. A third party's public code names the collect among its inputs; its results have not been read. The second analyst has not been given the scene.

*Areas (`src/fetch_september.py`).* The centres of the October areas (for each pyramid midway between its south and west windows; eight open-ground places) are projected to the ground at 80 m ellipsoidal height with the October metadata, and from there into the new image. Each area is 1,024 x 6,144 pixels, or the same size in metres to the nearest 256 pixels if a spacing differs by more than 20%. No area is moved after download. An area outside the image is dropped and named.

## 4. Processing (`src/tests_september.py`)
1. The 120 brightest local maxima (highest within 17 x 25 pixels) of mean power in 5 x 7 pixels, at least 12 rows and 50 columns from the edge.
2. 31 pairs of looks, each 0.35 of the occupied band wide, 0.15 of it apart, Hann taper, swept across the band.
3. Azimuth shift of each spot in each pair by normalised cross-correlation, window 9 x 33 pixels, lags to 20 pixels, parabola at the peak except at the limit.
4. *Steady spots:* mean peak correlation 0.6 or more, and no more than 1 of the 31 shifts within a pixel of the search limit.
5. A straight line is removed from every path (height above the focus plane makes spots drift; what is left of its curvature is about 0.1% of the shift), and paths are scaled to unit length.
6. **In-step score r:** mean correlation of all pairs of steady spots at least 20 rows **and** 80 columns apart. The looser "or" is reported beside it.
7. p, one-sided, from 9,999 draws in which every path gets a random sign.

## 5. Tests
**Primary (one test).** Khufu: r > 0 at p <= 0.05.

**Secondary, Holm over those that can be run.** Khafre and Menkaure, each only with 15 steady spots and 80 pairs or more.

**Cross-check, for a positive primary result.** Correlation of Khufu's spots with all steady spots of the open-ground places together, one-sided (two-sided reported). It needs 30 such spots. If p <= 0.05 the motion belongs to the satellite or the processing. With fewer than 30 spots, or if r is not above zero in both the near and the far half of the face, the positive result is not cleared and is called inconclusive.

**Descriptive.** r at each open-ground place; 10, 50 and 90% quantiles over spots of the standard deviation of the path after step 5; share of shifts at the limit; shift between the two halves of the band for the five brightest steady spots of each open-ground place.

## 6. Checks, each of which can fail
- *Enough spots:* fewer than 20 steady spots, or fewer than 100 pairs, at Khufu: uninformative.
- *False alarms:* 400 sets, each as large as Khufu's (at least 20), drawn from a pool of at least 1,200 simulated spots. A spot is 1 to 8 still points within 12 pixels of its centre, amplitude 30 U(0.3, 1) over speckle of unit power, with the band of the scene. If more than 9% have p <= 0.05 (999 draws) the result is void. This tests the sign draw on independent glint, not the geometry of the real face.
- *Power, needed only to interpret a null:* a common azimuth motion D cos(2 pi c u + phase) is given to the whole Khufu area before the looks are formed; spots are chosen again on every image; D = 0.25, 0.5, 1 and 2 pixels; c = 2.5 and 3.2 cycles; 20 phases; 999 draws. **Detectable motion** is the smallest D found in at least 15 of 20 at both values of c. If there is none up to 2 pixels, the scene supports no null.

## 7. What each outcome means
- **In step at Khufu, cleared by the cross-check, false alarms passed:** a shared motion of the visible face, unexplained by independent glint. It would say nothing about depth or about a cavity. A phase error that varies over the scene, or glint that is alike on many courses, would still have to be excluded.
- **In step at Khufu and with open ground:** satellite or processing.
- **Not in step, power passed:** no azimuth-displacing motion shared by the bright spots at or above the detectable size, for 2 to 4 cycles per collect. The frequency in hertz is that number divided by the duration of the collect (for October, 32.9 s: 0.06 to 0.12 Hz). The method is blind near 6.7 cycles (0.2 Hz) and above, so the main band of natural ground hum and all building resonances are outside it, as are motion seen only in range, local motion and parts moving against each other. In velocity along the line of sight one pixel is dx V / R; for October, 0.41 mm/s.
- **A check fails:** no conclusion, and the scene is spent.

## 8. Development on the October scene (exploratory; the scene had been used before)
Khufu: 48 steady spots, 900 pairs, r = -0.010, p = 0.81 (with "or": 1,079 pairs, r = -0.005, p = 0.65). Khafre and Menkaure have too few spots. Open ground: 74 spots together; cross-check r = 0.000, p = 0.50. Power: 0.25 pixel 0 and 0 of 20; 0.5 pixel 12 and 4; 1 pixel 20 and 20; 2 pixels 20 and 20 (c = 2.5 and 3.2). False alarms 6.5%.

*Cut-off paths.* A drift that runs into the search limit bends, and bends alike for spots at one height. In a stress test on the October paths, given random signs and a common drift, false alarms rose to 100% for the two largest drifts tried when every spot was kept. With the rule of step 4, no drift gave more than 6%; large drifts left too few spots instead. In Draft 1 the limit was 10 pixels and nothing was dropped.

## 9. Predictions before the scene is opened
| Prediction | Analyst |
|---|---|
| Khufu in step at p <= 0.05 | 6% |
| Detectable motion 1 pixel or less, if there are enough spots | 85% |
| Too few steady spots or pairs at Khufu | 25% |

## 10. Limits
One or two faces of one pyramid in one collect. The spots are whatever is brightest and need not sit on the core masonry. The sign draw assumes that without shared motion a path is as likely as its mirror image: a common flash at one moment, or stepped courses that glint alike, would break this and look like shared motion.

## 11. Reporting
All values, including failures, are published with the paths of every spot. Changes after locking are listed with time and reason. Order: `fetch_september.py header`, `areas`; then `false`, `power`, `cross`, `step`, `focus`; then `verdict`, which applies the rules of sections 5 to 7. Files (SHA-256):

    73fa02cbfaf5655f395b2bd174a5372ca9916a3f3051a0239437a7506290e945  src/tests_september.py
    5aa8a9ce8fc9d06cceb6a0b2958fc144d255bd2367eb637c0c098bee75aaaaeb  src/fetch_september.py
    79b9b99afe51fbf53a44cc74f4187a3b5dace609f063fa9ade0c34dee3a17196  src/lookpair.py
    2b19462fab2f987cb864d2c27e07306c89e203cd4ef4b58d032b25077fd6626e  src/fetch_new_scenes.py
    b909df7d20a9d58187996bba4a11aee98a3132e8c840ac7d6de6b3a5730b46d4  docs/new_scenes_windows_v2.json

## 12. Answers to the outside check of Draft 1
Search limit widened from 10 to 20 pixels, and cut-off paths dropped (a stricter rule than the proposed 5% void rule; the proposed void rule on the half-band shift is reported only, because the shift matters only through cut-off paths). Cross-check: minimum of 30 spots, one-sided, near and far halves. False alarms: larger pool, limit 9%. Power: spots chosen again after the motion is added, 15 of 20, used only for a null. Minimum number of pairs. Projection, focus, Holm and verdict code written and hashed. Product and change of use stated. Pairs in one column or one row excluded from the primary score. Frequency range, wobble size and simulation settings defined.
