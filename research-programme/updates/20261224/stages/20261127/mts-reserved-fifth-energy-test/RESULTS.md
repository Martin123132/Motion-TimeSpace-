# Unsealing the two fifth-interval wave-energy forecasts

**The frozen field forecast beat both controls in each reserved interval.** It predicted the change in the correct direction in the complex plane. Most of its remaining error is an overestimate of the size of the change, not a phase error. These are two prospective scores relative to the preceding checkpoint, inside existing simulation histories; the meshes and gravity steps are repeatability tests, not additional independent physical trials.

| Reserved window | Field error p16 / p32 | Past-slope error p16 / p32 | Constant energy | Field magnitude bias / phase error (p32) |
|---|---:|---:|---:|---:|
| Earlier fifth, 128→160 | 2.61013% / 2.61012% | 20.15614% / 20.15619% | 100% | +2.580% / +0.225° |
| Later fifth, 384→416 | 5.33321% / 5.33320% | 19.58013% / 19.58019% | 100% | +5.328% / +0.133° |

Primary mesh shown; the interlaced mesh gives the same ranking and the same rounded errors. Error is 100 times the magnitude of the **complex difference**, divided by the magnitude of the saved change. Compared with extending the incoming slope, the field forecast reduces error by **87.05%** earlier and **72.76%** later. The larger overshoot is in the later interval; two windows alone do not establish a general amplitude bias, and no bias correction was fitted.

**What was actually predicted?** In units of 10⁻¹² of the normalized energy, in the saved Fourier convention:

| Primary p32 | Frozen (real, imaginary) | Saved (real, imaginary) |
|---|---:|---:|
| Earlier | (+1.16848, −2.20131) | (+1.13067, −2.15041) |
| Later | (−1.12007, +2.38340) | (−1.05814, +2.26531) |

Both endpoints were on the original grid. The direct field-state expression, (v n + (a m)² b f + 3 v² Φ + qE) a/r₀, and the stored-history energy readout agree at the level required by the independent numerical check. Neither route re-evolves the wave. For cold there is no heavy wave: all three raw changes and their absolute errors are zero by construction, so no relative percentage or skill gain is assigned. **The 0.5% test is for a complete gravity residual. This is a raw wave-energy test; no new fifth-interval gravity verdict was computed.**

**Provenance.** Both signed field vectors and the backward-slope forecasts were frozen before this stage. Persistence is exactly zero change. The registered scorer completed the signed comparisons but its initial file-integrity check lacked four cold clock files (the previous forecast supplied the exact cold null without reading those clocks). The immediately preceding neighbour checkpoint already sealed both cold drive files and both cold particular histories. The final verifier checks those four against that older receipt and every other used input against the original forecast receipt; no prediction, parameter, target, score or tolerance was changed. Replaying the scorer reproduced the saved score files byte for byte.

**Next:** for a test facing observations, propagate joint parameter uncertainty from the existing training data into the already-frozen Stage48 redshift-drift curve and an equivalently calibrated flat ΛCDM curve. Find out whether the difference is wider than the allowed prediction ranges before treating it as an observational discriminator. The fifth-interval result motivates further wave tests but does not establish that redshift-drift prediction.

Files: `locked-inputs.csv` (exact forecast and controls); `endpoint-checks.csv` (both saved readouts); `scores.csv` (36 signed comparisons); `comparison.csv` (paired outcomes); `seal.json` (integrity). Reproduction from this directory: `python -B unseal.py lock`, then `python -B verify.py`. Both are read-only with respect to the existing research stages.
