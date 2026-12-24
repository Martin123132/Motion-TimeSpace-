> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# Wave shear is too small to explain the late miss

The native wave shear helps on the late window, but by only 0.00000002353 percentage points on the primary p32 calculation. Against the unchanged 0.5% tolerance, the shortfall before this substitution was 0.00907140 points. Even if the direct shear and the response it induced in ordinary matter had both pointed exactly the right way, their **combined magnitudes are only 0.00000003101 points**: about one 293,000th of what was needed. This rules out this particular source substitution on the saved history, not shear in general.

| Sample indices | Gravity step | Previous residual | With native shear | Inherited + new numerical allowance (pp) |
|---|---|---:|---:|---:|
| 192–224 | p16 | 0.27618445% | 0.27618441% | 0.00011902 |
| 192–224 | p32 | 0.27618723% | 0.27618719% | 0.00001574 |
| 448–480 | p16 | 0.50931943% | 0.50931941% | 0.00002303 |
| 448–480 | p32 | 0.50907140% | 0.50907138% | 0.00002075 |

These are primary-mesh, original-response-order scores. The interlaced mesh gives the same decisions. Driving the ordinary response by averaging the instantaneous slip instead gives 0.50856930% and 0.50832125% late on p16 and p32. Cold has exactly zero incremental heavy shear and stays at 0.13457% early and 0.13531% late on primary-order p32. This is a check of a single saved mode, not a new comparison with observations.

## What changed and what did not

The archived forward heavy component supplies only the replacement for the retained companion shear. The direct late p32 constraint change projects −2.368e−8 pp along the prior residual; the induced ordinary response projects +1.483e−10 pp. They partly oppose each other. The propagation uses the original phase-entry state for the ordinary increment, not a reset at either window, and leaves the 77-bin history fixed. See [protocol](PROTOCOL.md) for the density conversion, clock, and placement of the expansion rate inside the phase average.

Over all 24 cases the two phase resolutions and ordinary integration steps change the component sum by less than 8e−17 pp in magnitude difference bounds. Independent split Gaussian integration differs by less than 2.5e−15 pp; using alternate native knots differs by less than 8e−14 pp. These are numerical cross-checks on the replacement, not precision claims for the whole physical model. The larger inherited allowances remain in the verdicts. [Frozen complex increments](evidence-001.zip) (archive member: `frozen-increments.csv`) · [signed decisions](evidence-001.zip) (archive member: `scored-windows.csv`) · [preceding reference](../mts-forward-surrounding-response/RESULTS.md).

**Next discriminating check:** use the saved response operator to bound the *change* in the 77 momentum bins’ density, current and shear under the matched metric drive relative to the original drive. Compare its maximum possible contribution with the remaining 0.00907 pp before a coupled rerun. Do not add the full pre-existing bin stress as a new source. Keep the early window and cold controls. The present result does not say those bins explain the miss.
