> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# Incoming ordinary matter: size and phase before a rerun

**Answer: no on both gravity steps.** Changing the representation of the incoming matter supplies only about one three-hundredth (earlier window) or one one-hundred-thirtieth (later window) of the *minimum* required correction. The sign helps in both cases. It is the size, not just a poor phase, that rules out this direct explanation. No evolution was run. The retained wave, surrounding gravity and previously induced response were not changed.

All numbers in the table are **percentage points of the original integrated heavy-current reference scale**. The gate is still 0.5%. “Ceiling” is the sum of magnitudes of all individual species × density/current/shear corrections: an intentionally generous allowance that lets each point independently in the most helpful direction. “After” uses their actual complex phases, not that allowance.

| Saved interval | Gravity step | Before | Minimum needed | Derived size | Ceiling | After |
|---|---|---:|---:|---:|---:|---:|
| Earlier 7 (192–224) | p16 | 0.747383 | 0.247383 | 0.000764 | 0.001527 | 0.747007 |
| Earlier 7 (192–224) | p32 | 0.747345 | 0.247345 | 0.000764 | 0.001527 | 0.746969 |
| Later 7 (448–480) | p16 | 0.612056 | 0.112056 | 0.000854 | 0.001698 | 0.611764 |
| Later 7 (448–480) | p32 | 0.611967 | 0.111967 | 0.000854 | 0.001698 | 0.611675 |

The shifted source sampling returns the same decisions and displayed corrections. On p32 the first-interval control still passes at 0.362447%. The unmodified cold baseline gives 0.07154% and 0.07127% in the seventh intervals at both steps. Cold's *increment* is zero because there is no heavy-frame change; its actual residual is not zero.

## Derivation and direct check

At fixed synchronous state let d=α_B−α_T and p=Φ_T−Φ_B. Since Φ=e−Hα, δ(Hα)=−p. The metric-corrected dust density δ_syn−3Hα−3Φ is unchanged, whereas the photon density leg shifts by 4p. Dust and neutrino velocity potentials shift by −d, and the photon velocity potential by −4d/3. The incident photon shear leg stays fixed; its quadratic metric weighting does not. For the retained slow scalar, f shifts by −v_s d. Its normal variable n shifts by 3(H_B−H_T)v_s α_T+(3H_B v_s+μ_s b_s)d. In the combination u=n−3v_sΦ the two large metric terms cancel exactly, leaving δu=μ_s b_s d. These relations determine changes in the sources; they do not assign a new density to the heavy wave.

Apply each change to both legs of every ordered product in the retained source using B(x_T,y_T)−B(x_B,y_B)=B(δx,ȳ)+B(x̄,δy). For example the dust density source is ρ[3P(Φ,D)+7.5P(Φ,Φ)+grad(V,V)/2]; its momentum source is ρ[dv(D,V)+3dv(Φ,V)]; its shear is ρ shear(V,V). An unchanged D therefore does not imply zero change in the dust sources. We applied the same product rule to photons, collisionless momentum and the slow scalar, preserving all original signs, weights and zero channels. The [registered calculation](PROTOCOL.md) gives the conversion to the rate residual, including momentum's contribution to **both** constrained density and current. No angular or temporal phase was aligned to the previous error.

On the fine step the **density / momentum / shear** contribution magnitudes were **0.000536 / 0.000257 / 1.05×10⁻¹⁰%** earlier and **0.000599 / 0.000288 / 9.15×10⁻¹¹%** later. They are complex and should not be added as magnitudes. Their signed projections along the old residual are −0.000376 and −0.000292 percentage points respectively. For any phase, |R+C| ≥ |R|−|C|; even allowing every species and channel a different phase cannot bring either interval within 0.5%.

## Controls and limits

- The original material-bank density, momentum and shear terms for all five groups replay on the native knots to within 2.91×10⁻¹¹ of each nonzero component's peak. Direct subtraction checks the polarized products, and the prepared switch returns zero change.
- The smooth wave and frame were interpolated from saved states, not evolved. On 124 epochs per sampling the reconstructed frame reproduces the previous frozen curvature-source **changes** to within 4.8×10⁻⁵ of their peaks. Comparing coarser/finer interpolation and quadrature at the two test windows changes the component budget by less than 0.000014 percentage points in each resolution test. These comparisons are not rigorous continuum bounds.
- This is a **direct-source** test at fixed histories, not a bound on possible dynamical amplification. No feedback, photon, gravity or wave rerun was performed. The two meshes and two steps are cross-checks, not more independent windows or observational data.

**Next economical test:** compute the full energy and momentum constraints on the saved instantaneous states and then average them. Compare this with constructing the constraints *after* averaging the sources. Retain the moving endpoints and the terms involving the changing H and constraint denominator. This tests whether the remaining mismatch comes from the order of operations rather than another small matter correction.

[All signed components](evidence-001.zip) (archive member: `signed-components.csv`) · [per-grid decisions](evidence-001.zip) (archive member: `decision.csv`) · [frame replay](evidence-001.zip) (archive member: `frame-replay.json`).
