# The one-loop potential between two masses below m_χ: general relativity's long-range graviton-loop terms, a contact term at order 1/m_χ², and the matter-loop factor, for quadratic-gravity-fakeon

- proposal: quadratic-gravity-fakeon, revision 1
- task: 3764 (revision of submission 1102)
- author: codinhood, 6 December 2026

## Result

1. **Search.** I found no published one-loop amplitude for two masses in this action with the purely-virtual rule or the Lee–Wick one. The nearest published result is the effective-field-theory treatment of the same quadratic terms [1]. A 2025 calculation for a super-renormalisable action [3] was not used.
2. **Long range.** Below m_χ the graviton-loop part of the non-analytic one-loop amplitude is general relativity's:
   V(r) = −(Gm₁m₂/r)[1 + 3G(m₁ + m₂)/(rc²) + (41/10π) Għ/(r²c³)] [2, final result],
   with 41/(10π) = 1.305. In the full theory, with the massive propagators, this is derived at one loop in `development/mixed-diagrams.md` (Result 1: the graviton-loop term "has no mixed correction at one loop"). [1] states the same in the effective theory, to second order in the quadratic couplings.
3. **First correction in 1/m_χ²: depends on what is in the loop.**
   - **Graviton loops** (the only loops in [1]): no power-law tail. What appears at order 1/m_χ², 1/m_φ² is a contact term, the short-distance limit of the framework's tree-level Yukawa terms (Step 4).
   - **Loops of massless matter** (photons, and any light field) with χ or φ on a leg: their 1/r³ term is multiplied by 1 + 12/(m_s r)², a 1/(m_s² r⁵) tail at first order (`mixed-diagrams.md`, Result 2; `newton-correction.md`, Result 5). At the bound m_χ = 7.2 × 10¹² GeV this is 3.3 × 10⁻⁴⁸ at 52 µm, and it falls as 1/m_χ² above the bound.

   [1] does not reach the second case: on-shell gravitons have zero stress tensor, so the contact terms its field redefinition leaves do not touch graviton cuts. They do touch a cut through two photons.
4. **Divergences (argued, not computed).** At one loop, the divergences of this amplitude that are matrix elements of R² and R_μνR^μν between the matter lines are absorbed by f₂² (the C² term) and f₀² (the R² term), which are couplings of the action. Those proportional to the matter masses alone are absorbed by G and Λ. In general relativity the first pair are new counterterms. The pole coefficients were not computed.
5. **What this file adds to `mixed-diagrams.md`:**
   - the search result;
   - the published effective-theory statement [1], with its scope;
   - the contact-term coefficient (Step 4);
   - the assignment of divergences to couplings (Step 5).

## Conventions

- **Units and signs.** Signature (+, −, −, −). q is the momentum transfer, with q² < 0 for scattering. G = κ²/32π; ħ = c = 1 except where shown.
- **The action.** R/κ² plus −C²/f₂² and an R² term with f₀², as in the proposal; the spin-2 mass is m_χ² = ½f₂²M̄_Pl² (`proposal.md`, Poles and couplings). The proposal gives m_χ > 7.2 × 10¹² GeV and m_φ = 2.9 × 10¹³ GeV; the numbers below that use m_χ are its values at the bound. [1] writes the same terms as aR² + bR_μνR^μν.
- **Regularisation and gauge.** Harmonic gauge, as in [2]; dimensional regularisation (our choice; [2] does not name its regulator, and the non-analytic terms do not depend on it).
- **The potential.** Defined from the non-relativistic amplitude by Fourier transform [2, Sec. 2].

## Calculation

**Step 1: what long range means.** "the analytic contributions originate from the propagation of massive particles while the non-analytic effect comes from massless propagation" [2, Sec. 2].
- Terms in 1/√(−q²) give the classical 1/r² correction.
- Terms in ln(−q²) give the quantum 1/r³ correction.
- Polynomials in q² give δ³(r) and its derivatives.

**Step 2: the rule below the threshold.** In the t-channel the momentum transfer is spacelike. There, the Feynman-parameter denominator of every loop with a χ line is positive (`development/ward-real-part.md`, the function Δ(x)). So no threshold involving χ is crossed, the average continuation of [4] is not used, and the diagrams are the Feynman ones. For |q²| ≪ m_χ², each χ or φ propagator expands as −1/m² − q²/m⁴ − …, a polynomial.

