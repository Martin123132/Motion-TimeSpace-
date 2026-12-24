> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# A large photon–baryon exchange term cancels against work already in the matter stress

We derived and checked one part of the second-order conservation relation instead of adjusting a coefficient to pass the photon test. The apparent collision term in the matched density constraint is cancelled by the drag derivative of the baryon kinetic stress and the baryon plus photon momentum conversion. **The cancellation is internal: adding it as a new force or subtracting it from the final photon discrepancy would count it twice.** Photon scattering in the transfer equation remains active.

**Where this matters.** The incident reduction on the fixed 89.65–90.4 conformal-Mpc window reproduces the matched photon vector as a sum of signed source responses. The sum of their individual visibility-weighted vector lengths is 567.36 times the length of their sum on the corrected p32 branch (557.68 on the disabled control). This is a sensitivity to breaking correlated terms apart, not an uncertainty estimate. In projection along the predicted matched discrepancy, in percentage points on the original small-correction scale:

| Input sector | Corrected p32 | Disabled p32 |
|---|---:|---:|
| Energy-constraint geometry U | −29.2495 | −29.8066 |
| Slip geometry Q | −6.9350 | −6.9402 |
| Momentum geometry Fq | +4.8821 | +4.9219 |
| Heavy field | +5.3839 | +5.5216 |
| Cold matter | +4.3821 | +4.5206 |
| Baryons | +20.5923 | +20.5595 |
| Photons | +18.7386 | +18.9595 |
| Explicit collision input | −17.4365 | −17.3703 |
| Collisionless bulk / microscopic bins | +0.09159 / −0.00063 | +0.09145 / −0.00063 |
| Incoming state | +0.00148 | +0.00149 |
| All, including slow and unassigned | **+0.45052** | **+0.45828** |

These columns label inhomogeneous *inputs*, not separately conserved stresses. The slow input is negligible at this precision; the unassigned and null responses vanish. Adding the sectors reproduces both previously frozen photon channels on p16 and p32 to better than 1.6e-9 points. The largest individual vector changes over the two quadratures and two gravity grids are below 3.0e-6 and 1.3e-6 points respectively. With the independently supplied resolved and incoming-photon controls restored, the full reduced p32 result is 0.634283%, against the actual 0.634325%, still above 0.5%. This stage compares two matched implementations and a supplied resolved wave, not a fresh LCDM fit or a sky measurement. [Protocol](PROTOCOL.md) · [Source checks](evidence-001.zip) (archive member: `source-checks.json`) · [Both channels and resolutions](evidence-001.zip) (archive member: `sector-scores.json`).

**What actually cancels.** Let s=V_g−4V_b/3. The linear drag equations give the baryon and photon momentum changes with opposite weights; they cannot be chosen independently. Differentiating the retained physical stress along that direction predicts work proportional to grad(V_b,s) in energy and dv(D_b,s) in current. These are precisely the opposite of the explicit collision contributions. In particular, the baryon trace removes half of the nominal kinetic energy, and the potential × velocity terms in the two species' currents cancel each other. [Derivation and falsifiers](BARYON-PHOTON-IDENTITY.md).

Five saved native Fourier projections × 121 epochs were tested with two centred velocity displacements, with predictions saved before opening the target collision table. Maximum discrepancies are **8.31e-11% of the explicit energy source** and **3.74e-11% of the explicit current source**. Omitting the trace gives a 100% energy error; omitting the photon's momentum conversion gives current errors of 0.59–9.05%, failing the unchanged 0.5% gate on every probe. Reversing the sign gives 200% in both channels. This tests the retained equations using common first-order inputs, not independent observational data. [Native checks](evidence-001.zip) (archive member: `stress-drag-scores.json`).

The explicit exchange alone projects −20.5093 points from heat and +3.0728 from net momentum on corrected p32. An independent single-equation transfer reproduces its signed result. Interpolating the previously frozen *physical* stress derivatives between native epochs and combining them with the explicit source before scattering leaves less than 6.4e-13 points in either photon channel on both grids; this last check uses the primary probe and saved interpolation, not newly evolved intermediate states. It tests cancellation of this pair, not of every photon/baryon term. [Exchange calculation](EXCHANGE.md) · [Photon scores](evidence-001.zip) (archive member: `exchange-scores.json`) · [Paired projection](evidence-001.zip) (archive member: `between-scores.json`).

**Next physical test:** with the drag pair now accounted for, differentiate the same physical baryon kinetic stress and baryon/photon currents along the *non-collision* first-order equations (free streaming, expansion, gravitational acceleration, intensity and shear). Contract with the same gravity constraint and compare to the supplied U, Q and Fq work. Freeze signed predictions first. Carry known background-weight derivatives and photon anisotropic stress expressly; do not equate a source partition with physical energy nonconservation or fit a counterterm.

**Replay:** Python 3.13, NumPy and SciPy; one numerical thread. Run sector_sources.py, sector_photons.py, score_sectors.py, exchange_work.py, physical_drag.py and between_knots.py, in order, with the pinned local ancestors. verify_sectors.py checks the result inventory and native receipts without rerunning physics. This is a local stage after the November 26 public release.
