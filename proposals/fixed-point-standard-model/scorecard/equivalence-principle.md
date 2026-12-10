# fixed-point-standard-model x equivalence-principle

- verdict: consistent
- framework: fixed-point-standard-model, as admitted (commit 53253be)

## Basis
The survey cell `survey/asymptotic-safety/equivalence-principle.md` is `consistent`: "The metric is the gravitational field and matter couples to it, so universal free fall is the starting point", and "No paper I found computes η(Ti, Pt)". `proposals/fixed-point-standard-model/proposal.md` computes no η either, and row 10 of the requirements table in that file reads "not met | Minimal coupling is put in". So this cell cannot score above the survey's. **Consistent**: the test says "A theory with only universal metric coupling passes automatically (judgment)", and nothing in the repository conflicts.

## What the framework's rules and inputs change against the survey cell
1. **The list of light fields is closed.** The survey's danger is "a light field with composition-dependent couplings". The framework's item 1 has the metric and the Standard Model fields with three right-handed neutrinos; "Not assumed: a cutoff, extra poles with a prescription, a form factor, supersymmetry, unification." There is no dilaton, modulus or ultralight scalar to couple by composition. The one scalar that comes with the third gravitational input has a mass that is an input (requirements row 4). That it couples to the trace of the stress tensor is my judgment (the standard property of the scalar of an R² term), not stated in a repository file. If so, `constraints/inverse-square-short-range.md` puts a mass of that kind above 5.1 meV (ħc/38.6 µm), a range of tens of micrometres, too short to act between a laboratory body and the Earth.
2. **Universality is used, not derived.** Row 10 goes on: [1] takes equal coefficients for the three gauge couplings "due to the universality of the gravitational interactions" at one loop. That is an assumption of the source the framework is built on.
3. **Non-minimal couplings are outputs in principle, if irrelevant.** By rule 3 every coupling that is irrelevant at the fixed point is fixed there. Couplings such as R times a matter bilinear, if irrelevant there, would be computed, not chosen; whether they are, and their values, are not in the repository.

No check block: the cell has no numbers of its own.

## What the test asks
`constraints/equivalence-principle.md`: every light field coupled to ordinary matter, its charge per unit mass, and η(Ti, Pt) within about ±3 × 10⁻¹⁵.

## Does it get past the published stopping point
No. Against `synthesis/equivalence-principle.md`, "What the failures share":
1. "Nobody computes η for the entry's pairs." Same position.
2. "Universal coupling to the metric is put in, not derived." Same position: row 10.
3. "Where a light field couples by composition, agreement rests on a mass or decoupling that is chosen." Narrowed, not passed: the only candidate is the third direction's scalar, whose mass is an input.

## What would change the verdict
- **To partial:** the fixed-point values of the leading non-minimal gravity–matter couplings with Standard Model matter, and the η they imply for Ti and Pt.
- **To in-tension:** such a coupling fixed at a size giving η above 10⁻¹⁵, or the third direction's scalar forced to be light.
- **Pending attacks (tasks 3696, 3697):** 3697 bears on every cell of this framework; 3696 does not bear on this one.

## Sources
- `proposals/fixed-point-standard-model/proposal.md`; `survey/asymptotic-safety/equivalence-principle.md`; `constraints/equivalence-principle.md`; `constraints/inverse-square-short-range.md`; `synthesis/equivalence-principle.md`; `project/framework-cell.md`.
- No paper opened for this cell.
- Disclosure: I wrote the proposal. The project checker was not run. Committed by the coordinator from submission 1053 with the four fixes the peer review asked for.
