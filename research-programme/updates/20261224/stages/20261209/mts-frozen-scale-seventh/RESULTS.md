> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# The previous pass does not persist on the next two intervals

The locked combined prescription **misses the 0.5% joint gravity tolerance on both new intervals**, on both gravity grids and MTS source meshes. There was no refit or restart. This is a continuation of the same saved simulation launches, not a new observational dataset.

| Interval (launch) | Grid | MTS damping alone | MTS combined scale + damping | Cold, either arm |
|---|---|---:|---:|---:|
| 192–224 (96) | p16 | 0.74523% | 0.72858% | 0.13457% |
| 192–224 (96) | p32 | 0.74523% | 0.72860% | 0.13457% |
| 448–480 (352) | p16 | 0.31624% | 0.59967% | 0.13531% |
| 448–480 (352) | p32 | 0.31615% | 0.59953% | 0.13531% |

Primary mesh shown. Each percentage uses that interval's original integrated heavy ruler. The combined p32 misses exceed the gate by 0.22860 and 0.09953 percentage points; the respective total allowances are about 0.00000105 and 0.00002074 points. The cold baseline changes by exactly zero between arms. The old combined p32 results of 0.49519% and 0.30262% still replay; the finding is about extending the prediction, not invalidating those scores.

## Why the two misses are different

- **192–224:** before any forecast stress is substituted, the saved MTS reference already has a joint residual of 0.66985% on p32. Damping alone gives 0.74523%, and the combined model slightly improves that to 0.72860%. Even the current-only substitution gives 0.66952% versus a signed current correction of magnitude just 0.00072 points. The earlier miss cannot be attributed solely to the integrated scale. The reference residual is not a lower bound: forecast contributions are complex and can reinforce or offset it.
- **448–480:** the saved MTS reference is within tolerance (0.41620% on p32) and damping alone passes (0.31615%). Here the combined prescription changes the verdict. With only its energy substituted the residual is 0.59923%; with only its current substituted it is 0.41641%. The failure is already present in the energy substitution.
- **Scale accuracy:** relative to the saved background on the new intervals, the integrated scale's RMS fractional errors are 3.48e-10 and 3.97e-10 on primary p32, versus 2.81e-8 and 2.64e-8 for damping alone. A much better scale history does not in itself ensure a better gravity score with the other stress histories held fixed.

## Verification and scope

The frozen launch coefficients were reused verbatim and the first 769 scale samples reproduced exactly. The projected forces and microscopic energy/current were continued from the original incoming knots; neither arm received refreshed qₙ or targets. Each arm keeps gravity memory from launch and uses the same microscopic path. The scale seal preceded the full prediction seal; no new interval was scored before all twelve forecast packets were frozen. The prior stress/force prefixes agree within 4.9e-13 of their previously saved variations. The signed third-interval scores agree within 4.1e-9 gravity points. Independent whole-source substitutions differ by at most 5.2e-8 points. A separate sequential integration of the background and normal response confirms the coupled forecast increments against the original 1e-7-point check. No tolerance, existing checkpoint or public repository was changed by the calculation.

**Next test, without extending again:** at 192–224, separate the archived nominal residual into ordinary-matter and gravity contributions and check both constraint routes before diagnosing a wave correction. At 448–480, use the frozen histories to separate the mass-induced field response from explicit stress normalization in the energy readout. Keep the combined prediction recorded as tested; do not select the damping-only arm after seeing the outcome.

[Protocol](PROTOCOL.md) · [scale agreement](evidence-001.zip) (archive member: `scale-agreement.csv`) · frozen forecasts (not bundled here) · [new and replay scores](evidence-001.zip) (archive member: `scores.csv`) · [verification](evidence-001.zip) (archive member: `verified.json`). Local replay with Python 3.13: `python -B -c "import seventh; seventh.scales(); seventh.predict()"`, then `python -B score.py` and `python -B verify.py`.
