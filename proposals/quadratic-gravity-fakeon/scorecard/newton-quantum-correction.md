# quadratic-gravity-fakeon x newton-quantum-correction

- verdict: consistent
- framework: quadratic-gravity-fakeon, revision 1

## Basis
`proposals/quadratic-gravity-fakeon/proposal.md` (rule 3; requirement row 4) says that below m_φ and m_χ the action is Einstein's with the Standard Model, the two extra poles giving Yukawa terms, and that the only massless state gravity adds is the graviton. So the ingredients of the test's universality argument are present, and more firmly than in the survey: the low-energy limit is read off the action instead of being hoped for. But the q² ln(−q²) term is not computed from this theory's rules, in the repository or in a source I opened; that the purely-virtual pole leaves the graviton loop's logarithm at 41/(10π) is an argument by decoupling. `development/newton-correction.md` (task 3439) derives that the massless sector's vertices are general relativity's and argues the rest; partial needs the amplitude computed. **Consistent**, not partial.

## What the test asks
`constraints/newton-quantum-correction.md`: the q² ln(−q²) term in the scattering of two heavy scalars, "41/(10π) from gravitons, plus computed terms for any other massless particles".

## Calculation
What the framework's low-energy theory gives, if the argument holds. Matter loops in the graviton propagator add, per species lighter than 1/r, N₂/(45π) to the coefficient, with N₂ = 1, 3, 12 for a conformal scalar, a Weyl fermion and a vector. This is the leading term of `proposals/zero-action-gravity/development/static-potential.md` rewritten with G in place of ℓ (its 1.66 for the spin-2 part of 74 scalars, 48 fermions and 12 vectors is 4N₂/(15(N₁ − g))); it does not depend on that framework. The photon gives 4/(15π), 6.5 per cent of the graviton's term. At r = 1 fm, with the photon, three light neutrinos and the electron lighter than 1/r, the coefficient is 1.50 in place of 1.31. The heavy poles change the potential by factors e^{−m r} with m r above 10¹³: nothing.

```check
from math import pi, exp
g = 41 / (10 * pi)
assert abs(g - 1.305) < 1e-3
per = lambda N2: N2 / (45 * pi)
assert abs(per(12) - 4 / (15 * pi)) < 1e-15 and abs(per(12) / g - 0.065) < 1e-3
N2_zag, N1g = 74 + 3 * 48 + 12 * 12, 58
assert N2_zag == 362 and abs(4 * N2_zag / (15 * N1g) - 1.664) < 1e-3     # static-potential.md's spin-2 leading term
# l^2/(N1 - g) = G/(12 pi): (4 N2/(15 (N1 - g))) l^2/r^2 = N2 G/(45 pi r^2)
assert abs(4 / 15 / (12 * pi) - 1 / (45 * pi)) < 1e-15
N2_fm = 12 + 3 * 3 + 2 * 3                                              # photon, three neutrinos, electron
assert N2_fm == 27 and abs(g + per(N2_fm) - 1.496) < 1e-3
m_r = 7.2e12 / 0.19733                                                  # m_chi (GeV) times 1 fm, hbar c = 0.19733 GeV fm
assert m_r > 1e13 and exp(-min(m_r, 700)) < 1e-300
```

## Does it get past the published stopping point
On point 2 of `synthesis/newton-quantum-correction.md` only: the extra fields are decoupled by a stated mass, m_φ = 2.9 × 10¹³ GeV and m_χ above 7.2 × 10¹² GeV, not by assumption, and the massless fields that couple are listed. Not on point 1: the coefficient is not computed from the theory's own dynamics. The number 1.50 is general relativity's with the Standard Model, so the test cannot tell this framework from Einstein's theory.

The repository adds the per-species term in closed form and the count at 1 fm.

## What would change the verdict
- **To partial:** the one-loop scattering of two heavy scalars with the propagator of this action and the purely-virtual rule for χ, showing the logarithm's coefficient is 41/(10π) up to terms of order q²/m_χ².
- **To in-tension:** that calculation giving another coefficient; attack 3410 showing χ contributes a non-analytic term at low energy.

## Sources
- `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1); `proposals/zero-action-gravity/development/static-potential.md` (Result, Conventions); `constraints/newton-quantum-correction.md`; `synthesis/newton-quantum-correction.md`; `project/framework-cell.md`.
- No paper opened for this cell. The Yukawa form of the heavy poles' contribution is from the proposal, which has it from its sources "not recomputed".
- Disclosure: I wrote the proposal and `static-potential.md`. The project checker was not run.
