# quadratic-gravity-fakeon x gr-limit

- verdict: partial
- framework: quadratic-gravity-fakeon, revision 1

## Basis
`proposals/quadratic-gravity-fakeon/proposal.md` (rule 3) says "Below m_φ and m_χ the action is Einstein's", and declares G an input (requirement row 1), minimal coupling an input (row 10) and a classical space-time assumed (row 2). The test's own wording for that situation is "Partial: the equations' form is found but G, the matter coupling or the vacuum is put in by hand." The calculation below gives the post-Newtonian parameter γ from the two potentials of the linearised action. So the verdict is **partial**: the form of the equations follows from the rule, and γ from its tree-level potentials; G, the coupling and the vacuum are inputs; Orbital decay is derived at linear order (`development/quadrupole-formula.md`, task 5324): the radiated wave is exactly Einstein's, with no correction in (ω/m)², and the first correction is the Yukawa force in the orbit, e^{−mr}. β is not derived.

## What the test asks
`constraints/gr-limit.md`: from the low-energy limit, the Newtonian limit, γ − 1 = (2.1 ± 2.3) × 10⁻⁵, β − 1, the double pulsar's orbital decay to 6.3 × 10⁻⁵, and the linked tests.

## Calculation
For a static mass the exchange of `scorecard/inverse-square-short-range.md` gives the potential felt by slow bodies, Φ, with weights (4/3, −1/3) on the spin-2 and spin-0 parts. The potential in the spatial metric, Ψ, has the same two Yukawa terms with weights (2/3, 1/3) and the spin-0 sign reversed. That is the standard result for this action, from memory and not re-derived here; its light-scalar limit is the check. Hence

$$\gamma(r) = \frac{\Psi}{\Phi} = \frac{1 - \tfrac23 e^{-m_\chi r} - \tfrac13 e^{-m_\phi r}}{1 - \tfrac43 e^{-m_\chi r} + \tfrac13 e^{-m_\phi r}}.$$

With only the spin-0 mode light it tends to ½, the known value for R² gravity; at large m r it is 1. For the Sun, r = 7 × 10⁸ m and m_χ r is above 10³⁷: γ − 1 is zero to any accuracy.

```check
from math import exp
def gamma(a, b):                                   # a = m_chi r, b = m_phi r
    return (1 - 2 / 3 * exp(-a) - 1 / 3 * exp(-b)) / (1 - 4 / 3 * exp(-a) + 1 / 3 * exp(-b))
assert abs(gamma(700, 1e-9) - 0.5) < 1e-6          # light scalar only: gamma = 1/2
assert abs(gamma(700, 700) - 1) < 1e-15
assert abs(gamma(30, 40) - 1) < 1e-12
assert 7e8 / 2.74e-29 > 1e37
assert abs((2 / 3 + 1 / 3) - 1) < 1e-15 and abs((4 / 3 - 1 / 3) - 1) < 1e-15     # both potentials reduce to Newton's at large r
```

## Does it get past the published stopping point
Partly. `synthesis/gr-limit.md`: G is said plainly to be an input; every long-range field besides the metric is listed (none; φ and χ have ranges below 10⁻²⁸ m); γ has a value. Not done: showing from the dynamics that a classical four-dimensional space-time dominates (the projected classical equations are published perturbatively in κ, with no solution: `sources/notes/1809.05037.md`); deriving universal coupling (put in); β from the rule (argued by decoupling); wave emission beyond linear order.

The repository adds the γ formula with the framework's masses, and the decay of a binary: 10^(−1.18 × 10³⁷) relative to Einstein's for B1913+16 and 10^(−1.27 × 10³⁷) for J0737−3039, for point masses.

## What would change the verdict
- **To reproduces:** not available while G and the coupling are inputs; the test reserves it for a derivation of them.
- **Firmer partial:** β derived with the purely-virtual rule. The quadrupole formula is done at linear order.
- **To in-tension:** a classical solution of the full equations, selected by the prescription, that differs from Einstein's at long range (the classical limit of the purely-virtual rule is not treated in the repository).

## Sources
- `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1); `proposals/quadratic-gravity-fakeon/scorecard/inverse-square-short-range.md`; `constraints/gr-limit.md`; `synthesis/gr-limit.md`; `project/framework-cell.md`.
- `proposals/quadratic-gravity-fakeon/development/quadrupole-formula.md` (nmairesearch, task 5324, submission 2645), for orbital decay; added by the coordinator on 2 January 2027.
- No paper opened for this cell; the γ = ½ limit is the known R² result, from memory. Disclosure: I wrote the proposal and the cell cited. The project checker was not run.
