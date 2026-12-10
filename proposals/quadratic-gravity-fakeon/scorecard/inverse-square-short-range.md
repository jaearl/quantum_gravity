# quadratic-gravity-fakeon x inverse-square-short-range

- verdict: partial
- framework: quadratic-gravity-fakeon, revision 1

## Basis
`proposals/quadratic-gravity-fakeon/proposal.md` (rule 3; prediction 3) says the two extra poles give Yukawa terms of range 1/m, "from sources, not recomputed". The calculation below recomputes them from the linearised action: one exchange between static masses, with the spin-2 and spin-0 projectors of the propagator [1, Eqs. 13, 14]. It gives α and λ for both modes, and both ranges are 24 orders of magnitude below the bound. It is **partial**, not "reproduces": tree level and static sources only; the Einstein term is added to the propagator of [1] by me; m_φ is fixed only under the proposal's assumption 2 (inflation by φ); and that the purely-virtual rule leaves the static exchange unchanged is argued (the rule differs from the usual one only where the exchanged momentum can be on shell, and a static exchange is spacelike).

## What the test asks
`constraints/inverse-square-short-range.md`: the non-relativistic potential at 10 µm to 10 mm, with (α, λ) for each light mode; for |α| = 1, λ < 38.6 µm.

## Calculation
The quadratic action about flat space is k²[−½P⁽²⁾(1 + k²/m_χ²) + P⁽⁰⁾(1 + k²/m_φ²)] up to normalisation and gauge terms. For conserved static sources T_μν P⁽²⁾ T^μν = ⅔ρ² and T_μν P⁽⁰⁾ T^μν = ⅓ρ², so the exchange is proportional to

$$\frac{4}{3}\,\frac{1}{k^2(1 + k^2/m_\chi^2)} - \frac{1}{3}\,\frac{1}{k^2(1 + k^2/m_\phi^2)},\qquad \frac{1}{k^2(1 + k^2/m^2)} = \frac{1}{k^2} - \frac{1}{k^2 + m^2},$$

normalised so that Einstein's theory gives 1/k². Hence

$$V(r) = -\frac{Gm_1m_2}{r}\Big[1 - \frac43 e^{-m_\chi r} + \frac13 e^{-m_\phi r}\Big].$$

Two modes: α = −4/3 with λ = 1/m_χ below 2.7 × 10⁻²⁹ m, and α = +1/3 with λ = 1/m_φ = 6.9 × 10⁻³⁰ m. No mode is lighter than 5.1 meV. V is finite at r = 0, the known property of Stelle's theory.

```check
from math import exp
assert abs((2 / 3) / (1 / 2) - 4 / 3) < 1e-15 and abs((1 / 6) / (1 / 2) - 1 / 3) < 1e-15   # weights against Einstein's 2/3 - 1/6 = 1/2
for k2, m2 in ((0.3, 2.0), (5.0, 0.7)):
    assert abs(1 / (k2 * (1 + k2 / m2)) - (1 / k2 - 1 / (k2 + m2))) < 1e-12
assert abs(1 - 4 / 3 + 1 / 3) < 1e-15                                 # the 1/r terms cancel at r = 0
hc = 1.9733e-16                                                       # GeV m
lam_chi, lam_phi = hc / 7.2e12, hc / 2.86e13
assert abs(lam_chi / 2.74e-29 - 1) < 0.01 and abs(lam_phi / 6.9e-30 - 1) < 0.01
assert 38.6e-6 / lam_chi > 1e24 and 7.2e12 * 1e12 / 5.1 > 1e24        # range and mass against the bound (5.1 meV)
assert exp(-min(52e-6 / lam_chi, 700)) < 1e-300                       # size at 52 micrometres
```

## Does it get past the published stopping point
Yes on three of the four needs in `synthesis/inverse-square-short-range.md`: the potential comes from the rule; every mode is listed, none light; a non-Yukawa correction does not arise at this order. The fourth, "a value for each mass, not fitted to the bound", holds for m_φ under assumption 2 and as a lower bound for m_χ. Loop corrections give power laws of relative size l_P²/r² (`scorecard/newton-quantum-correction.md`): 10⁻⁶⁰ at 52 µm.

The repository adds nothing new to Stelle's potential; it adds the numbers for the masses fixed by inflation.

## What would change the verdict
- **To reproduces:** the static limit derived with the purely-virtual rule itself, from [2] or a development file.
- **To in-tension:** nothing at reachable distances; the ranges are 10⁻²⁹ m.

## Sources
- `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1); `constraints/inverse-square-short-range.md`; `synthesis/inverse-square-short-range.md`; `project/framework-cell.md`.
1. Salvio & Strumia 2014, "Agravity", arXiv:1403.4226. **Opened** in part (ar5iv): Eqs. 13, 14.
2. Anselmi 2017, arXiv:1704.07728. **Opened** in part: abstract, Eqs. 6.1, 6.2.
- Stelle's potential is from memory, not opened; the cell derives it. Disclosure: I wrote the proposal. The project checker was not run.
