> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# Pressure survives the moving phase window, but does not explain its worst gravity residual

**Interval seven (89.136860159–89.142682199 conformal Mpc).** From the field equations, phase endpoints and saved ordinary response, the signed budget predicts a residual of **1.0467%**. Directly measuring the finite curvature change and metric work gives **1.0415%** on p32 (**1.0416%** on p16). The complex prediction error is at most **0.0065%** of the original integrated heavy rate scale over all eight intervals, both request meshes and both gravity grids. Agreement with the earlier native run (before breakpoint refinement) is within **0.089%**. This explains the residual numerically, not away: four of the eight refined intervals still exceed the unchanged 0.5% threshold.

## What the pressure test decided

In the energy and Euler equations pressure enters with opposite signs. At a single time the two contributions nearly cancel. Across a moving half-period, however, the constraint uses the expansion rate at today's endpoint, not the expansion rate when each piece of stress was produced. Averaging the two equations and cancelling pressure are therefore not interchangeable.

| Interval seven, fine grid | Magnitude (% of original reference) | Signed component along measured residual |
|---|---:|---:|
| Pressure, instantaneous endpoint only | 0.0000314 | +0.0000305 |
| Pressure, including transported history | **0.41259** | **+0.02162** |
| Predicted table/coordinate-path correction | 0.79332 | +0.64321 |
| Source interpolation contribution | 0.00341 | +0.00277 |
| Budget with equation-based slopes on the same levels | **0.61201** | +0.40068 |
| Full budget | **1.04667** | +1.04666 |

A complex Fourier component has both amplitude and phase. The 0.41259% pressure contribution points almost perpendicular to the measured residual; subtracting its magnitude as a scalar would be wrong. Removing the actual pressure vector would **increase** the budget magnitude to **1.106%**. A second calculation using the trace and a direct pressure-history integral agrees with the original signed pressure calculation to better than 0.000001% of the reference, without subtracting the two individually large pressure terms.

The budget with the derived table-path work and interpolation change omitted is a fixed-state diagnostic, not a new trajectory. Its 0.61201% result independently matches the previously evolved smooth-background value of **0.61211%**; their signed difference is at most 0.00032% over all eight intervals. Thus the table explains much of the change between representations, **but a smaller miss survives in both**. The cold baseline peaks at 0.0713%, using its own matched-phase clock; no heavy pressure or heavy occupation was assigned to it.

## Where the remaining balance lives

On the fully represented interval-seven history, the heavy sector supplies **+2.6211**, the explicit incident geometry **−1.6275**, the incident matter **+0.0537**, and the driven ordinary matter **−0.0006** percentage points along the measured residual. Individual signed terms depend on how the equations are grouped; their sum and the finite metric test do not. This localizes the next test to the balance between heavy-wave work and the incident metric rather than to an omitted scalar pressure or a new ordinary-matter coupling.

## Derivation and cross-checks

Here K is the squared output wavenumber, h the sector's conformal expansion rate, μ=(am)² and v the homogeneous conformal field velocity. Energy and pressure below are in the same rescaled units as the saved sources. For the outer perturbation (F,y) let K₁=vy+3v²Φ, V₁=μbF. Then E₁=K₁+V₁, p₁=K₁−V₁ and J₁=KvF. Product differentiation of its two original wave equations gives

    E₁′ = −h(E₁+3p₁) − J₁ + 3v²Φ′ + v Qn + μb Qf + 2(a′/a−h)V₁,
    J₁′ = −2h J₁ + Kp₁ + K v²Ψ + K v Qf.

No postulated pressure law is needed. For the incoming quadratic Fourier pairs, let P denote the retained scalar mode contraction, G the gradient contraction and D the signed divergence with J₂=−D(n,f). Write X=3vP(Φ,n)−(3/2)v²P(Φ,Φ). The energy is E₂=X+[P(n,n)+G(f,f)+μP(f,f)]/2 and p₂=(E₂−trace₂)/3. With Lf=vΨ, Ln=−μbΨ+3vΦ′ from the incident wave/metric equations, the continuum pair equations are

    E₂′ = −h(E₂+3p₂) − J₂ + P(n,Ln)+G(f,Lf)+μP(f,Lf) + X′+4hX,
    J₂′ = −2hJ₂ + K[p₂+(2/3)S₂] − D(Ln,f)−D(n,Lf) − KX.

The coefficients and signs follow from the original ordered Fourier products, and the two rates were checked against direct differentiation of those products. For the source table, additional terms arise because v, Φ, f, n and μ vary along the prepared constrained path rather than exactly along a continuous KG trajectory at the tabulated point. Those terms were calculated from their primitive derivatives; none was inferred by subtracting the final gravity target. The endpoint metric and the incident matter history are supplied, not independently predicted anew here.

Let B denote the trailing π-phase average minus its right endpoint. For each normalized energy/current channel X, the endpoint flux is ω_R[X(R)−X(L)]/π. It was checked two ways: from actual levels on the two edges, and by integrating the channel equations across every inherited table segment. The metric derivative includes the derivatives of its denominator d and current weight β_R=3H_m(R)/K. For a pressure channel, its combined rate contribution is

    3/(2d_R) × { [H_m(R)−h(R)] p(R)/ρ(R)
               − (ω_R/π) ∫ from L to R [H_m(R)−h(s)] p(s)/ρ(s) ds }.

Here ρ is the retained heavy reference density proportional to 1/a, not a new fitted density. Keeping both edges matters: omitting their heavy flux gives a spurious 113% residual in interval seven. The integrated channel-edge reconstruction differs from the direct two-edge flux by at most 0.00041% of the reference; lowering the integration order changes it by at most 0.00052%. Halving the **outer** time sampling changes a complete interval budget by up to 0.027%. Those are numerical sensitivity checks, not observational errors.

**Bookmark:** separate the heavy metric-density work and wave forcing from the incident metric's energy, slip and current terms. Use their equations to predict their signed cancellation on the preceding saved intervals before inspecting those readouts. Keep the current eight as the control and the 0.5% criterion fixed. No new photon run, fit, public update or background job.

[Registered test](PROTOCOL.md) · [moving-boundary convention](MOVING-BOUNDARY.md) · [signed interval ledger](evidence-001.zip) (archive member: `interval-ledger.csv`) · [all comparisons](evidence-001.zip) (archive member: `signed-comparison.json`) · [independent pressure and smooth-wave checks](evidence-001.zip) (archive member: `pressure-control.json`).
