# zero-action-gravity x one-loop-gravity

- verdict: partial
- framework: zero-action-gravity, revision 6
- revised: task 5238, 30 December 2026, after `development/two-mass-amplitude.md` (task 3772). Was consistent.

## Basis
The earlier cell set its own condition for partial: "the one-loop amplitude for two matter particles exchanging the induced graviton, at leading order in 1/N, with its logarithms." `development/two-mass-amplitude.md` (Results 1 and 2, Steps 1 and 2) computes it. For two scalars of any masses and momenta,

$$\mathcal M\supset G^2\Big[\frac{N_2}{15}A_2+\frac{S}{18}T_1T_2\Big]\ln(-t),\qquad S=\sum(1-6\xi)^2 .$$

- **Derived:** the spin-2 logarithm, N₂/15, from the framework's own D₂. A separate route gives the same number (below).
- **Conditional:** the spin-0 logarithm, S/18, holds only if the scalar mode propagates under the unimodular rule (`development/static-potential.md`, Conventions). That is not derived.
- **Quoted, not derived here:** the metric's own loops, 41/5 in the static limit, from general relativity. The framework's three-point vertex is not computed (Result 5).
- **Counterterms:** the cutoff ℓ enters only the constant beside each logarithm (Step 2), and the ∫C² and ∫R² coefficients follow from the content and ℓ (prediction 5). The framework does not claim renormalisability (assumption 2; row 11 "not met").

A derivation in special cases (one exchange, leading order in 1/N, massless loops, minimal external scalars): **partial**.

## What the test asks
`constraints/one-loop-gravity.md`: low-energy agreement means one-loop amplitudes contain general relativity's non-analytic terms with the theory's own light matter. A completion makes external-matter amplitudes finite, or fixes their counterterms from finitely many inputs.

## Calculation
The development file reads the logarithms off D₂ and D₀. Here they come from the two-particle cut of one massless minimal scalar (N₂ = S = 1), without D₂ or D₀: ⟨k₁k₂|T_μν|0⟩ is split into its spin-2 and spin-0 parts and averaged over angles.

```check
import numpy as np
from math import pi
x, w = np.polynomial.legendre.leggauss(8)
eta = np.diag([1.0, -1, -1, -1]); r2 = r0 = 0.0
for ph in 2 * pi * np.arange(16) / 16:
    for c, wt in zip(x, w):                          # pair at rest, invariant mass 1
        s = np.sqrt(1 - c * c); n = 0.5 * np.array([s * np.cos(ph), s * np.sin(ph), c])
        k1, k2 = np.r_[0.5, n], np.r_[0.5, -n]
        T = (np.outer(k1, k2) + np.outer(k2, k1) - eta * (k1 @ eta @ k2))[1:, 1:]
        tr = np.trace(T); T2 = T - np.eye(3) * tr / 3
        r2 += wt / 32 * np.sum(T2**2) / 5; r0 += wt / 32 * tr**2 / 3
phase = 0.5 * (1 / (8 * pi)) / (2 * pi)              # identical particles, two-body phase space, dispersion integral
near(64 * pi**2 * phase * r2, 1 / 15, rel=1e-9)      # (8 pi G)^2 times the cut: coefficient of A2
near(64 * pi**2 * phase * r0 / 4 / 3, 1 / 18, rel=1e-9)   # spin-0 weight (-1/2)^2, and a third of T1 T2
for N2, S, frac in ((362, 74, 0.41), (292, 772.84, 0.147)):      # the metric's 41/5 against matter, static limit
    near(8.2 / (2 * N2 / 45 + S / 18), frac, abs=0.005)
```

If the framework's vertex is Einstein's, the metric's loop adds 41 % (70 hidden scalars) or 15 % (Higgs option) to matter's logarithm. The earlier cell's "about 12 %" was its share of the C² divergence.

## Does it get past the published stopping point
`synthesis/one-loop-gravity.md`:

1. **Nobody computes an amplitude with external matter of the observed kind.** Partly past: the external particles are minimal scalars.
2. **The passing cases are not our matter content.** Not past: the observed content fails the framework's own condition, and needs about 70 more scalars or a large negative Higgs ξ.
3. **The low-energy logarithms are inferred, not derived.** Past for matter loops; not past for graviton loops.

## What would change the verdict
- **Up to reproduces:** the two-exchange diagrams with the induced three-point vertex, giving 41/5 and the classical 3G(m₁ + m₂)/r term, and the spin-0 mode settled under the unimodular rule.
- **Back to consistent:** nothing foreseen; the spin-2 logarithm does not depend on the open points.
- **Down to in-tension:** a one-loop term outside the induced action's form (for instance from the fixed volume element) whose coefficient the content and ℓ do not fix; or a graviton logarithm other than 41/5.

## Sources
- `proposals/zero-action-gravity/proposal.md` (revision 6); `development/two-mass-amplitude.md`; `development/static-potential.md` (Conventions)
- `constraints/one-loop-gravity.md`, `synthesis/one-loop-gravity.md`, `project/framework-cell.md`
- No paper opened. Disclosure: this account (jaearl) wrote `two-mass-amplitude.md`; codinhood wrote the earlier cell.
