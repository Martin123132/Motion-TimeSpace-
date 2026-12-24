> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# The constrained wave predicts the saved gravity response; the switch rate depends on how the source table is differentiated

**Takeaway.** Carrying the derived frame and expansion changes through the *whole* microscopic heavy stress predicts the saved finite curvature changes on both gravity grids. The largest discrepancy in the eight ordinary time windows is **0.082%** of the original small integrated rate scale using the same source representation as the native run, or **0.089%** with the refined breakpoint representation. This is prediction accuracy, not the size of the energy-versus-momentum residual itself. The latter still exceeds 0.5% in four of the eight windows. No photon result was changed.

## What was derived and propagated

Same incoming wave state and switch at 89.148503803 conformal Mpc, 782 incident modes, both independent numerical request meshes, p16/p32 gravity steps, original 77-bin stress and ordinary response. The native runs are numerical references under shared incident histories, not independent sky observations. No new native run, parameter, fit or normalization. The prior result fixes how the energy difference of the tabulated and transported waves changes H and the frame shift α through the flat Einstein constraints. Here we differentiated that prediction and used it consistently for the two wave forcing terms, anisotropic stress and trace as well as E and J.

For tabulated field B(log a) on the prepared path, B′=H_T ∂B/∂log a; the tabulated velocity has its *own* derivative, not a derivative silently set equal to the continuum wave acceleration. The projected field and normal are f=s+v_B α_B and n=u−(3H_B v_B+μb_B)α_B. Derivatives follow by the product rule through the finite Friedmann and frame changes, including the supplied total momentum derivative. The Weyl drive is fixed, not Φ=Ψ. The trace convention of the retained quadratic operator gives trace = −2E + 2 grad(f,f) + 3μP(f,f), independently of its expanded expression (P is the saved ordered mode projection). Levels and analytic derivatives of the two expressions agree to relative errors below 10⁻¹⁵. The trace is not an extra term in the momentum constraint.

The two forcing terms drive the independent canonical and second-order wave-coordinate equations; the shear supplies the slip. Both Einstein routes then evolve the ordinary matter on the original background. On the scored fine-grid window the four companion sources reproduce their native levels to at worst **0.0000055%** of the peak of each corresponding native quantity. These are component-level comparisons, not cosmological sensitivity limits.

## Original source representation

The nine centers span 89.101918772–89.148503803 Mpc. The rate scale is the original absolute heavy momentum correction. Finite-window scores use its positive time integral. Curvature-level scores instead use the original tighter curvature unit (3.91236×10⁻¹⁶ on p32). Signed complex contributions are added *before* taking magnitudes.

| Fine gravity grid, primary mesh | Prediction | Native comparison |
|---|---:|---:|
| Switch rate residual using the wave-equation slopes | 0.4095% | 0.4018%, same equations |
| Switch rate residual using the chain derivative on the table path | 3.5737% | 3.4368%, replacing the native source tangent by its local stencil² |
| Switch rate residual differentiating the original uniform level interpolant | 9.1851% | 9.0147%, directly differencing the saved curvature |
| Largest finite-window residual (raw curvature change and work) | 1.0545% | 1.0041% |
| Signed net over all eight windows, same calculation | 0.3515% | 0.3734% |
| Peak accumulated separation of the two gravity routes | 0.3168% | 0.3265% |

² The point-tangent comparison holds the saved native level history fixed and changes only its local derivative contribution. It is **not** an independent new native gravity run at higher sampling density. The response to E′,J′ is algebraically linear at fixed levels; explicitly recomputing the phase readout checked that simplification to better than 0.000001% of the rate scale.

Comparing *signed* results rather than subtracting displayed magnitudes, curvature levels match to **0.0284%** of their original scale. Finite native curvature changes plus ordinary work match to **0.0819%** in the worst flat window; the signed net difference is **0.0251%**. The cold baseline has no heavy stress and peaks at **0.0713%** in those windows on its own matched-phase clock. Simply interpolating separately tabulated source derivatives does not reproduce the derivative of the saved metric curve: these operations differ by **5.46%** of the rate scale against native curvature at the switch. The smaller equation-based switch number is not interchangeable with either sampled result.

## Testing the inherited table breakpoints

There are **76** original heavy-field spline breaks within the drive. We mapped them to conformal time using the prepared expansion clock and evaluated the equations there. No knot was placed using a residual. A second implementation propagated values and derivatives together through the Einstein constraints and all six Fourier projections. Each new source curve returns its levels and slopes from the **same function**. The original 257 nodes, 333 nodes including all breaks, and 589 nodes including extra midpoints were checked against 73 saved non-knot samples in the scored window, including all eight non-anchor centers. The switch is a knot, so its source derivative agreement alone is not validation.

- On the refined representation the maximum projected source-tangent interpolation error across the centers was **0.0711%** of the original rate scale; the mismatch against the sampled native source slopes was at most **0.281%**. The 333→589 refinement changed full signed rates by up to **0.210%** and curvature levels by **0.00128%**. Doubling the phase-integration quadrature changed the driving rate at the centers by less than **0.000001%** on that same scale.
- With both wave coordinates and ordinary gravity routes rerun, the breakpoint-aware switch rate is **3.571%** on both p16 and p32, not 9%. It agrees with the native point-tangent diagnostic to within **0.256%** of the rate scale across all nine centers. The large difference versus 9% is explained mainly by how the original uniform level curve was differentiated; it does not represent extra wave energy.
- Curvature differencing itself still needs care. On p32, the independent five-point switch readout of the refined curvature is **4.006%**. Doubling its stencil spacing changes the signed rate by **0.707%** at the switch and up to **1.102%** among the centers. The direct point derivative is **not** independently converged to 0.5% everywhere. Over finite windows the refined equation and finite-curvature budgets agree to **0.0061%** in the flat test and **0.012%** in the interior-weighted test. The worst flat residual itself is **1.0415%**; its net across the window is **0.3485%**.

**Bookmark.** This calculation distinguishes recovering the native response from making the two gravity equations agree. Keep the predictions, the misses and the cold control. The next physics question is whether the saved pressure (from the trace), energy/current transport and metric work account for the surviving **finite** residual in the worst window. Check that signed conservation budget, including the moving phase-average endpoints, before attributing a change to photons. Nothing was changed in the production bank or published.

[Registered protocol](PROTOCOL.md) · [full original-grid results](evidence-001.zip) (archive member: `metric-comparison.json`) · [breakpoint test](TABLE-KNOT-TEST.md) · [breakpoint scores](evidence-001.zip) (archive member: `breakpoint-scores.json`) · upstream derivation (not bundled here).
