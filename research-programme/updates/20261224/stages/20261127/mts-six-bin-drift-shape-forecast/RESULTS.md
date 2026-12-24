# Can the six-bin drift shape distinguish MTS from flat ΛCDM without fixing H₀?

**At the retained MTS best fit, yes in principle: the predicted shape cannot be matched simply by rescaling the ΛCDM curve. The reverse test is much weaker.** No drift data were used. This is an instrument-independent precision target under a specified hypothetical error model, not a detection or an assertion of feasibility.

## What the forecast asks an observer to measure

Use the ten-year shifts at z = 0.1, 0.5, 1, 2, 2.33, 3 as a single correlated measurement. A simple illustration: divide the drift at z=3 by the drift at z=0.5. The retained best fits predict **−1.159 for MTS, −0.989 for flat ΛCDM**, independent of an overall positive scale. This single ratio is illustrative, not a stand-alone discriminator. The actual test uses all six shifts, not six noisily divided ratios. It uses the metric-clock drift relation discussed by [Loeb (1998)](https://arxiv.org/abs/astro-ph/9802122), with the same propagation and clock assumptions as Stage48.

| Hypothetical true shape | Alternative allowed to vary | D | Per-bin σ for distance 2 | Per-bin σ for distance 3 |
|---|---|---:|---:|---:|
| MTS best fit | Flat ΛCDM at its trained shape; free scale | 0.25810 | 0.12905 | 0.08603 |
| MTS best fit | Flat ΛCDM anywhere in its 95% training region; free scale | **0.17525** | **0.08763** | **0.05842** |
| Flat ΛCDM best fit | MTS at its trained shape; free scale | 0.27620 | 0.13810 | 0.09207 |
| Flat ΛCDM best fit | MTS anywhere in its 95% training region; free scale | 0.00002278 | 0.00001139 | 0.00000759 |

Units are cm/s in accumulated drift over ten observer years at illustrative true H₀=70 km/s/Mpc. Primary design: equal marginal σ in each bin, pairwise error correlation +0.25. Smaller σ means better precision. The robust way to state the MTS-best-fit distance-3 requirement without a chosen H₀ is **σ ≤ 2.53% of the actual absolute ten-year shift at z=0.5**. Dimensional thresholds scale by H₀,true/70 at fixed dimensionless shape. The number 3 is a distance-to-noise benchmark on noiseless synthetic data, not a calibrated three-sigma model rejection. It is conditional on the generating parameter point, not the worst case over two uncertain model families.

**Why a signal remains in the forward test.** The best ΛCDM imitation picks Ωm=0.308664 and a scale 0.91874 times the generating scale, well inside its training allowance (Δχ²=0.296). It misses low at z=1 and 2 and high at z=0.1, 0.5 and 3, with almost no residual at 2.33. In particular, data minus imitation at z=0.1, 0.5 and 3 are −0.09775, −0.10068 and −0.09259 cm/s. No per-bin amplitudes, redshift cuts or fitted phase were used. With an additional unconstrained **additive spectroscopic zero point**, the distance-3 requirement tightens from **0.05842 to 0.03780 cm/s**. For correlations 0 and 0.50 (fixed marginal error, no free additive offset), it is respectively 0.05339 and 0.06623 cm/s. These are error scenarios, not a measured instrument covariance.

## Why the reverse conclusion is different

On this scalar branch, positive μ=m/H₀ approaching zero permits a very slowly varying energy density. MTS can then imitate constant dark energy over the measured redshifts. For the ΛCDM-best-fit synthetic curve the best MTS imitation reaches the retained numerical floor **μ=0.01**, not a mass derived by the parent theory. Its training penalty 5.43065 lies inside the scalar's two-parameter nominal joint 95% cut (5.99146). In the formal constant-density limit the penalty is 5.43205, also inside. This is a limit at fixed present scalar density, not the assertion that the exactly massless field at finite amplitude has nonzero potential energy.

The tiny reverse precision threshold in the table is therefore **set by the allowed mass floor**, not an intrinsic experimental requirement for falsifying MTS. A ΛCDM-like result could disfavor the current best-fit MTS shape without ruling out the whole retained branch. Conversely no precision guarantees a separation for every MTS generating shape if smaller masses are admitted.

There is a direct equation check. Let N=ln a and use dimensionless field momentum p with p(N=−5)=0, so that the scalar density in H₀² units obeys S′=−6p². At leading order in μ and fixed Ωm, p(N)=−μ√Ωd exp(−3N) ∫[−5,N] exp(3v)/EΛ(v) dv. Integrating 6p² backwards from S(0)=Ωd gives the leading drift departure proportional to **μ²**. Projecting that departure off the amplitude and matter-density directions (and the additive offset in its diagnostic) independently reproduces the primary profiled distance at the floor to about **0.0011%**. Doubling μ² in the direct solver doubles the distance by a factor 2.00002. That is why a smaller permitted mass erases the supposed reverse leverage.

## Test and checks

For generating vector y and alternative shape t, minimize (y−A t)ᵀR⁻¹(y−A t) over a single positive A. Its square root is D in the table. Where enabled fit a common additive offset too. Minimize again over the alternative's joint training region, keeping one physical shape across all bins. The original full-covariance SN/BAO likelihood supplies the allowable shapes: Δχ² ≤ 3.84146 for ΛCDM's one shape parameter, ≤ 5.99146 for MTS's two. These conventional joint regions are not the previous stage's pointwise 95% bands. The original data are not added twice; there is no absolute H₀ prior. Six arbitrary independent E(z) values would describe a different model.

Reproduced the original minima, checked shape extrema on two resolutions of the retained scalar surface and directly against the native likelihood, checked the small-mass edge analytically, tested an independent 1,501-point ΛCDM search, and replayed whitening, scale invariance, proportional nulls and offset checks. All 16 combinations and 96 signed bin entries are saved. Future peculiar accelerations, unknown real observing cadence, redshift-dependent systematic errors and non-Gaussian noise have not been assigned a precision.

**Next useful step:** replace the illustrative equal-error bins with the redshift coverage and noise assumptions of a published observing proposal. Keep its actual gaps and systematics; do not assign an instrument a low-redshift measurement it cannot make. Then see whether any realistic or combined programme reaches the forward target before claiming an observable distinction.

`PROTOCOL.md` specifies the frozen design. `normalized-curves.csv` contains the scale-free predictions; `shape-precision.csv` the directional precision tests; `signed-bin-curves.csv` the fitted curves and residuals; `small-mass-controls.csv` the independent limiting-law check. `fit-checks.json` and `seal.json` identify the retained inputs and checks. No earlier research products changed.
