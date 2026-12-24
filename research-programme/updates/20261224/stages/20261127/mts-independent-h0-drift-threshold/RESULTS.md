> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# How precisely must an independent H₀ measurement calibrate the redshift-drift test?

**Forecast answer:** if the best-fit Stage48 MTS curve generates the eleven-bin drift signal and the two instruments' additive velocity zero points are known, a Gaussian measurement centred at 70 km/s/Mpc needs **1σ uncertainty ≤5.8105 km/s/Mpc (8.3007%)** to reach a combined noise-weighted distance of 3 from every training-eligible flat ΛCDM shape. If each instrument has its own unrestricted zero point, **even knowing H₀ exactly is insufficient**.

| Instrument zero points | No independent H₀ | 10% H₀ error | 5% H₀ error | Exact H₀ | Largest 1σ error reaching 3 |
|---|---:|---:|---:|---:|---:|
| Both known | 1.392 | 2.611 | 4.333 | 15.799 | 8.3007% |
| One freely fitted per instrument | 0.343 | 1.562 | 2.070 | 2.434 | None |

**What makes the crossing happen?** At the known-zero-point crossing the competing flat ΛCDM shape has Ωm=0.289122 and H₀=54.626 km/s/Mpc. The drift contributes 1.999 and the independent H₀ measurement contributes 7.001 to the total squared distance of 9. The drift alone does **not** reach 3 there. Tightening or loosening the threshold uncertainty by 0.1% gives 3.00234 or 2.99767. At exactly known H₀ the closest Ωm moves to the *opposite* edge, 0.320284: keeping the original alternative frozen would have overstated separation.

With free offsets and exact H₀ the optimizing shifts are −0.1473 cm/s per decade for radio and +0.5662 cm/s per decade for optical (offset added to the alternative). One optical target cannot constrain shape when its own offset can absorb any residual. A radio-only replay then yields the same score throughout. The remaining within-radio shape difference does not reach 3 at the saved errors. These fitted shifts are **not measured instrument biases**.

**Reverse direction:** if the saved flat ΛCDM curve is the sky instead, a previously training-eligible low-mass MTS curve with exactly the same H₀ leaves distance at most 0.00411 with known offsets, or 0.000920 with free offsets. Those explicit examples also bound the best achievable model separation from above for any looser H₀ input. This is a test of the particular MTS prediction, not a symmetric test against the entire scalar family.

## Calculation and independent checks

Hold fixed the [previously verified survey design](../mts-published-survey-drift-reach/RESULTS.md), all eleven signed model values at the generating best fit, velocity errors and diagonal covariance. The independent H₀ information is a prospective Gaussian observation with mean equal to the assumed truth, independent of the velocities and SN/BAO training. No observed H₀ data, new survey data, telescope time, training fit, or calibration bias model was introduced. Dimensionless expansion shapes and the saved radiation prescription are unchanged when varying their common physical scale. The errors and offsets in the velocity table are cm/s per decade; H₀ and its absolute error are in km/s/Mpc.

For a given Ωm, divide the truth and the alternative template by their bin errors *after* subtracting their respective inverse-variance-weighted means within each instrument if offsets float. Call the resulting vectors y and t. Set K=t·t, a=(t·y)/K, D²=‖y−a t‖². With fractional H₀ uncertainty f, minimizing over the alternative amplitude A gives

    S²(Ωm,f) = D² + (1−a)² / (f² + 1/K).

This follows by completing the square in D² + K(A−a)² + (A−1)²/f². All fitted amplitudes are positive. Taking the minimum over the full permitted Ωm interval gives the reported score. For each Ωm the score cannot decrease when calibration tightens, so the minimized score cannot either. Consequently the exact-scale ceiling rules out a crossing with free offsets; it is not an extrapolation from a finite grid of calibration errors.

The independent implementation appended H₀ as a data row and solved directly for the scale and instrument offsets, re-searching the allowed matter-density interval on a different mesh with local refinement. It reproduced every profile point, including both old free-scale limits. [Precision scan and χ² split](evidence-001.zip) (archive member: `profile.csv`) · [thresholds](evidence-001.zip) (archive member: `thresholds.csv`) · [reverse witnesses](evidence-001.zip) (archive member: `reverse-bounds.csv`) · [frozen protocol](PROTOCOL.md). Reproduce with `python -B calibrate.py` from this folder.

**Next:** leave the lone optical zero point free, replace the two extreme radio assumptions by a finite radio zero-point uncertainty, and derive how precisely it must be known for a 5% H₀ measurement to reach 3. Use exact H₀ as a control. That would put the remaining instrumental requirement in cm/s per decade without claiming any instrument already achieves it.
