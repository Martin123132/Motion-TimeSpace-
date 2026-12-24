> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# Launch-derived expansion removes most of the damping error, but not the entire earlier gravity miss

With the acceleration forecast frozen before scoring and both projected forces unchanged, the earlier primary p32 joint residual drops from **0.75841% to 0.53745%**; the later control improves from **0.28670% to 0.17414%**. The earlier interval is still **0.03745 percentage points above** the original 0.5% threshold. Both source meshes and gravity steps agree; the earlier numerical/ordinary margin is under 0.00000067 points.

| New interval | Gravity grid | Original constant ℋ | Change damping of n only | Change damping of v and n |
|---|---|---:|---:|---:|
| 160–192, launch 96 | p16 | 0.75838% | 0.62749% | 0.53741% |
| 160–192, launch 96 | p32 | 0.75841% | 0.62752% | 0.53745% |
| 416–448, launch 352 | p16 | 0.28668% | 0.23015% | 0.17411% |
| 416–448, launch 352 | p32 | 0.28670% | 0.23018% | 0.17414% |

These are joint outer-energy/current substitutions on the original gravity ruler, with the microscopic terms retained. The cold baseline has no corresponding outer wave, and its residuals are exactly unchanged by either substitution: approximately 0.11720% earlier and 0.11784% later.

## Derivation and freeze

ℋ denotes the conformal expansion rate, not today's Hubble constant. The retained background acceleration equation is ℋ′ = −(grho+3 gpres)/6, with the saved density and pressure already weighted by the gravitational and scale factors. This is the equation used by the synchronous background integrator (not bundled here); the microscopic transport (not bundled here) already linearly continues this source from its last two incoming knots.

Let D be this acceleration, ηₖ the latest available knot, η₀ the original launch and τ = η−η₀. From the two knots at or before launch, set S = (Dₖ−Dₖ₋₁)/(ηₖ−ηₖ₋₁) and A₀ = Dₖ+S(η₀−ηₖ). Integration gives **ℋ(τ) = ℋ₀ + A₀τ + Sτ²/2**. The acceleration equation is retained physics; extending its incoming slope over this short interval is an approximation tested here, not an identity about the subsequent pressure. The outer rate is matched to the original entry. No post-launch density or pressure, endpoint calibration, midpoint refresh, or new fit was used. Conditional on the same saved reconstructed launch states and clock as earlier work.

| MTS launch (p32) | ℋ₀ (Mpc⁻¹) | Predicted Δℋ at end (Mpc⁻¹) | Saved Δℋ | RMS rate error / constant-rate error on new interval |
|---|---:|---:|---:|---:|
| 96→192 | 0.01285794 | −2.39138e−6 | −2.42653e−6 | 1.423% |
| 352→448 | 0.01285043 | −2.10854e−6 | −2.06815e−6 | 1.771% |

All twelve launch histories, new outer states (as increments), energies and currents were sealed (not bundled here) before target comparisons. The test changes **only explicit outer damping**. The existing scale factor, effective mass, metric, qf, qₙ, microscopic evolution, score coefficients and all incoming trends are retained. It is not a new self-consistent expansion history, observational fit or global expansion-rate measurement.

## What changed physically?

On earlier p32 the magnitude of the damping contribution to the n gravity error falls from **0.214445 to 0.003045 points**; the total n contribution falls from 0.325325 to 0.115399 points. In the later control the damping piece falls from **0.026750 to 0.000664 points**, while the total n contribution falls from 0.059505 to 0.054629. These are vector magnitudes and need not fall by the same amount. The n-only arm already improves both joint residuals; allowing the background wave velocity to respond to the same damping improves them further.

The earlier p32 energy-only residual remains 0.53746%; the current-only residual is 0.42716%. The remaining joint miss is not caused by worsening the current. Independent sequential integration separates the background response from the normal response and agrees with the simultaneous difference solver to <1e−14 gravity points. The whole-source gravity substitution agrees within 3.1e−8 points. Frozen-force hashes, zero initial corrections, the unchanged cold null and all 108 channel/interval decisions were verified.

**Next discriminating test:** keep this ℋ forecast fixed and integrate a′/a=ℋ from each original launch, rather than giving the mass term and energy normalization the old scale factor. Freeze the new a history before testing against this damping-only control, keeping qₙ fixed. That tests a required consistency relation rather than tuning the remaining 0.03745-point gap.

[Launch inputs](evidence-001.zip) (archive member: `launches.csv`) · [rate and n-damping checks](evidence-001.zip) (archive member: `damping.csv`) · [all scores](evidence-001.zip) (archive member: `scores.csv`) · [verification](evidence-001.zip) (archive member: `verified.json`). Replay with Python 3.13: `python -B expansion.py freeze`, `python -B expansion.py score`, then `python -B verify.py`.
