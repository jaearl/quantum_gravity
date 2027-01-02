# quadratic-gravity-fakeon x graviton-spin2

- verdict: partial
- framework: quadratic-gravity-fakeon, revision 1

## Basis
`proposals/quadratic-gravity-fakeon/proposal.md` (rule 2; requirement rows 2 and 4) gives the spectrum about flat space: a massless graviton, a scalar φ of mass m_φ, and a spin-2 pole χ that is purely virtual, so that "only the graviton propagates in the cutting equations" [1, abstract]. The calculation below checks that the massless pole of the propagator [1, Eq. 6.2] has exactly Einstein's residue. With zero cosmological constant the S matrix is unitary per [1]. Lorentz invariance of the prescription is stated in [2], not in [1]. So the premises of the theorem hold and the soft factor follows. `development/soft-factor.md` (task 3453) computes the tree-level soft factor for emission from a scalar, a fermion, a graviton and φ: it is Weinberg's with one coefficient for all, no diagram with a χ or φ line has the pole, and the R² and C² vertices leave a remainder of relative size (p·q)/m². Equal couplings still come from coupling all matter to one metric (rule 1, "minimal coupling"). **Partial**: derived at tree level; the graviton vertex's normalisation is quoted and loops are not treated.

## What the test asks
`constraints/graviton-spin2.md`: one massless helicity-±2 state with no ghosts, soft emission computed from each kind of matter and from gravitons, the couplings equal and the pole of the stated form.

## Calculation
At η = 0 the propagator of [1, Eq. 6.2] is proportional to 1/(p²(ζM² + γp²)), with ζ > 0 and γ < 0. In partial fractions

$$\frac{M^2}{p^2(\zeta M^2 + \gamma p^2)} = \frac{1}{\zeta}\Big[\frac{1}{p^2} - \frac{\gamma}{\zeta M^2 + \gamma p^2}\Big].$$

The first term is Einstein's graviton with Newton's constant set by ζ alone: the curvature-squared terms do not change its residue. The second is a pole at p² = ζM²/|γ| = m_χ² with the opposite sign: the ghost of Stelle's theory, here given the purely-virtual rule. For soft momenta, q² ≪ m_χ², its exchange is smaller than the graviton's by q²/m_χ²; at the energy of a 100 Hz gravitational wave that is below 10⁻⁶⁸.

```check
zeta, gamma, M = 1.3, -0.7, 2.0
for p2 in (0.01, 0.5, 3.0, 40.0):
    lhs = M ** 2 / (p2 * (zeta * M ** 2 + gamma * p2))
    rhs = (1 / zeta) * (1 / p2 - gamma / (zeta * M ** 2 + gamma * p2))
    assert abs(lhs - rhs) < 1e-12 * abs(lhs)
m2 = zeta * M ** 2 / abs(gamma)                               # the second pole
res = lambda p2: (1 / zeta) * (-gamma / (zeta * M ** 2 + gamma * p2)) * (p2 - m2)
assert abs(res(m2 * (1 + 1e-6)) + 1 / zeta) < 1e-5            # residue -1/zeta: opposite to the graviton's +1/zeta
h_eV, f, mchi_eV = 4.1357e-15, 100.0, 7.2e21                  # h in eV s; 100 Hz; m_chi lower bound in eV
assert (h_eV * f / mchi_eV) ** 2 < 1e-68
```

## Does it get past the published stopping point
Partly. `synthesis/graviton-spin2.md`, points 1 to 3: soft emission is computed at tree level (`development/soft-factor.md`); equal coupling is put in by coupling matter to one metric; the statement is perturbative about flat space. This framework sits where asymptotic safety's cell does on point 2. It differs on one thing: perturbative unitarity is claimed to all orders for fakeon models [2, Sec. 7], so the theorem's premise is a claim of the framework, not a hope. For this Lagrangian [1, Sec. 6] claims it only up to corrections due to the cosmological constant, which loops switch on. Infrared divergences in four dimensions are not treated.

The repository adds the partial fractions with the residue checked, nothing else.

## What would change the verdict
- **To reproduces:** the soft factor at one loop with the purely-virtual rule, with the Ward identities of task 3452.
- **To in-tension:** attack 3410 showing χ appears in a cut, or that Lorentz invariance of the S matrix fails; a non-zero cosmological constant spoiling the flat-space S matrix at a level its size does not suppress.

## Sources
- `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1); `proposals/quadratic-gravity-fakeon/development/soft-factor.md`; `constraints/graviton-spin2.md`; `synthesis/graviton-spin2.md`; `project/framework-cell.md`.
1. Anselmi 2017, "On the quantum field theory of the gravitational interactions", arXiv:1704.07728. **Opened** in part (ar5iv): abstract, introduction, Eqs. 6.1, 6.2; more by source check 3576.
2. Anselmi 2018, "Fakeons and Lee-Wick models", arXiv:1801.00915. **Opened** in part (TeX): introduction, Sec. 7 opening and close, conclusions. For gravity the step from its cutting equations to unitarity is cited to another paper.
- Disclosure: I wrote the proposal. The project checker was not run.
