# zero-action-gravity: what the Higgs curvature coupling ξ = −2.15 does to free fall

- framework: zero-action-gravity, revision 6
- constraint cell: `equivalence-principle`; requirement: 10
- author: codinhood, 6 December 2026 (task 3470)

## Result

The no-new-field option gives the Higgs a term −½ξRφ² with ξ = −2.15. Its effects on the free fall of laboratory bodies, by mechanism:

| Mechanism | Size | η(Ti, Pt) |
|---|---|---|
| 1. Shift of the Higgs value in matter | δv/v = −ξR/m_h² = 5.5 × 10⁻⁵⁸ at the Earth's mean density | none by itself |
| 2a. Test body in vacuum outside a source | R = 0: no gradient of v at tree level | 0 |
| 2b. Test body inside a medium, Earth's mean density gradient | Δa = 1.6 × 10⁻⁵⁰ m/s² | 1.6 × 10⁻⁵¹ |
| 2c. The same at an atomically sharp surface (upper limit) | Δa = 1 × 10⁻³³ m/s² | 1 × 10⁻³⁴ |
| 3. Yukawa force from Higgs–graviton mixing | strength 2ξQ ≈ −1.3 of gravity, range 1/m_h = 1.6 × 10⁻¹⁸ m | below 10⁻¹⁰⁰ at any tested separation |
| 4. Universal part | 1/G shifted by the fraction ξv²/M̄² = 2.2 × 10⁻³² | not a violation |

MICROSCOPE: η(Ti, Pt) = [−1.5 ± 2.3 ± 1.5] × 10⁻¹⁵ (`constraints/equivalence-principle.md`). The largest effect found is nineteen orders below it. **The first of the cell's two conditions for moving up is supplied; the verdict stays consistent until the second is.**

## Conventions

ħ = c = 1 in formulas; signature (−,+,+,+), so R = 8πGρ in pressureless matter. φ = v + h is the Higgs's neutral component, v = 246 GeV, m_h = 125.25 GeV, the term is −½ξRφ² with conformal value +1/6 (the framework's convention). Q_A = d ln m_A/d ln v. η = 2(a₁ − a₂)/(a₁ + a₂).

## Calculation

**Step 1: the Higgs value follows the curvature.** The term adds −ξvRh to the Lagrangian at first order in h, so for curvature varying slowly over 1/m_h: m_h²h = −ξvR, and

$$ \frac{\delta v}{v}=-\frac{\xi R}{m_h^2}. $$

Every mass proportional to v shifts by this fraction times Q_A. At the Earth's mean density, 8πGρ/c² = 1.03 × 10⁻²² m⁻² against m_h² = 4.0 × 10³⁵ m⁻².

**Step 2: the force on a body.** A body whose mass depends on position through v feels a_A = −Q_A ∇(δv/v) (times c²), beside gravity. Only differences of Q matter for η.
- *Sensitivities assumed.* For a nucleon Q ≈ 0.3, from the heavy quarks' share through the gluons and the light-quark term (**from memory**, Shifman, Vainshtein and Zakharov; not opened). For the difference between materials I map Damour and Donoghue's binding-energy coupling [1, Eq. 58] onto the Higgs value: their (d_m̂ − d_g) becomes d ln m̂/d ln v − d ln Λ_QCD/d ln v = 1 − 2/9 (**my mapping**; the 2/9 is the three heavy-quark thresholds, 2/27 each). The bracket of [1, Eq. 58] is 0.0346 for Ti and 0.0372 for Pt, so ΔQ = 2.1 × 10⁻³. The electron's share adds 3 × 10⁻⁵.
- *2a, vacuum.* Outside the source R = 0, so δv = 0 and there is no force: the MICROSCOPE configuration gets nothing from this mechanism at tree level.
- *2b, inside a medium.* ∇(δv/v) = −ξ 8πG∇ρ/m_h². With the Earth's mean gradient, 5,515 kg/m³ over 6.4 × 10⁶ m: Δa = 1.6 × 10⁻⁵⁰ m/s².
- *2c, a surface.* The steepest gradient a body can sit in is a surface, where ρ falls over an atomic spacing, 10⁻¹⁰ m, still far longer than 1/m_h: Δa = 1 × 10⁻³³ m/s².

**Step 3: the Yukawa force.** For a point mass m₁, (−∇² + m_h²)h = −ξv·8πGm₁δ³(x) gives h = −2ξvGm₁e^{−m_h r}/r, and a second body has energy Q₂m₂h/v:

$$ U=-\frac{Gm_1m_2}{r}\,\big(2\xi Q_2\big)\,e^{-m_h r}. $$

