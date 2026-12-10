# zero-action-gravity x cosmological-constant

- verdict: partial
- framework: zero-action-gravity, revision 6
- revised: task 3147, after `development/vacuum-term.md` (task 3132). Was consistent.

## Basis
The earlier cell named its route up: a file showing that the 1/ℓ⁴ term does not enter the tracefree equations, with the coefficient computed. `development/vacuum-term.md` does this.

- **The 1/ℓ⁴ term stays out** (its Result 1, Steps 1–2): at fixed volume element the zero-curvature term of the matter loops and of the metric's loop is a number times ∫ω d⁴x, which no allowed variation changes. Size: 1/(64π²ℓ⁴) per state, 3.0 × 10⁷³ and 2.2 × 10⁷⁵ GeV⁴ for the two contents.
- **Changes of vacuum energy gravitate** (Result 2, Steps 3–4): the tracefree equations give one constant of motion, and a transition that lowers the vacuum energy by ΔV lowers Λ_eff by 8πGΔV, as in general relativity.
- **Result 3, the setting of the constant** (Step 5): before the electroweak transition the constant must equal 8πGΔV, with ΔV = m_H²v²/8 = 1.19 × 10⁸ GeV⁴, **to 55 digits** for today's Λ to come out, and ΔV changes at each order of the matter loops. Padilla and Saltas's objection holds, as a retuning of an initial condition order by order.

The weak pass (the measured Λ admitted as a free number) is derived for this rule at one loop, on a flat background: **partial**.

## Why not in-tension
The earlier cell listed "the integration constant needing retuning at each order" as a route down. Result 3 is that retuning. It is not scored in-tension, for two reasons: the test's weak pass allows Λ as a free parameter, and the retuned quantity is an initial condition, in the same position as in general relativity. Kill condition 5 as worded ("the 1/ℓ⁴ term gravitating after all") does not fire. The framework removes the time-independent piece only; the proposal should say so.

## What the test asks
`constraints/cosmological-constant.md`: a solution with four large dimensions, Λ > 0 and matter, and what fixes Λ. Weak pass: admits the measured value. Strong pass: predicts it without tuning.

```check
from math import pi, sqrt, log10
mP, rho = 1.220890e19, (2.24e-12) ** 4            # GeV; rho_Lambda in GeV^4
term = lambda n1g, net: abs(net) * (mP / sqrt(n1g / (12 * pi))) ** 4 / (64 * pi ** 2)
a, b = term(58, 2), term(39.6, -68)
assert abs(a / 3.0e73 - 1) < 0.02 and abs(b / 2.2e75 - 1) < 0.02
assert 120 < log10(a / rho) < 121 and 121 < log10(b / rho) < 122
dV = 125.25 ** 2 * 246.22 ** 2 / 8
assert abs(dV / 1.19e8 - 1) < 0.01 and 54 < log10(dV / rho) < 55     # 55 digits
```

## Does it get past the published stopping point
`synthesis/cosmological-constant.md` asks to "name the mechanism that stops it gravitating". Named and now shown for the constant piece; shown not to work for transitions. De Sitter with H ≪ 1/ℓ solves the induced equations and is stable at linear order against helicity-2 and spin-0 perturbations below the cutoff (`development/de-sitter-tensors.md`; `development/de-sitter-scalar.md`, Results 1–2); the induced logarithm shifts H² by a relative (S/(N₁ − g))(Hℓ)², which the constant absorbs (Result 3). No solution with matter is exhibited, and that a classical space-time dominates is still assumed (rule 3).

## What would change the verdict
- **Up to reproduces:** something in the framework that fixes the integration constant. None is in sight.
- **Down to in-tension:** the 1/ℓ⁴ term entering at the next order in 1/N, where the rule is not yet defined.
- **Back to consistent:** the fixed-volume argument failing on a curved background.

## Sources
- `proposals/zero-action-gravity/development/vacuum-term.md` (Results 1–4, Steps 1–5)
- `proposals/zero-action-gravity/proposal.md` (revision 6); `constraints/cosmological-constant.md`; `synthesis/cosmological-constant.md`; `project/framework-cell.md`
- `proposals/zero-action-gravity/development/kernel-poles-g16.md` (Result 2: the ξ content is ξ = −2.15, N₁ − g = 39.6)
- `proposals/zero-action-gravity/development/de-sitter-scalar.md` (Results 1–3), `development/de-sitter-tensors.md` (Step 2)
- No paper opened for this revision. Disclosure: I wrote the development file, the earlier cell and the attacks.
