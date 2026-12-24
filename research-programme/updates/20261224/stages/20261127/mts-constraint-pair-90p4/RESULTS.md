> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# A simpler stress law exposes an inherited energy mismatch

**The most useful result is a distinction, not a better fit.** On 211 fully supported phase windows from 89.74375 to 90.4 conformal Mpc the pressure needed to conserve the averaged heavy current is close to the change in canonical pressure obtained by averaging the wave. The corresponding energy **change tracks well, but its absolute level does not**. On the fine grid the energy difference starts at 99.895% of its peak magnitude and moves by only 0.457% of that peak during the supported window. This identifies a preparation/early-history test that later refinements of the waveform cannot replace.

## Whole-constraint and photon control

Re-evolved both saved matched and resolved states from 89.65, with their own incoming constraints, both gravity routes, the same phase memory and 77 microscopic bins. Added a read-only observer to the retained equations. All compared dense observations, physical-current series and tile-end arrays were bit-identical to the corresponding archived runs (7,681 or 15,361 epochs per branch). Contracted the complete energy, longitudinal current, shear and geometric inputs without using the archived later curvature as the prediction. Nine source groups and 36 signed work columns reassemble the two independent gravity equations. See [the equations](PROTOCOL.md), [orbit checks](evidence-001.zip) (archive member: `native-checks.json`) and [signed results](evidence-001.zip) (archive member: `component-scores.json`).

| Joint visibility-weighted photon discrepancy, % of original launch contrast | p16 | p32 |
|---|---:|---:|
| Existing coupled calculation | 0.634370 | 0.634325 |
| Reassembled from gravitating matter and geometric terms | 0.634370 | 0.634325 |
| Incident forcing only on **both** branches, with the incoming differences carried | 0.632566 | 0.632526 |
| New combined-load equation, evolved live with all bins | 0.634370 | 0.634325 |

The incident-only forecast no longer supplies the later resolved photon source. Its p32 vector error is 0.00393 percentage points, or 0.619% of the actual gap vector. On the matched branch alone the error is 0.00956% of its vector, but on the much smaller resolved branch it is 16.94%. Do not mistake the accurate net magnitude for equally accurate physics on both branches. With the original 0.5% physical gate, the matched versus resolved photon discrepancy still misses. The pre-window photon vector has magnitude 0.21277 points and the new window 0.45471; they add as vectors, not as magnitudes. The unchanged cold cosmology supplies the normalization, not a fictitious cold wave. The two no-memory controls are internal checks, not new cold-universe fits.

## One less independent stress history

For conformal expansion H, K=k², density rho, heavy enthalpy difference W=rho-v², and mean-minus-wave specific current delta, the two compensating energy variables enter gravity only as **Z=rho(e+3H delta/K)+X**. Their summed law is

    Z' + H Z = [-1+3(H'-H²)/K] rho delta + 3H W(Psi-Phi) - 3W' Phi .

The separate fast current derivative and the explicit expansion clock mismatch cancel. This follows from the retained equations, without fitting a coefficient or assuming both gravity constraints already agree. Integrating it first on supplied matter and currents reproduced the change of Z on both routes. Then the new solver discarded the two old energy histories, initialized Z once, and evolved the remaining phase mean and Z with matter, metric, lagged radiation and spectral shape. On p32 its full photon vector differs from the old one by 4.16e-8 launch-normalized percentage points. This is a validated simplification of the closure; an equivalent change of variables cannot cure its physics. [Derivation](COMBINED-LOAD.md) · [live solve](LIVE-TEST.md) · [live checks](evidence-001.zip) (archive member: `live-scores.json`).

## Test against the wave's own stress

Use the trailing pi in the saved phase and normalize the canonical stress by rho *before* averaging, as for the retained current. This statement fixes the particular comparison; it is not a claim that every covariant prescription averages this way. On each physical orbit we predicted the difference between the conserving compensator and the literal change average-minus-instantaneous, including the pieces that arise because evolution and averaging do not commute.

- **Pressure:** Peak difference is 0.05659% of the peak required compensating pressure, on both gravity grids and both routes. The derived expression reconstructs the discrepancy itself to better than 3.3e-7% of peak discrepancy. The phase-clock and expansion terms alone miss about 65% of it. The explicit microscopic current and pressure terms nearly cancel; attributing the result to either in isolation would give the wrong physics. [Pressure derivation](PRESSURE-IDENTITY.md) · [data and omission tests](evidence-002.zip) (archive member: `pressure-scores.json`).
- **Energy:** The peak difference is 43.72% of the peak required compensating energy, or 67.79% of the peak direct average-minus-instantaneous energy. **These are percentages of a correction, not of the universe's energy or of the total heavy energy.** The difference's drift over the window is only 0.2743% of the required energy's own change. Propagating the derived energy-balance difference from the carried first-center load predicts this drift to better than 0.000012% of the drift on both routes and grids; the p16/p32 change is 0.00015% of the drift. The first-center value was supplied by the previously carried load and canonical history, not predicted by this last integral. It was not fitted to the later energy or photons. [Energy derivation](ENERGY-IDENTITY.md) · [energy comparisons](evidence-001.zip) (archive member: `energy-scores.json`).
- Neither the 43.72% level mismatch nor the much smaller pressure mismatch has been applied as an extra force. The tests are internal, conditional on the histories. They do not establish that this energy offset causes the photon discrepancy, and the 0.5% target was not changed.

## Decision and next test

Go back to the actual preparation at the 89.148503803-Mpc switch. Carry the fully and partially populated causal phase windows, the initial compensation and the ordinary wave energy on their own metric. Account explicitly for the separate metric-work initialization at 89.65 (zero *physical* extra work there is not necessarily zero total compensation). Freeze an **absolute** first-full-window energy difference before comparing with this stage's first center. Disentangle any term fixed by the pre-switch history from the constant-entry prehistory convention and from the later conservation work. Do not set the difference to zero by adopting a new normalization. Only if a parent-derived preparation changes the stress should its photon prediction be rerun; otherwise retain the difference as a specific limitation of the closure.

All results are local. No new experimental downloads, fits, publication, changes to previous checkpoints, or persistent workers. Reproduction order with one numerical thread: replay.py, contract.py, incident_pair.py, project_pair.py, comparison.py, combined_load.py, load_scores.py, live_load.py, live_photons.py, live_scores.py, pressure_diff.py, pressure_scores.py, energy_diff.py, energy_scores.py. verify_pair.py verifies the saved evidence without rerunning the evolution.
