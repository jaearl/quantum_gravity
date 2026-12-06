# quadratic-gravity-fakeon x lorentz-violation-photons

- verdict: consistent
- framework: quadratic-gravity-fakeon, revision 1

## Basis
`proposals/quadratic-gravity-fakeon/proposal.md` (rule 1; requirement row 6) takes Lorentz invariance and locality of the action as inputs, with no cutoff, shortest length or preferred frame; row 6 reads "both exact by construction; microcausality given up below 10⁻³⁷ s". With an exactly Lorentz-invariant theory the photon has E = pc at every energy and the test's first pass condition holds: "no energy-dependent speed". Two things keep this from being a derivation. That the purely-virtual prescription itself is Lorentz invariant is the sources' claim: Anselmi, arXiv:1801.00915, introduction, states that with the loop space-momentum domain deformed into complex values "Lorentz invariance is recovered" (opened in `development/ward-identities.md`); it was not found in the parts of [1] I opened. And the photon's propagation with graviton and χ loops included is not computed. The estimate below shows that even a violation at the scale where microcausality is given up would be far inside the n = 2 limit and that the n = 1 limit could not be met by it. **Consistent.**

## What the test asks
`constraints/lorentz-violation-photons.md`: the photon dispersion relation at 0.2 to 7 TeV and the delay law over cosmological distances. Pass: no energy-dependent speed, or E_QG above 1.0 × 10²⁰ GeV for n = 1 and 6.9 × 10¹¹ GeV for n = 2.

## Calculation
A conditional estimate. The only scale at which the framework departs from a local Lorentz-invariant field theory is m_χ, above 7.2 × 10¹² GeV. If the prescription did induce an energy-dependent photon speed, its scale would be E_QG of order m_χ. For n = 2 that is above the limit by a factor 10 at the least, and the fractional change of speed at 7 TeV would be below 10⁻¹⁸. For n = 1 the limit is 8.2 Planck energies, so a linear term at m_χ, or at any scale below M_Pl, is excluded: the framework needs the linear term to be exactly absent, which Lorentz invariance gives.

```check
m_chi = 7.2e12                                   # GeV, lower bound
assert m_chi / 6.9e11 > 10 and (7e3 / m_chi) ** 2 < 1e-18
assert 1.0e20 / 1.2209e19 > 8.1 and m_chi < 1.0e20        # n = 1: a linear term at m_chi would fail
```

## Does it get past the published stopping point
On one need of `synthesis/lorentz-violation-photons.md`: it says whether Lorentz invariance is exact, emergent or broken (exact, as an input). Not on the rest: "show it follows from the fundamental rule" is not done through quantisation, and no photon dispersion relation is derived from the dynamics.

The repository adds nothing to published work here.

## What would change the verdict
- **To partial:** the photon self-energy at one loop with graviton, φ and purely-virtual χ exchange, shown to be a function of p² only.
- **To in-tension:** attack 3410 finding that the prescription selects a frame (older Lee–Wick prescriptions did; from memory, not opened), with a linear term in the photon dispersion.

## Sources
- `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1); `constraints/lorentz-violation-photons.md`; `synthesis/lorentz-violation-photons.md`; `project/framework-cell.md`.
1. Anselmi 2017, arXiv:1704.07728. **Opened** in part (ar5iv): abstract, introduction, Eqs. 6.1, 6.2; a search of its text for "Lorentz inv" found nothing.
- Disclosure: I wrote the proposal. The project checker was not run.
