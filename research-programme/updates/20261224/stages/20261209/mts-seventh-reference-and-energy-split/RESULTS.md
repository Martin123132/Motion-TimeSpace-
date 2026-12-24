> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# Two misses, two different mechanisms

**192–224:** the saved reference already misses. Its ordinary-matter response is too small to account for that. The residual sits in the gravity readout of a near cancellation between the wave's energy and current. **448–480:** the reference passes, but changing how the integrated scale enters the wave stress pushes the forecast above threshold. Most of that later shift comes from an explicit mass coefficient, not from the wave changing its motion.

These are saved sample indices and internal simulation comparisons. All numbers use each interval's sealed ruler. Percentage points (pp) below refer to signed projections of complex vectors; they add only when projected on the same stated direction. No extension, fits, resets, reclassification of guards, or new observations.

## Earlier reference: which equation carries the miss?

On primary p32, along the earlier saved nominal residual, the gravity term supplies **+0.671400 pp**, and the ordinary response **−0.001550 pp**, leaving **0.669850%**. Even removing the entire ordinary vector (magnitude 0.002065 pp) cannot take gravity below 0.5%. Gravity splits into reconstructed wave **+1.408707**, source bank **−0.736582**, and the saved geometry/matter adjustment **−0.000725** pp. The wave's compact energy, current and shear projections are **−2613.946740**, **+2615.255138**, and **+0.100309** pp. These are large relative to the tiny residual ruler, not huge physical energy changes. They explain why separate unsigned estimates give a misleading answer. The longer-history part of the wave is reconstructed from averaged constraints; this split localizes the issue but does not independently validate that reconstruction.

| Saved sample interval | Ordinary solution | Average sources first | Average instantaneous constraint first |
|---|---|---:|---:|
| 192–224 | energy constraint | 0.746969% | **0.669850%** |
| 192–224 | momentum evolution | 0.001302% | 0.332661% |
| 448–480 | energy constraint | 0.611676% | **0.416199%** |
| 448–480 | momentum evolution | 0.001434% | 0.290324% |

Only the bold column entries on the energy solution are the **retained nominal** scores. For each route, with exterior potential P, ordinary slip L and ordinary current V, the route remainder is the endpoint and expansion work of Φ−P−C, where C is the ordinary energy-constraint potential. It vanishes on the energy solution. The reported diagnostic adds the ordering-specific exterior gravity to the endpoint and expansion work of Φ−P plus L, minus current work. The raw momentum solution satisfies its own evolution equation by construction (integrated residual below 1.3e−8 pp on all cases). Its smaller corrected residual does not erase the disagreement between routes. The early p16 nominal is 0.669916%; the cold nominals are 0.13457% early and 0.13531% late on both grids.

## Later forecast: two explicit effects reinforce

For D the damped stress and u the fractional scale change, the exact outer-stress change is M + uD + uM. M includes the change in field trajectories at the old coefficient and the explicit change of (a m)² evaluated on the updated fields. The particle mass m stays fixed. The microscopic histories and forces do not change. Transfer each term separately from the original launch before projecting on the combined-minus-damping direction.

| Primary p32 / 448–480 | Energy only (pp) | Energy + current (pp) |
|---|---:|---:|
| Mass-induced **field** response | −0.019137 | −0.019262 |
| Explicit change in (a m)² | +0.299771 | +0.299772 |
| Explicit stress normalization | +0.134806 | +0.134785 |
| Mass–normalization interaction | −0.00000001 | −0.00000001 |
| **Net vector shift** | **+0.415440** | **+0.415295** |

With both energy and current retained, the residual magnitude goes from **0.316145%** (damping) to **0.599532%** (combined). The change in magnitude is smaller than the vector shift because the correction is not parallel to the damping residual. Adding the mass effect alone would give **0.477557%**, and normalization alone **0.395256%**. Neither single-factor diagnostic crosses 0.5% on its own; together they do. These are attributions of the tested miss, not new accepted arms. At 192–224 the same cases give 0.682748% and 0.788493%, respectively, versus 0.745233% damped and 0.728599% combined: the later mechanism is not a universal fix.

## Verification and next test

Both heavy meshes and both gravity steps agree on the interpretation. The cold stress increments are exactly zero. All 12 saved nominals replay; across all 36 energy/current/joint comparisons, the factor sum reproduces the sealed shift to within 3.4e−16 pp. Wave/bank source channels close to within 1e−9 pp. Readout-grid thinning changes the stress split by less than 4.9e−14 pp. These are numerical checks on the decomposition, not bounds on model error.

**Next:** test the earlier cancellation without extending. Form the combined constraint numerator (compact energy minus 3ℋ times current divided by twice the squared wavenumber) before averaging. Separate contributions from the wave history reconstructed from averages and the directly represented part; compare with an independently forward-prepared history over their actual overlap, if present. Keep shear, work terms, endpoints and the bank in the same readout. Merely rearranging exact arithmetic should reproduce the old result; the discriminating test is independent history. If no such input covers the disputed region, say so rather than scoring the reconstruction against itself. Keep the later scale prescription unchanged as a control.

[Signed reference routes](evidence-001.zip) (archive member: `reference-routes.csv`) · [gravity components](evidence-001.zip) (archive member: `gravity-components.csv`) · [wave and bank channels](evidence-001.zip) (archive member: `reference-channels.csv`) · [mass and normalization split](evidence-001.zip) (archive member: `stress-split.csv`) · [factor checks](evidence-001.zip) (archive member: `split-checks.csv`) · [test contract](PROTOCOL.md). Local replay: Python 3.13 with `-B`, run `diagnose.py reference`, `diagnose.py stress`, `check_channels.py`, then `verify_result.py`.
