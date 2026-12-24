> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# The cancellation survives in the forward wave; the small residual changes

The early MTS wave's energy and current also nearly cancel when taken from a saved forward evolution, not inferred from a gravity average. **The small amount left over is sensitive to the history.** The change reduces the early discrepancy on the common support and increases the later one. This is a same-simulation cross-check with shared physics and metric input, not an independent observational dataset.

## Forward history and support

The sealed 27 November capture (not bundled here) evolved the ordinary and wave fields from the 89.0 Mpc restart. Its heavy source column computes energy and current from the native field, its normal momentum, the background and the forcing; it does not invert phase-averaged gravity to obtain them. The older continuous wave branch (not bundled here) also recorded the field coordinate on either side of 89.0, but not a dense normal-momentum history. These are two different ways to read the native simulation. Neither is an independent galaxy or sky measurement. The two reconstructed wave meshes compare to the **same** native input on a given gravity step.

The original rectangular phase average has moving endpoints. At saved indices **192–224**, its earliest required time is **88.99700033 Mpc**; the retained wave joins its directly represented portion at **89.05530583 Mpc**. The independent stress table begins at **89.0 Mpc**. Therefore only **16 of the 33** averaging windows are entirely covered. The missing region is about **0.827%** of the time-weighted phase width, not a bound on the error. We compare on every covered segment, without setting the missing segment to zero. At **448–480**, all **33 of 33** histories are covered (earliest required time 89.04364823 Mpc). Times quoted for MTS; each cold control uses its own matched clock.

## What the wave actually does

All entries in this table are signed percentage points along the interval's original nominal residual on primary p32. The energy/current columns include their respective gravitational work; shear is kept on the retained history and is included in the joint wave column.

| Indices / support | History | Energy | Current | Joint wave |
|---|---|---:|---:|---:|
| 192–224 / common portion | Reconstructed | −2633.84636 | +2635.15873 | +1.41430 |
| 192–224 / common portion | Forward stress table | −2634.24426 | +2635.15925 | +1.01691 |
| 448–480 / complete | Reconstructed | −3203.74191 | +3205.43094 | +1.80267 |
| 448–480 / complete | Forward stress table | −3203.65032 | +3205.43125 | +1.89457 |

The early signed change is **−0.39739 pp** on p32 (**−0.39732** on p16). Most of it comes from the **instantaneous endpoint and work** (−0.41356 pp on p32), not the older side of the memory integral (+0.01687 pp); the newer memory contributes −0.00070 pp. This argues against assigning all of the early miss to the reconstruction of the older half-cycle. It does not classify the full earlier interval.

For the complete later window, holding the ordinary response, bank, shear and other sources fixed while substituting the forward E,J takes the **nominal diagnostic from 0.41620% to 0.50812%** on p32, and **0.41632% to 0.50837%** on p16. Both meshes give the same verdict at the fixed **0.5%** threshold. The numerical sensitivity allowances are under 0.000024 pp. Cold has exactly zero substitution and its nominal remains about 0.13531% late (0.13457% early). None of this replaces the sealed forecast, including the separate combined scale result of 0.59953% late.

## Why no full early score

We also reconstructed normal momentum by differentiating the recorded native field coordinate, using its own native force and metric. This covers the whole requested time range, but on the **known early overlap** the transferred difference against the directly saved stress is **0.01119 pp (p32)** and **0.07248 pp (p16)**. Both exceed the unchanged **0.001 pp** independent-comparison check. The whole-window field-only numbers in the machine output are rejected diagnostics, not a pass. Extrapolating the direct stress or treating the unmeasured tail as negligible would give a verdict the saved calculation does not warrant.

## Calculation and checks

We formed the numerator before averaging: P = (Z₀ − 3ℋJ/(2k²))/d with Z₀ = −E/2 for the wave. We kept the full work ℋP − rJ/(2k²) + ℋrS/k² − rF, the instantaneous endpoint change and both sides of the memory. The signed wave and individual channels replay the old direct method at its fixed resolution. A separate calculation transfers the **forward-minus-retained source difference first**, comparing direct integration with integration by parts and then against subtraction of the two complete readouts. The largest direct/parts difference on that shift is 5.0e−11 pp, phase-grid difference 3.1e−9 pp, and disagreement with subtraction of separate readouts 1.2e−8 pp. Dropping every other native stress knot changes the shift by at most 2.3e−6 pp. The absolute diagnostic readouts are less precise: direct versus parts differs by up to 1.67e−5 pp, above 1e−7; we do not claim that precision for the absolute split. The gate uses the **sealed nominal plus the directly verified difference**, not the difference of two unchecked absolute magnitudes.

**Next:** recover the short missing pre-89.0 span with the native normal-momentum equation rather than differentiating the field coordinate. Use the saved 89.0 native state for a local backward/forward consistency test and the forward stress table on the overlap for an independent check. Accept it only if it recovers the saved normal momentum and the 0.001 pp stress comparison on both grids; otherwise retain the partial verdict. No longer cosmological evolution is needed for that test.

[Coverage](evidence-001.zip) (archive member: `coverage.csv`) · [wave channels and signed pieces](evidence-001.zip) (archive member: `wave-budgets.csv`) · [forward comparisons including rejected diagnostics](evidence-001.zip) (archive member: `comparisons.csv`) · [certified difference checks](evidence-001.zip) (archive member: `overlap-checks.csv`) · [absolute numerical checks](evidence-001.zip) (archive member: `numerical-checks.csv`) · [protocol](PROTOCOL.md). Replay locally with Python 3.13 and bytecode disabled: `compare.py`, then `check_overlap.py`, then `verify.py`.
