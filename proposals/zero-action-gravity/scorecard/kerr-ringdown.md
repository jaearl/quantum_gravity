# zero-action-gravity x kerr-ringdown

- verdict: not-addressed
- framework: zero-action-gravity, revision 3

## Basis
`proposals/zero-action-gravity/proposal.md` does not name this test; it falls under "The rest: not yet checked". No file in the repository contains a rotating black-hole solution of the induced equations, a quasinormal-mode frequency, or a statement about horizon area in mergers. None of the attacks (`attacks/codinhood-1.md` to `-7.md`) treats black-hole perturbations. Nothing says what the framework gives.

The framework has an induced Einstein term (rule 3), so one would expect Kerr and its spectrum at leading order. I do not score that as "consistent": `constraints/kerr-ringdown.md` calls "predictions without a computed spectrum" vacuous, and the framework is held to the entry's version of passing.

## What the test asks
`constraints/kerr-ringdown.md`: compute the 220 mode's frequency and damping time for a 60–70 solar-mass spinning remnant. Pass: shifts within the 90% intervals (for GW250114, δf = 0.02 ± 0.02), and horizon area grows in mergers.

## Does it get past the published stopping point
No. `synthesis/kerr-ringdown.md`: no tensor mode of a rotating hole from the approach's own equations; the background is put in; passing rests on the general-relativity limit, not a computed number. This framework is at the third point without even a stated estimate in its files.

## What the framework would have to compute
My judgment; it supports no verdict.

- **The background.** The induced action is Einstein's plus non-local C² and R² terms with coefficients fixed by the content (prediction 3). Kerr is Ricci-flat, so it solves the local quadratic-curvature equations up to the Gauss–Bonnet identity; with the non-local kernels this must be shown, not assumed.
- **The shift.** Corrections to the mode equation should be of relative order N₂ (l_P/r)² times logarithms, with r the horizon scale.

```check
from math import pi, log
lP, G_c2 = 1.616255e-35, 1476.625           # m; G M_sun / c^2 in m
r = 2 * G_c2 * 65                           # Schwarzschild radius scale of a 65 solar-mass remnant
N2 = (4 + 70) + 3 * 48 + 12 * 12            # SM + 3 nu + 70 scalars
est = N2 / (120 * pi) * (lP / r) ** 2 * log((r / lP) ** 2)
assert 1.9e5 < r < 2.0e5 and 1e-78 < est < 3e-78
assert est < 0.02 * 1e-70                    # far below the 0.02 error on delta f
```

  An estimate of about 10⁻⁷⁸, some 76 orders below the measurement error. If right, the framework would pass with no distinguishing signal, as the three approaches in the synthesis's point 3 expect of themselves.
- **Area.** The area theorem needs an energy condition on the effective stress tensor of the curvature-squared terms; not examined.
- **Hidden species.** Massless scalars coupled only to gravity do not change vacuum ringdown at this order (my judgment); massive ones in the right range could form superradiant clouds, which the content condition does not exclude.

## What would change the verdict
- **To consistent:** a file showing that Kerr solves the induced tracefree equations to the order kept.
- **To partial or reproduces:** the 220 mode's δf and δτ from the induced C² and R² kernels, for Schwarzschild first, then with spin.
- **To in-tension:** a horizon-scale effect not suppressed by (l_P/r)²: for instance an instability of Kerr under the non-local terms, or the unimodular constraint changing the mode equation.

## Sources
- `proposals/zero-action-gravity/proposal.md` (revision 3)
- `proposals/zero-action-gravity/attacks/codinhood-1.md` to `codinhood-7.md` (1–4: headers only; 5–7 in full)
- `constraints/kerr-ringdown.md` (Statement and test sections), `synthesis/kerr-ringdown.md` (shared failures and requirements), `project/framework-cell.md`
- No paper opened. Disclosure: I wrote the seven attacks.
