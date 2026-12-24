> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# The heavy wave responds to the incoming trend

Returning to the wave–gravity branch: on both previously scored fifth intervals, extrapolating the incoming forces instead of holding them constant removes most of the wave-energy forecast error. No coefficient, phase or period was fitted.

| Window (primary source mesh, finer gravity time step) | Constant-drive field | One-spacing incoming trend | Two-spacing sensitivity |
|---|---:|---:|---:|
| Earlier, 128→160 | 2.6101% | 0.2374% | 0.3041% |
| Later, 384→416 | 5.3332% | 0.7986% | 0.9552% |

Error means the absolute complex error in predicted raw energy change divided by the magnitude of the saved change. Both gravity steps and both source samplings give the same conclusion (eight heavy cases but only two distinct time windows). Cold has zero heavy wave; its absolute error is exactly zero and no percentage is assigned. The tested targets were previously seen. This is an internal dynamics diagnostic, not new sky evidence. No total gravitational or photon residual was recomputed.

**What changed physically.** The fields evolve with the same prepared conditions, phase clock, background and potential Φ tangent as before. Only four incoming quantities change: the second potential Ψ, the two perturbing field forces, and the pair-energy production rate. Each takes its old left value plus the backward-estimated slope times elapsed time. In the microscopic pair term the added energy is exactly (a_right/r₀) times one half the rate slope times elapsed time squared. The remaining correction comes from evolving the passive field with the altered forcing. The original forecast plus these two signed corrections is compared with the previous direct endpoint target.

On the primary finer grid, the two corrections have magnitudes 13.30% and 11.44% of the saved earlier energy change; later they are 12.94% and 9.18%. They point in nearly opposite directions (cosines −0.991 and −0.966). Adding their magnitudes would give the wrong answer. The improvement therefore does not support rescaling the entire wave amplitude or correcting pair production in isolation.

**Checks.** The packet source slopes use only native samples timestamped at or before entry. The metric slope uses the two saved metric values through entry; the old left values and states are inherited from the original history reconstruction, not independently prepared. Replaying constant forcing agrees with each frozen forecast within 1.1×10⁻¹² of its magnitude. Independently integrating the energy balance agrees with the direct endpoint expression within 1.3×10⁻¹² of the old forecast magnitude. The output was written before scoring against the saved endpoints. No full matter, gravity or photon evolution was run.

[Protocol](PROTOCOL.md) · [signed forecasts and corrections](evidence-001.zip) (archive member: `forecast.csv`) · [all scores](evidence-001.zip) (archive member: `comparison.csv`). To replay: `python -B trend.py predict` then `python -B trend.py score`. The score is for raw energy, not the separate 0.5% gravity tolerance.

**Next:** keep the one-spacing rule fixed and apply it to the two fourth intervals (96→128 and 352→384); freeze the new signed vectors before scoring those windows. If this transfers, propagate the signed correction to gravity rather than continuing to optimize the energy score. Green Bank is parked; no contact, data request or calibration prior.
