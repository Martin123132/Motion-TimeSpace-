> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# Native momentum closes the early window

The native forward-wave energy/current comparison now covers all 33 averaging windows at indices 192–224. Its joint gravity residual is **0.27539%**, below the unchanged **0.5%** threshold on both gravity grids and both heavy meshes. The corresponding retained reference is **0.66985%** on p32. This is a **conditional simulation readout**: only wave energy and current are substituted; the bank, ordinary response, shear, metric readout, phase clock and ruler are held fixed. It does not revise the independent score of the launch-only scale forecast.

| Saved indices | Grid | Retained MTS nominal | With recovered/direct native wave | Cold, unchanged |
|---|---|---:|---:|---:|
| 192–224 | p16 | 0.66992% | **0.27539%** | 0.13457% |
| 192–224 | p32 | 0.66985% | **0.27539%** | 0.13457% |
| 448–480 | p16 | 0.41632% | **0.50837%** | 0.13531% |
| 448–480 | p32 | 0.41620% | **0.50812%** | 0.13531% |

The late control does not use any recovered sample and reproduces the previous result. Its p32 miss is 0.00812 percentage points beyond the gate. The missing early region had affected 17 of 33 lower limits, but its **signed contribution is small**: +0.00228 pp along the p32 nominal, slightly *opposing* the −0.39739 pp contribution from the already covered overlap. The newly available early verdict therefore comes from validating the coverage, not from finding a large cancellation inside the gap.

## What was recovered

Use the actual complex field f and normal momentum n in the saved native heavy state at conformal time η = 89.0 Mpc. In the recovered dynamics f′ = n + v(Ψ+3Φ) + q_f, and n′ = −2ℋn − (k²+μ)f + μ b(3Φ−Ψ) + q_n, where μ=(a m)², b is the background wave, v its velocity, and prime denotes d/dη. Read all coefficients and metric inputs from the branch on the corresponding side of 89. No numerical derivative of f is used. Invert the two-stage Radau update on the original log-time knots before 89 and integrate its forward form afterwards. This is an inverse **step of the native field equations**, not an inference of past stress from averaged gravity. Interior stage potentials use interpolation of recorded metric values; the overlap replay tests that approximation.

Compute E=(v n+μ b f+3v²Φ+q_E)/r and J=(k² v f+q_J)/r. Freeze both grids before scoring. The forward trajectory after 89 is a validation witness only. For the complete score **keep the direct stress table after 89**; use the recovery only from the earliest required MTS time 88.99700033 to 89.0. Account explicitly for the possible jump of the constrained potential at the join. It contributes only 2.30e−7 pp in magnitude on either grid. Nothing is smoothed across the join to make the test pass.

## Checks and decision

- Backward/forward return recovers the true 89.0 field and momentum within 1.2e−15 relative. The recovered field before 89 agrees with the recorded field coordinate within 9.1e−11 relative to the peak on the checked segment.
- An independent witness obtained from the **known stress table** where the background velocity is well conditioned (323 p16 knots and 645 p32 knots) agrees with the predicted normal momentum within 1.6e−10 of its peak. An additional masked test starts from the tabulated state inferred at 89.003125 and works backward; its 89.0 momentum agrees with the saved checkpoint within 8.8e−13 relative. No witness is used to seed the missing segment.
- Over the known stress history, the worst transferred discrepancy across energy, current and their sum is **0.000118 pp**, below the unchanged 0.001 pp independent-comparison limit. Thus the check that rejected the differentiated field now passes on both grids.
- Direct evaluation of the full joined history and addition of the signed prefix to the saved overlap agree within 3.7e−12 pp. Readout refinement and integration by parts are below 1e−7 pp. The total numerical sensitivity allowance is under 0.000120 pp early and 0.000024 pp late; it is not a physical uncertainty interval. Cold has zero heavy stress and zero change everywhere.

**Next:** use the fully covered later window to test the response of the non-wave sources to the same forward wave, with the early pass as a fixed control. Start by matching coordinates, grouping and normalization; transfer the signed differences with the existing constraints and do not count an ordinary source already included in the bank twice. If no like-for-like response exists in the saved records, identify that specific gap instead of applying a fitted correction.

[Predeclared protocol](PROTOCOL.md) · recovery freeze (not bundled here) · [state and stress validation](evidence-001.zip) (archive member: `overlap-validation.csv`) · [complete signed scores](evidence-001.zip) (archive member: `complete-windows.csv`) · [preceding comparison](../mts-forward-wave-cancellation/RESULTS.md). To replay in this directory, use Python 3.13 with bytecode disabled, in order: `recover.py`, `validate.py`, `score.py`, `verify.py`. No new cosmological interval, fit or public upload.
