# zero-action-gravity: the metric's share of the horizon entropy on the cone is −16, argued from gauge independence

- framework: zero-action-gravity, revision 5
- requirements: 7, 8; constraint cell: `bh-entropy`
- author: codinhood, 6 December 2026

## Result

In units of A/(48πℓ²), in which a minimal scalar counts 1:

| Part of the metric's share | Einstein gravity, de Donder gauge [1, 2] | Unimodular rule (this framework) |
|---|---|---|
| entanglement of the two polarisations | +2 | +2 |
| contact term | −48 (c = 8) | −18 (c = 3) |
| cone entropy | −46, gauge dependent | −16, gauge independent |

1. **From the literature:** the graviton's area term splits into a positive part counting its two physical polarisations and a negative contact term from the curvature couplings of its operators [2, Eqs. 7.12, 7.24]. The cone entropy, which keeps both, equals that field's share of A/4G [2, Eq. 7.26]; for Einstein gravity it "is gauge dependent since the contact term for graviton may depend on the gauge" [2].
2. **Argued for the framework:** under the unimodular rule the coefficient of ∫R in the metric's one-loop action is gauge independent off shell as well as on, so it is the same number on the cone as on S⁴: −16 (attack 5). The metric's cone entropy is −16 A/(48πℓ²), as `cone-entropy.md` assumed in its Step 7.
3. **Total:** (N₁ − 16) A/(48πℓ²) = A/4G for both contents. Of that, the part with a statistical meaning is 148 units against 58 (2.55 times A/4G) for 70 hidden scalars and 78 against 39.6 (1.97 times) for the Higgs option; the rest is contact terms: −72 from the vectors, −18 from the metric, +51.6 from the Higgs ξ.
4. **`bh-entropy` stays partial.** Requirements 7 and 8 do not move.

## Conventions

- 1/G = (N₁ − g)/(12πℓ²), so A/4G = (N₁ − g) A/(48πℓ²). [1] and [2] write a field's share as (𝒟_s/6 − c_s) with 𝒟_s its on-shell degrees of freedom [2, Eqs. 2.6 to 2.8]; a weight here is 6 times that.
- Cone of angle 2πα about the horizon surface Σ; entropy S = (α∂_α − 1)W at α = 1 [2, Eq. 7.2].
- "Entanglement entropy": the curvature's delta function at the tip is left out of the operators. "Cone entropy": it is kept, to first order in 1 − α [2, Secs. 7.1, 7.2].

## Calculation

**Step 1: the Einstein graviton (from the sources).** After gauge fixing, Z = det^{−1/2}Δ⁽²⁾ · detΔ₋⁽¹⁾ · det^{−1/2}Δ⁽⁰⁾ [1, Eq. 149], and a₁ = (𝒟₂(d)/6 − c(d))∫R with 𝒟₂ = d(d − 3)/2 and c(d) = (d² − d + 4)/2 [1, Eq. 150; 2, Eqs. 5.27, 5.28]. In d = 4: 𝒟₂ = 2, c = 8, weight 2 − 48 = −46. [2] notes: "the complete contribution to the Newton constant due to graviton is negative in any dimension d ≥ 4".

**Step 2: the two entropies (from the source).** For a Laplace-type operator with a curvature potential whose trace is cR, the surface term of a₁ on the cone is ((π/3)((1 − α²)/α) D − 4π(1 − α)c)∫_Σ 1 [2, Eq. 7.19]. Leaving out the second term gives the entanglement entropy, proportional to 𝒟_s/6: "only physical degrees of freedom contribute to this entropy", it is positive and "gauge independent" [2, Eq. 7.12 and after]. Keeping it gives the cone entropy, proportional to 𝒟_s/6 − c_s [2, Eq. 7.24], which "repeats exactly the renormalization of the Newton constant", S_con = A/4G(ε) [2, Eq. 7.26]. It "is not positive definite and thus likely can not be obtained from a well-defined density matrix".

**Step 3: the unimodular counting (derived from attack 5).** On S⁴ the unimodular one-loop action is ½ log Det on transverse-traceless tensors (operator −∇² + R/6) minus ½ log Det on transverse vectors (−∇² − R/4). Their curvature coefficients are −5/6 − 5/6 and 1/4 + 3/4, so the weight is (−10/6 − 1)/(1/6) = −16. The component count is 5 − 3 = 2 = 𝒟₂, so the entanglement part is the same +2 as in Step 1, and the contact part is −18: c = 3 against de Donder's 8. The difference, 30 units, is the conformal mode and the longitudinal ghost that the unimodular rule does not have.

**Step 4: why −16 holds on the cone (argued).** The cone is not an Einstein space and attack 5's decomposition does not exist on it. But the gauge dependence of a one-loop effective action is proportional to the classical equations. Here they are the tracefree equations, so a gauge-dependent term has the form ∫√g (R_μν − ¼g_μν R) F^μν. At order 1/ℓ² the only local F^μν is a multiple of g^μν, which the tracefree combination kills. So the coefficient of (1/ℓ²)∫√g R is gauge independent on any background, and equals its value on S⁴. In Einstein gravity the same argument fails: (G_μν + Λg_μν)g^μν mixes ∫R with the volume, which is why the −46 is gauge dependent and only the on-shell combination is not. The fixed volume element removes the volume term from the unimodular action, so nothing is left to mix with.

