# quadratic-gravity-fakeon x equivalence-principle

- verdict: consistent
- framework: quadratic-gravity-fakeon, revision 1

## Basis
`proposals/quadratic-gravity-fakeon/proposal.md` couples the Standard Model minimally to one metric (rule 1, assumption 4) and scores its own requirement 10 "not met: minimal coupling is put in". The test says a theory with only universal metric coupling passes automatically, so η = 0 at tree level by construction. The two extra gravitational modes couple to the stress tensor, not to composition: χ to its traceless part and φ to its trace (`scorecard/inverse-square-short-range.md`). The trace coupling is the one that could tell materials apart, since binding energy contributes differently to the trace and to the mass; the calculation shows its range makes that irrelevant. Not derived: that loops generate no species-dependent couplings. The diffeomorphism Ward identities under the purely-virtual rule, which such a derivation would use, are formalised and checked at one loop in the graviton self-energy with matter loops (`development/ward-identities.md`, from arXiv:1803.07777, Eqs. 4.7 to 4.10); the universality of matter's couplings is not written out there. **Consistent.**

## What the test asks
`constraints/equivalence-principle.md`: every light field coupled to ordinary matter, its charge per unit mass for Ti and Pt alloys, and η towards Earth within about ±3 × 10⁻¹⁵.

## Calculation
There is no light field: the lightest gravitational mode besides the graviton has range below 2.7 × 10⁻²⁹ m. A Yukawa force of strength α and range λ from a source at distance r is suppressed by e^{−r/λ}. Towards Earth's centre r = 6.4 × 10⁶ m; even for a laboratory source at 1 cm the exponent is 4 × 10²⁶. So η from φ and χ is zero to any accuracy, whatever their composition dependence. The Higgs curvature coupling ξ, which assumption 4 leaves free, adds a mixing of the Higgs with φ; both are heavy, and no long-range force results (my judgment, not computed).

```check
from math import exp
lam = 2.74e-29                                       # m, upper bound on 1/m_chi
assert 0.01 / lam > 3.6e26 and 6.4e6 / lam > 1e35
assert exp(-min(0.01 / lam, 700)) < 1e-300
assert abs(1.9733e-16 / 125.0 / 1.58e-18 - 1) < 0.01  # the Higgs's own range, 1.6e-18 m, for comparison
```

## Does it get past the published stopping point
No. `synthesis/equivalence-principle.md` asks that universal coupling be derived "without putting minimal coupling into the action", and that loops be shown not to generate species-dependent couplings. Neither is done; the framework says so (requirement 10). It meets two lesser needs: every field coupled to matter is listed, and the scalar's mass is fixed by the inflationary amplitude, not chosen to evade this test (under assumption 2).

The repository adds nothing to published work here.

## What would change the verdict
- **To partial:** a development file showing that, with the purely-virtual rule, matter loops renormalise only the universal couplings (a Ward-identity argument written out).
- **To in-tension:** a non-minimal coupling forced by renormalisation that differs between species and survives at long range. For scalars the coupling ξ is known to be needed and is species dependent, but it acts only through the heavy φ.

## Sources
- `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1); `proposals/quadratic-gravity-fakeon/scorecard/inverse-square-short-range.md`; `constraints/equivalence-principle.md`; `synthesis/equivalence-principle.md`; `project/framework-cell.md`.
- No paper opened for this cell. Disclosure: I wrote the proposal and the cell cited. The project checker was not run.
