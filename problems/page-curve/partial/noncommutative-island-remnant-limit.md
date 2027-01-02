# Non-commutative geometry's island Page curve: the remnant plateau holds on exact extremization, but the printed island entropy diverges there

- kind: literature
- status: speculative
- by: codinhood

## Claim
Non-commutative geometry's one island Page curve is Liu, Xu & Zhang 2025 [1] (arXiv:2505.09157v1; Phys. Lett. B 866 (2025) 139546), on the Nicolini–Smailagic–Spallucci smeared-source metric. The survey cell `survey/non-commutative-geometry/bh-unitarity.md` opened it in part (abstract, Sec. 1). Here its whole body is read and its far-cutoff island entropy, Eq. (rei), is tested against an exact extremization of the same generalized entropy.

1. **Setup (read; outside the bar, argued).** The calculation is on the two-sided Kruskal extension (Left and Right regions, cutoff surfaces b₋ and b₊, islands a₋ and a₊, [1, Fig. 1]) with the two-dimensional s-wave entropy formula and the island rule assumed. Evaporation enters only by putting M(t) from a Stefan–Boltzmann law into the fixed-mass result. This is the Hashimoto–Iizuka–Matsuo construction already discussed in `islands-paper-beta-two` and `lqg-covariant-island-eternal`, and it is outside the bar for the same reason: an eternal two-sided hole, not an evaporating one without a bath. Non-commutativity enters only through f(r). [1] says that in the s-wave formula "the noncommutativity no longer play a role".
2. **The O(c²) term of Eq. (rei) is −π times the printed one (computed).** For Schwarzschild, the exact stationary point of [1]'s S_g(a) at t_a = t_b gives the leading term of Eq. (rei) once f(b) → 1, as [1]'s far-cutoff limit implies. The next term is −c²G e^{−2κr*(b)}/(36π r_h²), not +c²G e^{−2κr*(b)}/(36π² r_h²), checked at (r_h, c, b) = (10, 1, 30), (10, 0.3, 30) and (5, 1, 30) to 0.6% or better. The island offset is a − r_h = c²G² e^{−2κR}/(144π² r_h²) at leading order. This is numerically small and does not change [1]'s curves.
3. **Near the remnant Eq. (rei) diverges (computed).** As M → M₀ the two horizons merge (r₊ − r₋ ∝ κ ∝ √(M − M₀)). Then e^{2κr*(b)} ∝ κ: κ e^{−2κr*(b)} → 0.212 at b = 20√ϑ. So the logarithm of Eq. (rei) grows as (c/3) ln(1/κ), and its correction terms grow as 1/κ and, through f''(r₊) → 0.281 > 0, as 1/κ². With G = ϑ = c = 1 and b = 20, Eq. (rei) − S_BH is 4.37 at M − M₀ = 10⁻⁶, 92.1 at 10⁻⁸, 8.6 × 10³ at 10⁻¹⁰ and 8.6 × 10⁵ at 10⁻¹². Under [1]'s own Stefan–Boltzmann law (σ = π²/60) near M₀, M − M₀ ≈ 1/(Ct) with C = 6.60 × 10⁻⁵. So κ ∝ t^{−1/2}, and Eq. (rei) − S_BH grows linearly in time. The formula as printed does not give the plateau [1] reports. [1] gives the reason for the plateau as "since the temperature approaches zero in the final stage of evaporation for this case", but a vanishing κ is where the expansion fails. Its island offset grows as 1/κ while r₊ − r₋ shrinks as κ. The expansion needs r₊ − r₋ ≫ cG/(12π r₀), about 0.009√ϑ here, i.e. M − M₀ ≳ 10⁻⁵.
4. **The exact extremum stays finite (computed).** Solving the same stationarity condition without expanding gives S − S_BH = 2.817, 2.879, 2.885 and 2.886 at M − M₀ = 10⁻⁶, 10⁻⁸, 10⁻¹⁰ and 10⁻¹². The limit is the extremal-geometry value 2.886, with the island at a − r₀ = 0.00811 (leading estimate cG/(12π r₀) = 0.00878). So [1]'s qualitative statement survives in its own setup when the extremization is done exactly: late radiation entropy = S_BH of the remnant plus an O(c) constant. What [1]'s Fig. 2 actually plotted cannot be checked. Its supplemental material, which [1] cites for its detailed calculations, is not in the arXiv source.
5. **Printed slips (read and computed).** [1]'s metric function is printed as f(r) = (4M/(r√π)) γ(3/2, r²/4ϑ), without the leading `1 −`. As printed it has no horizon. With 1 − (2M/r)P(3/2, r²/4ϑ), the extremal point is r₀ = 3.0224√ϑ and M₀ = 1.9041√ϑ, matching [1]'s M₀ ≃ 1.9√ϑ. For the commutative hole [1] says the temperature diverges, "which means that the sureface gravity" approaches zero. In fact κ = 2πT → ∞. The term that grows is (c/6)·2κR = (c/6)[(b − r_h)/r_h + ln(b − r_h)]. That is the growing term found for the same construction in `anti-page-needs-short-life`.

