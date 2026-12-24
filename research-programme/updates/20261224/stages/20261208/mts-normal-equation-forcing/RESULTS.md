> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# Metric forcing does not explain the earlier normal-variable error

Using the original unrefreshed launches, the measured change in Φ and Ψ removes **1.86%** of the earlier complex n discrepancy in the gravity readout; **98.14% remains**. It removes **56.68%** in the later, passing control. This is one direct metric force in the n equation plus an indirect response through f. Both gravity grids, both MTS source meshes and both endpoint orders agree. A separate calculation actually swapping the metric histories reproduces the attribution without fitting an amplitude or phase.

| Scored interval | Grid | Saved n error | Metric response | Error left after metric alone | Frozen joint residual |
|---|---|---:|---:|---:|---:|
| 160–192 | p16 | 0.325326 | 0.033832 | 0.319273 | 0.75838% (miss) |
| 160–192 | p32 | 0.325325 | 0.033832 | 0.319272 | 0.75841% (miss) |
| 416–448 | p16 | 0.059507 | 0.035251 | 0.025778 | 0.28668% (pass) |
| 416–448 | p32 | 0.059505 | 0.035251 | 0.025778 | 0.28670% (pass) |

Primary mesh shown. The three n columns are magnitudes in gravity percentage points; the third is the magnitude of the **signed vector difference**, not the difference of magnitudes. The metric vector's directional cosine with the earlier error is only 0.229 (later: 0.982). On p32 the direct/via-f magnitudes are 0.04799 / 0.02956 earlier and 0.02997 / 0.00690 later; these vectors do not add as scalars. These are attributions of the existing simulation error, not adjustments to the joint forecast. The cold baseline receives no wave or metric-induced n correction and retains its passing 0.11720% and 0.11784% scores.

**The state itself gives a useful distinction.** Over the scored interval, 95.22% of the earlier n-history RMS error remains with metric forcing alone, and 66.54% remains in the control. At the right endpoints the corresponding remainders are 96.48% and 62.34%. Thus the metric explains a majority of the **weighted gravity discrepancy** in the control, not a majority of its time-domain n error.

## What drives n instead?

On earlier primary p32, projected onto the saved n-error direction, the expansion-rate mismatch through the damping term contributes **+0.21392 points** and the projected normal force qn contributes **+0.10351 points**. The four signed metric pieces (direct Φ, direct Ψ, via-f Φ, via-f Ψ) are −0.03318, +0.07038, −0.00908 and −0.02036 points. They largely cancel. This does not remove the separate direct Φ error in the energy term 3v²Φ identified in the preceding stage. Nor does it exclude a role for gravity in generating qn: that force is kept as its own saved input here.

## Independent checks

- We integrated Δf and Δn together from the original launches. The homogeneous operator transports the damping and restoring feedback; measured Δn or Δf is **not** inserted as a force for the metric-only prediction. See [protocol](PROTOCOL.md), [signed source vectors](evidence-001.zip) (archive member: `source-vectors.csv`) and [all path and endpoint checks](evidence-001.zip) (archive member: `normal-budget.csv`).
- On each saved background, two independent canonical trajectories were also evolved with identical initial state and nonmetric drivers but opposite selections of forecast/reference metric. The swaps agree with the corresponding endpoint-order source calculation to within 7.1e-9 gravity points. Halving the independent integration step changes any reported comparison by at most 1.12e-8 points. This is a diagnostic use of the saved reference metric, not a proposed forecasting rule.
- The physical source sum alone differs from the **archived** n readout by as much as 2.93e-6 points, above the 1e-7 numerical closure threshold in 18 of the 36 order/case rows. The original tolerances were not widened. Independent forward integration of the reference equation isolates a small difference from the saved reference trajectory (largest on earlier p32); the forecast replay difference is much smaller there. Keeping those measured numerical differences separate closes the signed budget to within 3.75e-9 points. The experiment does not identify which original solver/interpolation detail accounts for the entire difference. The physical source budget agrees with the independent forward equation pair itself at the same precision. See [crossed replays](evidence-001.zip) (archive member: `crossed-metric.csv`).

**Next:** use the background evolution equation at each original launch to predict the change in the conformal expansion rate H, rather than holding it constant. Freeze that prediction before testing its effect on the damping contribution to n on both windows, with qn fixed. This targets the largest signed contributor in the earlier window while retaining the later control.

Local replay: Python 3.13, `python -B forcing.py`, `python -B crosscheck.py`, `python -B verify.py`. No saved input, threshold, or earlier checkpoint was changed.
