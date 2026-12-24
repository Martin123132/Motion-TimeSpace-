# Wave and surrounding gravity: the cancellation repeats on the preceding eight intervals

**Decision.** The equations predicted opposition in all eight intervals before their curvature readouts were opened. An independent reconstruction on the original saved wave confirms it. The amount left over is not universally small: the refined MTS residual passes the original 0.5% threshold on intervals 3–5 only. Both gravity steps and both source samplings agree on those three. The actual cold baseline passes all eight at both steps.

## What was predicted and measured

The signed complex predictions were frozen in `predictions-frozen.json` for indices 0–256, approximately 89.05531–89.10192 conformal Mpc on the MTS clock. Index 256 alone is shared with the previous test. Each interval uses exactly 32 original steps. For MTS the forecast integrates the energy and current equations, including transport over the trailing phase window. The external geometry is split into curvature U, slip −Q and current Fq. The induced ordinary response was evolved afresh from the original entry, not read from the scoring files. No parameters, phases, tolerances or inputs were adjusted. These are conditional predictions on an already saved simulation, not predictions of observational data.

For the independent check, we recovered each source group's potential, current and slip using the original native source, wave velocity coordinates and time-domain phase integration. Then we **differenced the potential at each interval's endpoints**, rather than using the wave derivative that made the forecast. We also differenced the saved total curvatures from the native and breakpoint-refined representations, including ordinary matter. The two gravity steps and the shifted source sampling are numerical controls, not additional independent intervals.

Cancellation below means the fraction of the sum of the magnitudes removed when the two complex vectors are added. Residual and error columns instead use the same original integrated heavy-current scale as the previous stage, including for cold. These percentages answer different questions.

| Earlier interval | Wave + geometry cancellation: predicted / native (%) | Full residual: predicted / refined (%) | Original native residual (%) |
|---:|---:|---:|---:|
| 1 | 84.62 / 86.53 | 0.562 / 0.562 | 0.486 |
| 2 | 87.27 / 85.95 | 0.614 / 0.612 | 0.682 |
| 3 | 93.70 / 93.73 | 0.351 / 0.351 | 0.349 |
| 4 | 97.92 / 98.04 | 0.121 / 0.120 | 0.109 |
| 5 | 94.05 / 94.24 | 0.302 / 0.303 | 0.291 |
| 6 | 90.55 / 90.94 | 0.575 / 0.576 | 0.589 |
| 7 | 78.40 / 78.78 | 0.984 / 0.989 | 0.971 |
| 8 | 81.48 / 82.75 | 0.548 / 0.548 | 0.549 |

Primary source sampling, finer gravity step shown. Across **both** steps and both MTS samplings, the maximum signed-complex error in the wave-plus-geometry forecast is below 0.102% of the original scale against the native reconstruction. For the full budget it is below 0.0087% against refined curvature and 0.102% against the original native curvature. Both checks compare vectors, not differences of magnitudes. Cold peaks at 0.07155% on the common scale on its own phase clock; it has no heavy wave and hence no wave–geometry cancellation percentage. Only interval 1 crosses the tolerance when switching source representations: the others retain their pass/fail classification. Interval 7 remains the largest miss on either representation, coarse or fine.

## What interval seven tells us

At the finer gravity step, projected along the measured refined residual, the heavy wave supplies **+2.094** percentage points, external U **−1.369**, external slip **−0.003**, external current **+0.069**, incident matter **+0.195**, and induced ordinary matter **−0.002**. Thus the external cancellation is driven by U and is incomplete; subtracting two positive magnitudes would miss this distinction. Inside the wave budget, canonical forcing and quadratic metric-density dressing cancel by more than 99.95% throughout this window. That internal split is equation bookkeeping, not a separate direct observation of either term. The table/coordinate path contributes **+0.467** points along the worst residual; this is already included in the heavy term, not another force to add.

The lower inner-integration order changes the interval wave budget by less than 0.00024%; halving the outer quadrature sample density changes the full budget by less than 0.029%. These are resolution differences, not rigorous error bounds. The independent exact-local-derivative plus moving-endpoint test agrees to **0.00037%**. Use `endpoint-control.json` for that test. The preliminary column named `moving_edge_check` in the raw comparison omits the local instantaneous derivative on its endpoint side; it is **not** an estimate of numerical error. The frozen forecast includes the local derivative.

**Next:** use the two seventh intervals (one in each saved half) as matched diagnostics: transport the heavy and incident U terms into one frame and use the independently evolved smooth-background history to test which part of the signed shortfall survives. Keep the first interval as a source-representation sensitivity control. Nothing here changes the photon histories or promotes either source representation to an observed result.

**Reproduction.** In a fresh copy of this stage folder without generated products, run `freeze.py`, then `compare.py`, then `endpoint_check.py`, then `verify.py`, using the original read-only siblings. In the completed folder use `verify.py` alone; it checks all receipts without overwriting them. The complete signed comparisons are in `signed-intervals.csv`; the cold rows appear once per gravity step.
