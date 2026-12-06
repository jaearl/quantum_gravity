# quadratic-gravity-fakeon x gw-speed

- verdict: consistent
- framework: quadratic-gravity-fakeon, revision 1

## Basis
In `proposals/quadratic-gravity-fakeon/proposal.md` light and gravitational waves move on the null cone of one metric: the action is local and Lorentz invariant, matter is minimally coupled (rule 1), and the massless spin-2 pole is at p² = 0 for any curvature-squared couplings (`scorecard/graviton-spin2.md`, from [1, Eq. 6.2]). So Δv = 0 about flat space at tree level, by construction. The test asks for the speed on a cosmological background at the event's frequency; that is not derived in the repository. The estimate below bounds the possible correction by dimensions. **Consistent**: nothing derived for the case asked, nothing in conflict.

## What the test asks
`constraints/gw-speed.md`: Δv/v_EM between −3 × 10⁻¹⁵ and +7 × 10⁻¹⁶ for the tensor mode at the event's frequency on a cosmological background. "A theory with equal speeds passes automatically."

## Calculation
Sizes only. The curvature-squared terms can change the tensor wave equation on a background of curvature H² by terms of relative order (H/m_χ)² and (hf/m_χ)². With m_χ above 7.2 × 10¹² GeV these are below 10⁻¹⁰⁸ today and below 10⁻⁶⁴ at 1000 Hz: 49 orders of magnitude inside the window at the least. The scalar φ is not a wave detectors respond to at these frequencies: its threshold is m_φc²/h = 7 × 10³⁶ Hz.

```check
m_chi_eV, h_eV, H0_eV = 7.2e21, 4.1357e-15, 1.5e-33
assert (H0_eV / m_chi_eV) ** 2 < 1e-108 and (h_eV * 1000 / m_chi_eV) ** 2 < 1e-64
assert 7e-16 / (h_eV * 1000 / m_chi_eV) ** 2 > 1e49
f_phi = 2.86e22 / h_eV                                   # m_phi c^2 / h in Hz
assert abs(f_phi / 6.9e36 - 1) < 0.01
```

## Does it get past the published stopping point
No. `synthesis/gw-speed.md` asks for Δv/v_EM "without setting a Lorentz-violating coupling by hand" and on an FLRW background with light's speed computed in the same state. Here Lorentz invariance and the single metric are inputs, as in general relativity, and the cosmological case is estimated, not derived. What is given: the speed, or absence, of every extra mode (φ above 10³⁶ Hz; χ has no states).

The repository adds nothing to published work here.

## What would change the verdict
- **To partial:** the tensor wave equation of this action on a late-time FLRW background with the purely-virtual projection, as arXiv:2005.10293 does for inflation, showing the propagation speed.
- **To in-tension:** attack 3410 showing the prescription is not Lorentz invariant, or that its violation of microcausality (proposal, "Numbers": below 9 × 10⁻³⁸ s) accumulates over cosmological distances.

## Sources
- `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1); `proposals/quadratic-gravity-fakeon/scorecard/graviton-spin2.md`; `constraints/gw-speed.md`; `synthesis/gw-speed.md`; `project/framework-cell.md`.
1. Anselmi 2017, arXiv:1704.07728. **Opened** in part (ar5iv): abstract, Eqs. 6.1, 6.2.
- Disclosure: I wrote the proposal and the cell cited. The project checker was not run.
