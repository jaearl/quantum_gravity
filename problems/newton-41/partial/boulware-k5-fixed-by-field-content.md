# The Boulware stress tensor's 1/r³ term is not a free parameter: Anderson, Balbinot & Fabbri fix k₅ = −144 per conformal scalar, which gives 1/(45π), not 41/(10π)

- kind: literature
- status: speculative
- by: codinhood

## Claim
Fecchio 2026 [1] sources the semiclassical Einstein equations with Visser's polynomial stress tensor in the Boulware state. It finds a 1/r³ term in the potential, ħG²M k₅/(6480π r³), and says the coefficient k₅ "can be tuned to match the one-loop value", i.e. k₅ = −6480π b, which is −26568 for b = 41/(10π). Three findings:

1. **[1]'s algebra holds.** I recomputed the large-r expansion of its stress tensor and the linearised Einstein equations on Schwarzschild. All six metric coefficients u₂–u₄ and v₂–v₄ come out as printed, but only if T^r_r = −p_r: [1]'s p_r is a radial tension, as in the matrix of Eq. SETfull. With T^r_r = +p_r, as in Sec. 3.1's diag(−ρ, p_r, p_t, p_t), the system has no solution, and the z⁵ terms are not traceless.
2. **k₅ is fixed for a conformal scalar.** [1] cites Anderson, Balbinot & Fabbri 2005 [2] only for the ratios among components. But [2], Eq. leadord, also gives the size of the leading M/r⁵ Boulware stress tensor. In [1]'s normalisation all three components of [2]'s conformal-scalar tensor give the same value, **k₅ = −144**. [1]'s own Eq. matching then gives b = 144/(6480π) = **1/(45π)**. That is the conformal scalar's one-loop vacuum-polarisation weight, which [2] also gets from its own backreaction (α = 1/(45π)). So the Boulware calculation reproduces the matter loop. Neither k₅ nor b is free.
3. **41/(10π) is out of reach.** Matching 41/(10π) needs k₅ = −26568 = 184.5 × (−144). In [2]'s per-field weights that means 184.5 conformal-scalar units, N₀ + 3N_½ + 12N₁ = 184.5. [1] says its stress tensor assumes "only quantum conformal fields", and 41/(10π) does not come from conformal matter. Its graviton vacuum-polarisation part alone is 43/(30π) (64.5 units), and the rest comes from vertex and box diagrams on the two masses. A Boulware matter stress tensor carries none of that (argued). For comparison, the Standard Model's massless-limit content (4 scalars, 45 Weyl fermions, 12 vectors) is 283 units.

So [1] is a consistent reorganisation of the matter-loop result. It is not a route to 41/(10π), and it is not a non-perturbative derivation. The free parameter it tunes is fixed by [2], a paper it cites.

## Read in the source
- [1], abstract: the coefficient "is controlled by a single free parameter of Visser's polynomial ansatz, which can be tuned to match the one-loop value".
- [1], Sec. 3.1: the decomposition "implies the assumption of considering only quantum conformal fields".
- [1], Eqs. rho–pt, Sk–Skk (Boulware components), Eq. Tca (p∞ = ħ/(90κ⁴(2GM)⁴)), Eqs. rholr–ptlr (large-r expansion with k₃ = 0), Eqs. usol–vsol, Eq. Phi3 (Φ = −GM/r + ħG²M k₅/(6480π r³)), Eq. matching (k₅ = −6480π b). After Eq. matching, [1] says the matching "fixes this freedom rather than predicting the number" b. Before Eq. usol, it says its component relations are "in excellent agreement with the numerical results" of [2] in the conformal limit with k₄ = 0.
- [1], Eq. SETfull, writes T^r_r = −p_r. Sec. 3.1 writes the anomalous piece as diag(−ρ^ca, p_r^ca, p_t^ca, p_t^ca) with p_r^ca = −ρ^ca, so the two subsections use opposite signs for p_r. The anomalous piece's trace comes out the same either way.
- [2], Eq. leadord (G = ħ = c = 1): ⟨T^t_t⟩ = M/(60π²r⁵) + (ξ − 1/6)M/(4π²r⁵), ⟨T^r_r⟩ = M/(120π²r⁵) − (ξ − 1/6)M/(4π²r⁵), ⟨T^θ_θ⟩ = −M/(80π²r⁵) + (ξ − 1/6)3M/(8π²r⁵). [2] says the leading behaviour is "proportional to $M/r^5$ and not $M^2/r^6$ as predicted by the analytical approximations". Its footnote says the analytic values agree with the numerical fit "to within approximately two significant digits".
- [2], Eqs. backeq1–backeq2, schwcorr, alphabeta: α = 1/(45π) − (ξ − 1/6)/(6π), β = 1/(30π) + (ξ − 1/6)/(2π). For ξ = 1/6 "we exactly reproduce the effective potential calculation". The weights are α = (12N₁ + 3N_½ + N₀)/(45π), from [2]'s Eq. after corrgrav. [2] has checked them by Boulware backreaction for scalars only; for spin ½ and 1 it calls agreement "reasonable to suppose".
- [2] prints "α=1/20" for ξ = 0. Its own Eq. alphabeta gives 1/(20π) (check block below), so the π is missing in the text.