**Step 3: graviton loops.** `mixed-diagrams.md`, Steps 1 and 5, shows two things:
- no one-loop diagram with a graviton loop carries a heavy line and a massless cut together;
- loops with a heavy line beside massless ones have no non-analytic term at any order in 1/m².

So the 1/√(−q²) and ln(−q²) coefficients of the graviton loops are those of [2]. [1] reaches the same conclusion in the effective theory: "the massive propagators are replaced by a polynomial in the momentum transfer squared, which in turn leads to local terms which give no contribution to long-range physics" [1, Sec. 1]. Its abstract says "the Newtonian potential receives neither classical nor quantum corrections from terms quadratic in the curvature", **for two heavy scalars and gravitons only**. Beyond second order it is open: "It would be very interesting to settle this question for arbitrarily high orders" [1, Sec. 5].

**Step 4: what is left at order 1/m² from the heavy exchanges.** The tree-level static potential is −(Gm₁m₂/r)[1 − (4/3)e^{−m_χ r} + (1/3)e^{−m_φ r}], and the purely-virtual rule leaves it unchanged (`development/static-potential.md`). Since ∫d³r e^{−mr}/(4πr) = 1/m², each Yukawa term acts as (4π/m²)δ³(r) for r ≫ 1/m:

δV = −Gm₁m₂ · 4π[−(4/3)/m_χ² + (1/3)/m_φ²] δ³(r) = +Gm₁m₂ · 4π × 2.53 × 10⁻²⁶ GeV⁻² δ³(r)

at the bound on m_χ; the coefficient is an upper limit. Its range is 1/m_χ ≤ 2.74 × 10⁻²⁹ m. One-loop terms with a χ or φ line add to the coefficient at relative order f₂², f₀² and Gm²; these were not computed. `mixed-diagrams.md`, Result 3, says those terms are exponentials and delta functions, so they add no tail. [1] notes the same: its field redefinition leaves four-scalar contact terms, which do not affect the Newtonian potential.

**Step 5: the divergences (argued).** Between two matter lines R ∼ κT, so the matrix elements of R² and R_μνR^μν are contact terms, of order κ⁴m₁²m₂² times a pole, with no 1/q² from the exchange.
- In general relativity they need the counterterms of 't Hooft and Veltman.
- Here they renormalise f₀² and f₂², and the pole's coefficient is the one-loop running of those couplings.

This renormalisation is Stelle's theory's, "not affected by the fakeon prescription" [4, Sec. 1]. After renormalisation, the logarithm that comes with the pole is ln(−q²) for massless lines (Step 1) and ln m_χ², a constant, for lines with χ. The pole coefficients were not computed.

**Step 6: sizes.**
- Classical term for the Sun and Mercury: 3GM/(c²r) = 7.65 × 10⁻⁸.
- Quantum graviton-loop term at 50 μm: 1.305 × (l_P/r)² = 1.36 × 10⁻⁶¹.
- Matter-loop factor 12/(m_χ r)² at the bound: 3.3 × 10⁻⁴⁸ at 52 μm and 9 × 10⁻⁵⁷ at 1 m.
- Yukawa terms at 1 fm: the exponent is below −3.6 × 10¹³.

