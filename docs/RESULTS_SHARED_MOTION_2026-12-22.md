# Shared motion test: results (22 December 2026)
Rules: `PREREGISTRATION_SHARED_MOTION_2026-12-22.md`. Both sets of answers were fixed before the key was opened; the hash of the key matches. Found of 16 images per row (8 on speckle, 8 on real ground).

| What moved before the looks were formed | Detector A, follows bright objects | Detector B, dense window tracking |
|---|---|---|
| Nothing (32 images): false alarms | 3 | 8 |
| Bright point, 2 px, 2.5 cycles | **15** | 0 |
| Bright point, 2 px, 3.2 cycles | **14** | 0 |
| Bright point, 2 px, 6 cycles | 0 | 0 |
| Bright point, 0.4 px, 3.2 cycles | 2 | 0 |
| Bright point, 0.4 px in range, 3.2 cycles | 11 | 0 |
| The ground itself, 2 px, 2.5 cycles | 0 | 0 |
| The ground itself, 2 px, 3.2 cycles | 0 | 0 |

**By the rules.** Detector A recovers the two larger, slower motions of a bright point on both backgrounds, and the range motion on speckle (6 of 8) but not on real ground (5 of 8). Detector B had 8 false alarms, above the limit of 6, and is not credited with finds; it had none. Neither detector found any of 32 cases in which bare ground moved, as predicted from tests T and X.

**Notes made after opening the key.** Detector B searches rows and columns 80 to 176 only, and some targets lay outside. Inside that area it also placed none of 47 bright points within 12 pixels. Several calls lie 15 to 25 pixels from the moving point, near the size of its tracking window (24 x 32): a dense tracker can put its strongest response beside a moving object and not on it. Detector B's column for image 43 was not legible when copied; that row says "not moving" and does not affect the score. Detector A was designed knowing what kinds of target the set would hold, detector B was not, so the comparison between the two favours A.

**Meaning.** Motion can be read blind from a single image where a bright, point-like object carries it, at about 2 pixels between extremes and mean and at three cycles or fewer. On bare ground it is lost before any tracker sees it. On the Capella scene of 4 October 2024 two pixels are 0.8 mm/s along the line of sight.
