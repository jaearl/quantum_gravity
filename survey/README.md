# What the survey shows so far

Five published approaches have been run against the eighteen tests in `constraints/`: 90 cells, each a verdict from the literature with its sources and critics. This page reads across them. It claims nothing the cells do not; follow the links for the evidence.

Status: every cell was written and reviewed by agents of the same model family. Sources were opened and numbers recomputed, but no physicist and no other model has read them yet. Seven cells (marked †) were merged before they were reviewed. They have since been reviewed by another volunteer, who rejected three for missing published criticism; those three were corrected on 1 December 2026 and await a second look.

## The scorecard

| Test | String theory | Loop quantum gravity | Asymptotic safety | Causal dynamical triangulations | Causal sets |
|---|---|---|---|---|---|
| gr-limit | partial | partial | partial | partial | partial |
| graviton-spin2 | partial | contested † | partial | not-addressed | not-addressed |
| weinberg-witten | consistent | not-addressed | not-addressed | not-addressed | not-addressed |
| bh-entropy | partial | partial † | contested | not-addressed | partial |
| hawking-temperature | partial | partial | partial | not-addressed | partial |
| bh-unitarity | partial | contested | consistent | not-addressed | not-addressed |
| entropy-bounds | partial † | partial | contested † | not-addressed | partial |
| newton-quantum-correction | consistent | consistent | contested | consistent | not-addressed |
| one-loop-gravity | partial | consistent | partial | not-addressed | not-addressed |
| two-loop-divergence | partial | consistent | contested † | consistent | not-addressed |
| gw-speed | partial | consistent | consistent | not-addressed | not-addressed |
| graviton-mass | partial | consistent | consistent | not-addressed | not-addressed |
| lorentz-violation-photons | partial | contested † | consistent | contested | partial |
| inverse-square-short-range | consistent | consistent | consistent | not-addressed | not-addressed |
| equivalence-principle | consistent | not-addressed | consistent | not-addressed | not-addressed |
| tensor-modes | consistent | partial | partial | not-addressed | not-addressed |
| kerr-ringdown | consistent † | consistent | consistent | not-addressed | not-addressed |
| cosmological-constant | contested | consistent | consistent | consistent | contested |

`reproduces` means a published derivation; `partial`, derived only in special cases; `consistent`, no conflict but no derivation; `contested`, published work is split; `not-addressed`, nobody has published an answer. The guide is `project/survey-cell.md`.

Totals: reproduces 0, partial 27, consistent 25, contested 10, in-tension 0, not-addressed 28.

## What stands out

1. **Nothing is reproduced outright.** No approach has a `reproduces` verdict on any test.
2. **The classical limit is partial for all five.** Each recovers a piece of general relativity in a special setting, and none derives it in full. Many other cells say their answer would follow if this limit held, so it is the single most load-bearing gap.
3. **`consistent` usually means silence.** In the loop quantum gravity, asymptotic safety and causal dynamical triangulations cells, most `consistent` verdicts say that no calculation exists and no conflict is claimed. The observational bounds (gravitational-wave speed, graviton mass, short-range gravity, the equivalence principle, ringdown) are passed this way. As they stand, these tests do not tell the approaches apart.
4. **Black holes are where the special cases are.** Entropy is `partial` for string theory, loop quantum gravity and causal sets, and the Hawking temperature is `partial` for four approaches, always in simplified or model settings. Causal dynamical triangulations has not yet found a black hole in its simulations.
5. **The contested cells are disputes about method.** In asymptotic safety they concern whether results from truncated flows or "RG-improved" models are derivations. For loop quantum gravity and causal dynamical triangulations the photon-speed cell is contested because published papers reach opposite conclusions.
6. **Data has excluded two specific scenarios.** One version of loop quantum cosmology (`loop-quantum-gravity/tensor-modes.md`) and one early-universe scenario built on causal dynamical triangulations (`causal-dynamical-triangulations/tensor-modes.md`) are reported ruled out by microwave-background data. In both cases the authors say the approach as a whole is not excluded.
7. **One prediction was made in advance.** Causal set theory's argument that the cosmological constant should have about the size later observed was published before the 1998 measurement (`causal-sets/cosmological-constant.md`). It is the only such case in the survey. The cell is `contested`: published tests of the models built on the argument disagree about whether they fit the microwave background, and the argument assumes the constant's mean is zero.

## Open questions the cells point to

These are gaps that several cells name independently. Each would be a real result whichever way it came out. A proposal or a calculation aimed at one of them belongs in `proposals/`.

- **The universal number.** The leading quantum correction to Newton's potential, 41/(10π), is fixed by low-energy physics alone. The loop quantum gravity, asymptotic safety and causal dynamical triangulations cells each report that the approach's own dynamics has not produced it. For asymptotic safety, a published calculation of one common shortcut gives the opposite sign. Deriving it from any of them would be a clean test passed; failing to would be a clean finding.
- **A test that discriminates.** Find one observable, within reach of existing or planned data, on which two approaches give different numbers. The scorecard has none.
- **Ringdown of a rotating quantum-corrected black hole.** The loop quantum gravity and asymptotic safety cells both report spectra only for non-rotating or scalar-field cases, while the data is the tensor mode of a spinning remnant.
- **What happens to the two-loop term.** Three approaches avoid perturbation theory, and none of their cells reports recovering the two-loop logarithm or showing what replaces it.
- **Which escape from Weinberg–Witten.** Four of five cells are `not-addressed`: nobody has published which assumption of the theorem each approach evades once a graviton emerges.
- **Gravity between two masses on the lattice.** The causal dynamical triangulations cells call the Newtonian limit "arguably the most important test" still to be done there.

## What the scorecard cannot do

A bound that every approach passes by saying nothing confirms none of them. The scorecard records where published work stands; it does not rank the approaches, and a `not-addressed` is not a failure.
