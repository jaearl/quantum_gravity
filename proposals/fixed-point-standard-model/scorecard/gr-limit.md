# fixed-point-standard-model x gr-limit

- verdict: partial
- framework: fixed-point-standard-model, as admitted (commit 53253be)

## Basis
`survey/asymptotic-safety/gr-limit.md` is `partial`: trajectories to general relativity "are found in truncations", but "the flows are truncated and mostly Euclidean" and "G and Λ are fixed by observation". `proposals/fixed-point-standard-model/proposal.md` makes that a rule: below k_tr "the theory is general relativity with the Standard Model" (rule 4, quoted from its source 1, not derived here), with G, Λ and one curvature-squared coupling as inputs. That is the entry's partial: "the equations' form is found but G, the matter coupling or the vacuum is put in by hand". **Partial**, not above the survey's cell.

## What the framework's rules and inputs change against the survey cell
1. **The third parameter is named.** The survey has "likely one free parameter beyond G and Λ". The proposal's Inputs take it from the f(R) truncation, where it multiplies R²: one scalar of mass m₀, not predicted (requirements table, row 4).
2. **Matter.** F2 has the fixed point for the Standard Model's content, in a truncation.
3. **A weak-field number.** The survey: "I found no derivation of γ or β". With item 1, γ follows (below; my derivation).

## What the test asks
`constraints/gr-limit.md`: the Newtonian limit, γ − 1 = (2.1 ± 2.3) × 10⁻⁵, β, the orbital decay, waves, coupling, black holes.

## Calculation (γ in the f(R) truncation)
Action R + R²/(6m₀²) below k_tr (Λ neglected), static mass m, metric −(1 + 2Φ)dt² + (1 − 2Ψ)dx². Linearised: G_μν + (g_μν□ − ∂_μ∂_ν)R/(3m₀²) = 8πG T_μν, R = 2∇²(2Ψ − Φ). Trace: (∇² − m₀²)R = −8πG m₀²ρ. Off-diagonal: Φ − Ψ = −R/(3m₀²). 00: ∇²Ψ = 4πGρ + ∇²R/(6m₀²). Solution:

Φ = −(Gm/r)(1 + e^{−m₀r}/3), Ψ = −(Gm/r)(1 − e^{−m₀r}/3), γ = Ψ/Φ.

- γ − 1 = −(2/3)e^{−m₀r} at leading order; Cassini's error is met where m₀r > 10.3.
- At r = 7 × 10⁸ m (the Sun's radius, from memory) that needs a range 1/m₀ below 6.8 × 10⁷ m. `constraints/inverse-square-short-range.md` holds gravitational-strength ranges to 38.6 µm at |α| = 1. At 1 mm the exponent is 7 × 10¹¹: γ = 1.
- Not derived: β, the orbital decay, anything beyond f(R); a R_{μν}R^{μν} admixture adds a massive spin-2 mode (kill condition 5).

```check
import sympy as sp
r, G, M, m = sp.symbols('r G M m', positive=True)
lap = lambda f: sp.diff(r**2 * sp.diff(f, r), r) / r**2
e = sp.exp(-m * r)
Phi, Psi = -G * M / r * (1 + e / 3), -G * M / r * (1 - e / 3)
R = sp.simplify(2 * lap(2 * Psi - Phi))
assert sp.simplify(R - 2 * G * M * m**2 * e / r) == 0            # R = 8 pi G m0^2 M e^{-m0 r}/(4 pi r)
assert sp.simplify(lap(R) - m**2 * R) == 0                      # trace equation outside the source
assert sp.simplify(Phi - Psi + R / (3 * m**2)) == 0             # off-diagonal equation
assert sp.simplify(Psi - R / (6 * m**2) + G * M / r) == 0       # 00 equation, with the source's 1/r
gam = sp.simplify(Psi / Phi)
assert sp.simplify(gam - (3 - e) / (3 + e)) == 0
assert abs(sp.series((3 - sp.Symbol('x')) / (3 + sp.Symbol('x')), sp.Symbol('x'), 0, 2).removeO().coeff(sp.Symbol('x')) + sp.Rational(2, 3)) == 0
x = float(sp.log(sp.Rational(2, 3) / 2.3e-5))
assert abs(x - 10.3) < 0.05 and abs(7e8 / x / 6.8e7 - 1) < 0.01 and abs(7e8 / 1e-3 / 7e11 - 1) < 0.01
```

## Does it get past the published stopping point
Against `synthesis/gr-limit.md`, "What the failures share":
1. "The action's form is reached and the rest is put in." Same position: G, Λ, m₀ and minimal coupling (row 10).
2. "Nobody shows that a classical space-time is what the theory's own sum produces." Same position (assumption 3).
3. "No weak-field number is derived." Passed for γ in one truncation; not for β.
4. "Extra long-range fields have to be removed by hand." Same position: the scalar's mass is an input.

## What would change the verdict
- **To reproduces:** the low-energy action derived from a trajectory with Standard Model matter, beyond f(R), with β and the orbital decay.
- **To in-tension:** a scalar or spin-2 mode forced to a range above 10⁸ m.
- **Pending:** the verdict leans on assumption 1 (the fixed point beyond its truncations); task 3696 (the Higgs mass) does not bear on it.

## Sources
- `proposals/fixed-point-standard-model/proposal.md`; `survey/asymptotic-safety/gr-limit.md`; `constraints/gr-limit.md`; `constraints/inverse-square-short-range.md`; `synthesis/gr-limit.md`; `project/framework-cell.md`.
- No paper opened for this cell. The linearised equations of R + R²/(6m₀²) are written from the standard variation and verified only through the solution in the check block.
