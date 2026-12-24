> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# Microscopic energy improves the fourth-window gravity forecast with current held fixed

The microscopic energy forecast is no longer the main discrepancy in either window. Using the same microscopic fields that predicted current reduced the joint gravity residual by about 68% earlier and 60% later. Both improvements survive the change of gravity step and source sampling. Neither joint result passes the unchanged 0.5% criterion. The remaining energy error is dominated by the unchanged outer wave.

| Window | Gravity step | Old joint | New joint | New energy only | Tested current only | Saved complete reference |
|---|---|---:|---:|---:|---:|---:|
| 96–128 | p16 | 14.07512% | 4.45512% | 4.46516% | 0.02706% | 0.01748% |
| 96–128 | p32 | 14.07506% | 4.45506% | 4.46510% | 0.02707% | 0.01749% |
| 352–384 | p16 | 31.01879% | 12.41897% | 12.39757% | 0.13481% | 0.12352% |
| 352–384 | p32 | 31.01863% | 12.41892% | 12.39751% | 0.13483% | 0.12355% |

Primary mesh; the interlaced mesh agrees at the displayed precision for the new joint scores. Percentages in this table are magnitudes of total gravity residuals divided by the original normalization, not errors relative to the small saved residual. “Only” means the other channel uses its complete saved reference. Current is identical in the two joint comparisons. Cold controls have zero wave change and retain their passing baseline residuals.

## Where the old error lived

On primary p32, the signed energy error before replacement had outer and microscopic contributions with magnitudes **4.468 and 16.912** gravity percentage points earlier, **12.376 and 19.114** later. Their complex sums have magnitudes 14.049 and 30.932 points; adding magnitudes would be wrong. The old pair path was reconstructed from its original left value, production rate and one-spacing slope, and removed from the frozen total to isolate the original outer forecast. Separately, the saved outer field stress and microscopic energy were projected on the original reference grid. The signed split reproduces the archived total energy error.

After replacement, the microscopic contribution to the gravity error is only **0.00725** and **0.01712** points, against the unchanged outer 4.468 and 12.376. As a separate check on the energy itself, relative errors in its normalized complex microscopic change fell from 1.77935% to 0.000765% earlier and 5.17976% to 0.004646% later. This is a short-window test on the same preparation, not a measured cosmological accuracy.

## Derivation and freeze

Let E=(〈n²〉+〈∇f·∇f〉+μ〈f²〉)/2+X, μ=(am)², and X=3v〈Φn〉−(3/2)v²〈Φ²〉 in the retained Fourier projection. Inserting the leg equations into the product derivative gives

    E′ + H E = −3H p − J + W + X′ + 4H X,
    W = 〈n F_n〉 + 〈∇f·∇F_f〉 + μ〈f F_f〉.

The momentum-stage leg integrator was reused verbatim through the construction of the fields. The external drivers still continue from the last two incoming samples, not from later reference histories. The pressure and work are evaluated on those predicted legs; J on the right is the previously frozen microscopic current, converted back to native units. Integrating with factor a preserves the old energy at entry. The gravity-facing a/r₀ normalization, including its original local continuation, was kept, as were the outer and microscopic current strings at every node. No part of the new forecast consumes the prior energy-error split or a gravity target.

The differential balance agrees with the independently differentiated product to 7.1e-12 of the peak rate. For an independent integrated check the direct contraction was corrected by the propagated *entry* offset and by the integral of the frozen-current minus direct-leg-current difference; it agrees to 1.6e-10 of the predicted variation. Signed paths and budgets were frozen before comparison (receipt SHA-256 `7e46f07f836acbf0a71d719e08a63acdd50ed54e77becb42709688367401b7cf`). All 12 window/model/mesh/step combinations were scored, two of them distinct physical windows. The independent whole-source calculation agrees with the new joint residual vector within 0.0000022 gravity percentage points. The largest included uncertainty margin for the new joint score is below 0.0000055 points.

**Next:** keep the tested microscopic energy and current. Compute the outer wave's driving terms qf and qn from the same predicted legs instead of continuing those two terms at their incoming slopes. Freeze them before inspecting their saved paths, then test the outer energy. Separately check the outer current produced by the modified trajectory rather than assuming that its existing agreement survives. Do not choose a drive, phase or amplitude to minimize gravity.

[Old signed split](evidence-001.zip) (archive member: `prior-energy-split.csv`) · frozen paths and source budgets (not bundled here) · [identity checks](evidence-001.zip) (archive member: `identities.csv`) · [all gravity scores](evidence-001.zip) (archive member: `scores.csv`). Replay: `python -B balance.py split`, `python -B balance.py freeze`, `python -B balance.py score`. No new full gravity simulation, fit or publication.
