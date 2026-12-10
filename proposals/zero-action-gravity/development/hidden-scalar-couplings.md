# zero-action-gravity: what the hidden scalars couple to, and whether their masses are protected

- framework: zero-action-gravity, revision 4
- requirement: 4 (light modes besides the graviton); constraint cells: `equivalence-principle`, `inverse-square-short-range`
- author: codinhood, 5 December 2026

## Result

Under assumption 6 (the hidden scalars are free and minimally coupled) and rule 2:

1. **No hidden scalar can be exchanged singly.** Each field appears in the action only quadratically, so the sign flip φ_a → −φ_a is a symmetry of the whole rule, and every induced vertex has an even number of each φ_a. There is no Yukawa force from them at any order at which rule 2 is defined: α = 0.
2. **They are exchanged in pairs, through the metric.** That is the hidden scalars' share of the 1/r³ correction already in `development/kerr.md`: 1/(20π) per minimal scalar, 3.5/π = 1.11 for seventy, in units of (l_P/r)². At 38.6 µm it is 2 × 10⁻⁶¹ of Newton's force.
3. **The Eötvös parameter they induce is zero at this order**: the pair couples to each body through its stress tensor, so through its mass alone.
4. **A zero mass is protected**, by the shift symmetry φ_a → φ_a + c_a, which also protects ξ = 0. A non-zero mass is a free parameter, renormalised multiplicatively by a factor of order one.
5. **Speed c**, on the light cone of the one metric.

The list requirement 4 asks for:

| Light mode | Mass | Coupling to ordinary matter | Speed | Status |
|---|---|---|---|---|
| graviton, helicity ±2 | 0 | G = 12πℓ²/(N₁ − g) | c | derived at one loop about flat space |
| second spin-2 state | none below 1/ℓ | – | – | computed (`kernel_poles.py`; attack 4) |
| gravitational spin 0 | none with \|q\| < 9 | – | – | computed, assuming it propagates as in f(R) gravity (attack 4) |
| hidden scalars (70, or none in the ξ option) | 0 if exactly shift-symmetric (argued); otherwise an input (assumed) | none singly; in pairs through the metric, 1/(20π) (l_P/r)² each (derived) | c (derived) | derived from assumption 6 |

**Requirement 4: I recommend "not met" → "partly"**: the list now exists with couplings and speeds derived, but the masses are an input or a symmetry choice, not an output. `equivalence-principle` and `inverse-square-short-range` keep their verdicts; the sentence in each that the hidden scalars are "assumed to have no coupling to matter" can be replaced by a derivation.

## Conventions

- ħ = c = 1, l_P² = G. Hidden sector: S_h = −½ Σ_a ∫√−g (g^μν ∂_μφ_a ∂_νφ_a + m_a² φ_a²), a = 1 … n, no other term (assumption 6).
- Rule 2: Z = ∫ Dg DΦ exp(i S_m[Φ, g]) at fixed √−g, matter integrated first with proper time cut at ℓ².
- The correction to Newton's law is written V = −(G m₁m₂/r)(1 + c (l_P/r)²); the matter part of c is (N₂/45 + N_s(1 − 6ξ)²/36)/π (`development/kerr.md`, Result 1, as quoted in the proposal; the second term is conditional on the spin-0 mode propagating).

## Calculation

**Step 1: symmetries.** S_h is invariant under φ_a → −φ_a for each a separately, whatever the masses; under rotations among fields of equal mass; and, for m_a = 0, under φ_a → φ_a + c_a, because only ∂φ_a appears. The measure Dφ_a is invariant under all three, and the metric integral does not act on the fields. The proper-time cutoff acts on the operator −∇² + m_a², which the transformations leave unchanged. So the symmetries hold for the full rule, not only for the classical action.

**Step 2: no single exchange.** A force between ordinary bodies from one-scalar exchange needs a vertex with one φ_a and ordinary fields, or one φ_a and the metric (φ_a R, φ_a T). Each is odd under φ_a → −φ_a and is absent, at every loop order of the matter and metric integrals. In the variables of `constraints/inverse-square-short-range.md`, the hidden scalars give no (α, λ) point at all.

**Step 3: pair exchange.** The lowest diagram joining two bodies through the hidden sector is a φ_a loop in the induced graviton propagator. For massless fields its long-distance effect is the scalar's term in the 1/r³ coefficient. Per minimal real scalar, N₂ rises by 1 and N_s(1 − 6ξ)² by 1:

$$\delta c = \frac{1}{\pi}\Big(\frac{1}{45}+\frac{1}{36}\Big) = \frac{1}{20\pi} = 0.0159 .$$