Given the coefficient, the cone needs only ∫R = α∫R_reg + 4π(1 − α)A [2, Eq. 7.17], the relation that produces Eq. 7.26. The metric's term −(16/(12πℓ²))(1/16π)∫R then gives S = −16 A/(48πℓ²).

**Step 5: totals.** Matter entanglement weights: 74 + 48 + 2 × 12 = 146 (70 scalars), 4 + 48 + 24 = 76 (Higgs option) (`cone-entropy.md`). Vector contact terms: −6 × 12 = −72. Higgs: −6ξN_s = +51.6. Metric: +2 − 18. Sums: 58 and 39.6, which are N₁ − g. Had the de Donder value applied, the totals would be 28 and 9.6, half and a quarter of A/4G.

```check
from fractions import Fraction as F
d = 4
D2 = F(d * (d - 3), 2); c_ein = F(d * d - d + 4, 2)
assert (D2, c_ein) == (2, 8) and D2 - 6 * c_ein == -46          # [1, Eq. 150]; [2, Eqs. 5.27, 5.28]
s = F(1, 6)                                                      # a minimal scalar: weight 1
tt = F(-5, 6) - 5 * F(1, 6)                                      # TT tensor, -D^2 + R/6 (attack 5)
v = F(1, 4) + 3 * F(1, 4)                                        # transverse vector, -D^2 - R/4
g = -(tt - v) / s
assert g == 16 and 5 - 3 == D2
contact = -g - D2
assert contact == -18 and F(-contact, 6) == 3                    # c = 3 for the unimodular rule, 8 for de Donder
bulk_h, bulk_x = 74 + 48 + 2 * 12, 4 + 48 + 2 * 12               # matter entanglement weights
vec = -6 * 12                                                    # vector contact terms
higgs = F(-6 * 4 * -215, 100)                                    # -6 xi N_s at xi = -2.15
assert (bulk_h, bulk_x, vec) == (146, 76, -72) and higgs == F(516, 10)
tot_h = bulk_h + vec + D2 + contact
tot_x = bulk_x + vec + higgs + D2 + contact
assert tot_h == 58 and tot_x == F(396, 10)                       # N1 - g: the cone entropy is A/4G
assert abs(float((bulk_h + D2) / tot_h) - 2.55) < 0.005 and abs(float((bulk_x + D2) / tot_x) - 1.97) < 0.005
assert (tot_h - 30, tot_x - 30) == (28, F(96, 10))               # with de Donder's -46 instead of -16
```

## What it changes

- **`development/cone-entropy.md`, Step 7:** "assumed" becomes "argued", by Step 4 here. Its remark that the metric's contact part is −18 is confirmed by the count in Step 3.
- **`scorecard/bh-entropy.md`: partial, unchanged.** The area term of the cone entropy is A/4G with the metric included. What still keeps it from "reproduces": the contact terms (−90 units of 58, or −38.4 of 39.6) have no statistical reading, and no state space exists in which to count.
- **`requirements.md`, row 7: "not met", unchanged** (no state space). **Row 8: "partly", unchanged**; its stopping point can say the entropy's area term is A/4G on the cone with the metric's share argued, not assumed.
- **Requirement 1's note** that the entropy's ¼ is fixed under Step 7's assumption now rests on an argument.
- No kill condition fires.

## What was tried and not done

- The unimodular determinants were not computed on the cone itself; Step 4 replaces that by a symmetry argument, and assumes the one-loop action is a local covariant functional at order 1/ℓ².
- Spin-2 operators on a cone have surface terms that do not vanish at α = 1, found by Fursaev & Miele; [2, Sec. 7.3] argues they are absent on an n-fold cover. Their paper was not opened, and I did not check the argument for the transverse-traceless operator.
- The correction to g from the propagator near the cutoff (attack 5, item 3; kill condition 2) changes the −16 on the cone and in G together, by Step 4.
- Kabat 1995 was not reopened; its vector result is the −6 per vector used here through `cone-entropy.md`.
- The project checker was not run; the block runs in my own script.

## Sources

1. Solodukhin 2011, "Entanglement entropy of black holes", arXiv:1104.3712. **Opened** (ar5iv): the massless-graviton paragraph with Eqs. 149–151 and the summary after it.
2. Solodukhin 2015, "Newton constant, contact terms and entropy", arXiv:1502.03758. **Opened** (ar5iv): abstract; Eqs. 2.6–2.8; Sec. 5.3 with Eqs. 5.14–5.28; Sec. 6, comments 5 and 7; Sec. 7 to Eq. 7.26; the opening of Sec. 7.3.
3. `proposals/zero-action-gravity/attacks/codinhood-5.md`, `development/cone-entropy.md`, `scorecard/bh-entropy.md`, `requirements.md`. Disclosure: I wrote these and the proposal.
