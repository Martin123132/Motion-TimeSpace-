> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# Both continuous launches pass through 160 and 416

Using only the original entry states and incoming trends, the projected wave stress passes the 0.5% gravity test for both full windows **and each half separately**. There was no new state or incoming slope at 128 or 384. All 12 histories (2 launches × 2 gravity steps × primary MTS, interlaced MTS or cold control) were frozen before comparison. This measures stress propagation against saved simulation histories with the background clock and other stresses held fixed; it is not an observational fit.

| Preparation | Gravity grid | First half | Second half | Full window |
|---|---|---:|---:|---:|
| MTS primary, 96→160 | p16 | 0.06099% | 0.29257% | 0.16168% |
| MTS primary, 96→160 | p32 | 0.06098% | 0.29255% | 0.16167% |
| Cold, 96→160 | p16 | 0.06500% | 0.08231% | 0.07264% |
| Cold, 96→160 | p32 | 0.06500% | 0.08231% | 0.07264% |
| MTS primary, 352→416 | p16 | 0.09857% | 0.10305% | 0.05985% |
| MTS primary, 352→416 | p32 | 0.09859% | 0.10307% | 0.05984% |
| Cold, 352→416 | p16 | 0.06536% | 0.08275% | 0.07304% |
| Cold, 352→416 | p32 | 0.06536% | 0.08275% | 0.07304% |

These are joint energy-and-current residual magnitudes, as percentages of the unchanged integrated heavy normalization. The interlaced MTS mesh gives the same results to the displayed precision. The full-window number sums the **complex signed** contributions before taking a magnitude; it is not the mean of two percentages. There is genuine partial cancellation in the later window, but neither half needs cancellation across the midpoint to pass.

**Where the error grows.** On primary p32 the earlier launch rises from 0.06098% to 0.29255%. In its second half, substituting the forecast energy moves the complex gravity readout by 0.23848 percentage points of the ruler, versus 0.000062 points for substituting current alone. The saved reference itself has a 0.15547% residual there. These are magnitudes of different signed vectors, not additive scalar errors. The earlier second half is the useful stress test for any extension.

**Checks.** Both energy and current were also substituted separately while retaining the saved other channel. All 108 scores pass including the ordinary-response and numerical allowances; they are not 108 independent datasets. The original first-half joint results replay within 1.2e-9 percentage points. Maximum difference against independent whole-source substitution is 2.2e-8 points; the largest total allowance is 0.0000061 points. The cold control has exactly zero added wave stress. The continuous gravity integral starts once at launch; its midpoint memory is carried into the second half. Signed channel and time-segment additivity are independently checked.

**Next discriminating test:** extend these same launches by one more 32-index interval to 192 and 448 with no refresh. Score the new interval separately before interpreting the cumulative residual; compare energy and current separately, especially at 160→192. Do not change the tolerance or infer longer-range accuracy from these two windows.

[Protocol](PROTOCOL.md) · freeze receipt (not bundled here) · [all 108 scores](evidence-001.zip) (archive member: `scores.csv`) · [launch checks](evidence-001.zip) (archive member: `launch-checks.csv`). Replay with Python 3.13: `python -B continuous.py forecast`, then `python -B continuous.py score`, then `python -B verify.py`.
