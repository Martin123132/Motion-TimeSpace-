> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# Averaging the gravity equations before or after constructing them

**Decision.** On the current, saved MTS prescription the order matters enough to close **one of the two** seventh-interval residuals. With the moving endpoints and changing coefficients included, the later interval passes 0.5% on both gravity steps; the earlier interval improves but does not pass. The cold control worsens slightly and still passes. These windows were selected for previously measured misses: this is a test of their cause, not a fresh observational validation.

Percentages are finite complex residual magnitudes on the original interval-integrated heavy-current scale, not errors in the total gravitational field. Each cell lists **source-first → constraint-first**. The previously induced ordinary response remains fixed in the two columns.

| Window | MTS p16 | MTS p32 | Cold p16 | Cold p32 |
|---|---:|---:|---:|---:|
| Earlier 7, indices 192–224 | 0.74701 → **0.66992%** | 0.74697 → **0.66984%** | 0.07154 → 0.13457% | 0.07154 → 0.13457% |
| Later 7, indices 448–480 | 0.61176 → **0.41632%** | 0.61168 → **0.41620%** | 0.07127 → 0.13531% | 0.07127 → 0.13531% |

Both MTS source samplings give the same pass/fail results. The earlier first-interval control stays below threshold (p32 MTS 0.36245 → 0.27689%). Cold uses its own matched phase times and the common positive reference scale, not a fictitious heavy-wave residual.

## Why one crosses and the other doesn't

The trailing half-period is fixed in phase, not in elapsed time. The energy constraint weights density and current with the expansion rate and denominator *at the time each contributes*. Using only the right-end weights gives a different potential. In addition, taking the derivative of a time-varying window is not the same as averaging a derivative. The work integral carries its own changing curvature, slip and momentum coefficients. The [protocol](PROTOCOL.md) gives all three signed terms.

On p32, the net correction has magnitude **0.33374** points earlier and **0.29079** later. Its direction matters more than that ordering of magnitudes. The projections of the endpoint, work, and phase-derivative terms along the old residual, in percentage points, are:

| Signed contribution | Earlier 7 | Later 7 |
|---|---:|---:|
| Changing coefficients in the endpoint curvature difference | −0.09968 | −0.25583 |
| Changing coefficients in gravity work | −0.03602 | +0.02621 |
| Time derivative of the moving phase window | −0.01200 | −0.00375 |
| Joint projection | **−0.14770** | **−0.23337** |

Even though the correction has the larger magnitude earlier, less of it points against that residual. Later it is principally the change in the endpoint curvature weights, not a new matter term, that carries the result across the gate. These are complex vectors: do not subtract their magnitudes or interpret the projection as the full change in residual magnitude.

## Independent checks and what is held fixed

- We froze the order differences before combining them with the saved residuals. The retested sources include the smooth heavy wave, external curvature, and the previous incident-matter changes exactly once. No parameters, starting states, wave periods, cutoffs or tolerances were adjusted.
- The saved smooth wave contains right-end levels and trailing means. For the earlier half of a trailing window, the phase primitive satisfies Z(θ−π)=Z(θ)−π Az (not bundled here). Recovering the earlier levels from that identity avoids extrapolating the wave or rerunning it. Switching cubic/quintic recovery changes the order correction by less than 0.000001 point in both seventh intervals.
- A second method integrates the instantaneous energy derivative and momentum work in phase, uses spline primitives for the moving limits, and restores the fixed ordinary contribution from the original saved source budgets. It gives **0.66985%** and **0.41620%** on p32; the largest signed difference from the frozen answers is **below 0.000008 percentage point** across both target intervals, steps and source samplings. Finite-node source averaging alone shows discrepancies up to 0.00233 points; these do not decide either verdict. A uniform-clock null test and a quadratic-clock analytic example verify the derivative sign separately.
- **Whole-trajectory control (different question).** On the original all-species p32 trajectory, averaging the instantaneous constraints gives **0.39421%** earlier and **0.09189%** later, versus **0.49778%** and **0.57243%** for constructing the constraints from averaged sources. The p16 constraint-first values are 0.39420% and 0.09213%. The cold all-species constraint-first residual is below 0.00005% in both windows. This control uses the archived energy-constrained metric, flux and slip; a separate eleven-group source archive covers the complete later window, but not the first 0.003 Mpc of the earlier averaging history. The complete archived metric covers both. Replaying an already supplied full trajectory is **not** a new closure for MTS, and its numbers must not be added to the primary comparison.

**Next test:** freeze this ordering without choosing any further correction and predict the sixth and eighth intervals on either side of both sevenths. Apply the same test to cold before considering a new evolution. That asks whether the late improvement travels beyond the intervals selected for a large miss.

[Signed terms](evidence-001.zip) (archive member: `signed-terms.csv`) · [all decisions and resolutions](evidence-001.zip) (archive member: `decisions.csv`) · [independent integration](evidence-001.zip) (archive member: `independent.json`) · [source reconstruction checks](evidence-001.zip) (archive member: `controls.json`). All work was local, using saved histories only.
