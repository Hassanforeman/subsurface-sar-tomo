# New scenes (Capella 2024-10-04, ICEYE 2025-06-02): results under the locked plan
Plan: `PREREGISTRATION_NEW_SCENES_2026-12-22.md`, stamped before the run. Outputs: `runs/new/`.

**Status: not confirmatory. Three of the plan's own checks failed.**
1. *Step 0.* The two halves of the ICEYE band disagree by a median of 5.6 pixels (limit 0.5). The ICEYE scene is void.
2. *Section 9, false alarms.* On 100 speckle images p was at or below 0.05 in 3% (stacked) and 9% (patches), and in 11% for one or the other. Read as written ("either statistic"), 11% is above the limit of 10% and voids the run. The rule was badly drawn: with two correct statistics at 5% each, a value near 10% is expected, so it would fail about as often as not. It is applied all the same.
3. *Test AG.* The motion control scores 40 of 40 at every amplitude, and also 40 of 40 with no motion. The planted peaks (2.1 to 2.4 cells) lie next to the cut-off at 2 cells, where the profile without motion always peaks. The control cannot tell motion from none. By the plan every window is uninformative and supports no null.

**What the tests gave, for the record.**
- *AA.* No excess in any of 12 windows. Smallest window p 0.10 (Capella, Khafre west); all are 1.0 after Holm.
- *AB.* The excess of v6.6 at Khafre does not recur: eight values from 0.13 to 0.98. Elsewhere the smallest is 0.024 (Khufu west, 0.38 after correction).
- *AC.* No target is above all 39 controls. Nearest: Khafre west on Capella, with one control as high.
- *AD.* Longer collects did not give more anomalies. Capella, stacked, at a quarter, half and the whole: 4, 2 and 1 of 39 controls; patches 2, 2, 3. ICEYE 2, 2, 2 and 2, 1, 0. No slope rises (p 0.60 to 0.999 for controls, 0.13 to 0.98 for targets against controls).
- *AE.* Of 42 places, four stand out on Capella and two on ICEYE, none on both. Between the halves of each collect, none stands out twice.
- *AF.* Not needed, as there was no excess.

**Reading.** Nothing here supports a signal at the pyramids, and nothing here can be used to rule one out. The Capella scene of 16 September 2024 remains unopened. A repeat needs a dated amendment with a sound false-alarm rule and a control that can fail.