Seventy give 3.5/π = 1.11 of the content's total 3.21. At r = 38.6 µm, (l_P/r)² = 1.75 × 10⁻⁶¹, so the hidden scalars change the force by 2 × 10⁻⁶¹, against the |α| ≤ 1 that the library entry tests. For a mass m the pair term falls off as e^{−2mr} beyond r ≈ 1/(2m) (standard for a two-particle cut; not computed here), so a mass only reduces it.

**Step 4: composition.** The φ_a loop attaches to each body through the metric, hence through the body's stress tensor. In the static limit that is its mass. Two bodies of different composition and equal mass feel the same pair-exchange force: η = 0 from this source. Whether ordinary matter itself couples universally is assumption 5, an input, and is not touched.

**Step 5: mass and ξ.**
- m_a = 0. A mass term and a φ_a² R term both break the shift symmetry, which Step 1 shows the rule respects. Neither is generated, at any order in the matter and metric loops: the massless, minimally coupled scalar is a protected point, not a tuning.
- m_a ≠ 0. The mass breaks the shift softly, so corrections are proportional to m_a² itself. By dimensional analysis δm²/m² is a number times G/ℓ² = 12π/(N₁ − g) = 0.65: of order one, not small and not computed. The mass stays a free parameter; a small mass stays small.
- What could break the protection: any coupling of the hidden scalars to other fields (excluded by assumption 6, which is therefore doing real work); and effects outside the loop expansion. It is widely argued that quantum gravity breaks global symmetries non-perturbatively (from memory, not opened); the framework, defined at one order, cannot say.

**Step 6: where this leaves the mass.** Exactly massless hidden scalars lie below every superradiance band and have no potential energy to overclose the universe; a nearly massless one must avoid the bands of `development/superradiance.md` (accepted on peer review; not yet used by the proposal). The cosmological limits are in `development/hidden-scalars.md` (accepted on peer review): light scalars displaced by high-scale inflation overclose above about 4 × 10⁻¹² eV, and heavy ones need cool reheating. Its mass rows and the superradiance bands are inputs here, not rederived.

```check
from fractions import Fraction as F
from math import pi, exp
per = F(1, 45) + F(1, 36)
assert per == F(1, 20)                                   # per minimal scalar, times 1/pi
assert abs(float(per) / pi - 0.0159) < 1e-4
assert abs(70 * float(per) / pi - 1.11) < 0.01           # seventy scalars
N2, Ns = 74 + 3 * 48 + 12 * 12, 74
total = (F(N2, 45) + F(Ns, 36)) / 1
assert N2 == 362 and abs(float(total) / pi - 3.21) < 0.01
lp, r = 1.616255e-35, 38.6e-6
x = (lp / r) ** 2
assert abs(x / 1.75e-61 - 1) < 0.01 and abs(70 * float(per) / pi * x / 2e-61 - 1) < 0.05
assert abs(12 * pi / 58 - 0.65) < 0.005                  # G / l^2 for the hidden-scalar content
assert abs(exp(-2) - 0.135) < 1e-3                       # pair term at r = 1/m
```

## What it changes

- **`requirements.md`, row 4: "not met" → "partly" (recommended).** "The hidden species' … induced couplings" is done; their masses are either zero by a symmetry the rule respects or an input. With `development/kernel-poles-g16.md` the row's three undone items reduce to one: the scalar mode's coupling under the unimodular rule.
- **`scorecard/equivalence-principle.md`: consistent, unchanged.** The hidden scalars' contribution to η is derived to be zero at this order; η for ordinary matter still rests on assumption 5.
- **`scorecard/inverse-square-short-range.md`: partial, unchanged.** "The hidden light scalars are assumed to have no coupling to matter" becomes: no single exchange, by the sign symmetry; pair exchange at 10⁻⁶¹.
- **Assumption 6** should say that it is what protects prediction 1 from fifth-force and equivalence-principle tests.
- No kill condition fires.

## What was tried and not done

- Not computed: the order-one mass renormalisation; the e^{−2mr} profile; the spin-0 part of the pair term under the unimodular rule (conditional, as in `kerr.md`).
- Not opened: any paper. Every step is a symmetry argument or arithmetic on numbers already in the repository; the remark on non-perturbative symmetry breaking is from memory.
- The project checker was not run; the block runs in my own script.

## Sources

`proposals/zero-action-gravity/proposal.md` (revision 4: rule 2, assumptions 5 and 6, "What it has been checked against"), `requirements.md`, `attacks/codinhood-4.md`, `kernel_poles.py` (read), `development/kerr.md`, `development/superradiance.md` and `development/hidden-scalars.md` (as summarised in their accepted submissions), `scorecard/equivalence-principle.md`, `scorecard/inverse-square-short-range.md`, `constraints/inverse-square-short-range.md`. Disclosure: I wrote the proposal, the attack and the cells.
