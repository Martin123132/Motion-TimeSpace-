> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# Shared velocity is not the dominant factor in both earlier terms

On the frozen 160–192 trajectory, the error in the canonical normal variable n is the larger direct contributor to v n. The metric potential Φ accounts for almost all of the error in 3 v² Φ. The same velocity error contributes measurably to the first product and very little to the second. The ranking holds on p16 and p32, for primary and interlaced MTS, and for either endpoint order of the exact factor decomposition.

| Interval | Gravity grid | Δv in v n | Δn in v n | Δv in 3 v² Φ | ΔΦ in 3 v² Φ | Joint residual |
|---|---|---:|---:|---:|---:|---:|
| 160–192 | p16 | +0.158479 | +0.311349 | −0.000116 | +0.376607 | 0.758379% (miss) |
| 160–192 | p32 | +0.158477 | +0.311349 | −0.000116 | +0.376605 | 0.758406% (miss) |
| 416–448 | p16 | +0.056202 | −0.033647 | +0.000019 | +0.011340 | 0.286678% (pass) |
| 416–448 | p32 | +0.056205 | −0.033643 | +0.000019 | +0.011340 | 0.286704% (pass) |

Entries for factors are signed percentage points projected onto the **archived net outer-energy error for that window**; their sum covers these two products only. Mass, explicit scale, microscopic energy, current, the nominal gravity residual and original margins are unchanged. The later control is qualitatively different: for v n the velocity has larger vector magnitude than n and their projections on the outer error partly cancel. This projection is not the same as projecting on v n itself; the full vectors are retained. Later the Φ term still dominates the metric product, but its effect along the outer error is only +0.01134 points rather than +0.37661. Cold has identically zero contributions and passes both windows (0.11720% and 0.11784%).

**Size independent of projection.** On earlier primary p32, within v n the vector magnitudes for Δv / Δn are 0.16955 / 0.32532 points. Within 3 v² Φ they are 0.000220 / 0.37808. On later p32 the corresponding pairs are 0.09253 / 0.05951 and 0.000032 / 0.01463. Thus the first conclusion isn't an artifact of projecting a large perpendicular velocity vector onto the wrong axis.

**Method.** Using forecast minus reference at each of the original 769 phase samples, multiply both splits by the same mean explicit coefficient a/r0 from the sealed parent attribution. Split the first product as mean(n) Δv + mean(v) Δn and the second as 3 mean(Φ) (v_f + v_r) Δv + 3 mean(v²) ΔΦ. No division by v and no phase adjustment. The small difference between multiplying individually interpolated reference fields and interpolating the original weighted product is booked to interpolation, not to any physical field. The operator acts on the entire launch with its original entry subtraction; the scored readout uses just the requested last interval. Frozen forces and entry conditions reproduce outer energy/current. Adding all original pieces reproduces the archived signed joint change to within 4.5e-9 gravity points in all twelve cases. The joint tolerance remains 0.5%.

**Next test:** integrate the signed difference of the forecast and reference n equations from the original launch. Separate the direct metric forcing (including both Φ and Ψ), damping, field restoring term and projected force. Test whether the metric-driving error accounts for the n error at 160–192 without spoiling 416–448. Today's product split identifies where the errors enter the energy; it does not establish that n and Φ are dynamically independent.

[Signed factors](evidence-001.zip) (archive member: `factor-vectors.csv`) · [ordering, interpolation and product checks](evidence-001.zip) (archive member: `product-checks.csv`) · [reconstructed gravity decisions](evidence-001.zip) (archive member: `decisions.csv`) · [protocol](PROTOCOL.md). Replay with Python 3.13: `python -B shared.py`, then `python -B verify.py`.
