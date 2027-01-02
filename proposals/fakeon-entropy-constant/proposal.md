# The fifth coupling of quadratic-gravity-fakeon: the Gauss-Bonnet term runs and sets the constant in a hole's entropy

- id: fakeon-entropy-constant
- kind: note
- status: speculative
- task: 3339 (opening, requirement 7; bears on 8, 1 and 11)

## The idea
`quadratic-gravity-fakeon` counts four gravitational inputs (`proposals/fakeon-finite-inputs`: "the Gauss–Bonnet term, a total derivative", is set aside), and row 7 of its requirements table says the entropy is "A/4G plus a constant". The constant is the Gauss-Bonnet coupling, and it cannot be set aside: the one-loop counterterm of this action contains it with a fixed coefficient, so it runs [1, Eqs. 38, 40]. On a Schwarzschild hole only the combination of the Weyl and Gauss-Bonnet couplings appears, and its running is a logarithm of the horizon radius in the entropy, with a coefficient the framework fixes: 413/45 from the metric, 7.55 with the Standard Model.

## Assumptions
1. The framework's rules (`proposals/quadratic-gravity-fakeon/proposal.md`); the running is that of the Euclidean theory (`fakeon-finite-inputs`, Step 3).
2. Wald's entropy for the local action; Schwarzschild is the hole (`proposals/fakeon-black-hole`, above 16 g by [2], below it by argument).
3. The renormalisation scale in the entropy of a hole is 1/r_H. **Argued**: it is the only scale of the Ricci-flat background.
4. Matter's Euler coefficients, 1, 11/2 and 62 in units of 1/360 for a real scalar, a Weyl fermion and a vector. **From memory**, not opened; the Weyl-squared ones are opened [3, Eq. 22].

## Mathematical structure
**E1, the action with all its couplings (from [1, Eq. 1]).** Beside the Einstein term R/κ², κ² = 16πG: −C²/(2λ) + E/ρ and an R² term, with E "the integrand of the Gauss-Bonnet term, which is topological in n = 4" and λ the framework's f₂².

**E2, it is renormalised (from [1, Eqs. 38, 40]).** The one-loop counterterm is (4π)⁻²(n − 4)⁻¹∫√g {(133/20)C² − (196/45)E + …}, and (4π)² dρ/dt = −(196/45)ρ², (4π)² dλ/dt = −(133/10)λ². So 1/ρ = 0 holds at one scale at most.

**E3, the entropy constant (derived).** On a Ricci-flat metric C² = E = R_μνρσ², so the action has a Riemann-squared term with coefficient 1/ρ − 1/(2λ). Wald's formula gives, for a Riemann-squared coefficient a, the shift 64π²a (the Gauss-Bonnet value: 32π² times the Euler number 2 of the horizon). So

$$S=\frac{A}{4G}+S_0,\qquad S_0=64\pi^2\Big(\frac1\rho-\frac{1}{2\lambda}\Big).$$

[2] uses the freedom: "We have used this to ensure the entropy of the Schwarzschild black hole vanishes when the mass vanishes", that is 1/ρ = 1/(2λ). With no Gauss-Bonnet term at all, S₀ = −32π²/f₂² = −2πM_Pl²/m_χ², and S < 0 for m < M_Pl²/(√2 m_χ): 26 g at the framework's bound on m_χ, above the 16 g below which a second branch exists.

**E4, the logarithm (derived from E2).** d(1/ρ − 1/2λ)/dt = (196/45 − 133/20)/(4π)² = −(413/180)/(4π)², so dS₀/dt = −413/45 and, with t = −ln r_H,

$$S=\frac{A}{4G}+S_0(r_*)+\frac{4}{180}\Big[413+N_0+\tfrac74N_W-13N_1\Big]\ln\frac{r_H}{r_*} .$$

Standard Model: 413 + 4 + 78.75 − 156 = 339.75, coefficient 7.55; the metric alone 413/45 = 9.18. For comparison Einstein's graviton gives 212 in place of 413 (from memory; the project's `log-coefficient` figure).

**E5, where it applies.** Both couplings run this way only above m_χ and m_φ, that is for r_H < 1/m_χ: holes lighter than 16 g. For heavier holes χ and φ have decoupled and the logarithm is that of the massless fields; S₀ at large r_H is then a number fixed by 1/ρ at the matching scale. **Argued**; the matching is not computed.

