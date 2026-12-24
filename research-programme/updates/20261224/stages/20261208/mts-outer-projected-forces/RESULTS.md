> Public reading copy: local links are mapped to released material or marked unavailable. Machine-specific passages, where present, have been omitted. See the inventory for the original digest.

# Both microscopic drives are needed for the outer wave

The two projected forces, frozen together before comparison with their saved histories, bring energy, current and joint gravity below the unchanged 0.5% threshold in both fourth windows. Replacing just one force does not bring joint gravity below threshold in either window. The microscopic energy and current contributions are the previous stage's signed paths, carried through unchanged. No amplitude, offset or phase was fitted.

| Window | Gravity step | Previous joint (both slopes) | Energy only, both drives | Current only, both drives | Joint, both drives | Complete reference |
|---|---|---:|---:|---:|---:|---:|
| 96–128 | p16 | 4.45512% | 0.06098% | 0.01749% | 0.06099% | 0.01748% |
| 96–128 | p32 | 4.45506% | 0.06098% | 0.01749% | 0.06098% | 0.01749% |
| 352–384 | p16 | 12.41897% | 0.09857% | 0.12353% | 0.09857% | 0.12352% |
| 352–384 | p32 | 12.41892% | 0.09859% | 0.12355% | 0.09859% | 0.12355% |

Primary source sampling shown; interlaced sampling gives the same decisions. Values are absolute total residuals versus zero divided by the original gravity normalization. “Only” keeps the other gravity channel at its complete reference; “joint” substitutes both predicted channels. Being nearer zero than the reference in the later window is not proof of a more accurate physical solution. The joint complex discrepancies from that reference are 0.04366 and 0.03986 gravity percentage points on primary p32. Cold, with no heavy-wave correction, stays at its original passing baseline.

## What was derived

Use the retained quadratic force operator in `../mts-synchronous-frame-transport-20261127/project.py` on the **forecast** leg fields from `../mts-micro-energy-balance-20261208/legs.py`, not on the saved target legs. Write P(A,B) for the existing symmetric Fourier product, D(A,f) for its divergence-gradient projection, μ=(am)², b and v for the background wave and velocity, and u=n−3vΦ. Substitution of u and collection of symmetric products gives

    qf = P(Ψ+3Φ,n) − (v/2)[P(Ψ,Ψ)+3P(Φ,Φ)].
    qn = D(Ψ−Φ,f) − μP(Ψ−3Φ,f)
         + (μb/2)[P(Ψ,Ψ)+6P(Φ,Ψ)−3P(Φ,Φ)].

The calculation checks these collected expressions against the original canonical expressions at every forecast sample and checks their signs and normalization at the incoming native seed. Both are used as *absolute* predicted drives, with no adjustment at entry. They enter respectively the outer equations for field change and normal-momentum change. The other outer drivers, launch state, H, scale factor and metric continuation are the same as for the control. The microscopic legs use the previously frozen preparation and one-spacing continuation of external drivers, not new target information.

## What the controls show

On primary p32, RMS errors in the **within-window change** of qf / qn are 0.000620% / 0.005790% earlier, and 0.002876% / 0.001409% later. The old incoming slopes give 6.169% / 18.052% and 19.666% / 6.795%, respectively. These percentages use the RMS of the reference force change on the saved time grid, not a gravity normalization.

| Primary p32 | Field force alone: joint | Momentum force alone: joint | Both: outer energy change error | Both: outer current change error |
|---|---:|---:|---:|---:|
| 96–128 | 8.317% | 11.320% | 0.003108% | 0.000000626% |
| 352–384 | 6.221% | 18.242% | 0.002849% | 0.000000896% |

The last two columns compare signed changes of the *outer* energy and current directly with the saved outer wave, rather than measuring only their influence on gravity. The outer-energy gravity error falls from 4.468 to 0.03895 points earlier and 12.376 to 0.04850 later. Outer-current gravity error also falls: 0.01291 to 0.00000532 points and 0.02166 to 0.00000758. The improved joint result therefore did not come from sacrificing the current to cancel the energy error.

## Scope and checks

The independent full-source gravity check differs by at most 6.2e-9 gravity points for the primary comparison including both source meshes and gravity steps. Halving the number of frozen force interpolation subintervals changes the projected stresses by at most 6.4e-12 points. Both energy and current balance identities pass, old controls replay, and individual force effects superpose as signed corrections on the unchanged outer background. All eight heavy combinations (two windows, steps, meshes) pass energy, current and joint gravity with the ordinary-response and numerical margins included; all four cold combinations remain unchanged. These are two short, already studied, prepared simulation windows, not independent observations or a long free evolution.

**Next:** continue each fourth-window prediction through the adjacent fifth interval, ending at indices 160 and 416, without re-seeding the outer or microscopic fields or updating the external trends at 128/384. Register the continuous forecasts before checking the saved midpoint and endpoint. This distinguishes a locally accurate force law from an accurate launch that loses phase over a longer interval.

[Frozen forces](evidence-001.zip) (archive member: `forces.csv`) · frozen outer stress and retained microscopic terms (not bundled here) · [force accuracy](evidence-001.zip) (archive member: `force-comparison.csv`) · [all gravity comparisons](evidence-001.zip) (archive member: `scores.csv`). Replay locally: `python -B outer.py forces`, `python -B outer.py evolve`, then `python -B outer.py score`. Force receipt: `1e561c1a0d505d202b12e421430348ea0782af01b637b19e59721a2295728372`; stress receipt: `f25e3182d14c4d8f9fc4bd69bcc187c2906f73515026953ef13c302893d8a8c9`.
