# What changed in the calculation

All quantities here are perturbations of the same saved solution for k = 0.3368801156243423 per comoving Mpc, not background expansion measurements. The phase interval fixes the branch-specific time through the saved scale factor; the cold control gets the same analysis clock, not a fictitious heavy field.

**Ordinary matter.** The source perturbation is a pair of potentials, not a direct force fitted to the discrepancy. In the retained canonical angular hierarchy, a change of curvature is already present algebraically in the measured radiation density: δX_phys = δgx + 4δΦ in the fractional photon convention. Hence the continuity equation for δgx does not have a further 4δΦ′. The velocity equations still feel both potentials. See [initial state and forcing equations](PROTOCOL.md). The 87 responding coordinates are cold matter, baryons, acoustic energy/current, the slow scalar, photon intensity and polarization up to degree 6, and the collisionless hierarchy up to degree 68. The retained thermal weights are used; the pre-existing 77-bin residual stress correction is held fixed, not simulated anew. Heavy density susceptibility is not counted both in D and in the external heavy stress.

The scale of the test is important. The gravitational energy constraint gives an instantaneous correction P; the momentum equation gives a rate M−H(P+S). Their signed difference in rate is r=P′+H(P+S)−M. With ordinary matter responding, the energy route adds C′+H(C+L)−V. C,L,V are independent readouts from the evolving matter state, not chosen to cancel r. If the two routes subsequently drive different matter states, their difference no longer equals simply an integral of r on a fixed trajectory. We integrate the two routes separately, starting with the same total curvature. The accumulated quantity is compared with the original, smaller 3.91236e−16 curvature scale (p32); the rate uses the original |heavy momentum correction| at each center, including for replacement sources.

**Heavy-source slope.** Let b and v=b′ be the homogeneous wave, f the first-order field on each of the 782 incoming wave numbers, n its Newtonian-gauge normal coordinate and u=n−3vΦ. In conformal time μ=(am)². The two first-order equations used to differentiate products are
```
b′ = v,              v′ = −2Hv − μb,
f′ = n + vΨ,         n′ = −2Hn − (k_leg²+μ)f − μbΨ + 3vΦ′.
```
They follow by differentiating n=u+3vΦ: the terms proportional to Φb and HΦv cancel. Φ and Ψ are not set equal. The flux constraint also supplies Φ′; differentiating the reconstructed spatial metric is a separate check. Let P denote the *original ordered, phase-weighted Fourier-pair projection* in this paragraph only, and grad and dg its two distinct spatial contractions. Then
```
E = 3v P(Φ,u) + 7.5v² P(Φ,Φ) + [P(n,n)+grad(f,f)+μP(f,f)]/2,
J = −dg(n,f).
```
The derivative differentiates both factors of every product, plus the explicit coefficients: e.g. J′=−dg(n′,f)−dg(n,f′) and μ′=2Hμ. It does not estimate E′ from its value at the switch. The shared event value remains a useful boundary constraint.

**Why a small source slope matters.** Write B for the fixed trailing phase mean minus the endpoint, d=D_o/ρ, β=3H/K. Holding the heavy coordinates fixed, the changes due to two competing energy/current source histories are
```
δP=−[B(δE/ρ)+β B(δJ/ρ)]/(2d),   δM=ρ B(δJ/ρ)/(2K),
δr=δP′+H δP−δM .
```
At fixed levels and edges a change in the endpoint slopes alone contributes +(δE′+βδJ′)/(2dρ) to the comparison. It can be sizeable on the *perturbative* tolerance even when the two underlying sources look identical as curves. The projection differentiates phase averages with their moving lower limit. We retain the full δP′, including the varying d, β and ρ. No error target enters this equation. The all-source control also propagates the field and conjugate forces and separately replaces the shear: [coherent-source specification](COHERENT-SOURCES.md).

**What is independent.** The retained field construction and the fresh native solver share the physical model. The short wave evolution used the saved switch state and a continuous incident metric, not the new native solver outputs at the 9 times. A native re-read at those requested times independently supplies the metric, field coordinates and total momentum flux for every contributing first-order wave number; it tests that reconstruction inside the old table cells. This does not test a galaxy, CMB survey or other observational catalog. Direct metric differentiation, two request meshes, and two gravity time steps are distinct numerical controls, not independent cosmological data.
