# entire-form-factor-gravity: the scorecard

The framework `proposals/entire-form-factor-gravity/proposal.md` (revision 2) scored against the tests in `constraints/`. Guide and verdict definitions: `project/framework-cell.md`. Started 6 December 2026; four of eighteen cells so far.

| Test | Verdict | What would move it next |
|---|---|---|
| `inverse-square-short-range` | partial | the torque of Lee et al. recomputed with f(Mr); the point-mass force is off by 19% at 52 µm for M = 0.047 eV |
| `gr-limit` | partial | β from the second-order field; the quadrupole formula |
| `gw-speed` | partial | the tensor wave equation on a matter-plus-Λ background |
| `graviton-mass` | partial | the same, and a waveform |

**Not yet scored:** `graviton-spin2`, `weinberg-witten`, `equivalence-principle`, `newton-quantum-correction`, `one-loop-gravity`, `two-loop-divergence`, `bh-entropy`, `hawking-temperature`, `bh-unitarity`, `entropy-bounds`, `lorentz-violation-photons`, `tensor-modes`, `kerr-ringdown`, `cosmological-constant`.

**What the four cells say.** On flat space at tree level the framework is general relativity with the source smeared over 1/M, so every long-distance test is passed by construction and the only place to look is the torsion balance. There the proposal's bound, from 1% in the potential, is not the experiment's quantity: the force oscillates about Newton's with a larger amplitude, and a bound on M needs the torque integral. All four cells are for flat space; the observed background has Λ > 0, which is the subject of a pending note.

**Requirements:** `../requirements.md`.
