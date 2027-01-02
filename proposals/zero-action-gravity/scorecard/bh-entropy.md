# zero-action-gravity x bh-entropy

- verdict: contested
- framework: zero-action-gravity, revision 6
- revised: task 5239, after `development/cone-metric-determinants.md` (task 3776). Was partial (task 3174), before that consistent.

## Basis
The matter part is **derived** on the flat cone from rule 2: it totals N₁ A/(48πℓ²) (`development/cone-entropy.md`, Steps 1 to 6). The sum is A/4G only if the metric's share is −16 in the same units, and two accepted files disagree on that:

- **Passes, argued:** `development/cone-metric-share.md`, Step 4: the coefficient of ∫R in the metric's loop is gauge independent, so it is −16 on the cone as on S⁴, if the loop is a local functional of the tip's curvature.
- **Fails, computed:** `development/cone-metric-determinants.md`, Results 1 and 2: the regular-mode rule that gives every matter row gives the metric **−10**, a total 1.10 or 1.15 times A/4G. It gives −16 only with S⁴'s curvature potentials put at the tip and a spin-2 term dropped.

This cell's condition for in-tension, "the metric's share on the cone differing from −16", is met for one evaluation and not the other, and neither file derives which one rule 2 selects: **contested**. Not in-tension, because −10 is a choice too: regular modes give it only for α → 1 from below. From above they give +14, and +8 for a gauge vector against its −4 in N₁ (computed below). Not partial, because the one case worked out does not return ¼ without a choice.

## What the test asks
`constraints/bh-entropy.md`: ¼ derived, with no free parameter chosen to give it, for non-extremal four-dimensional holes, without assuming the first law.

## Calculation
Units of A/(48πℓ²), from `cone-entropy.md`: real scalar 1 − 6ξ (bulk 1, contact −6ξ; Steps 1, 2, 4); Weyl fermion 1 (Step 3); vector 2 − 6 = −4 (Step 5); metric −16 (argued) or −10 (regular modes).

| Content | bulk | scalar contact | vector contact | total, metric −16 | total, metric −10 |
|---|---|---|---|---|---|
| Standard Model, 3 ν_R, 70 minimal scalars | 146 | 0 | −72 | 58 = N₁ − g | 64 |
| Standard Model, 3 ν_R, Higgs ξ = −2.15 | 76 | +51.6 | −72 | 39.6 = N₁ − g | 45.6 |

Since 1/G = (N₁ − g)/(12πℓ²), only the −16 column is A/4G.

Logarithmic term: C ln(a/ℓ), C = (2N_s + 7N_w/2 − 26N_v + 424)/90 over fields lighter than ħ/(ac) (`development/log-coefficient.md`); no bearing on the ¼.

```check
from fractions import Fraction as F
unit = {"s": lambda xi: (F(1), -6 * xi), "w": (F(1), F(0)), "v": (F(2), F(-6))}
def budget(Ns_min, Ns_xi, xi, Nw=48, Nv=12, g=16):
    bulk = Ns_min + Ns_xi + Nw * unit["w"][0] + Nv * unit["v"][0]
    sc = Ns_xi * unit["s"](xi)[1]
    vc = Nv * unit["v"][1]
    return bulk, sc, vc, bulk + sc + vc - g
assert budget(74, 0, F(0)) == (146, 0, -72, 58)
assert budget(0, 4, F(-214, 100)) == (76, F(5136, 100), -72, F(3936, 100))
assert budget(0, 4, F(-215, 100))[3] == F(396, 10)
assert abs(146 / 58 - 2.517) < 1e-3 and abs(76 / 39.6 - 1.919) < 1e-3
assert F(1, 4) * F(1, 12) == F(1, 48)                    # A/4G per unit of N1 - g, of A/(pi l^2)
# metric on the cone: a component of plane spin j has heat-trace term B2(a)/(2 al) - al/12, a = 1 - |j||1 - al| (closed form, differentiated exactly)
def weight(j, side):                                     # side = -1: al -> 1 from below; +1: from above
    da = -side * F(j)                                    # d a / d al at al = 1
    dg = F(1, 2) * da - F(1, 12) - F(1, 12)              # B2'(1) = 1, B2(1) = 1/6
    return -6 * dg                                       # S = (1 - al d/d al), the term itself vanishes at al = 1
for side, vec, met in ((-1, -4, -10), (1, 8, 14)):
    s0, s1, s2 = (weight(j, side) for j in (0, 1, 2))
    V = 2 * s1 + 2 * s0; T9 = 2 * s2 + 4 * s1 + 3 * s0
    assert s0 == 1 and V - 2 * s0 == vec and T9 - 2 * V + s0 == met
assert abs(64 / 58 - 1.10) < 5e-3 and abs(45.6 / 39.6 - 1.15) < 5e-3
C = lambda Ns, Nw, Nv: F(1, 90) * (2 * Ns + F(7, 2) * Nw - 26 * Nv + 424)
assert (C(0, 0, 1), C(70, 0, 1)) == (F(398, 90), F(538, 90))
```

## Does it get past the published stopping point
Not past. `synthesis/bh-entropy.md`: counts for a general hole fix the coefficient by hand, and a parameter-free ¼ comes without a count. Here ℓ cancels, but there is no count (the bulk entanglement is 2.52 or 1.92 times A/4G, the rest contact terms; `proposals/sector-entropy-positivity`) and the metric's share depends on the tip.

## What would change the verdict
- **Back to partial:** a derivation from the framework's rules that the metric's loop carries the curvature potentials at the tip without the spin-2 term, for instance rule 2 on a smoothed tip with α → 1 taken first.
- **To in-tension:** a derivation that rule 2 selects regular modes, or any share but −16.
- **Up to reproduces:** the first, plus a state space that counts the contact terms.

## Sources
- `proposals/zero-action-gravity/development/cone-entropy.md` (Steps 1–8, review notes), `development/log-coefficient.md` (Steps 1–5), `development/cone-metric-share.md` (Results 2 and 3, Step 4), `development/cone-metric-determinants.md` (Results 1–4, Steps 1–4), `proposal.md` (revision 6), `attacks/codinhood-5.md`
- `constraints/bh-entropy.md`, `synthesis/bh-entropy.md` (as quoted in the previous version of this cell), `project/framework-cell.md`
- No paper opened for this revision; the development files cite Solodukhin 2011 and 2015, Kabat 1995, Sen 2012 and Fursaev & Miele 1996 as opened. Disclosure: codinhood wrote the previous version, `cone-entropy.md`, `log-coefficient.md`, `cone-metric-share.md`, the proposal and the attacks; jaearl wrote `cone-metric-determinants.md` and this revision.