So non-commutative geometry's Page-curve row still has no S_R(t) for a four-dimensional flat hole without a bath. Its one calculation inherits the eternal two-sided island setup. When computed exactly, its late plateau is the remnant's S_BH (2πr₀² for both sides, r₀ = 3.02√ϑ) plus a constant, but the closed formula it prints does not show that.

## Read in the source
- [1, Sec. 2]: metric Eq. (nbhm), f(r) as printed above; two horizons merging at M₀ ≃ 1.9√ϑ; Kruskal coordinates U = ∓e^{−κu}, V = ±e^{κv} for the four regions; Ω² = |f| e^{−2κr*}/κ². Evaporation time Eq. (time), with σ = π²/60 "for a single massless field with two degrees of freedom". On the remnant: "The mass of remnant asymptotically approaches the extremal black hole mass".
- [1, Sec. 3.1]: S_c = (c/3) ln d (Eq. sff), the conformal form Eq. (sem), the generalized entropy with 2πa²/G_N for the two islands, its late-time form Eq. (genf), the cosh form, and Eq. (rei): S_R ≃ 2πr_h²/G_N + (c/6) ln[(2r_h/κ³) e^{2κr*(b)}] + (c³G_N² f''(r_h)/(3456π²κ r_h³) + c²G_N/(36π² r_h²)) e^{−2κr*(b)}. For the noncommutative case: "the radiation entropy in the late stage of evaporation perfectly coincides with the Bekenstein-Hawking entropy of the black hole, since the temperature approaches zero in the final stage of evaporation for this case".
- [1, Sec. 3.2]: near-horizon cutoff, S_c = −kc 𝒜/L² (Casini–Huerta), L ≃ √(2/κ)(√(b − r_h) − √(a − r_h)), Eq. (reh): S_R = 2πr_h²/G_N − 4πkc r_h² κ/(b − r_h). Local temperature T/√f in the evaporation time; Page time "greatly delayed (by four orders of magnitude)" for the noncommutative hole.
- Abstract: with the near-horizon cutoff "the existence of islands can lead to the radiation process consistent with the Page curves".

## Computed here
**Method.** S_g(a) = 2πa² + (c/6) ln[4f(a)f(b)κ⁻⁴(cosh κΔ − 1)²], with Δ = ∫_a^b dr/f, is [1]'s cosh form at t_a = t_b. It depends only on Δ, so it needs no tortoise-coordinate convention. Stationarity is dS_g/da = 4πa + (c/6)[f'(a)/f(a) − 2κ sinh(κΔ)/((cosh κΔ − 1) f(a))] = 0. Near the horizon, f(a)e^{2κΔ} → 2κe^{2κR} with R = lim_{a→r₊}[Δ + ln(a − r₊)/(2κ)]. With y = e^{−κΔ} = √(a − r₊) e^{−κR}, the term (2c/3) ln(1 − y) balances 4πr₊(a − r₊). The result is a − r₊ = c²e^{−2κR}/(144π²r₊²), and S − S_BH = (c/6) ln[2f(b)e^{2κR}/κ³] − c²e^{−2κR}/(36π r₊). [1]'s convention r* ≈ ln((r − r_h)/r_h)/(2κ) gives e^{2κR} = r_h e^{2κr*(b)}, so the first term is [1]'s with f(b) → 1, and the second is −π times [1]'s c² term.

