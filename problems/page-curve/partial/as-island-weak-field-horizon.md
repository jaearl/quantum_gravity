# The asymptotic-safety island Page curve uses a weak-field metric at its horizon, and its Page-time table does not follow from its formulas

- kind: literature
- status: speculative
- by: codinhood

## Claim
Kazempour, Sun & Yu 2025 [1] was the one Page curve that `survey/asymptotic-safety/bh-unitarity.md` listed for this approach when this was written (the cell now also has Saha et al. 2025, arXiv:2503.19475, an eternal hole with a true horizon and the island rule imported; task 5121). Opened here in the arXiv TeX, it does not meet this problem's bar, for four reasons. Items 1–3 are computed here from [1]'s own printed formulas; item 4 is argued.

1. **No horizon in the metric used.** [1] takes the Yukawa-corrected metric of Pawlowski & Tränkle [2] and treats g(r_h) = 0 as the horizon. In [2] that metric is only the weak-field starting condition at r_in = 20. [2] then integrates the full sixth-order equations inward. Used down to r_h, the formula gives f(r_h) ≠ 0: f(r_h) = 0.620, 0.294 and 0.0017 at M = 1, 2 and 10 (S₀ = 2, S₂ = 1, m₀² = 0.095, m₂² = 2.5, Planck units, [1]'s own values). With f(r_h) > 0, g_tt does not vanish where g^rr does. The tortoise coordinate is then finite at r_h (∫dr/√(fg) over [r_h, r_h + 0.1] = 1.356 at M = 1), not logarithmic, so the Kruskal coordinates, the surface gravity k = ½√(f′g′) and the temperature that [1] builds on them do not describe a horizon. [2] names this case: a finite f(r_h) "would correspond to a wormhole geometry".
2. **Where the metric is close to Schwarzschild, the result is Schwarzschild's.** At M = 10, 20 and 50 the horizon shift (r_h − 2M)/2M is 1.5 × 10⁻³, 2.9 × 10⁻⁶ and 2.6 × 10⁻¹⁴. So for any black hole above about 20 Planck masses, [1]'s island entropy, Page time and scrambling time are those of Hashimoto, Iizuka & Matsuo's Schwarzschild calculation (`islands-paper-beta-two`) to that accuracy. The S₀ dependence [1] reports lives at M of a few Planck masses, where item 1 applies.
3. **Table 1 is not reproduced.** From [1]'s own formulas, c·t_Page = 3r_h²/T = 96πM³ in the Schwarzschild limit: 3.02 × 10⁵ at M_i = 10 and 3.02 × 10²³ at 10⁷. The table prints 1.706 and 8.216. Likewise σ·t_crit = ∫dM/(4πr_h²T⁴) grows as (8π)⁴M_i³/(48π): 2.76 × 10⁶ at M_i = 10 and 2.65 × 10²⁴ at 10⁷, where the table levels off at 2.359 × 10⁹. The ratio t_crit/t_Page → (8π²/9)(c/σ). For σ = gπ²/60 (g bosonic degrees of freedom) that is (160/3)(c/g), about 53 for c = g, at every M_i ≥ 100. [1]'s conclusion that the Page time comes first survives, but by a factor of about 50, not the table's 10⁸ to 10⁹. The critical mass, the maximum of T on the type II branch, comes out at M = 1.66 (1.64 with [1]'s printed T formula), not the printed 1.47.
4. **The setup is outside the bar (argued).** [1]'s curve is for an eternal two-sided hole, with the radiation entropy growing as (c/3)kt at fixed mass and saturating at 2S_BH. Evaporation is not followed, and the island rule is assumed, not derived from the approach. That is the same setup as `islands-paper-beta-two`, so nothing in [1] is a derivation from asymptotic safety of S_R(t) turning over.

