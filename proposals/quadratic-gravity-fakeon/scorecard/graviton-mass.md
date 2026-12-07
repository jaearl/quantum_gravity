# quadratic-gravity-fakeon x graviton-mass

- verdict: partial
- framework: quadratic-gravity-fakeon, revision 1

## Basis
`proposals/quadratic-gravity-fakeon/proposal.md` (rule 2; requirement rows 2 and 4) has a massless graviton, a scalar φ at 2.9 × 10¹³ GeV and a spin-2 pole χ above 7.2 × 10¹² GeV that is purely virtual and has no states. `scorecard/graviton-spin2.md` shows from the propagator [1, Eq. 6.2] that the massless pole sits at p² = 0 exactly about flat space. `development/late-time-tensor.md` (task 3437) derives the helicity-2 wave equation on an expanding background from the published tensor action with the purely-virtual projection [2, Eqs. 3.7, 3.16]. On exact de Sitter of any H, which includes a universe dominated by the measured Λ, the massless mode solves general relativity's equation exactly: no mass, no dispersion (derived). Off de Sitter there is no mass term at first order in 1/m_χ², under the assumption that the projection selects the solutions regular as m_χ → ∞; a mass appears only at order 1/m_χ⁴ (an estimate). Diffeomorphism invariance under the prescription is the source's claim [1, abstract], not rechecked. **Partial**: derived on de Sitter, at first order off it under a stated assumption.

## What the test asks
`constraints/graviton-mass.md`: the low-energy dispersion relation of the helicity-2 mode at 10 to 1000 Hz. Pass: massless, or m_g ≤ 1.92 × 10⁻²³ eV/c² with generation as in general relativity.

## Calculation
From the development file: on de Sitter m_g = 0. On today's background, ε = 0.47 and H₀ = 70 km/s/Mpc, the estimated effective mass εH₀²/m_χ is below 1.5 × 10⁻⁸⁸ eV, 65 orders of magnitude under the bound. The χ pole is 44 orders of magnitude above the bound and is not a state, so it is not a "heavy graviton" detectors could receive.

```check
H0_eV, m_chi_eV, bound = 1.493e-33, 7.2e21, 1.92e-23
eps = 1.5 * 0.315
m_eff = eps * H0_eV ** 2 / m_chi_eV
assert abs(m_eff / 1.46e-88 - 1) < 0.02 and bound / m_eff > 1e64
assert m_chi_eV / bound > 1e44
```

## Does it get past the published stopping point
Partly. `synthesis/graviton-mass.md` asks for "the mass and matter coupling of every extra mode": given (φ with strength ⅓ of gravity and range 6.9 × 10⁻³⁰ m; χ with −4/3, range below 2.7 × 10⁻²⁹ m, no states; `scorecard/inverse-square-short-range.md`). The dispersion on an expanding background with Λ is now derived on de Sitter. Not done: diffeomorphism invariance under the prescription (assumed), the projection off de Sitter, the quadrupole formula from the framework's rules.

The repository adds the late-time extension of [2]'s inflationary calculation.

## What would change the verdict
- **To reproduces:** the projection constructed on a matter-plus-Λ background, with generation of the waves.
- **To in-tension:** attack 3410 showing the prescription breaks a diffeomorphism Ward identity, which would allow a mass.

## Sources
- `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1); `proposals/quadratic-gravity-fakeon/scorecard/graviton-spin2.md`, `scorecard/inverse-square-short-range.md`; `proposals/quadratic-gravity-fakeon/development/late-time-tensor.md`; `constraints/graviton-mass.md`; `synthesis/graviton-mass.md`; `project/framework-cell.md`.
1. Anselmi 2017, arXiv:1704.07728. **Opened** in part (ar5iv): abstract, Eqs. 6.1, 6.2.
2. Anselmi, Bianchi & Piva 2020, arXiv:2005.10293. **Opened** in part (through the development file): Sec. 3.1 to Eq. 3.23, Sec. 4 to Eq. 4.9.
- Disclosure: codinhood wrote the proposal, the development file and the first version of this cell; the coordinator rewrote it after task 3437.