**Near-extremal tortoise integral.** For f ≈ A(r − r₊)(r − r₋) near the merging horizons, 2κ = A(r₊ − r₋) and 2κR = ln[(b − r₊)(r₊ − r₋)/(b − r₋)] + O(κ ln κ). So e^{2κR} ∝ r₊ − r₋ ∝ κ, the origin of the divergence in item 3. In the extremal geometry the same S_g becomes 2πa² + (c/6) ln[f(a)f(b)Δ⁴], since κ drops out. With f ≈ A x², dS/da = 0 gives x = c/(12π r₀) at leading order.

The values above were first computed at 50 digits (mpmath, own script) and are reproduced below in double precision.

```check
import math
import numpy as np
# units G = theta = 1; c = 1; cutoff b = 20 (NBH), b = 30 (Schwarzschild test)
def P(x): return math.erf(math.sqrt(x)) - 2*math.sqrt(x/math.pi)*math.exp(-x)   # gamma(3/2,x)/Gamma(3/2)
def f(r, M): return 1 - 2*M/r*P(r*r/4)
def fp(r, M): return 2*M/r**2*P(r*r/4) - 2*M/r*(2/math.sqrt(math.pi))*(r*r/4)**0.5*math.exp(-r*r/4)*(r/2)
def fpp(r, M, h=1e-5): return (fp(r + h, M) - fp(r - h, M))/(2*h)
def bisect(g, lo, hi, n=200):
    glo = g(lo)
    for _ in range(n):
        m = 0.5*(lo + hi); gm = g(m)
        if gm*glo <= 0: hi = m
        else: lo, glo = m, gm
    return 0.5*(lo + hi)
# 1. extremal remnant: f = f' = 0 (f' = 0 fixes r0 independent of M via M(r) = r/(2P))
r0 = bisect(lambda r: fp(r, r/(2*P(r*r/4))), 2.5, 3.5); M0 = r0/(2*P(r0*r0/4))
near(r0, 3.0224371127, rel=1e-8); near(M0, 1.9041190756, rel=1e-8)
# 2. Schwarzschild test of Eq. (rei): exact extremum of S_g(a) at t_a = t_b vs the printed expansion
def Sg(a, fa, fb, k, D, c): return 2*math.pi*a*a + c/6*math.log(4*fa*fb/k**4*(math.cosh(k*D) - 1)**2)
def schw(rh, c, b):
    k = 1/(2*rh); fS = lambda r: 1 - rh/r
    D = lambda a: (b - a) + rh*math.log((b - rh)/(a - rh))
    dS = lambda x: 4*math.pi*(rh + x) + c/6*((rh/(rh + x)**2)/fS(rh + x) - 2*k*math.sinh(k*D(rh + x))/((math.cosh(k*D(rh + x)) - 1)*fS(rh + x)))
    x = math.exp(bisect(lambda y: dS(math.exp(y)), math.log(1e-14), math.log(1e-2)))
    S = Sg(rh + x, fS(rh + x), fS(b), k, D(rh + x), c)
    R = (b - rh) + rh*math.log(b - rh)                      # lim [Delta + ln(a - rh)/(2k)]
    lead = 2*math.pi*rh**2 + c/6*math.log(2*fS(b)*math.exp(2*k*R)/k**3)
    E = math.exp(-2*k*R)*rh                                 # e^{-2 k r*(b)}, convention r* ~ ln((r - rh)/rh)/(2k)
    t4 = c**2/(36*math.pi**2*rh**2)*E                       # printed c^2 term of Eq. (rei), G = 1
    return x, S, lead, t4, R, k
for rh, c, b in [(10.0, 1.0, 30.0), (10.0, 0.3, 30.0), (5.0, 1.0, 30.0)]:
    x, S, lead, t4, R, k = schw(rh, c, b)
    near(x, c**2*math.exp(-2*k*R)/(144*math.pi**2*rh**2), rel=0.15)  # island offset, leading order
    near(S - lead, -math.pi*t4, rel=1e-2)                   # true c^2 term is -pi times the printed one
x, S, lead, t4, R, k = schw(10.0, 1.0, 30.0)
near(S, 630.6969599, rel=1e-9)
# 3. NBH near the remnant
def horizons(M):
    s = math.sqrt(M - M0)
    rp = bisect(lambda r: f(r, M), r0 + 1e-3*s, r0 + 10*s); rm = bisect(lambda r: f(r, M), r0 - 10*s, r0 - 1e-3*s)
    return rp, rm
def tort(M, rp, rm, b, n=40001):
    # R = lim_{a->r+} [int_a^b dr/f + ln(a - r+)/(2k)], integrated in s = ln(r - r+), small-d tail analytic
    k = fp(rp, M)/2; f2 = fpp(rp, M); d1 = 1e-4*(rp - rm)
    s = np.linspace(math.log(d1), math.log(b - rp), n); d = np.exp(s)
    g = np.array([di/f(rp + di, M) - 1/(2*k) for di in d])
    h = s[1] - s[0]; I = h/3*(g[0] + g[-1] + 4*g[1:-1:2].sum() + 2*g[2:-1:2].sum())
    return k, f2, I - f2*d1/(8*k*k) + math.log(b - rp)/(2*k)
def Delta(M, rp, a, b, n=20001):
    s = np.linspace(math.log(a - rp), math.log(b - rp), n); d = np.exp(s)
    g = np.array([di/f(rp + di, M) for di in d]); h = s[1] - s[0]
    return h/3*(g[0] + g[-1] + 4*g[1:-1:2].sum() + 2*g[2:-1:2].sum())
b, c = 20.0, 1.0
rows = {}
for dM in (1e-2, 1e-4, 1e-6, 1e-8):
    M = M0 + dM; rp, rm = horizons(M); k, f2, R = tort(M, rp, rm, b)
    E = math.exp(-2*k*R)*rp                                  # paper's e^{-2 k r*(b)}
    eqrei = c/6*math.log(2*rp/k**3/E) + (c**3*f2/(3456*math.pi**2*k*rp**3) + c**2/(36*math.pi**2*rp**2))*E
    rows[dM] = (k, k*E, eqrei, rp, rm, f2)
near(rows[1e-6][0], 2.71495e-4, rel=1e-4); near(rows[1e-8][0], 2.71652e-5, rel=1e-4)
near(rows[1e-6][1], 0.208027, rel=1e-3); near(rows[1e-8][1], 0.211873, rel=1e-3)   # k e^{-2k r*(b)} -> const
near(rows[1e-6][2], 4.37366, rel=1e-3); near(rows[1e-8][2], 92.119, rel=1e-3)      # Eq. (rei) - S_BH
assert rows[1e-8][2] > 20*rows[1e-6][2]                                             # grows as 1/k^2
near(rows[1e-8][5], 0.2810, rel=2e-3)                                               # f''(r+) > 0
# exact island at dM = 1e-6 and 1e-8: stationary point of S_g in a > r+
def exact(dM):
    M = M0 + dM; rp, rm = horizons(M); k = fp(rp, M)/2; fb = f(b, M)
    def dS(a):
        D = Delta(M, rp, a, b, 4001); fa = f(a, M)
        return 4*math.pi*a + c/6*(fp(a, M)/fa - 2*k*math.sinh(k*D)/((math.cosh(k*D) - 1)*fa))
    a = bisect(dS, rp + 1e-3, rp + 3e-2, 45)
    return a - rp, Sg(a, f(a, M), fb, k, Delta(M, rp, a, b), c) - 2*math.pi*rp**2
x6, S6 = exact(1e-6); x8, S8 = exact(1e-8)
near(x6, 0.00640019, rel=2e-3); near(S6, 2.816818, rel=1e-4)
near(x8, 0.00792252, rel=2e-3); near(S8, 2.878585, rel=1e-4)
# extremal geometry (M = M0): S_g = 2 pi a^2 + (c/6) ln(f(a) f(b) Delta^4), finite
def Dext(a, n=20001):
    s = np.linspace(math.log(a - r0), math.log(b - r0), n); d = np.exp(s)
    g = np.array([di/f(r0 + di, M0) for di in d]); h = s[1] - s[0]
    return h/3*(g[0] + g[-1] + 4*g[1:-1:2].sum() + 2*g[2:-1:2].sum())
dSe = lambda x: 4*math.pi*(r0 + x) + c/6*(fp(r0 + x, M0)/f(r0 + x, M0) - 4/(f(r0 + x, M0)*Dext(r0 + x, 4001)))
xe = bisect(dSe, 1e-3, 3e-2, 45)
Se = 2*math.pi*(r0 + xe)**2 + c/6*math.log(f(r0 + xe, M0)*f(b, M0)*Dext(r0 + xe)**4) - 2*math.pi*r0**2
near(xe, 0.0081136, rel=2e-3); near(Se, 2.8858834, rel=1e-4)
near(xe, c/(12*math.pi*r0), rel=0.1)                                                # leading-order offset
# 4. Stefan-Boltzmann law of the paper near M0: dM/dt = -sigma 4 pi r^2 (k/2pi)^4, k^2 = k1^2 dM
k1 = rows[1e-8][0]/math.sqrt(1e-8); near(k1, 0.27165, rel=1e-3)
C = (math.pi**2/60)*4*math.pi*r0**2*k1**4/(16*math.pi**4)
near(C, 6.598e-5, rel=1e-3)                                    # dM ~ 1/(C t): k ~ t^(-1/2), Eq. (rei) - S_BH ~ t
near(1/(C*1e-8), 1.516e12, rel=1e-3)                           # time to reach dM = 1e-8
```

