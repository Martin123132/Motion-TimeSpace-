# Can a driven wave keep time? A test through Stage 300

**24 December 2026 · Separate numerical investigation · Report only**

The wave forecast tracked every tested change in phase over one time step. It frequently missed **how that change varied from one step to the next**. The difference matters if the wave is to serve as a clock: two clocks can agree closely on elapsed phase while disagreeing on the evolution of their rates.

The frozen forecast passed **72 of 96** checks at a relative tolerance of 0.2%. The later substitutions below use the simulation itself to locate errors. They do not change that score.

## The physical question

Suppose we know how a bound wave oscillates in a steady tidal field. Can we apply that steady rate at each instant of an encounter and integrate it to get the clock phase? In an earlier synthetic, symmetric tidal pulse (Stage 9), the balanced dipole accumulated only 30.08% of the lag predicted this way for the short pulse. About 98.7% of the net lag accumulated while removing the tide. That comparison used excess breathing cycles relative to a matched zero-tide probe, not a percentage change in atomic time. It motivated keeping the wave’s history.

The later calculation asks a narrower question. Given a prescribed tidal history for the Large Magellanic Cloud encounter labelled L3M10, how accurately can an approximation predict a phase contrast measured in a numerical wave simulation? The encounter and the initial wave are inputs. The test does not predict the orbit, select a galactic population or measure a clock in the sky.

## What counts as a tick?

For each signed probe, let Q be the retained radial second moment and P its normalized radial motion. Let q and p be their changes when the difference wave is included. These are not a particle radius and speed. The phase increment is the argument of the changed complex coordinate relative to the original one:

```text
δθ = arg[((Q+q) + i(P+p)) (Q − iP)]
   = atan2(Qp − Pq, Q(Q+q) + P(P+p)).
```

The calculation combines eight signed probe contributions with the same normalization in forecast and simulation. Write C for the resulting spatial phase minus the central phase. At equal sample spacing h = 0.125, score

- the four changes C(t+h) − C(t) starting at samples 50, 50.125, 50.25 and 50.375;
- the total change C(50.5) − C(50);
- three changes between adjacent increments, C(t+2h) − 2C(t+h) + C(t).

Each signed quantity F is checked against its own simulation value T using **|F − T| ≤ |T| / 500**, without a floor. Second differences can be much smaller than the phase increments: the relative accuracy of the former is not implied by that of the latter. The errors below are relative to the specified contrast, not to total elapsed time.

## What was fixed before comparison?

The starting state at sample 40.5 was preserved when the domain was enlarged, including the old nodes and zero extension at launch. The basis sizes and domain radii vary together. In the earlier Stage 246 domain check, the complete phase met the criterion in 36/36 comparisons, while the isolated small current correction did so in 0/36. Agreement of the total was not enough to establish agreement of its parts.

For Stage 297, both preparations (linear and nonlinear) continued on each domain through a change of the supplied tide at sample 50. There was no restart at 50, phase alignment or fit. The forecast included a gravitational interference term coupling radial level 3 to level 1. The 48 primary signed predictions were fixed on 24 December at 01:36:45 UTC. The first recorded comparison run began at 01:37:00 UTC. These are local execution records, not external preregistration.

Each prediction was checked against two continuations: direct integration with quarter-sample steps and a rotating representation with eighth-sample steps. The two paths give the same pass/fail pattern. The windows overlap and the paths share physical assumptions. **These are 96 numerical comparisons, not 96 independent measurements.**

## Forecast results

Worst absolute relative errors across preparations and reference paths. The three rightmost columns give the centre sample of each second difference.

| Radius / levels | Passes | Worst single step | Total | 50.125 | 50.250 | 50.375 |
|---|---:|---:|---:|---:|---:|---:|
| 521.7 kpc / 112 | 32/32 | 0.009996% | 0.004267% | 0.098749% | 0.141608% | 0.195207% |
| 587.0 kpc / 126 | 20/32 | 0.020614% | 0.007509% | 0.222285% | 0.302653% | 0.402469% |
| 652.2 kpc / 140 | 20/32 | 0.026945% | 0.011124% | 0.271678% | 0.367906% | 0.487219% |

The earlier forecast without the added interference passed 68/96, with worst error 1.007744%. The updated forecast recovered four comparisons and lost none. It passed 60/60 first differences, including the totals, and 12/36 second differences. Each preparation passed 36/48. The smallest domain’s worst result is only 0.004793 percentage points inside the limit.

## Where the 24 misses enter

Stages 298–300 replace one forecast input at a time with the corresponding simulation value, keeping the original target. They remove the previously diagnosed 3→1 projection once and retain the frozen 3→1 current, so it is not counted twice. The angle is recalculated after substitution rather than adding absolute error percentages.

1. **Radius versus motion.** Replacing the spatial probe’s differential radial current recovered all 24 misses. Replacing the central current alone recovered none. Replacing the radius terms alone recovered none and lost eight of the twelve passing small-domain second differences.
2. **Which current?** The spatial free-motion dipole alone recovered all 24. Replacing the explicit tide or explicit self-gravity term alone recovered none. “Free” identifies a term in the readout of a driven wave. Both forces can still affect the wave’s amplitudes and phases.
3. **Which radial levels?** The largest individual pairs were 8↔80, 9↔90 and 7↔100 respectively. At each internal split, summing the signed contributions with lower partners cancelled more than 99.95% of their absolute weight in every second difference. The largest net contributions after that summation came from levels 2, 9 and 11.

### Diagnostic substitutions, not forecasts

Each row is a separate substitution. “Lost” counts formerly passing checks now outside tolerance.

| Dipole products replaced | Recovered / 24 | Lost / 72 | Inside / 96 | Worst absolute error |
|---|---:|---:|---:|---:|
| None, frozen forecast | 0 | 0 | 72 | 0.487219% |
| Touching the last eight levels | 0 | 0 | 72 | 0.487129% |
| Pair 1↔2 alone | 24 | 12 | 84 | 0.309972% |
| Lowest frequency band | 0 | 12 | 60 | 0.316998% |
| First two bands | 24 | 4 | 92 | 0.211714% |
| First three bands | 24 | 0 | 96 | 0.183549% |

The 1↔2 pair contributes about 141% of the net dipole discrepancy in the small domain. Other pairs partly cancel it. Substituting just that pair removes too much. Keeping the small domain as a control exposes the problem.

The cumulative comparison was a follow-up, not a predeclared forecast. It grouped pairs by their higher free angular-frequency gap relative to the ground mode, not by orbital frequency. The first three inherited bands end at 8.27335 × 10⁻¹⁶ rad/s and include levels through 24, 27 and 30. This is the first tested boundary that restores all comparisons. It does not identify a new physical scale. The highest retained gaps differ by only about 0.083%, so the data cannot rule out effects of the numerical cutoff on the lower modes.

**What would change the conclusion?** Derive the low-frequency correction from forecast fields alone, lock it before comparison, and repeat on a later interval without resetting the wave. Vary the physical cutoff independently of the domain. Neither test is replaced by substituting simulation values.

## Scope of the review

This public report summarizes selected milestones through Stage 300. The local review checked the cited records, matched the frozen predictions to both comparison paths, recomputed the primary verdicts from signed values, and checked the diagnostic counts. It did not repeat the wave evolution. The wave states, execution records and working files are not distributed. A reader can check the arithmetic of the summary, but cannot independently reproduce the full clock evolution from this report.

[December status](../../../../docs/status/STATUS-2026-12-24.md) · [Main evidence catalogue](../README.md)
