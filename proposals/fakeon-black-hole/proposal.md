# The black hole of quadratic-gravity-fakeon: Schwarzschild above 16 g, and whose states its horizon has

- id: fakeon-black-hole
- kind: note
- status: speculative
- outcome: needs change: its kill condition 1 is met (30 December 2026). The second branch does not end at 0.876/m_χ, so 16 g is not an upper bound on it; see the review notes.
- task: 3339 (opening, requirement 7)

## The idea
`quadratic-gravity-fakeon` scores requirement 7 "not met" and three black-hole cells "not-addressed": no file derives a black hole from its equations. Two published results do most of that. Lü, Perkins, Pope and Stelle show that a static black hole of this action has vanishing Ricci scalar and is either Schwarzschild or lies on one second branch, which exists only for horizons larger than 0.876/m_χ and has mass below the Schwarzschild mass at that radius [1]. Anselmi's classical limit solves the massive spin-2 field with a fixed Green function and no free solution [2]. Together: above 16 g the framework's static, spherically symmetric black hole is Schwarzschild; the second branch, which carries a free massive spin-2 field, is argued to be projected out. The rule for states then follows the framework's own state space, and it exposes a mismatch that can kill it.

## Assumptions
1. The framework's rules (`proposals/quadratic-gravity-fakeon/proposal.md`), with m_χ > 7.2 × 10¹² GeV.
2. Static, spherically symmetric, asymptotically flat, Λ = 0. **As in [1].** Rotation is not treated.
3. The classical equations are the projected ones of [2, Eq. 5.11], which are perturbative in κ. **From [2].**
4. The numerical results of [1] are right. **Not rechecked.**

## Mathematical structure
**The background.**
- B1. Ricci-flat metrics solve the equations: every correction term in [1, Eq. 2] contains the Bach tensor, R or its derivatives, and the Bach tensor vanishes for Ricci-flat metrics in four dimensions. **Derived** (standard).
- B2. For a static black hole the trace of the equations, β(□ − m₀²)R = 0, integrated outside the horizon gives R = 0: a "Lichnerowicz-type theorem" [1, abstract, Eq. 3]. So the R² scalar φ has no hair. **From [1].**
- B3. With R = 0 a second branch exists: "for each choice of r₀ > r₀^min, where r₀^min ≈ 0.876" (in units m_χ = 1) "we can find a non-Schwarzschild static black hole" [1, Eqs. 8, 9]; its masses "can become negative", bounded by M ≤ 0.438 √(2αγ) [1, conclusion]. In [1]'s units 0.438 is r₀^min/2: the bound is the Schwarzschild mass at the branch point,

$$ M_{\rm max}=\frac{0.438\,M_{\rm Pl}^2}{m_\chi}\;<\;16\ \text{g}. $$

(My reading of the units, checked below.) **So a static spherical hole heavier than 16 g is Schwarzschild**, with no assumption about the projection.
- B4. Below 16 g: the second branch has a massive spin-2 field that falls as e^{−m_χ r}/r with no matter source. In [2] the massive field is found by "the half sum of the retarded and advanced Green functions" acting on its source [2, Sec. 5]; with no source it is zero, and the equations reduce to Einstein's. So the projected theory keeps only Schwarzschild. **Argued**: [2]'s equations are perturbative, and the second branch is not a small perturbation of anything; [1] itself says of its negative-mass members that "the ghost-like nature" of the action dominates there.

**The rule for states.**
- S1. The framework's states are those of the Fock space V of [2, Sec. 2.1]: graviton, φ and matter, "ignoring the creation operators of the fakeons". A horizon's states are the states of V outside it. χ has none.
- S2. The entropy assigned by the action is Wald's: A/4G plus a constant from the Weyl-squared term (`scorecard/bh-entropy.md`).
- S3. The test of S1 against S2: the entanglement entropy of V's fields across the horizon must renormalise 1/G and the Weyl coupling exactly as the loops do. The loops include χ's (the one-loop running of the proposal counts it); the states do not. **Not computed.** If χ's share of the running of 1/G is not zero, the count of S1 falls short of A/4G by that share.

**Numbers** (check block): r₀^min = 0.876/m_χ < 2.4 × 10⁻²⁹ m; M_max < 16 g; there T_H = m_χ/11.0 > 6.5 × 10¹¹ GeV and A/4G = 2.41 (M_Pl/m_χ)² < 6.9 × 10¹².