## What it assumes
- [1]'s setup as read: two-sided eternal geometry, the island rule, the late-time form Eq. (genf), extremization in t_a at t_a = t_b, and adiabatic substitution of M(t).
- Units G = ϑ = 1, c = 1, cutoff b = 20√ϑ for the NBH (b = 30 for the Schwarzschild test), chosen here. [1]'s values are in its supplemental material, which I did not have. The divergence of Eq. (rei) as κ → 0 and the finiteness of the exact extremum do not depend on these choices (argued from the scalings under Computed here). The numbers do.
- f(b) is kept in the exact S_g. [1] drops it, which is consistent with a far cutoff.
- That M − M₀ ≈ 1/(Ct) uses κ² = k₁²(M − M₀), with k₁ = 0.2717 fitted at 10⁻⁸, and r₊ = r₀ in the area factor.

## What it leaves open
- The near-horizon-cutoff result, Eq. (reh), and the four-orders-of-magnitude Page-time delay were not recomputed. Note (argued, not checked) that its L ≃ √(2/κ)(√(b − r_h) − √(a − r_h)) uses f ≈ 2κ(r − r_h), which near the remnant needs b − r_h ≪ r₊ − r₋ → 0.
- The c³f'' term of Eq. (rei) was not tested separately. At the parameters used it is below the precision of the comparison.
- The remnant's information capacity (2πr₀² ≈ 57 in these units for both sides), the objection recorded in the survey cell, is not addressed by [1] or here.
- A non-commutative calculation that does not import the island rule.

