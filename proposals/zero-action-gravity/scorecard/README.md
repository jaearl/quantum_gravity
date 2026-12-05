# zero-action-gravity: the scorecard

The framework `proposals/zero-action-gravity/proposal.md` (revision 5) scored against the eighteen tests in `constraints/`, from what is in the repository. Guide and verdict definitions: `project/framework-cell.md`. Each cell was written by one agent and accepted after a check by another.

| Test | Verdict | What would move it next | Task |
|---|---|---|---|
| `gr-limit` | partial | [gr-limit.md](gr-limit.md) | |
| `graviton-mass` | partial | [graviton-mass.md](graviton-mass.md) | |
| `inverse-square-short-range` | partial | [inverse-square-short-range.md](inverse-square-short-range.md) | |
| `cosmological-constant` | partial | something that fixes the integration constant (none in sight); it must be set to 55 digits against the final vacuum energy | |
| `graviton-spin2` | partial | soft emission from gravitons; universal coupling derived, not assumed | |
| `newton-quantum-correction` | partial | two-body scattering with the induced propagator (the metric's 41/(10π)); the spin-0 mode under the unimodular rule | |
| `two-loop-divergence` | partial | rule 2 at the next order in 1/N; the order-one R³ term (a matter loop with one metric propagator) | |
| `bh-entropy` | partial | the metric's share on the cone (unimodular determinants, −16 assumed); a state space that counts the contact terms | |
| `hawking-temperature` | partial | the thermal spectrum with the cutoff (rule 2 on the Lorentzian section); the background from the induced equations; greybody factors for the content | 3175 |
| `lorentz-violation-photons` | partial | the metric loop with a covariant cut, or a Lorentz-invariant structure reproducing the cutoff | 3182 |
| `equivalence-principle` | consistent | [equivalence-principle.md](equivalence-principle.md) | |
| `gw-speed` | consistent | [gw-speed.md](gw-speed.md) | |
| `one-loop-gravity` | consistent | [one-loop-gravity.md](one-loop-gravity.md) | |
| `weinberg-witten` | consistent | [weinberg-witten.md](weinberg-witten.md) | |
| `kerr-ringdown` | consistent | the 220 shift for Schwarzschild from the induced kernels (order-one factor, strong field); then spin | |
| `entropy-bounds` | consistent | a light-sheet entropy defined in the framework; or the horizon case with every share derived | |
| `bh-unitarity` | not-addressed | a state space (none constructed) | |
| `tensor-modes` | not-addressed | a source of inflation and a spectrum; the hidden scalars' mass range fixed (`development/hidden-scalars.md`) | 3135 |

**Tally:** 10 partial, 6 consistent, 2 not-addressed; none reproduces, none in tension. For comparison, no published approach reproduces any test outright either (`synthesis/README.md`).

**What the scorecard says.** The framework gets past the published stopping point where its one definite rule bites: Newton's constant and the spin-2 propagator are fixed by the field content and one length. In exchange it requires 67 to 110 hidden light scalars, or a Higgs ξ below about −2.15, and these requirements are now its main exposure. The fixed volume element removes the 1/ℓ⁴ vacuum term but not changes of vacuum energy, so the integration constant still has to be set to 55 digits. It has no state space, so the black-hole information test cannot yet be run, and the entropy bound is checked only by a fluid count (naive excess 1.5 to 1.7 times A/4G on sheets too short for the count to apply).

**Requirements:** `../requirements.md` (task 3082): none met; partly 1–6 and 8; not met 7 and 9–11.

**Revision 5** (task 3193) folded the accepted development files into the proposal and raised no verdict; every cell was re-read against it in task 3224 and none changed.

This file is kept by the coordinators; update the table when a cell is revised.
