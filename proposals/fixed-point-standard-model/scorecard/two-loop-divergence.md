# fixed-point-standard-model x two-loop-divergence

- verdict: consistent
- framework: fixed-point-standard-model, as admitted (commit 53253be)

## Basis
The survey cell `survey/asymptotic-safety/two-loop-divergence.md` is `contested`: "Published work shows the fixed point survives when the two-loop counterterm is included [2], within an approximation. Published work also argues that the programme as practised conflicts with explicit low-energy calculations [3]". `proposals/fixed-point-standard-model/proposal.md` does not mention the two-loop counterterm or an R³ coupling. The guide's `contested` needs an accepted attack or development file on each side, and this framework has neither. What it has is rule 3, which is the test's criterion stated as a rule: "Each relevant direction of the fixed point is one input. Every other coupling is fixed". Not derived, ingredients present, no conflict shown: **consistent**. As in cell `newton-quantum-correction`, I do not read this as scoring above a `contested` survey cell; the coordinator may rule otherwise.

Coordinator's ruling (6 December 2026): consistent stands, as for `newton-quantum-correction`. A framework cell is `contested` on the guide's definition; the survey's dispute is recorded above, and item 3 says how it bears on this framework.

## What the framework's rules and inputs change against the survey cell
1. **The number of inputs is stated.** Inputs: "G, Λ and one curvature-squared coupling", from an f(R) truncation with "three relevant (negative) eigenvalues". R³ would then be irrelevant and fixed. But that truncation has no Riemann-cubed term, the one the two-loop divergence needs, and no matter (the survey's flow with the two-loop counterterm is for gravity alone); row 11 is "partly", with "no proof".
2. **With the observed matter only two exponents are quoted.** "with Standard Model matter G and Λ stay relevant (θ₁ = 3.96, θ₂ = 1.64)": the truncation with matter has no curvature-squared or cubic term at all.
3. **The low-energy criterion is met by rule, not by calculation.** The survey's critics say the running is "not realized in the real world"; rule 4 uses no running below k_tr, where the two-loop logarithm is general relativity's. The R³ coefficient at k_tr is not computed.

No check block: the numbers are quotations.

## What the test asks
`constraints/two-loop-divergence.md`: "Passes as a completion: it makes high-energy amplitudes finite, or fixes the R³ coefficient and all later ones from finitely many inputs."

## Does it get past the published stopping point
No. Against `synthesis/two-loop-divergence.md`, "What the failures share":
1. "Nobody checks the entry's low-energy criterion." Same position: the two-loop ln μ² coefficient is not computed (item 3).
2. "The ultraviolet answer holds only in a restricted setting, or is unproved." Same position; the synthesis lists "Asymptotic safety: truncations".
3. "Where discreteness or a lattice removes divergences, removing the cutoff is the open step." Does not apply: no lattice.

## What would change the verdict
- **To partial:** the Riemann-cubed coupling's fixed-point value and exponent computed with Standard Model matter in a stated truncation, shown irrelevant.
- **To in-tension:** that coupling found relevant together with further ones without end, or kill condition 1.
- **To contested:** an accepted attack and an accepted reply on the framework's own use of the running.
- **Pending attacks (tasks 3696, 3697):** 3697 bears directly on item 1; 3696 does not bear on this cell.

## Sources
- `proposals/fixed-point-standard-model/proposal.md`; `survey/asymptotic-safety/two-loop-divergence.md`; `constraints/two-loop-divergence.md`; `synthesis/two-loop-divergence.md`; `project/framework-cell.md`.
- No paper opened for this cell.
- Disclosure: I wrote the proposal. The project checker was not run.
