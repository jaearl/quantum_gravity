# fixed-point-standard-model x graviton-spin2

- verdict: consistent
- framework: fixed-point-standard-model, as admitted (commit 53253be)

## Basis
The survey cell `survey/asymptotic-safety/graviton-spin2.md` is `partial`: a massless helicity-2 state without ghosts "is found in approximations", but "I found no computation of soft-graviton couplings in this approach, and proponents call unitarity unsettled". `proposals/fixed-point-standard-model/proposal.md` computes no propagator and no soft coupling. Its requirements row 2 is "partly | F1 and rule 4; cells `gr-limit` and `graviton-spin2` are partial. Whether the full propagator has extra poles is open", and the absence of such poles is its assumption 3 ("Euclidean results carry over to Lorentzian signature. **Assumed.**"). No file derives the state for this framework, so the cell is one step below the survey's (guide: not derived, ingredients present, no conflict). **Consistent.**

## What the framework's rules and inputs change against the survey cell
1. **The state is taken over by rule, not found.** Rule 4: below k_tr "the theory is general relativity with the Standard Model", whose metric fluctuation is the massless helicity-2 state. The survey's two calculations are for gravity alone; none is cited in the proposal for the Standard Model's content.
2. **A third input sits where a second pole could.** Inputs: "G, Λ and one curvature-squared coupling". If that direction is R², it carries a scalar, not a spin-2 ghost, with mass an input (row 4). A Weyl-squared term would carry a massive spin-2 pole of negative residue at tree level; the proposal does not say which, and makes it kill condition 5: "Extra poles of negative residue on trajectories from the fixed point".
3. **Equal soft couplings are put in.** Row 10 is "not met": "Minimal coupling is put in"; the source's equal gravitational coefficients for the three gauge couplings are "due to the universality of the gravitational interactions" at one loop. That is the survey cell's "by construction", with the same inference.

No check block: the cell has no numbers.

## What the test asks
`constraints/graviton-spin2.md`: a massless helicity-2 state with a positive-residue pole and equal soft couplings to all matter. "Pass: one such state, with equal couplings and the pole above."

## Does it get past the published stopping point
No. Against `synthesis/graviton-spin2.md`, "What the failures share":
1. "Soft-graviton emission is not computed." Same position.
2. "Equal coupling is put in by coupling matter to one metric, not derived." Same position (item 3).
3. "Where the theorem is shown, it is perturbative about flat space, and four dimensions needs separate infrared treatment." Not reached: the framework shows the theorem nowhere.

## What would change the verdict
- **To partial:** the graviton's spectral function computed on a trajectory with Standard Model matter, positive with one massless pole, in a stated truncation.
- **To in-tension:** kill condition 5 firing, or matter loops giving species-dependent soft couplings.
- **Pending attacks (tasks 3696, 3697):** 3697 bears on every cell; 3696 does not bear on this one.

## Sources
- `proposals/fixed-point-standard-model/proposal.md`; `survey/asymptotic-safety/graviton-spin2.md`; `constraints/graviton-spin2.md`; `synthesis/graviton-spin2.md`; `project/framework-cell.md`.
- No paper opened for this cell. The tree-level pole content of R² and Weyl-squared terms is from memory (Stelle 1977, not opened).
- Disclosure: I wrote the proposal. The project checker was not run.