## Read in the source
- [1], Sec. 2 (metric): f and g as in [2]'s weak-field equation, with "we have similarly fixed" S₂ = 1 and S₀ varied. Horizon from g(r_h) = 0. Because the exponentials make exact roots hard, "we expand the exponential terms in a series" (cubic in r_h, Eq. rh). M(r_h) (Eq. M); T = (1/4π)√|f′g′| (Eq. T); S = πr_h², obtained from dS = dM/T (Eq. entropy7).
- [1], Sec. 3: r_* = ∫dr/√(fg); k = ½√(f′(r_h)g′(r_h)); Ω² = √(fg)/(k²e^{2kr_*}). Near r_h it writes f ≃ f′(r_h)(r − r_h) and g ≃ g′(r_h)(r − r_h), and adds: "For consistency with the definition of $k$, assume the quadratic term dominates." No-island entropy (c/3)kt_b (Eq. ETE); island entropy 2πr_h²/G_N + O(1) ≃ 2S_BH (Eq. ETL); t_Page ≃ 6S_BH/(ck) ≃ 3S_BH/(cπT) (Eq. tPage).
- [1], Sec. 3.4: t_Page(M_i) = 3r_h²/(cT(r_h)); dM/dt ∼ −σAT⁴; t_crit as the integral from M_crit to M_i; Table 1 at S₀ = 2 with "$M_{crit}= 1.47 M_{pl}$".
- [2], Sec. 5.2: "We assume that at very large radii, $r_{\rm in}\gg1$, where we initialise our numerical integration", the dominant terms are R + R² + R_μν², and the weak-field solution (Eq. WeakFieldLimit, labelled f(r ≫ 1), g(r ≫ 1)) sets the initial conditions. "We choose to initialise our integration at the radius $r_{\rm in}=20$". The full system is then integrated inward. For type II, f also tends to zero at r_h numerically, but "Due to the limited numerical resolution, a finite value $f(r_h)\neq 0$, which would correspond to a wormhole geometry, can not be excluded however." [2] uses √|f′g′|/4π only "as an order parameter for the classification", and says r_h "may not mark a physical horizon for all solutions types".

## Computed here
Planck units (G = 1), [1]'s parameters S₂ = 1, m₀ = √0.095, m₂ = √2.5, S₀ = 2 unless stated. Roots of g found numerically on the formula as printed. This is [1]'s weak-field metric, not [2]'s numerical solutions.

| M | r_h | (r_h − 2M)/2M | f(r_h) |
|---|---|---|---|
| 1 | 3.4178 | 0.709 | 0.620 |
| 2 | 5.0722 | 0.268 | 0.294 |
| 10 | 20.0299 | 1.5 × 10⁻³ | 1.7 × 10⁻³ |
| 20 | 40.0001 | 2.9 × 10⁻⁶ | 3.2 × 10⁻⁶ |