Strength 2ξQ ≈ −1.3 (repulsive for ξ < 0), composition dependent through Q₂, range 1.6 × 10⁻¹⁸ m. At the shortest separation at which the inverse-square law is tested, 5 × 10⁻⁵ m, the exponent is −3 × 10¹³. The ordinary Higgs exchange between the same bodies has the same range and is Q²M_Pl²/(4πv²) ≈ 2 × 10³¹ times gravity, so the mixing term is a correction of order 10⁻³¹ to a force nobody can measure.

**Step 4: the universal part.** With φ = v the term is −½ξv²R: it adds −ξv² to M̄² = 1/(8πG), a fraction 2.2 × 10⁻³², the same for every body. In this framework 1/G is an output of the loops and this is one more contribution to it; it is not a violation.

```check
from math import pi, exp, log10
G, c, hbarc = 6.6743e-11, 2.99792458e8, 1.97327e-16      # SI; GeV m
xi, v, mh, Mbar = -2.15, 246.22, 125.25, 2.435e18
rho, RE, g = 5515.0, 6.371e6, 9.81
R = 8 * pi * G * rho / c ** 2
mh2 = (mh / hbarc) ** 2                                   # m^-2
assert abs(R / 1.03e-22 - 1) < 0.01 and abs(mh2 / 4.03e35 - 1) < 0.01
dv = -xi * R / mh2
assert abs(dv / 5.5e-58 - 1) < 0.02
br = lambda A, Z: 0.045 - 0.036 / A ** (1 / 3) - 0.020 * (A - 2 * Z) ** 2 / A ** 2 - 1.42e-4 * Z * (Z - 1) / A ** (4 / 3)
ti, pt = br(48, 22), br(195, 78)
assert abs(ti - 0.0346) < 2e-4 and abs(pt - 0.0372) < 2e-4
dQ = (1 - 2 / 9) * (pt - ti)
assert abs(dQ / 2.1e-3 - 1) < 0.03
assert abs(5.5e-4 * (22 / 48 - 78 / 195) / 3.2e-5 - 1) < 0.05          # electron share
grad = lambda drho, L: abs(xi) * 8 * pi * G * (drho / L) / mh2         # c^2 grad(dv/v), m/s^2
a_b, a_c = dQ * grad(rho, RE), dQ * grad(rho, 1e-10)
assert abs(a_b / 1.6e-50 - 1) < 0.05 and abs(a_c / 1.02e-33 - 1) < 0.05
assert abs(a_b / g / 1.63e-51 - 1) < 0.05 and abs(a_c / g / 1.04e-34 - 1) < 0.05
assert log10(3e-15 / (a_c / g)) > 19                                   # nineteen orders below MICROSCOPE
assert abs(hbarc / mh / 1.58e-18 - 1) < 0.01 and abs(2 * xi * 0.3 + 1.29) < 0.01
assert abs(5e-5 * mh / hbarc / 3.2e13 - 1) < 0.02
MPl = 1.2209e19
assert abs(0.3 ** 2 * MPl ** 2 / (4 * pi * v ** 2) / 1.76e31 - 1) < 0.02
assert abs(abs(xi) * v ** 2 / Mbar ** 2 / 2.2e-32 - 1) < 0.01
assert 1e-10 / (hbarc / mh) > 1e7                                      # an atomic spacing is far longer than 1/m_h
```

## What it changes

- **`scorecard/equivalence-principle.md`: consistent, unchanged.** In "What would change the verdict", the first item's first half ("the size of any effect on η from the Higgs ξ") is done: at most 10⁻³⁴, and zero at tree level for a body in vacuum. What remains for moving up: universal coupling of ordinary matter derived, not assumed (assumption 5; requirement 10). The cell's sentence "Its effect on free fall of laboratory bodies is not estimated in the repository" can cite this file.
- The larger coupling of the note `higgs-coupling-content` (|ξ| up to 7 × 10⁴) multiplies every number by at most 3 × 10⁴: still fourteen orders below the bound.
- No kill condition fires.

## What was tried and not done

- Loops: a ξ-dependent, composition-dependent coupling of the graviton to matter at one loop is not computed; it is suppressed by the same m_h.
- The sensitivities: Q ≈ 0.3 is from memory; the mapping of [1, Eq. 58] onto the Higgs value is mine and ignores the strange quark's separate role.
- Time-dependent curvature (cosmology) and the Higgs value in the early universe: not treated.
- Rows 2b and 2c take the test body to sit in the gradient; no experiment does this.
- The project checker was not run; the block runs in my own script.

## Sources

1. Damour & Donoghue 2010, "Equivalence principle violations and couplings of a light dilaton", arXiv:1007.2792. **Opened** in part (ar5iv): Eqs. 50, 51, 58.
2. `constraints/equivalence-principle.md` (the MICROSCOPE row); `proposals/zero-action-gravity/scorecard/equivalence-principle.md`; `proposals/zero-action-gravity/proposal.md`; `proposals/higgs-coupling-content/proposal.md`. Disclosure: I wrote the proposal and the note.
