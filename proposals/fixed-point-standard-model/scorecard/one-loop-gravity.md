# fixed-point-standard-model x one-loop-gravity

- verdict: partial
- framework: fixed-point-standard-model, as admitted (commit 53253be)

## Basis
The entry passes a completion whose counterterms are fixed by finitely many inputs. One case is computed: with the framework's own matter, in one f(R) truncation, the R² coupling is irrelevant, so rule 3 makes it an output (below, by the flow of `proposals/fixed-point-standard-model/development/static-potential-fr-flow.md`). With a scalar and both counterterm structures, one of two is fixed [1]. No external-matter amplitude is computed. **Partial**, as in `survey/asymptotic-safety/one-loop-gravity.md`: truncated Euclidean flows only.

## What the framework's rules and inputs change against the survey cell
1. **The entry's second way to pass is rule 3:** "Each relevant direction of the fixed point is one input. Every other coupling is fixed". `requirements.md` row 11 scores it "partly".
2. **Whether R² is an input is open.** The proposal lists one curvature-squared input, from an f(R) flow without matter. With Standard Model matter "there are two UV-relevant directions" [2], and R² is an output. If instead it is an input, it is measured, and the entry still passes if the list ends there.
3. **The matter is the observed one, in some schemes.** `attacks/jaearl-2.md`: the works in its table all have a fixed point for the Standard Model in some scheme, but in [2] it does not converge with the type II operator, the kind F2 uses. F2's exclusion of other contents does not survive.

## What the test asks
`constraints/one-loop-gravity.md`: "with matter included, external-matter amplitudes are finite, or their counterterms follow from finitely many inputs."

## Calculation
Type I flow of [2], φ = g₀ + g₁r + g₂r² (r = R/k²), solved for (N_S, N_D, N_V) = (4, 24, 12), the framework's content; the development file did (4, 45/2, 12).

- **Fixed point:** 16π²(g₀, g₁, g₂) = (−7.52, −5.46, 1.20); exponents 4, 2.33, −1.62, as published [2]. At order 8 in [2]: still two positive; the third is −1.72.
- **What it leaves out:** R_{αβ}R^{αβ}. In [1] (scalar, R² and C²) the exponents are 2.67, 1.39, 7.86, −1.50: three inputs for four couplings.
- **Not delivered at low energy:** the development file's branch towards weak gravity ends at a pole, and the other was not computed.

```check
import numpy as np
from math import pi
c = 1 / (4 * pi)**2
P = np.polynomial.polynomial
def mul(*ps):                                             # product of series in r, kept to r^2
    out = np.array([1.0])
    for p in ps: out = P.polymul(out, p)[:3]
    return np.pad(out, (0, 3 - len(out)))
def inv(p):
    p = np.pad(np.array(p, float), (0, 3 - len(p))); a = 1 / p[0]
    return np.array([a, -p[1] * a * a, (p[1]**2 - p[0] * p[2]) * a**3])
def rhs(g, b, m):                                         # traces of arXiv:1802.00498, type I, d = 4
    (_, g1, g2), (_, b1, b2), (S, F, V) = g, b, m; D = 2 * g2 + g1 / 3
    grav = (2.5 * c * mul([1, -1/6], [1, -1/12], inv([1, 1/6]))
            + 5/12 * c * mul([b1 + 2 * g1, 2 * b2], inv([g1, 2 * g2]), [1, -2/3], [1, -1/6])
            + c * g2 / D * mul([1, -1/2], [1, 11/12]) + c / 6 * b2 / D * mul([1, 3/2], [1, -1/3], [1, -5/6])
            - c / 48 * mul([72, 18, -19], inv([1, -1/4])))
    return grav + (S / 2 * c * mul([1, 1/4], [1, 1/6]) - 2 * F * c * mul([1, 1/6])
                   + V / 2 * c * (3 * mul([1, 1/6], [1, 1/12], inv([1, 1/4])) - mul([1, 1/2], [1, -1/12])))
def beta(g, m):                                           # lhs: b + (4 g0, 2 g1, 0)
    f = lambda b: np.array(b) + np.array([4 * g[0], 2 * g[1], 0]) - rhs(g, b, m)
    r0 = f((0., 0., 0.)); A = np.array([f(e) - r0 for e in np.eye(3)]).T
    return np.linalg.solve(A, -r0)
def solve(m, g=(-0.045, -0.034, 0.0075)):
    g = np.array(g)
    for _ in range(40):
        J = np.array([(beta(g + 1e-6 * e, m) - beta(g - 1e-6 * e, m)) / 2e-6 for e in np.eye(3)]).T
        g = g - np.linalg.solve(J, beta(g, m))
    return g / c, sorted((-np.linalg.eigvals(J)).real, reverse=True)
for m, gs, ths in (((4, 24, 12), (-7.52, -5.46, 1.20), (4, 2.33, -1.62)),
                   ((4, 22.5, 12), (-6.7744, -5.2122, 1.1455), (4, 2.339, -1.671))):
    g, th = solve(m)
    assert np.allclose(g, gs, atol=0.006) and np.allclose(th, ths, atol=0.006)
    assert sum(t > 0 for t in th) == 2
assert sum(t > 0 for t in (2.67, 1.39, 7.86, -1.50)) == 3
```

## Does it get past the published stopping point
Against `synthesis/one-loop-gravity.md`, "What the failures share":
1. "Nobody computes an amplitude with external matter of the observed kind." Same position.
2. "The passing cases are not our matter content." Partly past: the observed content has the fixed point in most truncations opened, depending on the scheme.
3. "The low-energy logarithms are inferred, not derived." Same position (rule 4).

## What would change the verdict
- **To reproduces:** both curvature-squared coefficients computed as outputs with Standard Model matter and carried to low energy, or a finite external-matter amplitude.
- **To in-tension:** the fixed point lost with this content in a larger truncation with type I coarse graining. Kill condition 1 is "not fired, and open in the proposal's own scheme" (`attacks/jaearl-2.md`).

## Sources
- `proposals/fixed-point-standard-model/`: `proposal.md`, `requirements.md`, `attacks/jaearl-1.md` (the Higgs mass; does not bear on this test), `attacks/jaearl-2.md`, `development/static-potential-fr-flow.md`. Also `survey/asymptotic-safety/one-loop-gravity.md`, `constraints/one-loop-gravity.md`, `synthesis/one-loop-gravity.md`, `project/framework-cell.md`.
1. Benedetti, Machado & Saueressig 2009, arXiv:0902.4630. **Opened** (TeX source): the counterterm section, the fixed-point section with its table of stability coefficients, the conclusion.
2. Alkofer & Saueressig 2018, arXiv:1802.00498. **Opened** (TeX source): abstract, the summary table of stability, the tables for the Standard Model with and without right-handed neutrinos (type I), the conclusions.
