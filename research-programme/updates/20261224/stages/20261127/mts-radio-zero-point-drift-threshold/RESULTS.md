> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# Radio zero-point requirement with a free optical offset

**The radio zero point must be independently known to about 0.04287 cm/s per decade (1σ) or better** for the retained best-fit MTS sky to reach combined distance 3 from training-eligible flat ΛCDM if H₀ has 5% independent uncertainty. That is about 0.429 mm/s of accumulated velocity shift over ten years. It is the uncertainty on **one offset shared by the ten radio bins**, not the per-bin statistical error, an offset per year, or a claim about achieved SKA calibration.

| Independent H₀ input, centred at 70 km/s/Mpc | S, radio offset unconstrained | Largest radio 1σ error giving S=3 (cm/s per decade) | S, radio zero point known exactly |
|---|---:|---:|---:|
| 5% (±3.5 km/s/Mpc) | 2.070 | 0.04286763 | 4.332 |
| Exact H₀ (control) | 2.434 | 0.08345014 | 15.798 |

Keeping H₀ exact almost doubles the permissible calibration error, but it does not remove the need for a calibrated radio zero point. In the 5% case a 0.050 cm/s error yields 2.842; 0.025 yields 3.575. The free optical offset can absorb the entire residual at the single usable optical redshift. Its statistical error and source redshift were not changed.

## What supplies the score?

| At the threshold | Alternative Ωm | Alternative H₀ | Fitted radio shift (cm/s per decade) | Drift χ² | H₀ χ² | Radio calibration χ² |
|---|---:|---:|---:|---:|---:|---:|
| 5% H₀ | 0.311429 | 63.557 | −0.076453 | 2.431 | 3.388 | 3.181 |
| Exact H₀ | 0.320284 | 70.000 | −0.145455 | 5.962 | 0 | 3.038 |

These shifts are added to the competitor's predictions; they are not estimated instrument biases. Columns sum to 9 before rounding. The 5% crossing is interior to the flat ΛCDM training interval; the exact-H₀ crossing lies at the upper edge. Neither result fixes the competing matter density at a previous best fit. The score of 3 belongs to the combined hypothetical experiment, not the drift observations alone. The [earlier low-mass reverse control](../mts-independent-h0-drift-threshold/RESULTS.md) remains valid: starting from a ΛCDM sky, allowing extra offsets or loosening H₀ cannot eliminate an already viable MTS witness.

## Derivation and verification

At fixed cosmological shape, write y for the MTS radio velocities, t for the alternative radio template at H₀=70, A for its H₀ divided by 70, and b for a common radio offset. Write τ for its independently calibrated uncertainty about zero and f for the independent H₀ fractional error. With the diagonal published uncertainties, inverse variances wᵢ, W=Σwᵢ, and weighted means marked with bars, minimizing over b gives

    χ²(A) = Σ wᵢ[(yᵢ−ȳ)−A(tᵢ−t̄)]² + (ȳ−A t̄)²/(1/W+τ²) + (A−1)²/f².
    b_best(A) = [τ²/(1/W+τ²)] (ȳ−A t̄).

Only the radio *mean* loses weight as τ increases; within-radio shape information survives. The optical residual vanishes after fitting its independent offset. Minimize the quadratic over A for f=0.05, or set A=1 exactly in the control; then minimize over the full previously allowed flat ΛCDM matter-density interval. At each shape and A the score cannot increase as the radio prior loosens, and this also holds after minimization. The crossing is therefore the maximum permitted uncertainty.

A second calculation retained all eleven bins and explicitly fitted both instrument offsets with an additional radio calibration row. Across 20 cases the profiled squared distances agreed within 5.1×10⁻¹³. Both unconstrained-radio limits reproduce the saved control. Loosening/tightening each threshold by 0.1% gives 2.99894/3.00106 (5% H₀) and 2.99899/3.00101 (exact H₀). No drift, H₀ or instrument calibration data were acquired or fitted.

[Frozen design](PROTOCOL.md) · [thresholds](evidence-001.zip) (archive member: `thresholds.csv`) · [full scan and score split](evidence-001.zip) (archive member: `profile.csv`) · [verification](evidence-001.zip) (archive member: `verification.json`). Run `python -B radio_calibration.py --seal` to check the input seal and replay the calculation.

**Next empirical question:** do independent calibration observations actually bound the common, decade-to-decade radio velocity offset to this level? Compare like units, baselines and common versus per-object errors; a short-term clock specification or a projected detection sensitivity alone does not answer that question.
