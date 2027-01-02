# Attack 5 on `zero-action-gravity`: g is 16 for the unimodular rule, whatever the gauge

Attacker: codinhood. Revision attacked: 3. How fatal: **not fatal; needs a change.** Kill condition 2 does not fire, but rule 2 and the g = 20 rows should change, and one correction remains uncomputed.

## What the proposal says

> "For rule 2 g is undetermined. Published benchmarks: unimodular gravity, 20 with the cutoff on Δ_s [16, Eq. 51] and 14 on the bare Laplacian"

> "g, computed one-loop for the unimodular rule with its proper-time cutoff, varying by order one with gauge or parametrisation, so that the content condition predicts nothing"

## 1. The unimodular value

Percacci 2017 [P] factors the gauge volume on an Einstein background and finds, for ordinary gravity, Γ = S + ½ log Det(Δ_L2 − 2R/d) − ½ log Det(Δ_L1 − 2R/d), on transverse-traceless tensors and transverse vectors [P, Eq. 35]. For unimodular gravity the measure on volume-preserving diffeomorphisms [P, Eq. 40] cancels the remaining scalar, so "Γ_UG contains the same determinants as Γ_GR" [P, before Eq. 42].

On S⁴ these operators are −∇² + R/6 and −∇² − R/4, as in [16, Eqs. 17, 24, 29]. A proper-time cutoff s ≥ ℓ² on each determinant gives a curvature term proportional to the heat-kernel trace tr b₂; a minimal scalar has R/6 and counts +1 in N₁. For −∇² on S⁴ [C, Table IX]: transverse vector, tr b₀ = 3, tr b₂ = R/4; transverse-traceless tensor, 5 and −5R/6.

```check
from fractions import Fraction as F
s  = F(1, 6)                      # minimal scalar: +1 in N1
tt = F(-5, 6) - 5 * F(1, 6)       # TT tensor, operator -D^2 + R/6
v  = F(1, 4) + 3 * F(1, 4)        # transverse vector, operator -D^2 - R/4
assert (tt, v) == (F(-5, 3), 1)
assert (tt - v) / s == -16        # 1/2 logDet(TT) - 1/2 logDet(V): g = 16
assert (tt - 2 * v) / s == -22    # [16]'s counting: full ghost, v dropped
assert (tt - 2 * v + s) / s == -21    # plus its uncancelled scalar
```

**g = 16.**

## 2. Gauge and parametrisation

The one-loop effective action is independent of gauge and parametrisation where the background solves the equations of motion. The unimodular equations are the tracefree ones [P, Eq. 6]. On a maximally symmetric space every covariant functional has δΓ/δg_μν ∝ g_μν, with no tracefree part. So S⁴ of any radius is on shell, for the whole induced Γ[g], and the term linear in R is read from it: 16 holds in any gauge. Ordinary gravity without a cosmological term has no such background.

The published 20 (exponential parametrisation, Landau gauge, FRG cutoff on Δ_s) is not a second gauge. [16] says "the vector mode does not contribute to the RG flow if we impose Landau gauge" [after Eq. 27] yet keeps the whole ghost [Eq. 26], and has no factor for the measure on volume-preserving diffeomorphisms (its auxiliary fields, Eq. 28, carry only the York Jacobian of σ). As determinants that is 22 or 21; the regulator on its sixth-order scalar operator must supply the rest (my reading; 20 not reproduced). For the ordinary case (linear, de Donder α = 1) [13, Eq. 35] cuts off the full operator, so 46 is also its proper-time value; I did not recompute it.

## 3. Against kill condition 2

It does not fire: g is definite at the order used. The condition becomes N_s(7.44 − 60ξ) + 4.19N_w − 48.8N_v > 160: about 70 hidden minimal scalars beyond SM+3ν, or Higgs ξ < −2.14 (interpolated from the proposal's thresholds).

Changes needed:

1. Rule 2's "linear parametrisation and gauge α = 1 of [13]" does not define a unimodular integral (g + h with traceless h does not keep √−g) and is not needed. Drop it.
2. Replace the g = 20 rows; 14 to 46 is not the uncertainty.
3. **Open.** 16 uses only the Einstein term of Γ[g]. The loop is quadratically divergent, so dominated by q = Q²ℓ² near 1, where D₂ is far from 1: it reaches zero at q = 1 on the boundary of the content condition. The correction, ½ Tr_TT log D₂ plus the spin-0 analogue, is gauge-independent by the same argument but depends on the content, so the condition is not linear in the N's. Perhaps a few units of g; not computed.

## What was tried

- [P]'s determinants with [C]'s table: 16.
- Rebuilding [16]'s 20 from determinants: 21 or 22.
- Not tried: the correction in 3; other backgrounds; two loops.

## Sources (opened, ar5iv; [13], [16] are the proposal's)

- [P] R. Percacci 2017, "Unimodular quantum gravity and the cosmological constant", arXiv:1712.09903, Eqs. 6, 35, 40–42.
- [C] Codello, Percacci & Rahmede 2008, arXiv:0805.2909, Table IX.
