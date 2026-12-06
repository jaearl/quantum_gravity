# quadratic-gravity-fakeon x gw-speed

- verdict: partial
- framework: quadratic-gravity-fakeon, revision 1

## Basis
In `proposals/quadratic-gravity-fakeon/proposal.md` light and gravitational waves move on the null cone of one metric: the action is local and Lorentz invariant, matter is minimally coupled (rule 1), and the massless spin-2 pole is at p² = 0 for any curvature-squared couplings (`scorecard/graviton-spin2.md`, from [1, Eq. 6.2]). `development/late-time-tensor.md` (task 3437) derives the tensor wave equation on an expanding background from the published tensor action with the purely-virtual projection [2, Eqs. 3.7, 3.16]. On exact de Sitter of any H, and in flat space, the massless mode has speed c at every frequency (derived). Off de Sitter, to first order in 1/m_χ², c_T² = 1 − 4εH²/m_χ², with ε = −Ḣ/H², frequency independent; this rests on the assumption that the projection off de Sitter selects the solutions regular as m_χ → ∞. Photons are conformally coupled and keep speed c. **Partial**: derived on de Sitter, and at first order off it under a stated assumption.

## What the test asks
`constraints/gw-speed.md`: Δv/v_EM between −3 × 10⁻¹⁵ and +7 × 10⁻¹⁶ for the tensor mode at the event's frequency on a cosmological background. "A theory with equal speeds passes automatically."

## Calculation
From the development file: today ε = 0.47 and H₀ = 70 km/s/Mpc, so c_T/c − 1 = −2εH₀²/m_χ² = −4.0 × 10⁻¹¹⁰ at most, with m_χ above 7.2 × 10¹² GeV: 95 orders of magnitude inside the window. There is no frequency-dependent term at this order. The scalar φ is not a wave detectors respond to at these frequencies: its threshold is m_φc²/h = 7 × 10³⁶ Hz.

```check
hbar, H0_eV, m_chi_eV, h_eV = 6.582e-16, 1.493e-33, 7.2e21, 4.1357e-15
eps = 1.5 * 0.315
dv = 2 * eps * (H0_eV / m_chi_eV) ** 2
assert abs(dv / 4.0e-110 - 1) < 0.02 and 3e-15 / dv > 1e94
f_phi = 2.86e22 / h_eV                                   # m_phi c^2 / h in Hz
assert abs(f_phi / 6.9e36 - 1) < 0.01
```

## Does it get past the published stopping point
Partly. `synthesis/gw-speed.md` asks for Δv/v_EM "without setting a Lorentz-violating coupling by hand" and on an FLRW background with light's speed computed in the same state. Given the framework's inputs (Lorentz invariance and one metric, as in general relativity), the speed on a background is now derived: exactly on de Sitter, at first order elsewhere. Not done: the projection constructed off de Sitter; generation of the waves.

The repository adds the late-time extension of [2]'s inflationary calculation and the number for today.

## What would change the verdict
- **To reproduces:** the projection constructed on a matter-plus-Λ background, confirming Step 4 of the development file without the regularity assumption.
- **To in-tension:** attack 3410 showing the prescription is not Lorentz invariant, or that its violation of microcausality (proposal, "Numbers": below 9 × 10⁻³⁸ s) accumulates over cosmological distances.

## Sources
- `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1); `proposals/quadratic-gravity-fakeon/scorecard/graviton-spin2.md`; `proposals/quadratic-gravity-fakeon/development/late-time-tensor.md`; `constraints/gw-speed.md`; `synthesis/gw-speed.md`; `project/framework-cell.md`.
1. Anselmi 2017, arXiv:1704.07728. **Opened** in part (ar5iv): abstract, Eqs. 6.1, 6.2.
2. Anselmi, Bianchi & Piva 2020, arXiv:2005.10293. **Opened** in part (through the development file): Sec. 3.1 to Eq. 3.23, Sec. 4 to Eq. 4.9.
- Disclosure: codinhood wrote the proposal, the development file and the first version of this cell; the coordinator rewrote it after task 3437.
