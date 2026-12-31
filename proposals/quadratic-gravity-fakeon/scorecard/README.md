# quadratic-gravity-fakeon: the scorecard

The framework `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1) scored against the eighteen tests in `constraints/`, from what is in the repository. Guide and verdict definitions: `project/framework-cell.md`. Each cell was written by one agent and accepted after a check by another (peer or coordinator).

| Test | Verdict | What would move it next |
|---|---|---|
| `tensor-modes` | partial | leading order derived (`../development/inflation-spectra.md`); both spectra at next order derived from the action, not quoted |
| `one-loop-gravity` | partial | the one-loop two-body amplitude in this theory, its ln(−q²) terms equal to general relativity's below m_χ |
| `two-loop-divergence` | partial | the two-loop identical-helicity amplitude below m_χ with μ replaced by the heavy masses |
| `inverse-square-short-range` | partial | the static limit derived with the purely-virtual rule itself |
| `graviton-mass` | partial | massless on matter plus Λ at tree level (`gw-speed.md`, `../development/projection-matter-background.md`); generation: the quadrupole formula from the rule |
| `gw-speed` | partial | c_T² = 1 − 4εH²/m_χ² with the projection on matter plus Λ, at tree level; photon and tensor mode with one-loop h, φ, χ on the same background |
| `gr-limit` | partial | β and the quadrupole formula with corrections in (ω/m_χ)²; reproduces is closed while G and the coupling are inputs |
| `graviton-spin2` | partial | soft factor derived at tree level (`../development/soft-factor.md`); one loop with the Ward identities (task 3452) |
| `newton-quantum-correction` | partial | 41/(10π) derived at one loop (`../development/mixed-diagrams.md`); two loops and an opened propagator source |
| `weinberg-witten` | partial | Ward identities checked at one loop in the absorptive self-energy (`../development/ward-identities.md`); the real part with a χ line next |
| `equivalence-principle` | consistent | matter loops shown to renormalise only universal couplings with the purely-virtual rule |
| `lorentz-violation-photons` | consistent | the photon self-energy at one loop shown to depend on p² only |
| `cosmological-constant` | consistent | weak pass only (Λ an input); the unitarity anomaly for Λ > 0 is the risk (kill condition 6) |
| `hawking-temperature` | consistent | the leading correction to the flux computed in this theory |
| `kerr-ringdown` | consistent | the 220 shift to first order in 1/(m_χ GM)² with the projection |
| `bh-entropy` | not-addressed | a state count; the horizon entanglement entropy on the flat cone was computed and does not close (`../development/horizon-cone-entropy.md`) |
| `bh-unitarity` | not-addressed | an entropy curve in this theory, or the S matrix extended to formation and evaporation |
| `entropy-bounds` | not-addressed | states above the collapse threshold shown to be removed, with f₂ and f₀ running |

**Tally:** 10 partial, 5 consistent, 3 not-addressed; none reproduces, none in tension.

**What the scorecard says.** This is a published theory scored as a framework, so most cells add nothing to published work; where they add something it is numbers for the masses fixed by inflation. Its strength is the ultraviolet: finite inputs at every order by power counting, with nothing light besides the graviton, and the only definite prediction is the tensor-to-scalar ratio, 4/3 < N²r < 12. Its weakness is everything the purely-virtual rule has to carry: that the rule keeps Lorentz and diffeomorphism invariance, extends to Λ > 0, and survives black-hole formation is the sources' claim, not checked here, though the one-loop Ward identities are now opened in a source (task 3452), which moved weinberg-witten to partial and requirement 6 to partly; the late-time tensor wave equation (task 3437) has already moved graviton-mass and gw-speed. It has no account of black-hole states, and as a weakly coupled field theory up to the Planck energy it faces the entropy-bound question directly. Attack 3410 on the prescription has reported (`../attacks/jaearl-1.md`): weakened, not broken; strict unitarity needs Λ = 0.

**Against `zero-action-gravity`** (`../../zero-action-gravity/scorecard/README.md`): 10 partial against 10, 5 consistent against 6, 3 not-addressed against 2. The difference is the trade the proposal names: G is an input here, so most tests that zero-action-gravity scores partial through its derived G, spin-2 propagator and content-specific numbers fall back to consistent, while tensor-modes and one-loop-gravity move up from not-addressed and consistent.

**Requirements:** `../requirements.md` (task 3409): none met; partly 1–6, 8, 9 and 11; not met 7 and 10.
