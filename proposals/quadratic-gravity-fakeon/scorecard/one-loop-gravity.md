# quadratic-gravity-fakeon x one-loop-gravity

- verdict: partial
- framework: quadratic-gravity-fakeon, revision 1

## Basis
`proposals/quadratic-gravity-fakeon/proposal.md` ("Running"; requirement rows 9 and 11) rests on two published results. Salvio and Strumia compute the one-loop divergences of this action with any number of vectors, fermions and scalars, and find they have "a tensorial structure equal to the structure of the graviton kinetic term", so they renormalise f₂ and f₀ [1, before Eq. 34]. Anselmi shows that the purely-virtual rule cannot change them: the extra pinching conditions have no solutions when the loop momentum goes to infinity, so "the LW pinching does not affect the renormalization of the theory" [2, before Eq. 2.2]. The calculation below maps the test's two counterterms onto the action's terms. It is **partial**, not "reproduces": the divergences are published and opened, not re-derived here; the one-loop amplitude for external matter is not written out; the low-energy logarithms are not derived.

## What the test asks
`constraints/one-loop-gravity.md`: with matter included, external-matter amplitudes are finite or "their counterterms follow from finitely many inputs"; and the amplitudes contain general relativity's logarithms at low energy.

## Calculation
In four dimensions R_μν R^μν = ½C² − ½E + ⅓R², E the Euler density. So the pure-gravity counterterm of the test becomes

$$\tfrac{1}{120}R^2 + \tfrac{7}{20}R_{\mu\nu}R^{\mu\nu} = \tfrac18 R^2 + \tfrac{7}{40}C^2 - \tfrac{7}{40}E,$$

two terms of the action and a total derivative; the scalar's (203/80)R² is a shift of α. Nothing is left over. Here the full coefficients, with the quadratic terms inside the loops, are those of [1, Eq. 34]: for the Standard Model the bracket of f₂ is 18.0, and f₀² changes by a fraction 2 × 10⁻¹² per e-fold of scale.

```check
from math import pi
assert abs(1 / 120 + 7 / 20 / 3 - 1 / 8) < 1e-15 and abs(7 / 20 / 2 - 7 / 40) < 1e-15
b2 = 133 / 10 + 12 / 5 + 45 / 20 + 4 / 60
assert abs(b2 - 18.02) < 0.01
f22, f02, xi = 1.73e-11, 2.76e-10, 0.0                      # the proposal's values; f22 is its lower bound
d_f02 = (5 / 3 * f22 ** 2 + 5 * f22 * f02 + 5 / 6 * f02 ** 2 + f02 ** 2 / 12 * 4 * (1 + 6 * xi) ** 2) / (16 * pi ** 2)
assert abs(d_f02 / f02 / 2.6e-12 - 1) < 0.05
assert b2 * f22 / (16 * pi ** 2) < 2e-12
```

## Does it get past the published stopping point
On two of three points (`synthesis/one-loop-gravity.md`, "What the failures share"). Point 2: the passing case is the observed content, with no supersymmetry [1]. "What a new theory would need", first item: the coefficient replacing (203/80)R² follows from finitely many inputs. Not point 1: no amplitude with external matter is exhibited. Not point 3: below m_χ the theory is Einstein's with the Standard Model, so the logarithms should be the effective theory's; that is decoupling, my judgment, not a derivation.

The repository adds nothing to [1, 2] beyond the mapping above and the numbers.

## What would change the verdict
- **To reproduces:** a development file with the one-loop amplitude for two matter particles exchanging gravitons in this theory, its divergence absorbed and its ln(−q²) terms shown equal to general relativity's below m_χ.
- **To in-tension:** attack 3410 showing that the prescription changes the one-loop divergences or breaks a Ward identity.

## Sources
- `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1); `constraints/one-loop-gravity.md`; `synthesis/one-loop-gravity.md`; `project/framework-cell.md`.
1. Salvio & Strumia 2014, "Agravity", arXiv:1403.4226. **Opened** in part (ar5iv): Eq. 34 and the paragraph before it.
2. Anselmi 2017, "On the quantum field theory of the gravitational interactions", arXiv:1704.07728. **Opened** in part (ar5iv): abstract, introduction, the paragraph before Eq. 2.2, which concerns the wider class with six-derivative terms; the argument does not depend on them (my reading).
- Disclosure: I wrote the proposal. The project checker was not run.
