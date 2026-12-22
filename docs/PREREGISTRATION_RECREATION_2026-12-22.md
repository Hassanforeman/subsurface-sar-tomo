# Rules for the recreation of the published pictures (test N), fixed before the search (22 December 2026)

**Erratum (23 December 2026):** `dense_shifts` in `src/test_n4_slices.py` computes an unnormalised local covariance, not the normalised correlation stated here and in its docstring. All comparisons within this test used the same tracker. The code is left as it was, because later plans quote its checksum.

**Question.** Can heat maps like the published ones be produced by the published kind of processing from inputs that contain no structure and no motion, and how much selection does it take?

**What a success would and would not show.** It would show that such a picture, by itself, is not evidence of a structure. It would not show how the published pictures were made. The published settings are not disclosed, and nothing here is a statement about the authors' intentions. Every step below is marked *stated* (in the paper, the patent, the slides or recorded talks) or *assumed*.

**Targets.** Five heat maps of the 2026 presentation: side, face, body and front view of the "second Sphinx" (slides 29, 34, 60, 61) and the vertical section beside the Great Sphinx (slide 7, panel d). The colour scale is inverted to numbers from 0 to 1 and reduced to 64 x 96 cells.

**Inputs.** (a) Synthetic speckle with no scene. (b) Bare desert south of the pyramids in the Umbra scene of 2023-02-07 (region P2 of the cemetery test), with no monument.

**Processing.** Master and slave bands half the Doppler band wide, moved together (*stated*); complex shifts by sub-pixel registration (*stated*); a Fourier transform in depth (*stated*); modulus (*stated*); jet colours (*seen*); a line of overlapping windows across the image (*assumed*); smoothing and clipping of the colour scale (*assumed, from the look of the maps*).

**What the analyst may choose** (*tuning is stated in talks; the list is assumed*): line position; number of steps 32, 64 or 128; band separation 0.05, 0.1 or 0.2; tracker; stride 1, 2 or 4 pixels; detrend 0, 1 or 2; the part of the depth axis shown; modulus, power or logarithm; levelling by row; smoothing; left-right and up-down flip; the part of the line shown.

**Score.** Pearson correlation r between candidate and target, both on 64 x 96 cells. Nothing else enters the selection.

**Results to be reported.**
1. *How r grows with the number of tries:* the median best r among 1, 10, 100, 1,000, 10,000 and all candidates.
2. *Are the published maps special?* 100 held-out maps from the same processing of fresh noise are used as targets in the same search. They are the first 100 drawn whose correlation lengths across and in depth lie inside the range of the five published maps, widened by a quarter; nobody looks at them first. (Finer-grained maps would be harder to match and would flatter the comparison.) If the best r of a published map lies inside the range of the held-out maps, noise matches it as well as it matches other noise. If it lies below the 5% point, the published map contains something this noise lacks, and that is reported.
3. *Will the search find anything?* Three shapes that are certainly not under Giza (a question mark, a key, a teapot) are searched for in the same way.
4. The best candidate for each target is shown whatever its quality, beside the median candidate.

**Joined slices** (*stated: the slides describe several views registered and fused*). A second search, reported separately, forms every candidate from four parallel lines 8 pixels apart, processed alike and combined by their mean or their maximum. About 25,000 candidates.

**Illustrations.** The later steps of the presentation (hand-placed tags; a three-dimensional model; shafts and cubes) are illustrated from noise with models drawn for this paper, and labelled as illustrations.

**Two versions.** A second analyst builds its own version from the same targets and score without seeing this one. A referee who does not know which is which ranks them.

*Size.* About 250,000 candidates from noise and 50,000 from desert. The two are reported separately.

*Development.* The code was tried on seeds that the search does not use. 840 maps were looked at; none was scored against a target.

## Addendum: shape and texture together (test N3), fixed before its search
**Why.** An interim look at the first search (86,400 candidates) showed best matches with r of 0.66 to 0.77 that are smoother than the published maps: correlation alone rewards broad blobs. 3,264 further development maps showed that two more display choices give the published streaks: turning the map on its side (depth across, position down; the published maps carry no axes) and smoothing with separate horizontal and vertical boxes.

**Processing.** As above, with these two choices added (*assumed*). Maps of 128 x 192 cells.

**Texture distance.** Root-mean-square difference of twelve numbers, each divided by its spread over the development maps: the lags at which the autocorrelation falls below 0.5 and 0.2 in both directions, four quantiles of the values (0.25, 0.5, 0.75, 0.9; weight 3), and the size of the gradients in both directions at two scales. The development spreads are stored with the results.

**Rule.** Only candidates within 0.75 of a target in texture count for that target. Among them the one with the highest r (64 x 96 cells) wins. About 150,000 candidates from synthetic speckle and 50,000 from bare desert, reported separately.

**Fair comparison.** 100 held-out noise maps from the same processing, each within 0.75 in texture of at least one published map, are searched for in the same way with their own texture. Result 2 above is evaluated on them.

**Line-up.** For each of the four "second Sphinx" maps, the five held-out maps closest to it in texture are set beside it in random order. A reader who has not seen the published maps should be able to pick out the published one if it differs from noise. The line-up is given to at least one judge who is told only that one map in each row may come from a different source.