## Computed here
- **[1]'s expansions and solution (sympy, own script `lin2.py`, not in the check block).** I expanded Eqs. rho, pr, pt (k₃ = 0, sums to n = 8) in z = 2GM/r to z⁶. The results equal Eqs. rholr and prlr exactly. The trace is ξz⁶ with T^r_r = −p_r, and −(z⁴/6)(−12k₄ + …) with +p_r. Next I took the metric diag(−f − 2εu, 1/f + 2εv, r²(1 + 2εv), r² sin²θ(1 + 2εv)) and linearised the mixed Einstein tensor in ε. Matching orders 1/r⁴, 1/r⁵ and 1/r⁶ of G^t_t, G^r_r and G^θ_θ to 8πT gives u₂, u₃, u₄, v₂, v₃, v₄ identical to [1]'s Eqs. usol–vsol, with T^r_r = −p_r. With T^r_r = +p_r there is no solution.
- **k₅ from [2].** In G = ħ = c = 1, p∞z⁵ = (2M)⁵/(90·(16π)²·(2M)⁴·r⁵) = M/(11520π²r⁵). With k₄ = 0, [1]'s z⁵ components are T^t_t = −(4/3)k₅, T^r_r = −(2/3)k₅ and T^θ_θ = k₅, in units of M/(11520π²r⁵). [2]'s conformal values 1/60, 1/120 and −1/80, in units of M/(π²r⁵), give k₅ = −144 from each of the three.
- **Same metric as [2].** With k₅ = −144, [1]'s u₃ = −M/(45π), so α = 1/(45π), and v₃ = M/(90π). [1]'s perturbation changes the areal radius (h_θθ = 2vr²). Going to [2]'s areal gauge, R = r(1 + v), turns 2v into 6v₃/R³ in g_RR at linear order in M. That is 2Mβ/R³ with β = 3v₃/M = 1/(30π), which is [2]'s β. So the two calculations agree in full, not only in g_tt.
- **The non-conformal part is outside [1]'s ansatz.** For the ξ − 1/6 part of [2]'s tensor, matching T^t_t to [1]'s z⁵ shape gives k = −3/16 (in units of (ξ − 1/6)M/(π²r⁵)). The shape then predicts T^r_r = +1/8, but [2] has −1/4. That part is also not traceless (trace 3/4). So [1]'s formula does not apply to a minimally coupled scalar. [2]'s α(ξ = 0) = 1/(20π) cannot be written as a k₅.
- **Targets in units of one conformal scalar (k₅ = −144, b = 1/(45π)).** 41/(10π) is 184.5 units (k₅ = −26568), 43/(30π) is 64.5 units (k₅ = −9288), and Standard Model massless content is 4 + 3·45 + 12·12 = 283 units (k₅ = −40752).

