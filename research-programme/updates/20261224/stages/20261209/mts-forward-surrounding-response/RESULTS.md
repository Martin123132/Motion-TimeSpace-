> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# The surrounding response does not close the 448–480 gap

Matching the surrounding geometry and matter to the same native forward wave makes the late residual slightly **larger**. The early control still passes comfortably. This is a signed finite-interval constraint test on the saved simulation, with one retained mode and a 0.5% threshold; it is not a data fit or a change to the archived predictions.

| Sample indices | Step | Wave-only substitution, as saved | Also match surroundings and induced matter | Decision |
|---|---|---:|---:|---|
| 192–224 | p16 | 0.27539% | **0.27618%** | pass |
| 192–224 | p32 | 0.27539% | **0.27619%** | pass |
| 448–480 | p16 | 0.50837% | **0.50932%** | miss |
| 448–480 | p32 | 0.50812% | **0.50907%** | miss |

Primary mesh shown. The interlaced mesh gives the same decisions. Cold stays at about 0.13457% early and 0.13531% late (primary response convention); its signed substitution changes by at most 1.2e−11 percentage points. The late p32 numerical allowance is 0.000021 points, much smaller than the miss.

## Which term matters?

On late p32 the residual needed a reduction of **at least 0.008121 percentage points**. Signed projections along the old residual and the magnitudes of the complex corrections are:

| Replacement | Signed projection (pp) | Magnitude (pp) |
|---|---:|---:|
| Incoming geometry: curvature, slip and current source | +0.00101092 | 0.0021745 |
| Incoming ordinary density, current and shear | −0.00006181 | 0.0008523 |
| Recomputed gravity-induced ordinary response minus the old response | +0.00000023 | 0.0000002 |

The incoming matter helps slightly; the geometry term points the other way. Even if each of these **three grouped vectors** had pointed exactly against the residual, their magnitudes sum to only **0.0030271 pp**, leaving at least **0.50509%**. This bound does not assume that phases are tunable and is not a bound on physics outside these terms.

The exterior readout always averages the instantaneous constraint before scoring. In the primary test the ordinary solver keeps its original convention for translating averaged-minus-instantaneous sources into potentials. As a secondary check, driving it with averaged-minus-instantaneous *potentials* instead gives late residuals of **0.50857% (p16)** and **0.50832% (p32)**; early gives 0.27693% and 0.27694%. Neither ordering changes the verdict. The maximum helpful late p32 shift even under this secondary three-vector bound is 0.003781 pp.

## What was actually matched

- Keep the previously tested native wave energy and current and the existing wave shear. On the native group table use geometry (U,−Q,Fq) and the four incident matter groups (photon/baryon, cold, slow scalar, collisionless). Convert to (U−E/2,J,S,F), in the original specific-energy normalization. Replace their old source bank **and** the corresponding old frame adjustments; do not stack the new sources on top.
- Where the table does not cover the trailing memory, reconstruct incident terms from the archived forcing, not extrapolation. The same conversion on covered native knots agrees to 8e−16 of the relevant channel scales. To drive ordinary matter from its original phase entry, the first average needs slightly more pre-89 wave history than the scored intervals. Recover that memory with the previously checked native momentum equation, reproduce the saved prefix, and compare with the stored field (relative discrepancy below 8.4e−11). No scored interval was extended.
- Evolve the existing linear ordinary response on the retained background from its original zero *increment*. On the energy route the ordinary metric contribution uses C (curvature), V (current), and L (slip): [C] + ∫[ℋ(C+L)−V] dη. Subtract the old induced term and add the new one, carrying the response across both windows without resetting. Absolute native ordinary-state and 77-bin rows are **not** the induced response and are not added a second time. Their supplied history is held fixed; no fully coupled matter/metric/bins rerun is claimed.
- An independent solve driven only by the difference reproduces full response minus saved response within 2.0e−12 pp. A separate absolute-source readout plus the newly evolved ordinary term reconstructs every final signed residual within 1.3e−9 pp. Include original allowances in every decision. Both meshes are numerical checks, not independent physical samples.

**Next discriminating test:** the wave energy and current are native, but the wave shear is still the retained shear. Compute their shear difference directly from the saved stress, transfer it through the slip and the induced response, and bound its possible effect before another evolution. Keep the same early control and both gravity steps. If it is too small, do not tune the verified surroundings to compensate.

[Protocol](PROTOCOL.md) · [signed source and response changes](evidence-001.zip) (archive member: `signed-changes.csv`) · [paired window scores and bounds](evidence-001.zip) (archive member: `window-decisions.csv`) · [previous wave-only result](../mts-native-momentum-prefix/RESULTS.md). Local Python 3.13 replay with bytecode disabled: `calculate.py`, `score_checked.py`, `verify_stage.py`. No external data, publication or GitHub changes.
