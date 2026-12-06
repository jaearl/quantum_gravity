# quadratic-gravity-fakeon x graviton-mass

- verdict: consistent
- framework: quadratic-gravity-fakeon, revision 1

## Basis
`proposals/quadratic-gravity-fakeon/proposal.md` (rule 2; requirement rows 2 and 4) has a massless graviton, a scalar φ at 2.9 × 10¹³ GeV and a spin-2 pole χ above 7.2 × 10¹² GeV that is purely virtual and has no states. `scorecard/graviton-spin2.md` shows from the propagator [1, Eq. 6.2] that the massless pole sits at p² = 0 exactly, for any values of the curvature-squared couplings, so about flat space the helicity-2 mode has E = pc at tree level and m_g = 0. The framework keeps diffeomorphism invariance (rule 1), which is what forbids a mass term at higher orders; that it survives the purely-virtual prescription is the source's claim [1, abstract], not rechecked. The test asks for the dispersion on an expanding background with the measured Λ, and for generation; neither is in the repository. **Consistent**: the ingredients are there and nothing conflicts.

## What the test asks
`constraints/graviton-mass.md`: the low-energy dispersion relation of the helicity-2 mode at 10 to 1000 Hz. Pass: massless, or m_g ≤ 1.92 × 10⁻²³ eV/c² with generation as in general relativity.

## Calculation
Sizes only. The pole at m_χ is 44 orders of magnitude above the bound, and it is not a state, so it is not a "heavy graviton" that detectors could receive. Within the wave equation the Weyl term changes the dispersion of a wave of frequency f by terms of relative order (hf/m_χ)², below 10⁻⁶⁴ at 1000 Hz. On a background of curvature H₀² the corresponding terms are of order (H₀/m_χ)², below 10⁻¹⁰⁸ (my estimate, by dimensions; not derived).

```check
m_chi_eV, bound = 7.2e21, 1.92e-23
assert m_chi_eV / bound > 1e44
h_eV = 4.1357e-15                                   # eV s
assert (h_eV * 1000 / m_chi_eV) ** 2 < 1e-64 and (h_eV * 10 / m_chi_eV) ** 2 < 1e-68
H0_eV = 1.5e-33                                     # hbar H0 for H0 = 70 km/s/Mpc
assert abs(6.582e-16 * 70 / 3.0857e19 / H0_eV - 1) < 0.01
assert (H0_eV / m_chi_eV) ** 2 < 1e-108
```

## Does it get past the published stopping point
On one need of `synthesis/graviton-mass.md`: "the mass and matter coupling of every extra mode" is given: φ with strength ⅓ of gravity and range 6.9 × 10⁻³⁰ m, χ with −4/3 and range below 2.7 × 10⁻²⁹ m and no states (`scorecard/inverse-square-short-range.md`). Not on the others: no dispersion relation on an expanding background with Λ, where the source's unitarity statement does not hold as it stands; diffeomorphism invariance is assumed, not derived; no quadrupole formula from the framework's rules.

The repository adds nothing to published work here.

## What would change the verdict
- **To partial:** the tensor wave equation of this action on a late-time expanding background with Λ, with the purely-virtual projection, showing the correction to E = pc explicitly. The inflationary case is done in arXiv:2005.10293; the late-time case is the same calculation with H₀ in place of the inflationary H.
- **To in-tension:** attack 3410 showing the prescription breaks a diffeomorphism Ward identity, which would allow a mass.

## Sources
- `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1); `proposals/quadratic-gravity-fakeon/scorecard/graviton-spin2.md`, `scorecard/inverse-square-short-range.md`; `constraints/graviton-mass.md`; `synthesis/graviton-mass.md`; `project/framework-cell.md`.
1. Anselmi 2017, arXiv:1704.07728. **Opened** in part (ar5iv): abstract, Eqs. 6.1, 6.2.
- Disclosure: I wrote the proposal and both cells cited. The project checker was not run.
