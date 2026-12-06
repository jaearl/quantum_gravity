# zero-action-gravity x bh-entropy

- verdict: partial
- framework: zero-action-gravity, revision 6
- revised: task 3174, after `development/cone-entropy.md` (task 3165) and `development/log-coefficient.md` (task 3164). Was consistent.

## Basis
`development/cone-entropy.md` (task 3165) derives the matter part of the horizon entropy from rule 2 on the flat cone: each species' entropy equals its weight in N₁ (Steps 1 to 5), so the matter total is N₁ A/(48πℓ²) (Step 6). The metric's share, −16 in the same units, is **argued** to carry over from S⁴ to the cone (Step 7); with it the sum is A/4G and ℓ cancels. A derivation in a special case scores **partial** under `project/framework-cell.md` (the coordinator's ruling, review note 2 of that file). Two limits: the metric's share is argued, not computed; and the entropy is not a count of states, since the bulk entanglement is 146 or 76 units against totals of 58 or 39.6, the rest being contact terms of both signs (Step 8).

## What the test asks
`constraints/bh-entropy.md`: ¼ derived, with no free parameter chosen to give it, for non-extremal four-dimensional black holes, by a count or a method that does not assume the first law. Proportional to area with the coefficient fixed by hand is only partial.

## Calculation
Units of A/(48πℓ²), from `cone-entropy.md`: real scalar 1 − 6ξ (bulk 1, contact −6ξ; Steps 1, 2, 4); Weyl fermion 1 (Step 3); vector 2 − 6 = −4 (Step 5); metric −16 (Step 7, argued).

| Content | bulk | scalar contact | vector contact | metric | total |
|---|---|---|---|---|---|
| Standard Model, 3 ν_R, 70 minimal scalars | 146 | 0 | −72 | −16 | 58 = N₁ − g |
| Standard Model, 3 ν_R, Higgs ξ = −2.15 | 76 | +51.6 | −72 | −16 | 39.6 = N₁ − g |

Since 1/G = (N₁ − g)/(12πℓ²), the totals are A/4G. (ξ = −2.15: `development/kernel-poles-g16.md`, Result 2.)

Logarithmic term, from `development/log-coefficient.md` (task 3164; Steps 1 to 3, 5): C ln(a/ℓ) with C = (2N_s + 7N_w/2 − 26N_v + 424)/90 over fields lighter than ħ/(ac); 398/90 for photon and metric, 538/90 with 70 light hidden scalars. Any theory with the same light fields gives the same C; it does not bear on the ¼.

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
assert abs(74 / 58 - 1.276) < 1e-3                       # sum with no metric share, against A/4G
C = lambda Ns, Nw, Nv: F(1, 90) * (2 * Ns + F(7, 2) * Nw - 26 * Nv + 424)
assert (C(0, 0, 1), C(70, 0, 1)) == (F(398, 90), F(538, 90))
```

## Does it get past the published stopping point
`synthesis/bh-entropy.md`: counts for a general hole fix the coefficient by hand, and a parameter-free ¼ comes without a count. Here nothing is chosen (ℓ cancels), but there is no count either: the bulk entanglement is 2.52 or 1.92 times A/4G, and the contact terms restoring it are not entropies of states (`proposals/sector-entropy-positivity`). The framework is not past the stopping point.

## What would change the verdict
- **Up to reproduces:** the unimodular metric determinants evaluated on the cone giving −16; and a state space in which the contact terms are counted (edge modes), so the total is a count.
- **Down to in-tension:** the metric's share on the cone differing from −16, so that the sum misses A/4G (by 74/58 = 1.28 if the metric contributed nothing, for the 70-scalar content).

## Sources
- `proposals/zero-action-gravity/development/cone-entropy.md` (Steps 1–8, review notes), `development/log-coefficient.md` (Steps 1–5), `development/cone-metric-share.md` (Result 2), `proposal.md` (revision 6), `attacks/codinhood-5.md`
- `constraints/bh-entropy.md`, `synthesis/bh-entropy.md` (as quoted in the previous version of this cell), `project/framework-cell.md`
- No paper opened for this revision; the two development files cite Solodukhin 2011, Kabat 1995 and Sen 2012 as opened. Disclosure: I wrote both development files, the proposal and the attacks.
