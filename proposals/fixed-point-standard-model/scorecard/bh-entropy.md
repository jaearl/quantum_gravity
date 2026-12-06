# fixed-point-standard-model x bh-entropy

- verdict: not-addressed
- framework: fixed-point-standard-model, as admitted (commit 53253be)

## Basis
The survey cell `survey/asymptotic-safety/bh-entropy.md` is `contested`: "Published work argues both that black hole entropy rules the approach out, and that it does not", and "the area law has been recovered from a truncated effective action". `proposals/fixed-point-standard-model/proposal.md` computes no entropy and names no states: row 7, "not met | No states"; row 8, "not met | Cell `bh-entropy` is contested". Nothing in the repository addresses the test for this framework, and the guide's `contested` needs an accepted attack or development file on each side, which do not exist here. **Not addressed.**

## What the framework's rules and inputs change against the survey cell
1. **The objection applies unchanged.** The survey's dispute is whether a theory defined at a fixed point, whose high-energy spectrum is that of a conformal field theory, can have the entropy of black holes. Rule 2 defines this framework by exactly such a fixed point, with Standard Model matter added; matter changes the fixed point's values (F2, F3), not the form of the argument. The proposal does not answer it.
2. **The leading term would be general relativity's.** By rule 4 a hole with horizon radius far above 1/k_tr is a solution of general relativity, so Wald's formula for the Einstein term gives A/4G. This is the classical first-law value, what the entry lists under "Not a count", and no file states it for the framework.
3. **A correction is nameable.** The third input is "one curvature-squared coupling"; a curvature-squared term adds a constant or a logarithm to Wald's entropy. Not computed.

No check block: the cell has no numbers.

## What the test asks
`constraints/bh-entropy.md`: "Pass: ¼ derived, with no free parameter chosen to give it, for non-extremal four-dimensional black holes such as Schwarzschild or Kerr."

## Does it get past the published stopping point
No. Against `synthesis/bh-entropy.md`, "What the failures share":
1. "Where states are counted for a general hole, the coefficient is put in by hand." Not reached: nothing is counted.
2. "Where ¼ comes out with no free parameter for a non-extremal hole, nothing is counted." Same position at best (item 2), and not shown in a file.
3. "The theory has not said what a black hole's states are in its own quantum variables." Same position: row 7.

## What would change the verdict
- **To consistent:** a development file giving the entropy from the framework's effective action below k_tr, with the third input's correction, and answering the scaling objection for the Standard Model's fixed point.
- **To in-tension or contested:** an accepted attack applying the scaling objection to this framework.
- **Pending attacks (tasks 3696, 3697):** 3697 bears on every cell; 3696 does not bear on this one.

## Sources
- `proposals/fixed-point-standard-model/proposal.md`; `survey/asymptotic-safety/bh-entropy.md`; `constraints/bh-entropy.md`; `synthesis/bh-entropy.md`; `project/framework-cell.md`.
- No paper opened for this cell. The Wald-entropy statements are from memory.
- Disclosure: I wrote the proposal. The project checker was not run. Committed by the coordinator from submission 1065.