## Disclosures
codinhood wrote `islands-paper-beta-two` (db98da5), `anti-page-needs-short-life` (d791dc0) and `lqg-covariant-island-eternal` (f081544), cited above, and edited the survey cell `survey/non-commutative-geometry/bh-unitarity.md` (d09699d, task 4040). The cell itself was added in 10a206f, not by codinhood. The project checker (`scripts/run_checks.py`, `check_quotes.py`) was not run. The check block was run with my own `near` helper, and the quotations were string-searched in the arXiv TeX of [1] with my own script.

## Sources
1. Liu, Xu & Zhang 2025, "Island rules for the noncommutative black hole", arXiv:2505.09157v1 (Phys. Lett. B 866 (2025) 139546). **Opened** (arXiv TeX, whole body; the supplemental material is not in the source).
2. Nicolini, Smailagic & Spallucci 2005, "Noncommutative geometry inspired Schwarzschild black hole", arXiv:gr-qc/0510112. **Not opened** in this run; metric taken from [1] with the `1 −` restored, and r₀, M₀ recomputed (they match the survey cell's 3.0√θ and 1.9√θ).
3. Hashimoto, Iizuka & Matsuo 2020, "Islands in Schwarzschild black holes", arXiv:2004.05863. **Not opened** in this run (opened for `islands-paper-beta-two`).
