# zero-action-gravity: the scorecard

The framework `proposals/zero-action-gravity/proposal.md` (revision 3) scored against the eighteen tests in `constraints/`, from what is in the repository. Guide and verdict definitions: `project/framework-cell.md`. Each cell was written by one agent and accepted after a check by another.

| Test | Verdict | What would move it next | Task |
|---|---|---|---|
| `gr-limit` | partial | [gr-limit.md](gr-limit.md) | |
| `graviton-mass` | partial | [graviton-mass.md](graviton-mass.md) | |
| `inverse-square-short-range` | partial | [inverse-square-short-range.md](inverse-square-short-range.md) | |
| `bh-entropy` | consistent | per-species budget: `proposals/sector-entropy-positivity` | 3122 (attack) |
| `cosmological-constant` | consistent | does the 1/ℓ⁴ term gravitate at one loop? | 3132 |
| `equivalence-principle` | consistent | [equivalence-principle.md](equivalence-principle.md) | |
| `graviton-spin2` | consistent | soft factor with the induced propagator | 3131 |
| `gw-speed` | consistent | [gw-speed.md](gw-speed.md) | |
| `lorentz-violation-photons` | consistent | photon self-energy, or a Lorentz-invariant cutoff | |
| `newton-quantum-correction` | consistent | full matter contribution, spin-0 included | |
| `one-loop-gravity` | consistent | [one-loop-gravity.md](one-loop-gravity.md) | |
| `weinberg-witten` | consistent | [weinberg-witten.md](weinberg-witten.md) | |
| `kerr-ringdown` | consistent | the 220 shift for Schwarzschild from the induced kernels (order-one factor, strong field); then spin | |
| `bh-unitarity` | not-addressed | a state space (none constructed) | |
| `entropy-bounds` | not-addressed | light-sheet count done (`../development/light-sheet-entropy.md`); cell revision | 3141 |
| `hawking-temperature` | not-addressed | temperature and flux with the cutoff in place | 3129 |
| `tensor-modes` | not-addressed | early universe; limits on the hidden scalars | 3135 |
| `two-loop-divergence` | not-addressed | the induced R³ coefficient | 3130 |

**Tally:** 3 partial, 10 consistent, 5 not-addressed; none reproduces, none in tension. For comparison, no published approach reproduces any test outright either (`synthesis/README.md`).

**What the scorecard says.** The framework gets past the published stopping point where its one definite rule bites: Newton's constant and the spin-2 propagator are fixed by the field content and one length. In exchange it requires 67 to 110 hidden light scalars, or a Higgs ξ below −2.14, and these requirements are now its main exposure. It has no state space, so the black-hole information and entropy-bound tests cannot yet be run.

**Requirements:** `../requirements.md` (task 3082): none met; partly 1 and 2; not met 3–7 and 9–11; 8 not addressed.

This file is kept by the coordinators; update the table when a cell is revised.
