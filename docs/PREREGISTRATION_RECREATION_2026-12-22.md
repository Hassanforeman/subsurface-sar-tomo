# Rules for the recreation of the published pictures (test N), fixed before the search (22 December 2026)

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
