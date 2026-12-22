# Results: do bright spots on the Great Pyramid move in step? (Capella, 16 September 2024)

Plan: `PREREGISTRATION_SEPTEMBER_2026-12-23.md`, committed and time-stamped before any byte of the scene was read. Run once with the hashed code. Values: `runs/september/`.

## 1. In short
**The scene gives no answer about the pyramid.** By the letter of the plan the result is "not in step", with every check passed. But a look at the image afterwards showed that none of the 21 spots that were followed lies on the pyramid. Seventeen sit on one bright triangular structure beside the road to the west, the other four on or beside the ground next to the pyramid. The plan took the brightest spots of an area around the pyramid and never required them to be on it. That is a fault of the plan. No null for the pyramid is claimed.

## 2. What the locked test gave
| | Result |
|---|---|
| Khufu area, primary | 21 steady spots, 134 pairs, r = 0.002, p = 0.42 |
| Menkaure area, secondary | 25 spots, 238 pairs, r = 0.005, p = 0.36 (Holm 0.36) |
| Khafre area | 3 spots: not tested |
| Cross-check with 112 open-ground spots | r = 0.002, p = 0.36 |
| False alarms | 4.75% (limit 9%) |
| Added motion found, c = 2.5 and 3.2 cycles | 0.25 pixel: 0 and 0 of 20; 0.5: 5 and 9; 1: 20 and 20; 2: 20 and 20 |
| Collect | 31.9 s; one pixel is 0.42 mm/s along the line of sight |

All eleven areas fell inside the image. The row spacing is 1.2000 times that of October, just over the 20% rule, so areas are 768 rows high (230 m).

**What this does support:** bright objects in the area did not share an azimuth motion of 1 pixel or more at 2.5 to 3.2 cycles, and the detector finds such a motion when it is put in. It is a working test applied to the wrong objects.

## 3. The same fault in the development scene
Of the 48 October spots, 36 lie beside the pyramid (most on bright objects at the road) and 12 on it, all along one edge. Statements in the plan about spots "on the pyramid faces" were therefore wrong for most spots. See `figures/september_spots.png`.

## 4. Exploratory, after the fact: spots on the pyramids only
Outlines were read off the images by eye; the 300 brightest maxima inside each were followed with the same settings.

| | October: steady of 300 | September: steady of 300 |
|---|---|---|
| Khufu | 20 | 0 |
| Khafre | 1 | 0 |
| Menkaure | 4 | 4 |

The typical peak correlation there is 0.26 to 0.37, against the 0.6 needed. Only Khufu in October can be tested at all: r = -0.034, p = 0.92, with 2 pixels of added motion found in 8 of 8, 1 pixel in 5 of 8 and 0.5 pixel in 0 of 8. This is exploratory, on a scene used many times.

**Reading.** In these two Capella scenes the visible surface of the pyramids offers almost nothing that keeps its appearance from one look to the next well enough to be followed. This agrees with the earlier tests in which motion put into speckle-like ground was lost. It does not show that the pyramids are still; it shows that this kind of tracking can hardly tell.

## 5. Changes after locking
None to the code or the settings. Section 4 was added after the result was seen.
