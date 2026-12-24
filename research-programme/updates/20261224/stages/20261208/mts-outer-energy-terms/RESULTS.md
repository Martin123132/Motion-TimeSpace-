> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# Velocity and metric errors reinforce each other in the earlier launch

Joint residuals on the primary MTS mesh remain **0.75838% / 0.75841%** at 160→192 and **0.28668% / 0.28670%** at 416→448 (p16 / p32). Thus the earlier miss and later pass survive reconstruction with the same 0.5% tolerance. The interlaced mesh gives the same verdicts; cold has no outer wave error and remains at 0.11720% and 0.11784% on both grids to five decimals.

## Where the outer error comes from

The underlying gravity change has a real and imaginary part. For one readable signed number per term, project it onto the direction of **that interval's archived net outer error**. Positive contributions reinforce that error; negative ones oppose it. Units are percentage points of the original interval normalization. The last column is the net **outer error**, not the total gravity residual.

| Interval | Gravity grid | Velocity × normal | Mass × fields | Metric | Explicit scale | Signed sum |
|---|---|---:|---:|---:|---:|---:|
| 160→192 | p16 | +0.46983 | −0.08165 | +0.37649 | −0.05685 | 0.70782 |
| 160→192 | p32 | +0.46983 | −0.08165 | +0.37649 | −0.05685 | 0.70781 |
| 416→448 | p16 | +0.02256 | +0.11104 | +0.01136 | +0.28003 | 0.42499 |
| 416→448 | p32 | +0.02256 | +0.11103 | +0.01136 | +0.28003 | 0.42499 |

On earlier p32, velocity and metric supply +0.84631 points together; mass and explicit scale cancel 0.13850 points. On later p32 the scale contribution instead dominates the projection: +0.28003, mostly from the mass term's cubic scale dependence (+0.29511), partly offset by the velocity term's linear scale dependence (−0.01508). A term can be large but nearly perpendicular to the total: in the control the velocity vector has magnitude 0.12465 points but projects to only +0.02256. The direction used for projection is not assumed the same between windows. See [signed vectors](evidence-001.zip) (archive member: `terms.csv`) and [scale components](evidence-001.zip) (archive member: `scale.csv`).

## Definition and checks

For outer fields b (background field), v (its velocity), f (perturbation), n (canonical normal) and metric potential Φ, write E = [a v n + a³ m² b f + 3 a v² Φ]/r0. For each product cT, assign mean(c) ΔT to the field term and mean(T) Δc to the explicit scale term. This is an exact symmetric difference, not a fit or a linearization. It separates the explicit scale dependence; it does not attribute the effects of expansion on the fields' earlier evolution. The metric term contains both v and Φ, so this split alone does not identify either as the faulty input.

The only numerical evolution replayed was the passive outer state using the sealed forces. Its energy and current were checked against the frozen paths. The diagnostic uses the full launch history for the gravity memory, not a fresh launch at the left side of the scored interval. Integrating a spline fitted to the sampled derivative (as in the previous total-energy calculation) missed the tighter **individual-term** resolution check on the first case (~5e-7 points for velocity and mass). The accepted readout instead integrates the derivative of the same potential spline on each panel using Gaussian quadrature; no physical samples, fields or acceptance limits were changed. Checks compare 4- vs 8-point integration, half the original sampling density, and a separate integration-by-parts expression. The original whole complex outer correction is recovered to within **5.2e-9 points** across both grids and meshes. Adding the unchanged microscopic energy, current correction and nominal readout recovers the original joint decisions. No forecast was changed.

**Next discriminating test:** split Δ(v n) into contributions from Δv and Δn, and Δ(v² Φ) into contributions from Δv and ΔΦ. Compare the shared velocity contribution across both products at 160→192 and use 416→448 as control. This tests whether one velocity-history error drives both large terms before changing the wave or its forcing.

[Protocol](PROTOCOL.md) · [all closures and both reconstructed gates](evidence-001.zip) (archive member: `checks.csv`) · [calculation receipt](evidence-001.zip) (archive member: `checked.json`). Replay: `python -B terms.py`, then `python -B verify.py`.
