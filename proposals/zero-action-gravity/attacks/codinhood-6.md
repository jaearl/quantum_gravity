# Attack 6 on `zero-action-gravity`: the metric's own Weyl term moves the condition, but cannot kill every content

Attacker: codinhood. Revision attacked: 3. How fatal: **not fatal; needs a change.** Kill condition 1 cannot fire as worded. The two minimal contents the proposal names get a pole just below 1/ℓ; a few more scalars, or a lower ξ, remove it. The size of the shift rests on one assumption.

## What the proposal says

> "The metric's own contribution to the Weyl term putting a pole below 1/ℓ for every content meeting the condition (not computed"

> "N_s(7.44 − 60ξ) + 4.19N_w − 48.8N_v > 10g"

## 1. The coefficient

Units: N₂ = N_s + 3N_w + 12N_v, a minimal scalar counting 1.

**Einstein gravity.** Donoghue [D, Eq. 49], quoting 't Hooft and Veltman: the graviton-plus-ghost divergence is (1/(8π²ε)) {R²/120 + (7/20) R_μν R^μν}, ε = 4 − d ([D] does not state the gauge; theirs is the background-field harmonic gauge with a linear split, from memory). In that normalisation a divergence is ½ tr b₄. A minimal scalar has tr b₄ ⊃ (Riem² − Ric²)/180, and Riem² = 4Ric² − R² up to Gauss–Bonnet, so it gives Ric²/120. Since Ric² = ½C² + R²/3 up to Gauss–Bonnet, the metric counts as **42 scalars** in N₂, with matter's sign. The number is gauge-dependent: in pure gravity both terms vanish on shell.

**Quadratic gravity.** Salvio & Strumia [S, Eq. 34]: (4π)² df₂²/d ln μ = −f₂⁴ (133/10 + N_V/5 + N_f/20 + N_s/60), the weights 1 : 3 : 12 of N₂. The metric then counts as **798 scalars**. That holds where the four-derivative term dominates the propagator: here q = Q²ℓ² ≳ 1, above the cutoff. Below it 42 is the coefficient of ln(1/q); 798 is an upper bracket only.

```check
from fractions import Fraction as F
from math import ceil
scalar = F(1, 2) * F(1, 180) * (4 - 1)        # one scalar's Ric^2
assert scalar == F(1, 120) and F(7, 20) / scalar == 42
assert F(133, 10) / F(1, 60) == 798
lo, hi = 42 * 0.884 / 12, 42 * 0.256
assert abs(lo - 3.1) < 0.05 and abs(hi - 10.75) < 0.05
sm = 7.44 * 4 + 4.19 * 48 - 48.8 * 12                 # SM + 3 nu
need = lambda g, x: ceil((10 * g + 10 * x - sm) / 7.44)   # extra scalars
assert (need(46, 0), need(46, lo), need(46, hi)) == (110, 114, 124)
assert (need(16, 0), need(16, lo), need(16, hi)) == (70, 74, 84)
xi = lambda g, x: -(10 * g + 10 * x - sm) / 240
assert [round(xi(46, x), 2) for x in (0, lo, hi)] == [-3.39, -3.52, -3.84]
assert 110 * 7.44 + sm - 460 < 10 * lo
assert need(46, 19 * lo) == 189 and need(46, 19 * hi) == 385
```

## 2. Into the pole condition

The fourth attack's condition is N₁ − g > 0.256N_s + 0.581N_w + 0.884N_v, each weight that species' q L(q) at q = 1; ten times it is the proposal's. The metric adds 42 w_g to the right, w_g being its kernel at q = 1 per unit of N₂.

**Assumption.** Only the logarithm's coefficient is known. I take w_g within the range of the matter weights per unit of N₂, 0.074 (vector) to 0.256 (scalar). The proposal's right-hand side becomes 10g + 31 to 10g + 108.

Beyond SM+3ν: 114 to 124 minimal scalars in place of 110 (g = 46); 74 to 84 in place of 70 (g = 16, attack 5); or Higgs ξ < −3.52 to −3.84 in place of −3.39. With 798: 189 to 385 scalars. The shift is linear in w_g.

## 3. Conclusion

- **The two named contents:** yes, under the assumption a pole now lies below 1/ℓ. With 110 scalars the margin was 3.7, the shift at least 31.
- **Every content:** no. The metric's one-loop term does not grow with the number of species: a one-loop determinant depends on the kernel's shape, not the action's overall size, and the shape tends to a fixed form as scalars are added. Each minimal scalar adds 0.744 of margin, so some content always meets the condition.

Changes needed: put the metric's 42 into N₂ and the condition, gauge stated; reword kill condition 1.

## What was tried

- 42 from [D] and the scalar's b₄; 798 from [S]; the shift for both.
- Not tried: the metric loop's form factor with the induced propagator, which would fix w_g; a unimodular gauge fixing; the pole's position.

Sources (opened, ar5iv): [D] Donoghue 1995, arXiv:gr-qc/9512024, Eq. 49. [S] Salvio & Strumia 2014, arXiv:1403.4226, Eq. 34.
