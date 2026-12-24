> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# A better energy forecast survives gravity averaging, but energy alone is not enough

Continuing the incoming drives reduced the **complex gravity prediction error relative to the saved wave** by 50.39% and 54.40% on the primary finer grid. The colder, no-heavy-wave control had exactly zero change. These are the same two internal windows, not two observations or independent mesh realizations.

| Window | Gravity step | Saved complete reference | Constant-drive energy substituted | Trend energy substituted |
|---|---|---:|---:|---:|
| 96→128 | p16 | 0.017485% | 28.32515% | 14.06285% |
| 96→128 | p32 | 0.017486% | 28.32496% | 14.06279% |
| 352→384 | p16 | 0.123524% | 67.80725% | 30.99719% |
| 352→384 | p32 | 0.123548% | 67.80686% | 30.99703% |

The table uses the absolute **total residual versus zero**, divided by the unchanged gravity normalization, not by the reference residual. The reference keeps the saved wave and surrounding matter; the last two columns substitute only energy and leave the other stresses identical. Reference passes 0.5% in both windows; neither partial replacement passes. The ordinary-response bounds are at most 0.0000034 percentage points for these MTS rows, too small to affect that distinction. The alternative source mesh gives the same decisions. Cold reference and both replacements coincide (about 0.0650% earlier and 0.0654% later).

**Where the correction goes.** The previous moving coefficient-endpoint test weights the wave energy by the *change* of the energy coefficient over the averaging window. Trend minus constant moves this one term by only 0.00001390 and 0.00001982 percentage points (primary p32). Its errors versus the saved term do shrink: 0.00001179→0.00000402 and 0.00002477→0.00000904 points. That near-null readout alone would miss the result in the full gravity equation.

In the full constraint, the historical averaged-rate term and the subtraction of the instantaneous potential and work carry different weights. In the earlier window their changes have magnitudes 0.733 and 33.843 points; their **signed sum** has magnitude 33.114. Later they are 1.078, 52.369 and 51.292 points. Thus the full shift retains about 97.8% and 97.9% of the instantaneous-part magnitude, not a cancellation to zero. Direction matters: the magnitude of the shift is not itself the reduction in residual. On p32 the complex errors relative to the reference are 28.316→14.049 and 67.837→30.932 points.

**Method and checks.** All forecasts were frozen before scoring. We reused the previous four-variable solver and its two drive histories, checking both endpoint vectors against their signed receipts. For x = normalized energy relative to entry, P=−c_E x/2 and W=−w_E x/2. The common prehistory cancels in differences. With phase θ, time t(θ), and L the left phase, the change on the new segment contributes

    G[x] = ∫dt (1/π) ∫_L^θ (P′/t′ + W) dθ̃ − [P(right)−P(left)] − ∫W dt .

The inner integrand is evaluated at θ̃; primes denote phase derivatives. The old endpoint channel instead uses −(c_E(θ̃)−c_E(right)) x(θ̃)/(2π) integrated over the segment. Two resolutions and integration by parts agreed to better than 4e-10 points on the forecasts. We reproduced the archived sixth-window independent gravity control within 1.4e-14 points. As a separate end-to-end check, we replaced just the energy channel in the entire saved source array and applied the original whole-history gravity routine. Its eight primary-mesh comparisons on both gravity steps agreed with the table within 0.0000086 points; no retuning. The partial substitutions are sensitivity tests, not conserved new preparations or refitted total gravity solutions.

**Next:** predict the wave current from the same prepared fields, not by solving for the current required to cancel the residual. Freeze its signed path before scoring. Keep the energy-only result as control, and compare current-only and joint energy-plus-current readouts with the same gravity norm, windows and 0.5% threshold. If the signed contributions do not compensate, retain that result. No new phase, coupling or amplitude is warranted here.

[Frozen forecasts](evidence-001.zip) (archive member: `forecasts.csv`) · [per-channel and total scores](evidence-001.zip) (archive member: `scores.csv`) · [independent full-source check](evidence-001.zip) (archive member: `whole-source-check.csv`) · maths-repo connection (not bundled here). Replay locally: `python -B gravity.py freeze`, then `python -B gravity.py score`, then `python -B crosscheck.py`.
