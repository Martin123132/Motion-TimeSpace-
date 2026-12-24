> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# Can a published redshift-drift experiment tell the two Stage48 shapes apart?

**Not at our design benchmark with the overall scale free.** If the retained MTS best fit generates the sky, the published radio design plus the usable optical target gives noise-weighted separation **1.392**, short of the preset **3**. Holding this bin pattern, covariance and true H₀=70 fixed would require marginal errors **2.16 times smaller**. This measures prospective resolving power, not which theory the sky favours.

## What we actually compared

The published design is [Martins et al., §3](https://arxiv.org/html/2412.07532v1): ten hypothetical SKA velocity uncertainties from 1% at z=0.1 to 10% at z=1.0. The authors describe these errors as possibly optimistic. We used their diagonal Fisher noise convention and the same fiducial absolute noise for both theories, **not** their parameter priors or Fisher parameter errors. [Cristiani et al., Table 4](https://doi.org/10.1093/mnras/stad1007) gives the seven optical targets and their uncertainties for 1500 h over 25 years in the favourable observing cadence. Only QID 552772 (z=2.999) is inside the signed-off background range; the next is z=3.240. Its 10.4 cm/s error over 25 years corresponds to 4.16 cm/s per decade. We did not move targets, reassign their observing time, or score the six out-of-range predictions.

The forecast uses the existing flat parent-scalar Λ=0 branch and its comparably trained flat ΛCDM control, observed-redshift and common-metric clock mapping as retained in the handoff. Both inherit their best-fit shapes from the same 1,624 SN plus 13 BAO entries; these are not new drift data. S is the length of the difference between two **noiseless** predictions measured in the proposed noise covariance, after choosing the competitor's positive drift scale. A distance of 3 is a design benchmark, not a model-selection significance. No physical parameter of the generating branch was re-fitted.

| MTS best-fit sky; ΛCDM competitor | S, fixed ΛCDM shape, scale free | S, shape anywhere in its 95% training interval |
|---|---:|---:|
| Radio alone, published bins/errors | 2.471 | 1.368 |
| In-range optical target alone | 0 | 0 |
| Radio + in-range optical, published errors | 2.474 | **1.392** |
| Same bins, imposed +0.25 radio-bin correlation | 1.863 | 1.201 |
| Same bins, independent noise, free additive zero point per instrument | 1.049 | **0.343** |

The single optical point gives zero *shape* information by itself because both models predict the same sign and can match one number by changing scale. It adds a little to the radio information if its zero point is known. With independent instrument offsets it adds none. Correlation and offset rows are separate stress tests, not published estimates of achieved performance. There is no measured calibration covariance in this calculation.

## Why the separation changes

- The closest eligible flat ΛCDM fit is at its lower training boundary, Ωm=0.289122 (Δχ²=3.84146); the shared amplitude is 0.778453. That corresponds to H₀≈54.5 for the alternative against an illustrative true 70. No H₀ prior was imposed: the training data fixed shapes with a free SN offset and BAO length. Absolute scaling is a testable degeneracy, not a measurement of a low H₀.
- Dropping just z=0.1 takes the forward joint score from 1.392 to 0.666 **after reoptimizing**. At that bin the proposal's fiducial absolute error is only 0.01005 cm/s per decade. Removing each of the other radio bins individually gives 1.283–1.388. These overlapping loss-of-information diagnostics are not independent percentages and must not be added.
- In reverse, comparing only the two central shapes gives 3.017. But an eligible scalar alternative (Ωm=0.3043120, μ²=0.0001, training Δχ²=5.43065 < 5.99146) already gives **S≤0.000125** for the best possible competitor, since a minimization cannot do worse than this example. Doubling μ² approximately doubles that witness's residual. The finite lower mass was a numerical bound, not a physical prediction. A ΛCDM-like observation therefore cannot distinguish the *whole* retained scalar family this way.
- This is not a statement about the full optical campaign or all possible MTS parameters. In particular the 2.16 factor is conditional on the retained best-fit MTS sky, known instrument zero points and uniform scaling of errors; it corresponds to neither an exposure forecast nor a rejection of either theory.

## Reproduce and continue

`python -B reach.py` checks its frozen protocol and input hashes, reloads the original expansion and training likelihood and regenerates the numerical outputs (or checks existing outputs byte for byte). `python -B verify.py` independently reconstructs the diagonal forward score and its upper/lower comparisons, checks the one-point and common-redshift controls, and seals this stage. Files: all inputs (not bundled here), [signed predictions and marginal errors](evidence-001.zip) (archive member: `retained-bins.csv`), [both directions and controls](evidence-001.zip) (archive member: `reach.csv`), [bin influence](evidence-001.zip) (archive member: `radio-bin-influence.csv`), [numerical checks](evidence-001.zip) (archive member: `verification.json`). No measurements of redshift drift were read.

**Next test:** keep the survey bins and errors fixed and derive how tightly an independent absolute expansion-rate calibration would have to constrain the shared scale to reach S=3. Do this first as a hypothetical precision scan centred on each generating value (no actual H₀ data), both with and without instrument zero points. Check the infinite-precision limit first: if even that cannot reach 3, there is no finite calibration precision that can.
