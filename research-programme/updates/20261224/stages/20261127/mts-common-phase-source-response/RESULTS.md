> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# Incident gravitational sources improve the accumulated curvature but not the instantaneous rate

27 November 2026. This is a saved-trajectory test of the heavy-wave to averaged-fluid junction. One Fourier mode, the same cold and MTS cosmologies, 77 momenta, two gravitational time steps (p16/p32), no new coupling or fit. The two gravity equations predict a change in curvature from energy and an evolution rate from current. If they describe the same perturbation those two routes should agree. The earlier heavy-only calculation did not include the surrounding input terms in its phase average. Here we apply the same average to those terms and check its consequences rather than inserting the measured difference.

### Instantaneous test

At the switch on p32, the heavy-only rate mismatch is **4.128%** of the required heavy momentum-rate correction. Including the explicit incident gravitational sources (U, Fq, Q) gives 3.291%; also including the explicit matter and radiation inputs gives **3.364%**. The independent reconstruction gives 3.345% for this last prescription. The same smoothing rule gives only 0.044% in the cold control at the switch (below 0.08% across the nine primary and interlaced centers). The signed MTS-minus-cold result is 3.340% at equal scale factor. The 0.5% instantaneous gate fails on both grids. Adding saved dynamical and bin terms does not fix it (3.316% on p32); averaging the complete equations and recovering the given trajectory is an algebraic check and is not counted as a closure. See [frozen equations and candidate definitions](PROTOCOL.md) and [signed readouts and omission tests](evidence-001.zip) (archive member: `scores.json`).

### Does the error accumulate?

From a common curvature at the left edge, the signed separation of the two routes obeys R′ + H R = D − M. Integrate this with its decaying memory factor. Independently reconstruct the energy-implied curvature from the recorded particular wave, integrate the other curvature directly from momentum and slip, and subtract. The reference uses the same background and sources; this is not an independent astronomical measurement.

In the latter half (89.101919–89.148504 conformal Mpc), on p32 the peak accumulated mismatch is **2.443%** for heavy alone versus **0.312%** with the incident gravitational and matter terms (independent check **0.311%**, p16 **0.306%**). Cold gives 0.042%. The unsigned envelope reaches 0.653%: ignoring the direction of the complex response would not establish this result. See [half-window results](evidence-001.zip) (archive member: `cumulative-scores.json`).

We froze an earlier start at **89.055306** and carried R into the already tested half, without zeroing the midpoint. This covers phase −π to 0: one period of the leading quadratic stress, not a full 2π oscillation of the underlying field. Absolute scales for the p32 peak tests: the original half-window integral of |heavy momentum correction| is 3.91236e−16; the full-window scale is 7.82667e−16, both with the same Hubble attenuation. These are small curvature changes, not percentages of the total metric or the observed sky.

| Peak accumulated discrepancy | Full-window scale (p32) | Original, stricter scale (p32) |
|---|---:|---:|
| Heavy MTS, heavy source alone | 1.181% | 2.364% |
| Heavy MTS, including incident gravity and matter | 0.1342% | 0.2685% |
| Independent reconstructed MTS, same terms | 0.1340% | 0.2682% |
| Cold control, same rule | 0.0422% | 0.0844% |
| MTS minus cold, signed before taking peak | 0.1400% | 0.2801% |

The complete incident prescription carries a nonzero 0.2167% of the old scale into the second half and finishes at 0.1505% on that scale; both grids pass the two predeclared accumulated tests. The independently reconstructed p16 peak on the full-window scale is 0.1328%. Testing just the gravitational terms gives a p32 peak of 0.2790% on the stricter scale: most of the improvement here comes from gravity, not the small difference made by adding the incident matter. Reproducing the old signed latter-half forecast after explicitly subtracting the carried entry changes it by at most 0.0034% of its original normalization for the complete prescription. This subtraction is a replication check only: the reported full trajectory does not do it.

[Full-cycle results, signed components, refinement and endpoint checks](evidence-001.zip) (archive member: `cycle-scores.json`) · [frozen extension](FULL-CYCLE-TEST.md) · [endpoint support correction](SUPPORT.md). In the earlier calculation the incoming wave fit was evaluated slightly beyond its last selected metric and forcing knots. The full-cycle result uses strictly bracketed interpolation through the switch from the same continuous unaveraged wave control, *not* from the switched fluid. Both sets of packets are preserved and labeled. No claim of independent formation initial data, observational validation or a general bound outside this interval.

**Next test:** linearize the ordinary matter response to the predicted perturbations of the two metric potentials, including their derivative wherever it enters the native equations. Use the inherited ordinary state with zero *increment* at the fixed left boundary; do not reset the physical state or fit an integration constant. Propagate the induced density, current and shear on both cosmologies; feed those terms into both gravity equations and freeze the predicted change in the signed rate residual before scoring the interlaced times. An initialized integrated pass does not repair a wrong instantaneous equation. Do not change the production photon histories on that basis: their last longer-window comparison is still 0.634325% against 0.5%.

Reproducibility: local Python 3.13 with bytecode disabled and one numerical thread. Run capture, response, independent and score; then accumulate and metric_evolution; then cycle_inputs and its --check pass (initial endpoint-support diagnostic); bracket_cycle and its --check pass; score_cycle and verify_common. The cold run used its own earlier complete matter restart, not the reduced 89.0 readout or a zero substitution. No new photon, galaxy or public-release calculation.