```check
from math import pi, sqrt
assert abs(133 / 20 - 196 / 45 - 413 / 180) < 1e-12
assert abs(64 * pi ** 2 * (413 / 180) / (16 * pi ** 2) - 413 / 45) < 1e-12 and abs(413 / 45 - 9.18) < 0.005
# matter on a Ricci-flat background: Weyl-squared minus Euler coefficient, in units 1/180
sc = 180 * (1 / 120 - 1 / 360); wf = 180 * (1 / 40 - 11 / 720); ve = 180 * (1 / 10 - 62 / 360)
assert abs(sc - 1) < 1e-12 and abs(wf - 7 / 4) < 1e-12 and abs(ve + 13) < 1e-12
tot = 413 + 4 * sc + 45 * wf + 12 * ve
assert abs(tot - 339.75) < 1e-9 and abs(4 * tot / 180 - 7.55) < 0.005
assert abs(4 * sc / 180 - 1 / 45) < 1e-12            # one scalar: the known 1/45
# E3: S0 = -32 pi^2 / f2^2 with f2^2 = 2 m^2 / Mbar^2, Mbar^2 = MPl^2 / (8 pi)
MPl, m = 1.2209e19, 7.2e12
f22 = 2 * m ** 2 / (MPl ** 2 / (8 * pi))
S0 = -32 * pi ** 2 / f22
assert abs(S0 / (-2 * pi * MPl ** 2 / m ** 2) - 1) < 1e-12 and abs(S0 / -1.81e13 - 1) < 0.01
mneg = MPl ** 2 / (sqrt(2) * m)                      # 4 pi m^2 / MPl^2 = 2 pi MPl^2 / m_chi^2
assert abs(4 * pi * mneg ** 2 / MPl ** 2 + S0) < 1e-3 * abs(S0)
g = 1.78266e-24
assert abs(mneg * g / 26.1 - 1) < 0.01 and abs(0.438 * MPl ** 2 / m * g / 16.2 - 1) < 0.01
```

## What it has been checked against
- One scalar: 4/180 = 1/45, the published logarithm for a scalar on Schwarzschild (from memory).
- [2]'s entropy, S = πr₀² − 4παδ* in its units, vanishes for Schwarzschild at zero mass by its stated choice: E3's 1/ρ = 1/(2λ).
- Not checked: the Wald shift for this action beyond the Gauss-Bonnet value; rotation; whether the purely-virtual rule alters finite parts of the entropy.

## Requirements it meets

| # | Status | Where |
|---|---|---|
| 7 | not met | no states; unchanged |
| 8 | partly, proposed | E4: a correction to the entropy from the framework's own loops, with a fixed coefficient, for holes below 16 g |
| 1, 11 | partly | five gravitational inputs, not four |

## How it differs from existing approaches
[1] recomputes the one-loop running, with the Gauss-Bonnet coupling, and confirms an earlier four-dimensional result (Avramidi and Barvinsky); [2] notes the freedom. Reading the running as the entropy's logarithm for this framework, the count of inputs, and the 26 g figure are this note's.

## What it predicts
1. S − A/4G is not a constant: below 16 g it grows as 7.55 ln r_H.
2. If the framework is written without a Gauss-Bonnet term at the scale m_χ, Schwarzschild holes between 16 g and 26 g, the only static solutions there, have negative Wald entropy. A positive entropy for every hole needs 1/ρ ≥ 1/(2λ) at that scale.

## What would kill it
1. The Euler counterterm of [1] being changed by the purely-virtual rule.
2. A reason that the Gauss-Bonnet coupling is unobservable even through the entropy (for instance, if horizons never form or disappear).
3. Assumption 3 failing: a different scale in the logarithm.
4. Matter's Euler coefficients differing from assumption 4.

## Derived, argued, assumed
Derived: E3, E4, the numbers. From sources: E1, E2. Argued: E5, assumption 3. From memory: assumption 4, the 1/45 and 212.

## Review notes (coordinator)

1. (30 December 2026; source check 3627 by jaearl, submission 1243, review 2587.) **16 g is not an upper bound on the second branch.** The branch of static holes in [2] continues past the point where [2] stops, to smaller horizons and larger masses (arXiv:1704.05493, Sec. 5.3; see the review notes of `proposals/fakeon-black-hole`). So assumption 2's "above 16 g by [2]", E3's "the 16 g below which a second branch exists" and prediction 2's "the only static solutions there" are not established. Uniqueness holds only above the second branch's largest mass, about 23 g by the reviewer's unpublished calculation. The entropy constant, its running, the 26 g and the use of 16 g as the scale r_H ≈ 1/m_χ do not depend on this.

## Sources
1. de Berredo-Peixoto & Shapiro 2005, "Higher Derivative Quantum Gravity with Gauss-Bonnet Term", arXiv:hep-th/0412249. **Opened** in part (ar5iv): abstract, Eqs. 1, 38 to 40, 79.
2. Lü, Perkins, Pope & Stelle 2015, arXiv:1502.01028. **Opened** in part: the entropy paragraph.
3. Modesto & Rachwał 2015, arXiv:1503.00261. **Opened** in part: Eq. 22.
4. `proposals/quadratic-gravity-fakeon/proposal.md`, `requirements.md`; `proposals/fakeon-finite-inputs`, `fakeon-black-hole`. Disclosure: I wrote all four. The project checker was not run.
