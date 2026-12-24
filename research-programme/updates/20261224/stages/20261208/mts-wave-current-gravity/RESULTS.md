> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# The predicted wave current opposes the energy error, but by different amounts

Both complete complex histories were frozen before checking the saved current. The current was not obtained by solving for a cancellation. The trend predicts an opposing current contribution in both fourth windows. Earlier it overshoots and the joint total is slightly worse than energy alone; later it reduces the total by almost two thirds. None of the heavy substitutions reaches the existing 0.5% tolerance.

| Window | Gravity step | Drive rule | Energy alone | Current alone | Both | Complete saved reference |
|---|---|---|---:|---:|---:|---:|
| 96–128 | p16 | Incoming trend | 14.06285% | 27.36430% | 14.47930% | 0.017485% |
| 96–128 | p32 | Incoming trend | 14.06279% | 27.36413% | 14.47922% | 0.017486% |
| 352–384 | p16 | Incoming trend | 30.99719% | 29.64203% | 11.25945% | 0.123524% |
| 352–384 | p32 | Incoming trend | 30.99703% | 29.64186% | 11.25941% | 0.123548% |
| 96–128 | p16 / p32 | Constant | 28.325 / 28.325% | 208.356 / 208.355% | 198.403 / 198.402% | same |
| 352–384 | p16 / p32 | Constant | 67.807 / 67.807% | 208.169 / 208.168% | 249.782 / 249.781% | same |

Primary source sampling shown; the interlaced sampling gives the same decisions. Each number is the magnitude of a signed total gravity residual on the original common normalization, not a percentage of the tiny saved residual. Under a single substitution the other channel still uses its saved history. Under the joint substitution the two **complex errors** add; residual magnitudes do not. The four cold window/step controls have no heavy field or microscopic wave current, so both rules leave their saved gravity totals unchanged (about 0.0650% and 0.0654%). Ordinary matter, shear, geometry, other stresses and all resolutions remain as before.

## Derivation and scope

In the saved scalar Fourier convention let K=k², μ=(am)², b the background field, v its conformal-time derivative, f the perturbation and n its canonical normal variable. The longitudinal momentum from the outer canonical stress is K v f; its microscopic pair contribution is qJ=−D(n₁,f₁) with the retained divergence-product operator. Thus j=(a/r₀)(K v f+qJ). The gravity source vector receives (−e/2,+j), not (−e/2,−j/2). The momentum coefficient in the potential is −3H/(2dK), and the work coefficient includes the additional −r/(2K).

Writing A=a′/a, the retained field equations give

    j′ = A j + (a/r₀){ K[(−2Hv−μb)f + v(n+v(Ψ+3Φ)+qf)] + qJ′ }.

The four fields and scale factor come from the same already tested passive trajectories as the energy. The left pair value and its rate Jd come from the saved microscopic contractions. The flat rule holds Jd constant; the trend rule adds the backward one-native-spacing slope times elapsed time. Integrating gives qJ=qJ_left+Jd_left Δt+½ slope Δt². This last continuation of the microscopic production rate is the forecast approximation; the field identity does not prove it exact. Inherited prepared left interpolants are unchanged; this is not an observational holdout. No gravity target supplies an input to current.

## What the signed errors show

On p32, expressing current error in units of complex energy error gives −1.867−0.560i earlier and −0.895−0.344i later. Earlier the opposing parallel component is too large; later it nearly cancels the parallel component but leaves a perpendicular mismatch. The nominal current-change errors against the saved end-to-end current changes are 1.85% and 2.01% respectively. These are distinct from the gravity residuals.

A **post-score attribution**, not a refit: split the gravity error of the trend current into the sourced pair term and the outer K v f term. On primary p32 their respective magnitudes are 27.3912 vs 0.0129 gravity percentage points earlier, and 29.6845 vs 0.0217 later. Their signed sums reproduce the scored current errors (27.3806 and 29.6638 points). The error is overwhelmingly in the microscopic-current contribution under this preparation/continuation; this does not by itself identify which part of that contribution is wrong.

## Verification and next test

The direct current path and integration of its independent product-rule derivative agree within 3.0e-15 of its within-window variation. Signed energy gravity predictions replay the old forecasts within 2.4e-10 points. All 48 heavy substitutions (two windows, steps, meshes and rules, three channel combinations) were separately inserted into the full saved source and evaluated with the original whole-history gravity solver: the largest discrepancy was 0.000029 points. The cold substitutions are exact nulls. No background, photon or gravity feedback simulation was restarted.

**Next:** use the microscopic momentum equation (pressure, shear and driving work) to predict how qJ′ varies from the prepared left state instead of extrapolating the last rate slope. Freeze those contributions before looking at the later current. Keep the energy and outer-field current fixed and rerun the same signed comparisons; do not select the source or its normalization to cancel the gravity error.

[Protocol](PROTOCOL.md) · [signed paths](evidence-001.zip) (archive member: `signed-paths.csv`) · freeze (not bundled here) · [all gravity comparisons](evidence-001.zip) (archive member: `scores.csv`) · [current-error split](evidence-001.zip) (archive member: `current-error-split.csv`). Replay: `python -B current_transfer.py freeze`, `python -B current_transfer.py score`, then `python -B attribute_current.py`.
