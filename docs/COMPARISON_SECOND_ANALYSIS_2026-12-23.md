# Two analyses of the same two scenes compared (Capella 2024-10-04, ICEYE 2025-06-02)

A second analyst ran an independent implementation of tests on both scenes on 22 December 2026, after writing its predictions down. Its results file (SHA-256 278bbe51...e6ee78) was opened on 23 December, after ours were committed (`RESULTS_NEW_SCENES_2026-12-22.md`). The checksum matches the one it announced beforehand.

**The two are not repeats of the same windows.** The second analysis used the centres of the supplied crops, which fall on the dark side of each pyramid; ours used the lit faces. Its test letters differ from ours. Both used our published statistic, so agreement supports the implementation and not the statistic.

| Question | This project | Second analysis |
|---|---|---|
| Fixed-pair excess at the pyramids | none in 12 windows (all 1.0 after Holm) | none in 2 primary windows (both 1.0) |
| Accumulated-pipeline excess at Khafre | none in 8 (smallest 0.13) | none in 2 (0.468; 0.192, Holm 0.77) |
| Peak of the accumulated pipeline | below two cells | 1.67 to 1.80 cells in 6 of 6 |
| More with a longer collect? | anomalies on Capella controls 4, 2, 1 of 39 for a quarter, half, whole | recovery of a planted motion falls with a longer collect: 0.0019, 0.0015, 0.0006 (Capella), 0.0047, 0.0030, 0.0012 (ICEYE), correlation tracker; the other tracker shows no such trend |
| Motion put into the real window before the looks | not usable (control could not fail) | almost nothing comes back: 0.0007 and 0.0030 of it |
| Motion of a single bright point, simulated | about 1 | 0.99 to 1.00 |
| Motion of plain speckle, simulated | about 0 | 0.00 |
| Same place in both sensors | none | not above two cells at Khafre |

**A shared oddity.** At Khafre on Capella the fixed-pair values are unusually *low* in both analyses: lower-tail ranks 0.020 and 0.004 at the dark side (second analysis) and 0.04 and 0.01 at the south face (ours). Neither plan asked about low values. A profile flatter than stationary speckle is not a sign of a shaft; it means that the model of motion-free ground does not fit that window well.

**Differences that remain.** The second analysis used 65,536 and we used 65,535 steps per turn for the ICEYE phase; it reports the same ranks for both. Its other checks of the decoding change individual ranks and no decision. ICEYE is void in ours because the two halves of its band do not line up, and conditional in the second.

**Together.** Two implementations, different windows, same answer: no excess, and a method that returns almost none of a motion that was really put into such ground. Neither can be read as proof that nothing is there.
