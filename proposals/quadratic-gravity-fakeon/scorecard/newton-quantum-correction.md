# quadratic-gravity-fakeon x newton-quantum-correction

- verdict: partial
- framework: quadratic-gravity-fakeon, revision 1

## Basis
`proposals/quadratic-gravity-fakeon/proposal.md` (rule 3; requirement row 4) says that below m_φ and m_χ the action is Einstein's with the Standard Model, the two extra poles giving Yukawa terms. Two development files now derive the long-distance coefficient at one loop. `development/newton-correction.md` (task 3439) shows from the action in separated variables [Anselmi, arXiv:1809.05037, Eqs. 1.2, 1.3] that diagrams with only massless lines are general relativity's vertex for vertex, and that the static potential needs only spacelike q², where the purely-virtual rule does not act. `development/mixed-diagrams.md` (task 3445) lists every one-loop diagram with a χ or φ line and expands it. None corrects the graviton-loop term. The massless-matter loops are multiplied by (1 + **q**²/m²)⁻², and diagrams with a heavy line inside the loop are analytic in q². So the coefficient is 41/(10π) at one loop, with corrections 12/(mr)² on the matter loops only. **Partial**: derived at one loop; the propagator decomposition is quoted as standard, not from an opened source.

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
On point 2 of `synthesis/newton-quantum-correction.md` only: the extra fields are decoupled by a stated mass, m_φ = 2.9 × 10¹³ GeV and m_χ above 7.2 × 10¹² GeV, not by assumption, and the massless fields that couple are listed. On point 1 at one loop: the coefficient follows from the theory's own vertices (the two development files). The number 1.50 is general relativity's with the Standard Model, so the test cannot tell this framework from Einstein's theory.

The repository adds the per-species term in closed form and the count at 1 fm.

## What would change the verdict
- **To reproduces:** the propagator decomposition from an opened source, and the two-loop case, where a χ line can sit beside a massless cut.
- **To in-tension:** that calculation giving another coefficient; attack 3410 showing χ contributes a non-analytic term at low energy.

## Sources
- `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1); `proposals/zero-action-gravity/development/static-potential.md` (Result, Conventions); `proposals/quadratic-gravity-fakeon/development/newton-correction.md`, `development/mixed-diagrams.md`; `constraints/newton-quantum-correction.md`; `synthesis/newton-quantum-correction.md`; `project/framework-cell.md`.
- No paper opened for this cell beyond those the development files record. The Yukawa form of the heavy poles' contribution is from the proposal, which has it from its sources "not recomputed".
- Disclosure: I wrote the proposal and `static-potential.md`. The project checker was not run.
