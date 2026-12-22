# Line-up (part of test N4) and the outline of the tracking window (23 December 2026)

## 1. Line-up
Rule: first and second addendum of `PREREGISTRATION_RECREATION_2026-12-22.md`. For each of the four "second Sphinx" maps, five held-out noise maps closest to it in texture were set beside it in random order. A judge who was told only that one map in each row may come from a different source, and who said it recognised none, answered before the key was opened. The judge was an AI system, in a fresh session.

| Row | Published map at | First choice (confidence) | Second choice |
|---|---|---|---|
| A | 6 | **6** (55%) | 2 |
| B | 4 | 2 (80%) | 5 |
| C | 1 | 2 (35%) | 3 |
| D | 5 | 4 (85%) | **5** |

One of four first choices is right. By guessing, 0.67 are expected, and one or more occurs in 52% of cases. The two most confident answers were wrong and named noise maps.

**Limits.** One judge and four rows: a judge who is right half the time would do no better than this in 31% of cases. The analyst, who had seen the published maps and so was not blind, could tell them apart: they have smoother, rounded contours, while the noise maps have straight threads. The published maps had also been read off screen images. The line-up says that the published maps do not stand out to someone who does not know them. It does not say that they are noise.

## 2. One bright point draws the tracking window (exploratory)
Code: `src/test_window_edges.py`; values: `runs/window_edges.json`; `docs/figures/fig5_window.png`. The idea came from the second analyst, whose dense detector had placed its answers 15 to 25 pixels beside the moving object in the shared motion test, and who then found that this distance follows the window. It is repeated here with separate code.

One bright point (30 times the speckle amplitude) lies in noise, at rest or moving by 2 pixels at 3.2 cycles before the looks are formed. Shifts are tracked with a box window slid one pixel at a time. 16 images per case.

| Window, range x azimuth | Box drawn by the moving point (half height) | Strength inside / outside | Point at rest: inside / outside |
|---|---|---|---|
| 48 x 24 | 50 x 31 | 4.7 | 0.62 |
| 48 x 48 | 48 x 53 | 6.1 | 0.83 |
| 48 x 72 | 48 x 76 | 6.7 | 0.98 |
| 24 x 48 | 26 x 55 | 4.8 | 0.65 |
| 72 x 48 | 72 x 53 | 6.6 | 0.94 |

- **The point becomes a sharp-edged rectangle.** Its size is that of the window, plus 5 to 7 pixels in azimuth. It says nothing about the size of the object, which is one resolution cell.
- **A point at rest draws a quiet rectangle** in a noisy field, most clearly with small windows, often with a bright line along its sides.
- Near the point, the strongest response lies on the rim of the window in 80 of 80 images with a moving point, 75 of 80 with a point at rest and 27 of 80 with no point.

**Meaning.** In a map made this way, a rectangle with straight walls, filled or hollow, can be the footprint of the tracking window around one bright stone or piece of metal. A simple test follows: if the size of a "chamber" changes when the window changes, it belongs to the processing. The published tracker and its window are not disclosed, so this does not show that any published feature arose in this way.

## 3. Correction, 23 December, 01:50
The tracker of test N4, used in section 2, takes the parabola through the *unnormalised* local covariance at three lags. An outside check of a later plan pointed this out. The documents of tests N4 to N6 and section 2 call it a normalised correlation, which is not exact. The tests of sections 4 to 6 of paper v6.7 use another, normalised tracker and are not affected.

Section 2 was repeated with a properly normalised correlation (`runs/window_edges_ncc.json`):
- **The rectangles remain.** Eight images per case: a moving point draws a box 4.0 to 4.9 times as strong as its surroundings and 35, 56 and 80 pixels wide for windows of 24, 48 and 72. A point at rest draws a quiet box, 0.53, 0.67 and 0.75 of the median of the map.
- **One statement is withdrawn in part.** The strongest response near the point lies on the rim of the window in 79 of 80 images with a moving point, but only in 47 of 80 (not 75) with a point at rest, against 25 of 80 with none. The bright sides of the hollow box were largely a product of the missing normalisation.

Tests N4 to N6 compare maps made with one and the same tracker, so their comparisons stand, for that tracker.
