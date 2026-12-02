# Public comment posted on the Cosmic Tusk podcast — 2 Dec 2026, ~13:15 AEST

Video: "Rebuilt Pyramid Scans Find the Great Pyramid's Grand Gallery" (The Cosmic Summit; Trevor Grassi with
George Howard), youtube.com/watch?v=K3iR9V7Oyy4. Posted as @hassanforeman6119 at Hassan's instruction
("detailed reply ... our findings and issues with the claims, link to our paper"). ~4,200 characters.
Comment link: youtube.com/watch?v=K3iR9V7Oyy4&lc=UgwerIspcitGrG0mAK54AaABAg
Contains a GitHub URL, so YouTube may hold it for the channel's approval; if it never appears publicly,
repost without the URL.

Sources for each item (not in the posted text):
1 Test P overlap/autocorrelation (RESULTS_FAKE_TARGETS_2026-11-12). 2 Test P: 0/315, fakes 4.5-24%
(runs/test_p_02-07.json, test_p_03-08.json). 3 transcript ~15:00 (WhatsApp); EXPLORATION_LOOKALIKE_2026-11-12.
4 ANALYSIS_ARF_RELEASED_DATA_2026-11-12 sec 1, 4. 5 same, sec 1-2 (max 0.0041; white-noise 99th pct 0.0037).
6 ANALYSIS_ARF_MODELS_2_3_2026-11-13 sec 2-3 (17% / 41%; brightest ~60 m). 7 X13/X33 (STATE).
8 physics: X-band skin depth in seawater ~mm. Repeat pass (Test R) deliberately left out (caveats).

---
Trevor and George, thanks for the detailed walkthrough. I'm an independent researcher. I rebuilt this method and tested it, and everything I did is public: code, scene list and a preprint (DOI 10.5281/zenodo.24062309, under review; code at github.com/Hassanforeman/subsurface-sar-tomo). Here's where the claims in this episode don't hold up against the data.

1. "The noise changes from pair to pair, so more pairs = cleaner image" (8:03, 38:05). That's only true if the noise in each pair is independent. These thousands of pairs are cut from heavily overlapping slices of the same recording, so they share most of their noise. Averaging copies of the same noise doesn't remove it. I measured that overlap in real Umbra data over Giza.

2. "If it's not real, you're accusing him of faking data" (42:20). There's a third option, and it's the one the tests point to: the method turns noise into chamber-like patches. I rebuilt Manu's pipeline from his public posts, wrote the rules down before running it, and tested the Osiris Shaft line against 200 invented "shafts". The real shaft's three known levels did not light up together in any of 315 tunings. Between 5% and 24% of the invented shafts did. Bare desert and pure random noise produced the same kind of pictures. Nobody has to cheat for this to happen.

3. "Manu found the same exact chambers" (42:41). Manu tuned his method over months, against Filippo's published images of the same targets. Matching an image you were aiming for isn't independent confirmation. You also mention that Manu, Filippo and you now share a WhatsApp group. Whatever was blind about it is over.

4. The fourth Osiris chamber: "that's what a chamber looks like in this image, so it's a chamber" (40:18). That's circular. In my tests, invented shafts produce that same look. Scan 3's own caption says the chamber outlines were "not fitted to this heat map". Its color scale tops out at an adjusted R-squared of about 0.009, meaning under 1% of the data explained.

5. Western Cemetery, "10 times deeper in one night" (58:09). The largest value in the released 3D model is 0.0041. Random noise run through the same settings scores the same. Three of the eight lines are empty. Below 5 m there's nothing to check against, so "deeper" can't be confirmed.

6. Great Pyramid. You say the overlay is "within the range of my photoshopping skills" (1:04:44). The released model's own note says its depth direction "does not validate the physical depth direction or identify chambers." I measured the model: about 1 in 6 same-size boxes elsewhere in the pyramid is as bright as the Queen's Chamber box, and 4 in 10 are as bright as the King's. The brightest cell is about 60 m above the pavement, not at either chamber.

7. The "negative control" (1:07:35). The empty scan is the same line, with the same chamber in it, recorded a few years later from a different angle. One recording shows it and the other doesn't. That's a failure to repeat, not a negative control. A negative control is ground known to be empty, run through the recording that does show patches.

8. The Titanic (30:16). Radar at these wavelengths is absorbed within millimeters of seawater. It can't reach a wreck 3.8 km down by any method. "It detects boundaries between densities" also contradicts the seismic-vibration explanation given earlier.

9. Reproducibility. There's still no public code, no scene IDs and no paper. Until there are, nobody outside can re-run any of this.

Where I agree with you both (1:15:48): testing on known structures beats comparing to GPR. So here's a concrete offer. Scan a surveyed mine or tunnel system, with the targets written down before anyone looks. Add a known-empty site and a pure-noise run through the same settings, do a second pass, and publish whatever comes out. I'll send my 200-target list to Manu, Filippo or any university that wants it. If the real shaft beats the fakes, that's evidence, and I'll say so publicly. If Filippo's code is released, I'll run it and publish either way.

Limits of my own work: my pipeline is a reconstruction from Manu's descriptions, not his code, and I've never been given his data. I'd welcome the chance to be proven wrong on the real thing.
---