- f(r_h) − g(r_h) = [S₀e^{−m₀r}(2 + m₀r) + ½S₂e^{−m₂r}(1 − m₂r)]/r, which is positive for S₀ > 0 at these radii. So f and g share a zero only when S₀ = S₂ = 0. At S₀ = 0.5 and 1 (M = 1), f(r_h) = 0.265 and 0.434.
- dM/dr_h = ½r_h g′(r_h) exactly, from 2M = r_h + G(r_h), where g = 1 − 2M/r + G/r. So dM/T = 2πr_h √(g′/f′) dr_h, which is 2πr_h dr_h only if f′(r_h) = g′(r_h). At M = 1 they are 0.046 and 0.353, so Eq. entropy7 (S = πr_h²) does not follow from dS = dM/T with [1]'s T.
- Table 1 recomputed (c·t_Page = 3r_h²/T; σ·t_crit from T's maximum at r_h = 4.504, M = 1.658):

| M_i | c·t_Page | σ·t_crit | [1]: t_Page, t_crit |
|---|---|---|---|
| 10 | 3.022 × 10⁵ | 2.756 × 10⁶ | 1.706, 1.493 × 10⁹ |
| 10² | 3.016 × 10⁸ | 2.646 × 10⁹ | 1.735, 2.265 × 10⁹ |
| 10³ | 3.016 × 10¹¹ | 2.646 × 10¹² | 2.064, 2.350 × 10⁹ |
| 10⁷ | 3.02 × 10²³ | 2.646 × 10²⁴ | 8.216, 2.359 × 10⁹ |

The table's scaling cannot come from any choice of c or σ: t_Page ∝ M³ in [1]'s formula, but the table grows by a factor of 4.8 over six decades. I do not know how the printed numbers were made.

```check
from math import pi, exp, sqrt
m0 = sqrt(0.095); m2 = sqrt(2.5); S2 = 1.0
def f(r, M, S0): return 1 - 2*M/r + S0*exp(-m0*r)/r + S2*exp(-m2*r)/r
def g(r, M, S0): return 1 - 2*M/r - S0*exp(-m0*r)/r*(1 + m0*r) + 0.5*S2*exp(-m2*r)/r*(1 + m2*r)
def Mof(r, S0): return r/2 - S0/2*exp(-m0*r)*(1 + m0*r) + S2/4*exp(-m2*r)*(1 + m2*r)
def root(M, S0, lo, hi):
    for _ in range(200):
        mid = (lo + hi)/2
        if g(lo, M, S0)*g(mid, M, S0) <= 0: hi = mid
        else: lo = mid
    return (lo + hi)/2
def dd(fn, r, M, S0, h=1e-6): return (fn(r + h, M, S0) - fn(r - h, M, S0))/(2*h)
# item 1: outer root of g and f there, S0 = 2
r1 = root(1, 2, 3.0, 6.0); near(r1, 3.4178, rel=1e-4); near(f(r1, 1, 2), 0.620, rel=2e-3)
r2 = root(2, 2, 4.5, 8.0); near(r2, 5.0722, rel=1e-4); near(f(r2, 2, 2), 0.294, rel=2e-3)
r10 = root(10, 2, 19.0, 22.0); near(f(r10, 10, 2), 1.70e-3, rel=1e-2)
near(f(root(1, 0.5, 2.1, 4.0), 1, 0.5), 0.265, rel=3e-3); near(f(root(1, 1, 2.2, 4.0), 1, 1), 0.434, rel=3e-3)
# Eq. M of [1] is g(r_h) = 0 solved for M
for r in (3.0, 4.5, 20.0): assert abs(g(r, Mof(r, 2), 2)) < 1e-12
# f - g identity
r = 3.7; M = 1.3; S0 = 2
near(f(r, M, S0) - g(r, M, S0), (S0*exp(-m0*r)*(2 + m0*r) + 0.5*S2*exp(-m2*r)*(1 - m2*r))/r, rel=1e-12)
# finite tortoise integral over [r_h, r_h + 0.1] at M = 1 (substitute r = r_h + u^2)
N = 20000; s = 0.0; U = sqrt(0.1)
for i in range(N):
    u = (i + 0.5)*U/N; rr = r1 + u*u; s += 2*u/sqrt(f(rr, 1, 2)*g(rr, 1, 2))*U/N
near(s, 1.356, rel=2e-3)
# item 2: horizon shift
near((r10 - 20)/20, 1.495e-3, rel=5e-3)
r20 = root(20, 2, 39.0, 42.0); near((r20 - 40)/40, 2.947e-6, rel=1e-2)
# dM/dr_h = r_h g'(r_h)/2, and f' != g' at M = 1
near(dd(lambda x, M, S0: Mof(x, S0), r1, 0, 2), r1*dd(g, r1, 1, 2)/2, rel=1e-6)
near(dd(f, r1, 1, 2), 0.0461, rel=1e-2); near(dd(g, r1, 1, 2), 0.3532, rel=1e-3)
# item 3: Schwarzschild limits of [1]'s formulas
M = 1000.0; rh = 2*M; T = 1/(8*pi*M)
near(3*rh**2/T, 96*pi*M**3, rel=1e-12); near(96*pi*10**3, 3.016e5, rel=1e-3); near(96*pi*1e21, 3.016e23, rel=1e-3)
near(6*pi*rh**2/(1/(4*M)), 96*pi*M**3, rel=1e-12)          # 6 S_BH/k, k = 1/(4M)
K = (8*pi)**4/(16*pi)                                        # dM/(4 pi r^2 T^4) = K M^2 dM
near(K/3*1e3**3, 2.646e12, rel=1e-3)
near((K/3)/(96*pi), 8*pi**2/9, rel=1e-12); near(8*pi**2/9*60/pi**2, 160/3, rel=1e-12)
near(160/3, 53.3, rel=1e-3)
# printed Table 1 growth of t_Page over six decades vs M^3
near(8.216/1.706, 4.82, rel=1e-3); assert 8.216/1.706 < 1e18
```

## What it assumes
- [1]'s formulas as printed. The roots of g are found exactly here, not from [1]'s cubic series (Eq. rh). That series is a separate approximation, and it may be where the printed M_crit = 1.47 comes from (not checked).
- σ = gπ²/60 is my reading of [1]'s "incorporates the Stefan-Boltzmann constant and the number of relativistic degrees of freedom" (said of σ). The M_i³ scaling does not depend on it.
- That [2]'s numerical type II solutions (not the weak-field formula) are this approach's black holes. [2] itself leaves open whether f(r_h) = 0 there.

## What it leaves open
- An island calculation on [2]'s numerical type II solutions, and whether they have a Killing horizon at all.
- Any asymptotic-safety derivation of S_R(t) for an evaporating hole. [1] imports the island rule, and its AS input enters only through r_h(M).
- The origin of the numbers in [1]'s Table 1.

## Sources
1. Kazempour, Sun & Yu 2025, "Entanglement Islands and Thermodynamics of the Black Hole in Asymptotically Safe Quantum Gravity", arXiv:2512.21995. **Opened** (arXiv TeX): abstract, Secs. 2, 3 (3.1–3.4), Table 1, conclusion.
2. Pawlowski & Tränkle 2024, "Effective action and black hole solutions in asymptotically safe quantum gravity", Phys. Rev. D 110, 086011, arXiv:2309.17043. **Opened** (arXiv TeX): Sec. 5.2 (Eq. WeakFieldLimit, the type I–III classification, Eq. HawkingTemp).
3. Hashimoto, Iizuka & Matsuo 2020, arXiv:2004.05863. **Not opened here**; as summarised in `islands-paper-beta-two`.
