> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# Pressure, shear and driving predict the microscopic current

On both saved fourth windows the physical momentum forecast passes the original 0.5% gravity test **when current is substituted and energy is left at its saved reference**. When both forecasts are substituted, the remaining gravity error tracks the unchanged energy prediction. The apparent benefit of current in the later window in the preceding experiment was largely compensation between two forecast errors.

| Window | Gravity step | Previous current only | Euler current only | Energy only (fixed) | Previous joint | Euler joint | Reference |
|---|---|---:|---:|---:|---:|---:|---:|
| 96–128 | p16 | 27.36430% | 0.02706% | 14.06285% | 14.47930% | 14.07512% | 0.01748% |
| 96–128 | p32 | 27.36413% | 0.02707% | 14.06279% | 14.47922% | 14.07506% | 0.01749% |
| 352–384 | p16 | 29.64203% | 0.13481% | 30.99719% | 11.25945% | 31.01879% | 0.12352% |
| 352–384 | p32 | 29.64186% | 0.13483% | 30.99703% | 11.25941% | 31.01863% | 0.12355% |

These are magnitudes of total gravity residuals on the original common normalization, primary source sampling. Interlaced sampling gives the same result at the displayed precision. The absolute complex gravity error of the current forecast **relative to the reference**, a different statistic, fell from 27.38057 to 0.01292 percentage points earlier and from 29.66380 to 0.02166 points later on primary p32. This is close to the previously isolated outer-current errors, which were deliberately not changed. Cold has no microscopic wave; both cold windows and steps reproduce their original residuals. Two windows, not eight independent physical tests.

## What was predicted

The stored Fourier conventions give microscopic pair current Q=−D(n,f), and differentiating the product with the two leg equations gives

    Q′ + 2H Q = K p + (2K/3) S + W − K X,    K = k_out²,
    W = −D(F_n,f) − D(n,F_f),    F_f = v Ψ,    F_n = −(am)² b Ψ + 3v Φ′.

Here b,v are the background wave and its velocity; f,n are the linear microscopic leg field and normal variable. D is the retained Fourier divergence product, S is its shear projection, and X=3v〈Φ n〉−(3/2)v²〈Φ²〉 is the metric contribution included in the stored pressure convention. Subtracting KX prevents counting that contribution as a physical pressure drive. The signed source budget is stored before scoring: homogeneous dilution and separate integrated pressure, shear, force and metric terms. It is the sum, not the individual magnitudes, that predicts the change. These budget entries are in unnormalized microscopic units; the gravity-facing microscopic history uses the original external a/r₀ normalization.

On each mesh and window we start at the last uniform native knot at or before entry. We transform its stored synchronous fields into the native Newtonian variables there, then advance 782 microscopic modes and the background. Only incoming samples set the linear continuation of the external Weyl driver, frame rate and background H′; the fields, pressure, shear and forces evolve from the equations. No later microscopic fields, current, or measured gravity residual set these forcings. The original preparation and transfer clock are inherited. Integrating the momentum equation with factor a² from the old current entry gives the forecast. The old energy and outer current were copied exactly and verified against the frozen paths, not re-evolved or rescaled.

On primary p32 the relative error in the **normalized microscopic current change itself** fell from 3.15755% to 0.000000642% earlier and from 3.42206% to 0.000000699% later. These small numbers are for a short continuation of the same prepared numerical histories, not independent observational precision. The higher later joint residual is consistent with increasing accuracy: the old current error pointed against the energy error; the equation-derived current no longer supplies that spurious cancellation.

## Checks and next step

The forecast histories and component budgets were hashed before scoring (freeze SHA-256 `396e7325538263c7e4431fc940effa5bb24230c4362e5397ef8d3f6a3bb16cf6`). The differential source balance agrees with the differentiated native product to 2.5e-15 relative to its maximum rate. The integrated trajectory agrees with a separate field contraction, including the homogeneous propagation of the initial offset, to 1.5e-14 of its within-window change. All whole-source checks of the new joint result agreed within 0.0000047 percentage points. Both numerical resolutions, ordinary-response margins and cold controls use the inherited gates.

**Next:** keep the tested current. Separate the fixed energy forecast into its outer and microscopic contributions and use the same predicted microscopic fields to derive and freeze the pair-energy change from pressure, current and metric work. Check each contribution and the joint constraint on the same windows; do not choose an energy correction to restore the old cancellation.

[Protocol](PROTOCOL.md) · [signed histories and budgets](evidence-001.zip) (archive member: `frozen-paths.csv`) · [source checks](evidence-001.zip) (archive member: `source-checks.csv`) · [scores](evidence-001.zip) (archive member: `scores.csv`). Local replay: `python -B momentum.py freeze`, then `python -B momentum.py score`. No feedback simulation, data fit, publication or GitHub change.