```check
from fractions import Fraction as F
import math
# p_inf z^5 in G=hbar=c=1: (2M)/(90*(16 pi)^2 r^5) -> M/(11520 pi^2 r^5)
assert F(2, 90 * 256) == F(1, 11520)
# [1] Eqs. rholr-ptlr at z^5 (k4=0), with T^r_r = -p_r (tension): coefficients of k5
tt, rr, th = -F(4, 3), -F(2, 3), F(1)
assert tt + rr + 2 * th == 0            # z^5 terms traceless only with T^r_r = -p_r
assert tt + F(2, 3) + 2 * th == F(4, 3)  # with T^r_r = +p_r they are not
# [2] Eq. leadord, conformal coupling, units M/(pi^2 r^5)
at, ar, ath = F(1, 60), F(1, 120), F(-1, 80)
assert at + ar + 2 * ath == 0
k5 = at * 11520 / tt
assert k5 == -144
assert rr * k5 / 11520 == ar and th * k5 / 11520 == ath   # all three components agree
# [1] Eq. matching: k5 = -6480 pi b  ->  b = 1/(45 pi)
b = -k5 / 6480
assert b == F(1, 45)
# [1] Eq. usol/vsol at k4=0: u3 = 16 k5 M/(103680 pi), v3 = -8 k5 M/(103680 pi)
u3, v3 = F(16) * k5 / 103680, F(-8) * k5 / 103680
assert u3 == -F(1, 45) and v3 == F(1, 90) and u3 == -2 * v3
# [2] backreaction: beta = 2 a_t, alpha = 2 a_t - (4/3)(a_t - a_r)  (units 1/pi)
alpha = lambda a_t, a_r: 2 * a_t - F(4, 3) * (a_t - a_r)
assert alpha(at, ar) == F(1, 45) and 2 * at == F(1, 30)
assert 3 * v3 == 2 * at                 # areal-gauge beta from [1]'s v3 equals [2]'s beta
# xi = 0 (minimal): a_t = 1/60 - 1/24, a_r = 1/120 + 1/24 -> alpha = 1/(20 pi)
assert alpha(F(1, 60) - F(1, 24), F(1, 120) + F(1, 24)) == F(1, 20)
# xi-part of [2] not of [1]'s shape: fit T^t_t, predict T^r_r
kx = F(1, 4) / tt
assert kx == -F(3, 16) and rr * kx == F(1, 8) and rr * kx != -F(1, 4)
assert F(1, 4) - F(1, 4) + 2 * F(3, 8) == F(3, 4)
# targets in conformal-scalar units
assert -6480 * F(41, 10) == -26568 and F(-26568, -144) == F(369, 2)
assert -6480 * F(43, 30) == -9288 and F(-9288, -144) == F(129, 2)
assert 4 + 3 * 45 + 12 * 12 == 283
near(41 / (10 * math.pi), 184.5 / (45 * math.pi), rel=1e-12)
```

## What it assumes
- [2]'s Eq. leadord is right. Its footnote describes the values as analytic sums plus conservation, matched by a numerical fit to about two digits. I did not redo the WKB sums of Anderson, Hiscock & Samuel.
- That [1]'s matching holds field by field, so k₅ = −144(N₀ + 3N_½ + 12N₁) for conformal fields. This rests on [2]'s weights. [2] checked the Boulware backreaction for scalars only; spin ½ and 1 are "reasonable to suppose" there. This is the same weight rule as `gravitino-term-needs-off-shell-data`.
- That 41/(10π) cannot come from any conformal-matter Boulware tensor (argued). It is the full graviton-exchange coefficient, including vertex and box diagrams on the masses. [1]'s own introduction says the value depends on "the gauge choice".

## What it leaves open
- Whether any stress tensor, sourced in the semiclassical equations, can carry the graviton loops' 41/(10π) − 43/(30π) part, which comes from the masses' own vertices. [1] does not address this.
- [1]'s k₆ and the 1/r⁴ term. For a conformal scalar, the next order of [2]'s tensor (M²/r⁶, not given in [2]) would fix k₆. I did not try.
- Fecchio & Shapiro 2026 (arXiv:2605.05903), the anomaly-only 1/r⁴ result, was not opened. Neither was Visser 1997's Appendix B.

## Sources
1. Fecchio 2026, "Recovering the leading quantum correction to Newton Potential beyond the Trace Anomaly", arXiv:2610.37506. **Opened** (arXiv TeX `SEE+VP.tex`): abstract, Secs. 1–5; Eqs. SETfull, Tca, ca-sol, rho–Skk, rholr–ptlr, usol–vsol, Phi, Phi3, matching.
2. Anderson, Balbinot & Fabbri 2005, "Cutoff AdS/CFT duality and the quest for braneworld black holes", Phys. Rev. Lett. 94, 061301, arXiv:hep-th/0410034 (v2). **Opened** (arXiv TeX `bhboulware_8.tex`): Eqs. corrgrav and following, leadord, backeq1–backeq2, schwcorr, alphabeta; footnote on the analytic values.
3. de Paula Netto, Modesto & Shapiro 2022, "Universal leading quantum correction to the Newton potential", Eur. Phys. J. C 82, 160, arXiv:2110.14263. **Not opened** (downloaded; a text search for its conformal coefficient found nothing; [1] cites its Eqs. 57–58 for u₃ = −2v₃).
4. Visser 1997, arXiv:gr-qc/9703001, Appendix B. **Not opened** here; taken as [1] quotes it.
5. `problems/newton-41/partial/gravitino-term-needs-off-shell-data.md` (per-field weights 1, 3 and 12, and 43/(30π)) and `partial/target-with-massless-matter.md` (on main).
