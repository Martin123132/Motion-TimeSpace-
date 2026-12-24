# Does the redshift-drift separation survive the training uncertainty?

**At z=0.5 the central difference survives fitting both models to the same data, but the pointwise 95% ranges overlap.** The best predictions are +2.310 and +2.680 cm/s over ten observer years. The 68% ranges are separated by only 0.076 cm/s. That makes this a concrete forecast to pursue, not an observational distinction already established.

| z=0.5, cm/s over ten years | Best | Approx. 68% range | Approx. 95% range |
|---|---:|---:|---:|
| Stage48 MTS, Λ=0 | +2.310 | +2.118 to +2.500 | +1.931 to +2.681 |
| Flat ΛCDM, own fit | +2.680 | +2.576 to +2.782 | +2.475 to +2.878 |

The old **0.385 cm/s** gap used the *same matter density* for both curves. With ΛCDM's own saved best matter density (0.304309 instead of MTS's 0.303173), the gap is **0.370 cm/s**, with MTS lower. The 95% overlap spans about 0.206 cm/s. It is the size of the parameter uncertainty, not a solver discrepancy, that limits this comparison.

## The full frozen grid

| z | MTS best | Independently fitted ΛCDM best | 68% ranges | 95% ranges |
|---:|---:|---:|---|---|
| 0 | 0 | 0 | Identical limit | Identical limit |
| 0.1 | +0.801 | +0.992 | Separate | Overlap |
| 0.5 | +2.310 | +2.680 | Separate | Overlap |
| 1 | +2.204 | +2.472 | Overlap | Overlap |
| 2 | −0.003 | +0.097 | Overlap | Overlap |
| 2.33 | −0.881 | −0.812 | Overlap | Overlap |
| 3 | −2.677 | −2.650 | Overlap | Overlap |

In particular, the opposite central signs at z=2 are not a robust sign prediction: both models allow either sign. See `overlap.csv` for the complete numerical ranges. Predictions at different redshifts are correlated.

## What was propagated

- Same Stage48 full-covariance training likelihood for both: 1,624 noncalibrator Pantheon+ magnitude rows and 13 DESI DR2 BAO entries; no SH0ES absolute calibration, independent H₀ prior, or redshift-drift measurements. The SN offset and BAO scale were re-profiled at every evaluated shape. Reproduced the original minima: χ²=1465.13071 (MTS) and 1470.56276 (ΛCDM).
- For each redshift we projected the **joint** scalar likelihood in (Ωm, μ²) onto the single reported drift, rather than varying either parameter while holding the other fixed. The parameterization changes no likelihood. ΛCDM profiles its own Ωm. We did **not** use the Hessian of the free-Λ scalar fit for the Λ=0 branch. Δχ²=1 and 3.84146 give conventional asymptotic one-observable ranges, not Bayesian credible intervals or simultaneous coverage for the whole curve ([profile-likelihood methodology](https://arxiv.org/abs/1007.1727)).
- The scalar search covers the connected contours around the retained minimum, not arbitrary disconnected theories: 289 directly calculated surface nodes, 9×9 versus 17×17 refinement, an enclosing boundary above Δχ²=5.43 and direct original-likelihood checks at the extrema. The largest coarse-to-final drift change is 0.000029 cm/s. Both levels, both models and every nonzero redshift give 48 endpoint checks. For the eight z=0.5 endpoints we separately recomputed the covariance-weighted likelihood using Cholesky solves and, for MTS, tighter integration and boundary shooting.
- The predictions use Δv=c Δt₀ H₀[1−E(z)/(1+z)] for the retained comoving metric clocks ([Loeb 1998](https://arxiv.org/abs/astro-ph/9802122)). **H₀=70 km/s/Mpc is conditional, not measured by these data with a free ruler and magnitude offset.** There is no unconditional absolute cm/s interval from this shape-only likelihood. At fixed dimensionless shape all table entries scale with H₀/70. This is not a rescaling at fixed dimensionful scalar mass, nor a forecast including peculiar accelerations, instrument drift or instrumental measurement noise.

## Same data do not mean independent errors

As a separate *local sensitivity check*, perturb the same training observations in both fits. If H is the observed Hessian of the nuisance-profiled χ², G the drift gradient, J the derivative of the profiled predicted SN/BAO means and C their covariance, the linear response to data noise is 2 G H⁻¹ Jᵀ C⁻¹. Differencing those response vectors before contracting with C preserves the cross-model covariance. At z=0.5, the local training-noise standard deviations are 0.191 (MTS) and 0.104 (ΛCDM) cm/s, with correlation +0.543. The local standard deviation of their **difference** is 0.161, not the independent quadrature sum of 0.218. This is a linearized repeated-training diagnostic, not an independent observation, discovery significance or replacement for the nonlinear profile ranges. Halving the numerical derivative steps changes any reported standard deviation by less than 0.000001 cm/s.

**Next observational question:** can the *shape* across multiple redshifts distinguish the forecasts after allowing a common unknown H₀? Predefine the redshift combination and a measurement-error scenario before testing it; profile the common scale, retain cross-redshift correlations, and report the precision needed rather than assuming it is achievable.

**Files:** `pointwise-bands.csv` and `overlap.csv` give the ranges, `endpoint-witnesses.csv` records the parameters attaining them, `paired-training-sensitivity.csv` and `paired-checks.json` give the local shared-data check. `training-receipt.json`, `independent-half-redshift-check.csv` and `seal.json` connect these results to the frozen inputs and validation. No prior checkpoint edits, external data acquisition, new calibration, or publication.
