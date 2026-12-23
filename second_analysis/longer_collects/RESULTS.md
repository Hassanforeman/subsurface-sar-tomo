# Independent results • AA–AF • 22 December 2026

**No primary upper-tail rejection. The real-window injection controls also recovered almost none of the known signal at the primary pair separation. This is a sensitivity-limited result.** It does not establish that structures are absent, that there is no surface vibration or that the images are statistically identical to stationary speckle.

The predictions were frozen in a local Git commit before outcome computation. These are two candidate acquisitions new to this analysis. Prior exposure by others is unknown. No external registration. No other analyst's results on these windows were used. Read the limitations before citing the figures.

## AA • primary Khafre windows

| Acquisition | S rank | S Holm | U stack rank | U patch rank | U combined | U Holm |
|---|---:|---:|---:|---:|---:|---:|
| Capella | .468 | 1 | .984 | 1 | 1 | 1 |
| ICEYE (conditional decoding) | .192 | .768 | .392 | .940 | .784 | 1 |

The zero-of-four prediction held. Conditional Monte Carlo upper-tail ranks use 249 surrogate scenes per sensor and a minimum of .004. U searches both frequency signs for peaks but its excess test is upper-tailed. U stack/patch values were 78.16/177.31 and 109.91/204.49 respectively. The Capella observation is unusually LOW. Descriptive reverse-tail ranks are .020 and .004, the latter at the simulation floor. This was not the prespecified direction. Neither pooling nor a claim of equivalence is warranted.

| Neighbourhood | Capella S11 | ICEYE S11 | Capella U | ICEYE U | Capella U centre rank* | ICEYE U centre rank* |
|---|---:|---:|---:|---:|---:|---:|
| Khafre | 1.692 | 1.766 | .910 | .910 | 5 | 1 |
| Khufu | 1.674 | 1.674 | .856 | .963 | 2 | 3 |
| Menkaure | 1.711 | 1.803 | .803 | .910 | 5 | 5 |

Peaks are in Fourier cells. *Rank 1 means the central U stack exceeded all four same-window corner scores. All six S11 peaks were within .25 cell of 1.705 and both Khafre U peaks below two cells, as forecast.

## AB • time restriction proxy

For the 1 Hz, four-pixel perturbation in the primary fixed pair, median paired RMS divided by four, full → half → quarter aperture, was .000645 → .001498 → .001943 for Capella and .001247 → .002980 → .004739 for ICEYE using NCC. The quarter-over-full prediction held for NCC, the U tracker. Phase correlation went the other way on both (.000713 → .000658 and .001100 → .001037). The protocol did not separately name the tracker for the prediction, so it is not a universal pass. These tiny changes in output need not represent the true waveform. This comparison changes bandwidth and resolution, and assumes linear time mapping. It cannot isolate a dwell-time effect.

## AC and AD • site specificity

S11 peak differences were .074, .000 and .092 cells, all within .25. S identity assignment mean correlation .93294 ranked fifth among six assignments (best .96502). Both S predictions held. U identity ranked FIRST (.99336, next .99164), a descriptive counterpoint. All six assignment averages were above .987. Three spatially related windows cannot support an independent-site significance claim. AD prediction held. ICEYE Khafre alone beat its four corners. Capella Khafre was last. These corners are local comparators, not verified empty or terrain-matched controls.

## AE • recovery

Median of condition medians, entries are Capella / ICEYE. NCC means normalised cross-correlation. PC means whitened phase correlation.

| Input | Adjacent NCC | Pair .05 NCC | Adjacent PC | Pair .05 PC |
|---|---:|---:|---:|---:|
| Isolated simulated point | 1.014 / 1.012 | .996 / .990 | .781 / −.406 | .076 / .028 |
| Two points plus weak clutter | 1.011 / 1.007 | .989 / .983 | .545 / .509 | .177 / .204 |
| Homogeneous speckle | −.003 / −.012 | −.004 / −.003 | approximately 0 / 0 | approximately 0 / 0 |
| Real Khafre window with injection | .00400 / .00328 | .00066 / .00301 | .00024 / .00001 | .00031 / .00135 |

All named AE directional predictions held. The real-window advantage is extremely small. Paired still-subtracted NCC gains at .05 were .00070 / .00113. Strong recovery on simulated points therefore does not validate sensitivity on the real target windows. At .20, outside the forecast, simulated homogeneous NCC gains were .612 / .274 with only 20 seeds per condition. Do not generalise a no-response result to that bank. PC can select wrong peaks. No claims of confidence or detection from gain alone.

## AF • fixed, assumed scale

At λs = 0.48 m the nominal conversion is 1.018 / 1.564 metres per U cell. Khafre global peaks label .926 / 1.423 m. The strongest guarded bin was the very first permitted bin, 2.033 cells, in all six windows, labelling 2.069 / 3.180 m. The prespecified conjunction failed to appear, as predicted. These are illustrative rescalings of frequencies. There is no measured wavelength or validated physical depth, and the two global peaks are below the guard. AF reuses AA and is not independent evidence.

## Implementation checks and limitations

* The fixed windows use the supplied projected centres without outcome-based repositioning. Both footprints contain all three site coordinates. Windows are not verified individual scattering centres and span different physical areas. Terrain height, projection, layover and differing HH/VV polarisations limit direct comparisons. No independently surveyed depth targets were used.
* Capella used signed I + iQ. ICEYE assumed linear amplitude proportional to band 1 raised to 4 (metadata power exponent .25), and phase 2π times band 2 divided by 65536. Exact encoding has not been independently established. An arbitrary constant phase offset cancels. A 65535 divisor gave the same ranks. Using amplitude power 2 instead changed S to .812 and U combined to 1, with S11 1.692 and U .856. All ICEYE conclusions are conditional. These checks do not validate phase sign or the physical time mapping.
* After the independent run, comparison with supplied v6.4 routines showed differences at some half-bin boundaries when computing S windows by linspace rather than repeated fractional spacing. With reference rounding the observed S statistics agree within 6e−14 and S ranks become .432 / .512. The primary decision is unchanged. Original U values agreed with double-precision reference to within .003 in absolute statistic units. See check.txt and roundcheck.txt. Do not compare exact ranks without aligning the band edges, seeds, simulation count, precision and random stream.
* The checks of decoder and rounding are post hoc and retained separately. No prospective result was replaced. No new tests of the original author's undisclosed processing were possible. The correct comparison is between documented reconstructions.