## Second addendum: many slices, several angles, no smoothing (test N4), fixed before its search
**Why.** The maps of tests N and N3 come from one line, or four joined, and need an added smoothing step. The published maps have a different grain: broad patches crossed by thin threads along both axes. In talks both analysts describe many more slices than we used (*stated*: dozens to hundreds of sub-aperture pairs; many sections side by side; cuts at right angles, turned and shifted; level cuts; layers laid over each other). Development maps showed that this grain appears by itself, without any smoothing, when a large tracking window is slid one pixel at a time over the image. Tests N and N3 were stopped for this reason, N after three of its speckle blocks (no joined slices, no desert) and N3 before any search block was saved. What N had produced is kept and will be reported as incomplete.

**Processing.** 295 overlapping pairs of half-band looks (*stated number, by Seyfzadeh*). The shift between the two looks of a pair is measured at every pixel by normalised correlation over a box window (*assumed*), giving a block of 448 x 512 positions x 295 looks. A Fourier transform along the looks gives a block in depth, 0.5 to 16.5 cycles over the aperture; its modulus is shown (*stated*). A picture is one cut through the block: a level cut (1, 3, 9 or 17 depths laid over each other) or an upright cut (1, 3, 9 or 17 parallel lines 4 pixels apart, at any angle).

**What may be chosen** (*assumed list*): window 48, 64 or 96 pixels in each direction; separation 0.0226, 0.05, 0.1 or 0.2 of the band; detrend 0, 1 or 2; azimuth, range or complex shift; place, size and angle of the cut; depth or depth range; mean or maximum over the stack; levelling by row; power 0.5, 1 or 2 of the modulus; colour limits; quarter turn and flips. **No smoothing step.**

**Score and rule.** As in N3, with the stricter texture limit 0.6. 400 blocks from synthetic speckle and 200 from bare desert, 300 cuts each, reported separately.

**Fair comparison and line-up.** As in N3, with 100 fresh held-out maps from this processing (at most two from one block).

*Development.* About 1,300 maps on seeds the search does not use; texture was measured, correlation with a target was not.

## Third addendum: known against unknown places (test N5), fixed before any real scene is scored
**Why.** In a public talk M. Seyfzadeh describes calibrating depth on known shafts (Campbell's Tomb, a shaft beside Khufu) before going to the Osiris Shaft (*stated*). If the processing sees shafts, settings calibrated on one known shaft should do better at a second known shaft than settings calibrated at a place with no known shaft.

**Places.** Osiris Shaft: coordinates of test P; levels 10, 22 and 33 m. Campbell's Tomb (LG 84): 29 58 31 N, 31 08 11 E, rounded to a second (about 15 m); the Harvard Giza archive places it on the north side of Khafre's causeway, north-west of the Sphinx. One level at 16.3 m, the historical depth of the central shaft. The best value within 20 m counts at Campbell and within 10 m at Osiris; the same distances apply at unknown places. Unknown places lie on a 16-pixel grid in the same crop, more than 40 m from both shafts, always in pairs with the same separation as the two shafts. Some unknown places hold smaller tombs, so "unknown" does not mean "empty".

**Processing.** As in N4 on 768 x 768 crops of the Umbra scenes of 2023-02-07 and 2023-03-08. 72 settings (window 48, 64, 96; separation 0.0226, 0.05, 0.1, 0.2; detrend 1, 2; azimuth, range, complex) x 25 depth scales (0.06 to 0.5 cycles per metre). At each depth the modulus is replaced by its rank over the image (0 to 1); the score of a place is the mean rank over the shaft's levels.

**Three questions, each answered by the share p of places or pairs that do at least as well as the known ones.**
1. *Calibration:* is the best score at Campbell's Tomb higher than the best score at unknown places?
2. *Transfer (primary):* with the setting that is best at Campbell's Tomb, how does Osiris rank among unknown places?
3. *Agreement:* over the 1,800 settings, do the scores at the two known shafts rise and fall together more than at unknown pairs?

The primary result per scene is question 2; two scenes, Holm-corrected, threshold 0.05. Questions 1 and 3 are descriptive.

**Controls.** Three noise images with the same geometry per scene (negative). One noise image per scene with an oscillation of 0.05 pixel planted at the levels of both shafts, at 0.2 cycles per metre, within 8 m (positive). If question 2 does not find the planted case (p <= 0.05), a null result says nothing, and that is reported.

*Development.* One noise image with and without the planted oscillation (seed 900).
On the development image the planted case gave p = 0.001 for question 2 and the plain case 0.81. In both, the best score at Campbell's Tomb and at the median unknown place was 1.0 of 1.0, so question 1 cannot separate them.

## Fourth addendum: open water (test N6), fixed before its search
**Why.** A tomogram-like picture has also been presented for the wreck of the *Titanic*, below about 3,800 m of sea (paper, section 7.3). Water is a natural control. Its surface does not keep its shape during a collect of tens of seconds, so no fixed scatterer is there to carry a vibration of the bed. If the processing gives the same kind of picture over open water as over speckle and desert, such a picture does not depend on anything fixed below.

**Input.** The river Nile in the Capella scene of central Cairo (2024-11-23): one crop of 1,024 x 2,048 pixels chosen on brightness alone, clear of banks, bridges and bright objects. River water is not the sea and is 1 to 2 orders of magnitude darker than the city, so receiver noise may be a large part of the signal; the brightness is reported.

**Processing, score and rule.** Exactly as test N4. 100 blocks, 300 cuts each. Compared with the first 100 speckle blocks and the first 100 desert blocks of N4 (equal budgets): share of cuts within the grain limit, and best r for each published map.

**Reading.** If water does as well as speckle and desert (best r within 0.10 for at least four of five maps, grain share within a factor of two), the picture is reproduced over water. No statement is made about how the *Titanic* picture was made.
