> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# The frozen scale factor brings 160–192 just inside 0.5%; the later control worsens but still passes

The outer-wave mass and normalization computed from the integrated scale factor pass the original joint gravity gate on both windows, gravity grids and source meshes. At 160–192 on primary p32, damping alone gives **0.53745%**, mass alone **0.47927%**, normalization alone **0.54864%**, and both **0.49519%**. The mass correction accounts for the crossing; normalization gives back part of the gain. At 416–448, the combined residual increases from **0.17414%** to **0.30262%**. The prescription therefore does not uniformly improve gravity agreement, even though it gives a closer scale history in both windows.

| Scored interval | Gravity grid | Damping alone | + mass only | + normalization only | + both |
|---|---|---:|---:|---:|---:|
| 160–192 | p16 | 0.53741% | 0.47923% | 0.54861% | **0.49516%** |
| 160–192 | p32 | 0.53745% | 0.47927% | 0.54864% | **0.49519%** |
| 416–448 | p16 | 0.17411% | 0.21827% | 0.20217% | **0.30261%** |
| 416–448 | p32 | 0.17414% | 0.21828% | 0.20219% | **0.30262%** |

Primary MTS mesh shown. The earlier combined p32 result lies **0.00481 percentage points below** the threshold; its carried ordinary-plus-numerical margin is 0.00000068 points. This qualifies as a pass on this saved history, not an uncertainty estimate for real data or a guarantee about a longer forecast. Interlaced results agree to the displayed precision. All cold arms are exactly unchanged (about 0.11720% earlier and 0.11784% later).

## What was predicted

With τ=η−η₀ and the already sealed ℋ(τ)=ℋ₀+A₀τ+Sτ²/2, integration from the original a₀ gives **a(τ)=a₀ exp(ℋ₀τ+A₀τ²/2+Sτ³/6)**. No new source values or fitted coefficients enter. The old comparison scale was a₀ exp(g₀τ); the implementation retained the small measured difference between its launch logarithmic slope g₀ and ℋ₀. On heavy primary p32, the two predicted endpoint scales are 0.0002248473291952 and 0.0002249820035895, respectively. The new RMS fractional scale errors are **1.13% and 1.21% of the damping-only scale errors** on the two scored intervals.

The mass arm replaces μ=m²a² in both outer equations and the explicit mass contribution μbf. The normalization arm replaces only the common a/r₀ multiplier in outer energy **and** current, with r₀ unchanged. The combined arm uses both replacements; qf, qₙ, metric, damping ℋ, microscopic stress, remaining stresses and gravity clock are identical across arms. These are outer-stress substitutions, not a new microscopic evolution. Scale paths were frozen first (receipt (not bundled here)); all stress predictions were then frozen separately (receipt (not bundled here)) before comparison with the saved histories.

## Cross-checks

The gravity calculation adds complex changes before taking the residual magnitude. The signed mass–normalization interaction on p32 is only 2.0e−9 and 5.3e−9 gravity points in the two intervals; the four residual magnitudes are not additive. On primary p32 the energy-only/current-only/combined-channel residuals under both replacements are 0.49505% / 0.42723% / 0.49519% earlier and 0.30256% / 0.20965% / 0.30262% later. A separate sequential integration of background and perturbation reproduces the stress correction to within 6.2e−16 gravity points; independent whole-source substitution agrees within 2.1e−8 points. Both original launches, zero entry increments, chronology of the two freezes, signed channel sums, force digests and all 144 decisions are recorded.

**Next:** retain the combined prescription, not the mass-only variant that scores best on the earlier window. Freeze its continuation from the original launches through 224 and 480 and score 192–224 and 448–480 separately against damping alone. This tests whether the narrow earlier pass and the worsening later residual persist without choosing a new normalization or refreshing the inputs.

[All scores and margins](evidence-001.zip) (archive member: `scores.csv`) · [scale accuracy](evidence-001.zip) (archive member: `scale-checks.csv`) · [interaction check](evidence-001.zip) (archive member: `interactions.csv`) · [verification](evidence-001.zip) (archive member: `verified.json`). Local replay, Python 3.13: `python -B scale.py scale`, `python -B scale.py predict`, `python -B scale.py score`, `python -B verify.py`.