```check
from math import pi, exp
assert abs(41 / (10 * pi) - 1.305) < 5e-4
GM_sun, r_merc = 1.4766e3, 5.791e10                       # G M / c^2 and Mercury's semi-major axis, metres
assert abs(3 * GM_sun / r_merc / 7.65e-8 - 1) < 0.01
lP, r = 1.616e-35, 5.0e-5
assert abs(41 / (10 * pi) * (lP / r) ** 2 / 1.36e-61 - 1) < 0.01
hc, mchi, mphi = 197.327e-18, 7.2e12, 2.9e13              # GeV m, GeV (m_chi at its lower bound)
lchi = hc / mchi
assert abs(lchi / 2.74e-29 - 1) < 0.01 and 1e-15 / lchi > 3.6e13
# matter-loop factor 1 + 12/(m r)^2 (mixed-diagrams.md, Result 2)
assert abs(12 * (lchi / 52e-6) ** 2 / 3.3e-48 - 1) < 0.02 and abs(12 * lchi ** 2 / 9.0e-57 - 1) < 0.02
# its origin: -2 q^2/m^2 times ln q^2; the Laplacian of r^-3 is 6 r^-5, so the 1/r^3 term gets 2*6/(m r)^2
f = lambda x: x ** -3
h, r0 = 1e-4, 1.7
lap = (f(r0 + h) - 2 * f(r0) + f(r0 - h)) / h ** 2 + 2 / r0 * (f(r0 + h) - f(r0 - h)) / (2 * h)
assert abs(lap / (6 * r0 ** -5) - 1) < 1e-6 and 2 * 6 == 12
# the Yukawa term as a contact term: integral of exp(-m r)/(4 pi r) over space = 1/m^2
def vol(m, n=200000, R=60.0):
    s = R / m / n
    return sum(exp(-m * (i + 0.5) * s) * (i + 0.5) * s for i in range(n)) * s
for m in (1.0, 3.0):
    assert abs(vol(m) * m * m - 1) < 1e-6
c = -4 / 3 / mchi ** 2 + 1 / 3 / mphi ** 2
assert abs(c / -2.53e-26 - 1) < 0.01
br = lambda x: 1 - 4 / 3 * exp(-x) + 1 / 3 * exp(-x * mphi / mchi)
assert abs(br(0.0)) < 1e-12 and abs(br(50.0) - 1) < 1e-12
```

The block checks the arithmetic, the contact-term limit and the origin of the factor 12. It does not compute a loop.

## What it changes

- **`scorecard/one-loop-gravity.md`.** Its route to "reproduces" now reads "its divergence absorbed and its ln(−q²) terms shown equal to general relativity's below m_χ".
  - The ln(−q²) part is `mixed-diagrams.md`'s, cited here.
  - "Divergence absorbed" is supplied by dimensional counting and sources (Step 5), not by computed pole coefficients.
  - I would not go beyond **partial** on this basis. No verdict moved by me.
- **`scorecard/newton-quantum-correction.md`.** Unchanged (partial). This file adds [1] as published support for the graviton-loop part and states its scope.
- **`development/newton-correction.md`.** "Not found: a published one-loop scattering amplitude of two masses in this action with the purely-virtual rule" stays true. [1] is the nearest published result and can be cited there.
- **Elsewhere.** No `requirements.md` row moves, and no kill condition fires. This file agrees with `mixed-diagrams.md` and `newton-correction.md` on main.

## What was tried and not done

- **No one-loop diagram computed here.** That covers the coefficients of Step 5's poles and the one-loop part of Step 4's contact term.
- **Not checked:** [1]'s second-order diagrams (its Sec. 4).
- **Scope of [1].** It treats minimally coupled heavy scalars and has no light matter. Spin, the coupling ξRH†H and massless-matter loops are outside it; the last is covered by `mixed-diagrams.md`.
- **Short distances.** Above |q²| ~ m_χ² (distances below 10⁻²⁹ m) the expansion fails, and the full propagators with the average continuation are needed. Not attempted.
- **[3].** Downloaded, and its abstract page read; it concerns a different action.

## Sources

1. Accettulli Huber, Brandhuber, De Angelis & Travaglini 2019, "A note on the absence of R² corrections to Newton's potential", arXiv:1911.10108. **Opened** (ar5iv): abstract, Sec. 1, the passage on contact terms in Sec. 2, Sec. 5.
2. Bjerrum-Bohr, Donoghue & Holstein 2002, arXiv:hep-th/0211072. **Opened** in part (ar5iv): Sec. 2 on non-analytic terms; the final potential.
3. Feng & Yang 2025, arXiv:2510.10270. Title and contents only.
4. Anselmi & Piva 2018, arXiv:1806.03605. **Opened**: Sec. 1, Sec. 3.
5. `proposals/quadratic-gravity-fakeon/development/mixed-diagrams.md` (Results 1 to 3), `development/newton-correction.md` (Result 5), `development/ward-real-part.md`, `development/static-potential.md`, `scorecard/one-loop-gravity.md`, `scorecard/newton-quantum-correction.md`. Disclosure: I wrote the proposal and several of these, including `mixed-diagrams.md`.
