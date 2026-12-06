# entire-form-factor-gravity x bh-entropy

- verdict: not-addressed
- framework: entire-form-factor-gravity, revision 2

## Basis
`proposals/entire-form-factor-gravity/requirements.md` scores requirement 7 "not met": "nothing about states". The accepted note `proposals/form-factor-horizon-entropy/proposal.md` gives the Noether-charge (Wald) entropy for this action: A/4G times 1 + α{−4F₁(□)G^t_t + 4F₃(□)f′/r} at the horizon, which with F₃ = 0 (revision 2's choice) is A/4G up to the Einstein tensor at the horizon. The test rules that method out as an answer: "Not a count: deriving S from the first law, or from the classical Euclidean action." No file defines black-hole states in this framework or counts them. So the verdict is **not-addressed**, as for `quadratic-gravity-fakeon`.

## What the test asks
`constraints/bh-entropy.md`: "Define black hole states within the theory, at fixed mass, charge and spin. Count them, or derive the entropy by a method that does not assume the first law. Compare the leading term with A/4, including the coefficient, for G measured at low energy."

## Calculation
None new. What the note's formula says, for the record of what a count would have to match:

- F₃ = 0: S_Wald = A/4G when the Einstein tensor vanishes at the horizon; on the linear erf solution of revision 1 the correction was of order e^{−(GmM)²} (the note's S2). For revision 2's power-law class the corresponding size is not computed.
- F₃ a non-zero constant: a shift 4παf₃₀/G, independent of the area. The coefficient of the area term is still ¼.
- The G in A/4G is the low-energy one: rule 2 has a(0) = 1, so the propagator's residue at k² = 0 is Einstein's.

A pending attack on the note (submission 963) reports that this formula is published (Conroy et al., arXiv:1509.01247; Myung, arXiv:1702.00915) and that the higher-order F₃ terms are off shell; neither changes this verdict.

```check
from math import pi
# the constant shift for F3 = f30: (A/4G) * 4 alpha f30 / r_H^2 with A = 4 pi r_H^2 is 4 pi alpha f30 / G, area-independent
for rH in (1.0, 7.0):
    A = 4 * pi * rH ** 2
    assert abs(A / 4 * 4 / rH ** 2 - 4 * pi) < 1e-12
```

## What would change the verdict
- **To partial:** a count proportional to area in the framework's variables: for instance the entanglement entropy across the horizon with the form factor as regulator, with the coefficient compared with ¼.
- **To consistent:** states defined, count not done.

## Sources
- `proposals/entire-form-factor-gravity/requirements.md`, `proposal.md` (revision 2); `proposals/form-factor-horizon-entropy/proposal.md`; `proposals/quadratic-gravity-fakeon/scorecard/bh-entropy.md`; `constraints/bh-entropy.md`; `project/framework-cell.md`.
1. Conroy, Mazumdar & Teimouri 2015, arXiv:1503.05568. **Opened** (TeX source) for the pending attack: Eqs. 9, 10.
