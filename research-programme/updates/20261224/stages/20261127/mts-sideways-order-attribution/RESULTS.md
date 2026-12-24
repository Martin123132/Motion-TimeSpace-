# Why the earlier gravity corrections point sideways

**Finding.** The changing weight on the wave current at the two moving endpoints gives the largest sideways contribution in the earlier seventh and eighth intervals. The integrated work and moving-clock terms oppose it, rather than causing it. The passing later intervals actually have **larger** sideways endpoint currents. What changes is how much the wave energy opposes the current, and how far the correction has already reduced the residual along its original direction.

The quantity measured is the complex gravity-constraint residual in each saved interval, not a new photon prediction or an observed velocity. All terms below use the original launch normalization. “Sideways” is the signed projection perpendicular to that interval’s own saved source-first residual; there is no fitted phase or common lab-frame direction implied across intervals. Numbers in the contribution columns are percentage points.

| MTS, fine gravity step | Endpoint: current | Endpoint: potential minus half energy | Integrated work | Moving clock | Net sideways | Final parallel | Final residual, coarse / fine |
|---|---:|---:|---:|---:|---:|---:|---:|
| Earlier seventh | +0.36759 | −0.00008 | −0.03247 | −0.03576 | +0.29928 | 0.59927 | 0.66992% / 0.66984% |
| Earlier eighth | +0.60242 | −0.14034 | −0.03097 | −0.02564 | +0.40547 | 0.38196 | 0.55711% / 0.55704% |
| Later seventh | +0.46783 | −0.18949 | −0.05416 | −0.05068 | +0.17350 | 0.37831 | 0.41632% / 0.41620% |
| Later eighth | +0.65145 | −0.31057 | −0.02690 | −0.03233 | +0.28164 | 0.24704 | 0.37471% / 0.37464% |

**The two misses are different.** Earlier seventh: even zero sideways contribution would leave 0.59927%, above the 0.5% gate. Earlier eighth: the final parallel component leaves room for 0.32266 sideways points; the actual 0.40547 exceeds this by 0.08281. The later controls have room for 0.32693 and 0.43471, respectively, and stay within it. The coarse and fine gravity steps and both MTS source meshes give the same diagnosis.

**Which input carries this?** Splitting the two endpoint coefficients on the stored history gives:
- Wave current alone: +0.30240 / +0.54260 points (earlier seventh/eighth), versus +0.40563 / +0.58982 (later).
- Wave energy alone: −0.00044 / −0.14034 earlier, versus −0.18889 / −0.30962 later. Within the wave slice this is the −e/2 channel; the separate surrounding history also contributes to the combined potential/energy channel.
- The surrounding sources add roughly +0.060 to +0.066 sideways points at the endpoints in these four cases. The direct incoming adjustment rounds to zero at this precision, not an assertion of exact zero. For cold, no heavy wave is present: the two endpoint channels nearly cancel, the net sideways component instead comes mostly from the work and clock, and the final residual is below 0.136% in all six intervals on both grids.

**Method and checks.** For each complex term T, compute the dot product and oriented area against the same archived pre-correction residual R, scaled by 100/(|R|N). Measure the two ends using the previous stage’s phase average, current coefficient −3H/(2Kd), and potential/energy coefficient 1/d. The recorded left edge already carries its minus sign. Individual edge values are large and largely cancel: it is the signed difference, not one large absolute endpoint, that enters the score. Both quadratures independently recover the archived complex endpoint within 1.3×10⁻¹² percentage points; individual sideways edge components move by less than 0.000010 points when changing quadrature. The uncertainty bound for the unsaved ordinary response from the neighbour study is retained, including its effect on the direction used for projection. Earlier eighth’s net sideways coordinate shifts by at most 0.000002 points under that bound. This diagnoses the saved solutions without any evolution rerun or modification to them. It does not establish why the wave was prepared with this timing.

**Next discriminating calculation.** Keep the phase clock and the two endpoint weights fixed. Use the saved density/current continuity equation to predict the *signed difference between the two wave-energy endpoints* from the current and metric work. Compare earlier versus later seventh/eighth without fitting. That tests the observed loss of energy cancellation directly; the earlier seventh’s parallel shortfall should be tracked separately.

Files here: `comparison.csv` is the compact result for 36 window/model/mesh/grid combinations; `directions.csv` retains perpendicular allowances and uncertainty bounds; `term-projections.csv` gives the original three terms; `endpoint-parts.csv` gives the edge, channel, source and quadrature split; `endpoint-checks.csv` compares to the sealed complex inputs. `PROTOCOL.md` and `seal.json` define the rule and verification. Both sixths are included for context, not as additional independent observations.
