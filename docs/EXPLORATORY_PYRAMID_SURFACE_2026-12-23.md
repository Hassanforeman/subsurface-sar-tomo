# A pyramid with nothing inside (exploratory, 23 December 2026)

`src/pyramid_surface.py` makes a motion-free radar image of the outside of a stepped pyramid: base 230 m, height 139 m, 210 courses, 40 degrees incidence, layover and shadow, rough ground and faces, and one stone about every 1.3 m along each course with random strength. Nothing is inside it and nothing moves. `src/tests_shafts.py` counts shafts: at least 100 connected pixels, each among the brightest 2% in at least 8 of 15 layers. Hann looks, half band, separation 0.05. Eight images each (seeds 20 to 27); values in `runs/pyramid/`. Medians at window 64:

| Image | Shafts | Shaft area | Shaft area on the most peaked tenth of the surface | Shafts through all 15 layers |
|---|---|---|---|---|
| Plain noise | 13.5 | 1.9% | 11% | 1 |
| Pyramid, no single stones | 18 | 1.9% | 70% | 9 |
| Pyramid, mild stones | 14.5 | 1.9% | 44% | 2.5 |
| Pyramid, strong stones | 18 | 2.0% | 32% | 9 |
| Same brightness as the mild one, fresh speckle | 16 | 1.9% | 39% | 1.5 |

- Shafts appear on the empty pyramid. They appear as often in plain noise, so they need no pyramid.
- What the surface decides is *where* they stand, and it makes more of them run through every layer.
- Their width grows with the tracking window, but slowly: in noise the median width of the five largest goes from 26.5 to 41 pixels when the window goes from 32 to 96.
- No spiral was looked for by rule, and none was seen. The rungs are described in `RESULTS_LEAK_2026-12-23.md`.

A second analyst, with separate code, other looks and another definition (persistent outlines), reports the following for 48 simulated pyramids: outlines in 35 of 48 pyramids, 35 of 48 with shuffled stones, 39 of 48 with shuffled pixels and 12 of 48 in noise at the main window; growth with the window; no enclosed three-dimensional chamber and no spiral. That is, brightness matters and the shape of the pyramid does not. Here noise did as well as the pyramid; there it did less. The definitions differ: there an outline is a dark core closed off by a brighter rim, looked for at five chosen places in each image. That analyst's looks have hard edges and its series is tapered, which leaves few shafts in noise (`RESULTS_LEAK_2026-12-23.md`). Code and results: `second_analysis/pyramid_and_surface/`.
