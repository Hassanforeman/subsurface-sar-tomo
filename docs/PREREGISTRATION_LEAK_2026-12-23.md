# Plan: do the deep layers of a depth block repeat one number per place?

23 December 2026. Fixed before any of the new scenes was downloaded; time-stamped by an outside service.

## 1. Why
Blocks of processed noise show upright bars or "shafts" that run through all depths. The depth transform is a Fourier transform along the look pairs. Half-band looks overlap strongly, so the measured shift changes slowly from pair to pair. The Fourier transform of a short piece of a slow curve leaks into all higher frequencies, in proportion to the mismatch between its two ends. If that is what happens, all deep layers repeat one number per place, |last reading - first reading|, and a spot where it is large becomes a shaft.

A first idea, that shafts come from single bad readings, was tested on development data and is wrong: in shafts the strongest five of 64 pairs hold the same part of the energy (0.24 to 0.26) as elsewhere (0.25).

## 2. Scenes
The list drawn by lot for the surface test (seed 20261223), from position 14 on: the next 12 scenes with readable, non-empty data. Positions 0 to 13 were used before. No rule on contrast. Central 768 x 768 pixels.

## 3. Primary
For each scene, medians over nine settings (windows 48, 64, 96; separations 0.025, 0.05, 0.1), complex shift, straight line removed, no taper. **Met** if (a) the rank correlation between the layer at 16 cycles and |last - first| is at least 0.90 and (b) at least 1% of the pixels are shafts, that is, among the brightest 2% in at least 8 of the 15 layers at 2 to 16 cycles. Independent layers would give almost none. **Confirmed** if met in at least two thirds of the scenes (at least nine scenes needed).

## 4. Checks (void if fewer than 9 of 10 pass)
Ten noise images with a 64-pixel square that oscillates at 8 cycles in the measured shifts: with a taper on the series at least 80% of the square must be hot at its own depth, and at most 50% at 3 and at 14 cycles. In the same ten, series that are independent from pair to pair must give a correlation of at most 0.5 and shafts on at most 0.2% of the pixels. So a real layer at one depth can be told from a shaft, and the answer to the primary could be no.

## 5. Reported without a rule
Shafts left when a Hann taper is put on the series before the transform. Development shows that this varies: from 6% to 92% of the shaft area is left in the twelve earlier scenes, and almost none in noise. Strong points of the surface make a second kind of shaft that a taper does not remove. Also the correlation of the layers at 6 and 16 cycles; five new noise images.

## 6. Development
Twelve scenes of the surface test, five Giza crops and noise: correlation 0.98 to 0.99 everywhere, shaft area 1.8 to 2.0%. At separation 0.2, where one-pixel limits cut the readings, both fall (0.76; 0.2%).

## 7. What a positive answer means
Given a slow series the relation follows from arithmetic; the test asks whether series from real scenes are that slow. It concerns this reconstruction: half-band Hann looks, a plain Fourier transform along the pairs and no taper. The published steering matrix is a plain Fourier matrix; whether a taper was used is not stated in the sources known to the author. It says nothing about what lies beneath any place.

Prediction: confirmed, 97%. The plan was not checked by an outside reader.

Usage: `tests_leak.py fetch`, `real` for each scene, `noise` seeds 0 to 4, `plant` seeds 0 to 9, `verdict`.

Files (SHA-256):

    19c25888315ef987f9cdc5338a9d10478fbd595289ed6eb7515235ff99144223  src/tests_leak.py
    0dc5b47857aabd0f6d548d9860dcef9e290d2045ba1dfa6001c44c611bfba9d6  src/explore_leak.py
    3b1a5dc6a81ad9a8967492062a2c768a993bcafa51bcf3a3b41655bfd648aa34  src/explore_glitch.py
    54fb7955a3a837dbd240b1abee72b71699c067ac70f01a2a5b0ef0d6a793cf20  src/tests_shafts.py
    5fe5c30863c8da46d67daf45395ee4314f318cc520f62eb41305f63d527e648c  src/pyramid_surface.py
    5822b10b4bdd2a47cc1741ea001b8245c4fe82075889e196c108fe6cc82ab8e4  src/tests_surface.py
    934d05c4a52a27938fb031fa4b66684967677c74c37061b60a2855f3405a3e39  src/fetch_surface.py
    5aa8a9ce8fc9d06cceb6a0b2958fc144d255bd2367eb637c0c098bee75aaaaeb  src/fetch_september.py
    8f45a04e439e3a1735379bdc4f0ef8c0e10e1b2cc7408a1d74c2d50a963f6464  src/test_n4_slices.py
    79b9b99afe51fbf53a44cc74f4187a3b5dace609f063fa9ade0c34dee3a17196  src/lookpair.py
    e48f99ef9eb1f6a847e582089f5966915a4c66763b50be2166271cca4e3200ee  docs/capella_spotlight_sicd_list_2026-12-23.json
