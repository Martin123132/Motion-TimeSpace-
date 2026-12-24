> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# The earlier launch misses in its third interval; the later launch passes

The original launch preparations at 96 and 352 were integrated through 192 and 448 without resetting fields, updating slopes, or re-zeroing gravity memory at intervening boundaries. All twelve 769-node forecasts were sealed before scoring. The primary decision is for the **new interval on its own**, not the cumulative mean. These are saved-history simulation checks with the other stresses and gravity coefficients held fixed.

| New interval | MTS primary p16 | MTS primary p32 | Cold baseline p16 | Cold baseline p32 |
|---|---:|---:|---:|---:|
| 160→192 (launch 96) | 0.75838% | 0.75841% | 0.11720% | 0.11720% |
| 416→448 (launch 352) | 0.28668% | 0.28670% | 0.11784% | 0.11784% |

Each entry is the joint gravity residual on the unchanged per-interval ruler. The interlaced MTS mesh gives the same decisions. The earlier miss is reproducible on both grids: on p32 it exceeds the threshold by 0.25841 percentage points, against a total allowance below 0.00000064 points. The cold controls pass both intervals. The cumulative MTS primary p32 residuals (96→192: 0.30235%; 352→448: 0.08242%) both pass, but do not erase the earlier interval failure.

## Which term is responsible?

On 160→192, the primary p32 saved reference residual is 0.42731%. Substituting only forecast energy raises it to 0.75813%; substituting only forecast current leaves it at 0.42725%. The joint result is 0.75841%. Across both grids and both MTS meshes, only the earlier third-interval energy-only and joint scores miss (eight of 144 checks). These checks share inputs; they are not independent datasets.

A post-score decomposition of the frozen energy error finds that its **outer wave** contribution is 0.70781 points and its microscopic contribution 0.05774 points on the earlier interval. The signed vectors combine to a magnitude of 0.73439 points; these are changes to the gravity readout, not percentages to add to the reference residual as scalars. The passing later interval is a useful control: its outer and microscopic energy changes are individually 0.42499 and 0.25125 points, partially cancelling to 0.20487 points. No prediction was revised after scoring.

## Verification and next step

The original 513 samples of each forecast replay to better than 7.4e-13 of the corresponding channel's maximum within-prefix change (cold stays exactly zero); signed earlier scores replay within 1.7e-9 gravity points. Maximum independent whole-source discrepancy is 5.8e-8 points. The full readout is reconstructed by adding signed contributions and then normalizing. The cold baseline receives no forecast wave stress.

**Next:** on the existing 160→192 and 416→448 paths, separate the outer wave energy error into velocity–momentum, mass–field and metric contributions, accounting separately for the changing scale factor. Check signed sums at both gravity steps and keep the later passing interval as a control before changing any incoming-trend law.

[Pre-score protocol](PROTOCOL.md) · frozen forecasts (not bundled here) · [all scores and margins](evidence-001.zip) (archive member: `scores.csv`) · [post-score signed energy split](evidence-001.zip) (archive member: `energy-split.csv`). Reproduce with Python 3.13: `python -B sixth.py forecast`, `python -B sixth.py score`, `python -B split_energy.py`, `python -B verify.py`.
