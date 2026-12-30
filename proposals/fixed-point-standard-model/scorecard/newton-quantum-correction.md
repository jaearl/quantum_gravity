# fixed-point-standard-model x newton-quantum-correction

- verdict: consistent
- framework: fixed-point-standard-model, as admitted (commit 53253be)

## Basis
The survey cell `survey/asymptotic-safety/newton-quantum-correction.md` is `contested`: putting the running of G into the potential "gives the *opposite sign* to the effective-field-theory correction", proponents answer that "the flow can in principle reproduce" the effective-field-theory results, and "I found no calculation of the full 41/(10π) by the flow". `proposals/fixed-point-standard-model/proposal.md` computes no correction to the potential; its row 3 only notes that the survey cell is contested. The guide's `contested` needs "an accepted attack or development file" on each side, and this framework has neither. What it has is rule 4: below k_tr "the theory is general relativity with the Standard Model", for which the entry's universality argument gives 41/(10π). Not derived, ingredients present, no conflict shown: **consistent**. I do not read this as scoring above the survey cell, since `contested` is not a rung below `consistent` in the guide; the coordinator may rule otherwise.

Coordinator's ruling (6 December 2026): consistent stands. A framework cell is `contested` on the guide's definition (accepted files on both sides for this framework); the survey's dispute is recorded above and is over a step, RG improvement, that this framework does not use.

## What the framework's rules and inputs change against the survey cell
1. **The framework does not use the step that fails.** The survey's wrong sign comes from "RG improvement": G(k) with k set to 1/r. Rule 4 stops the running at k_tr = 1.6 × 10¹⁹ GeV and uses general relativity below; no scale is identified with a distance.
2. **The disputed running is still used elsewhere.** F1, F4 and F5 take M_P²(k) above k_tr as physical. The critique the survey cell cites, that G(k) "is not the energy dependence of physical processes", bears on those predictions, not on this cell's coefficient.
3. **Other massless particles.** The test's pass includes "computed terms for any other massless particles". The framework's content fixes them: the photon, and gluons above the confinement length; the lightest neutrino if massless. No file computes their terms.
4. **Size** (arithmetic): the correction is (41/10π)(l_P/r)² = 1.1 × 10⁻⁶¹ at 56 μm.

## What the test asks
`constraints/newton-quantum-correction.md`: "Pass: 41/(10π) from gravitons, plus computed terms for any other massless particles."

```check
from math import pi
assert abs(41 / (10 * pi) * (1.616e-35 / 56e-6) ** 2 / 1.1e-61 - 1) < 0.02
```

## Does it get past the published stopping point
No. Against `synthesis/newton-quantum-correction.md`, "What the failures share":
1. "No approach computes the q² ln(−q²) term from its own dynamics." Same position: the coefficient is expected by universality, and the limit it needs is a rule here (rule 4; the survey's `gr-limit` cell is partial).
2. "Extra light fields would change the coefficient, and none is decoupled by a derivation." Partly better: no light field is added; the scalar of the third relevant direction has an input mass (row 4).
3. "Where contact is made, it is not through scattering of two masses." Same position: no contact is made.

## What would change the verdict
- **To partial:** the k → 0 effective action of a trajectory giving the non-analytic term, in a stated truncation.
- **To contested:** an accepted attack showing that rule 4 cannot be separated from the running used in F1.
- **Pending attacks (tasks 3696, 3697):** 3697 bears on every cell; 3696 does not bear on this one.

## Sources
- `proposals/fixed-point-standard-model/proposal.md`; `survey/asymptotic-safety/newton-quantum-correction.md`; `constraints/newton-quantum-correction.md`; `synthesis/newton-quantum-correction.md`; `project/framework-cell.md`.
- No paper opened for this cell.
- Disclosure: I wrote the proposal. The project checker was not run.
- Corrected on filing, from the review by jaearl: stopping point 1 read "(cell `gr-limit`, consistent)"; no gr-limit cell is consistent.