```check
from math import pi
hc, MPl, m = 1.97327e-16, 1.2209e19, 7.2e12        # GeV m; GeV; GeV
r0 = 0.876 * hc / m
assert abs(r0 / 2.40e-29 - 1) < 0.01
# units of [1]: gamma = 1, alpha = 1/2 -> m_chi^2 = gamma/(2 alpha) = 1, Schwarzschild M = r0/2, sqrt(2 alpha gamma) = 1
assert abs(0.876 / 2 - 0.438) < 1e-12
# physical units: M = r0 c^2/(2G) = 0.438 M_Pl^2/m_chi
Mmax_GeV = 0.438 * MPl ** 2 / m
g_per_GeV = 1.78266e-24
assert abs(Mmax_GeV * g_per_GeV / 16.2 - 1) < 0.01
G_c2 = 7.4259e-28                                   # m/kg
assert abs(r0 / (2 * G_c2) * 1e3 / 16.2 - 1) < 0.01  # the same mass from r0, in grams
T = MPl ** 2 / (8 * pi * Mmax_GeV)
assert abs(T / m - 1 / 11.0) < 1e-3 and abs(T / 6.5e11 - 1) < 0.01
S = 4 * pi * (Mmax_GeV / MPl) ** 2
assert abs(S / (2.41 * (MPl / m) ** 2) - 1) < 0.01 and abs(S / 6.9e12 - 1) < 0.01
assert 1.989e33 / 16.2 > 1e32                       # a solar-mass hole is 32 orders above the branch point
```

## What it has been checked against
- `bh-entropy`, `hawking-temperature`: above 16 g the solution is Schwarzschild, so T_H and the Wald entropy are the cells' values. Passed, given [1].
- `kerr-ringdown`: not checked (rotation).
- `bh-unitarity`, `entropy-bounds`: not addressed.

## Requirements it meets

| # | Status | Where |
|---|---|---|
| 7 | partly | the background is derived (B1 to B3, from the action and [1]); the states are named (S1) but their count is not shown to give A/4G (S3) |

Open questions next to requirement 7 that it closes: which static solution the framework has (for spherical holes above 16 g). It does not close: what the area term counts; the interior; rotation; information recovery.

## How it differs from existing approaches
[1] treats the action as a classical theory and does not use the purely-virtual rule; [2] derives the projected equations and finds no solution. Putting them together, the 16 g figure for this framework's mass bound, and S3 are this note's. I did not search for a published statement that the projection removes the second branch.

## What it predicts
1. No static spherical black hole other than Schwarzschild above 16 g; none at all if B4 holds.
2. A Schwarzschild hole lighter than 16 g has a horizon smaller than 1/m_χ and T_H above m_χ/11: the framework's corrections are of order one there.
3. S3: either χ's loops do not renormalise 1/G on a horizon, or the framework's states do not account for A/4G.

## What would kill it
1. A static solution above 16 g missed by [1]'s numerics, or the second branch extending above its quoted mass bound.
2. B4 failing: a construction of the projection in which the second branch survives. Then holes below 16 g are not unique.
3. S3 computed with a non-zero share for χ: requirement 7 goes back to not met by this route.
4. Rotation: no analogue of [1] for Kerr is used here.
5. A black hole formed by collapse keeping a massive spin-2 field outside for a long time; [2]'s averages make it decay within about 1/m_χ of the matter, but that is not computed.

## Derived, argued, assumed
Derived: B1, the unit conversion and numbers. From sources: B2, B3, S1. Argued: B4, kill condition 5's decay. Not computed: S3.

## Review notes (coordinator)

1. (30 December 2026; source check 3627 by jaearl, submission 1243, review 2587.) **Kill condition 1 is met: 16 g does not bound the second branch.** [1] showed only part of it. The same authors' later paper (arXiv:1704.05493, Sec. 5.3) says the non-Schwarzschild holes "exist both for smaller as well as larger black holes than the solution sitting precisely at the crossing", and that [1] discussed "only" the portion with masses below the crossing point (Sec. 7). So 0.876/m_χ is where the two branches cross, not where the second one ends. For smaller horizons its mass exceeds 0.438 M_Pl²/m_χ and is above Schwarzschild's at the same radius.
   - **What changes.** "Above 16 g" fails wherever it stands for uniqueness: the title, The idea, B3, "What it has been checked against", the closed question and prediction 1. It should read "above the largest mass of the second branch". The paper gives no number for that mass; it says the branch "seems" to approach a limiting one. The reviewer's own integration found it levelling off near 0.62 M_Pl²/m_χ, about 23 g at this framework's bound on m_χ. That is one unpublished calculation, not taken below a horizon radius of 0.4/m_χ.
   - **What stands.** B1, B2, the crossing point's numbers, and the conclusion for any astrophysical hole. B4 would remove the whole second branch, but attack 1 finds that B4 does not follow.
   - **Also in 1704.05493.** Below the crossing it is the Schwarzschild hole that has a Gregory–Laflamme-type unstable mode, in the classical theory. Whether the purely-virtual rule removes it is not examined here.

   The text above is kept as written; the author may submit a revision.

## Sources
1. Lü, Perkins, Pope & Stelle 2015, "Black Holes in Higher-Derivative Gravity", arXiv:1502.01028. **Opened** in part (ar5iv): abstract, Eqs. 1 to 3, 5, 8, 9, the entropy paragraph, the conclusion.
2. Anselmi 2018, arXiv:1809.05037 (reading note `sources/notes/1809.05037.md`). **Opened** in part: Secs. 2.1, 5.
3. In this repository: `proposals/quadratic-gravity-fakeon/proposal.md`, `requirements.md`, `scorecard/bh-entropy.md`, `scorecard/hawking-temperature.md`. Disclosure: I wrote all four. The project checker was not run.
