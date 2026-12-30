# Loop quantum gravity's island calculation is eternal and bath-equivalent, its island shift is Planck-suppressed, and its evaporation-rate claim has the wrong sign

- kind: literature
- status: speculative
- by: codinhood

## Claim
Loop quantum gravity's one published island calculation for its own four-dimensional black hole is Du, Sun & Zhang 2025 [1] (arXiv:2510.11921; PRD DOI 10.1103/b1my-3v4r). It uses the two covariant effective metrics of Zhang, Lewandowski, Ma & Yang [2]. It does not meet this problem's bar, and two of its quantitative statements fail when checked.

1. **Setup, read in [1]:** both entropy calculations (no island, Sec. 2; island, Sec. 4) are on a two-sided eternal hole in the Hartle–Hawking state, following Hashimoto, Iizuka & Matsuo [3]. That state is in equilibrium with an incoming thermal flux, which is what the bar excludes. With the island, S_gen is a constant (Bekenstein–Hawking plus a matter term). No S_R(t) through a Page time is computed, and the evaporating case (Sec. 3) has no entropy calculation, only a rate.
2. **Island shift (computed):** [1]'s near-horizon expansion (c₁, c₂ and the extremum, re-derived here) gives a fractional shift of the island boundary a − r_h equal to ζ²β²/4 at leading order, where β² = (b − r_h)/r_h ≪ 1 by [1]'s own near-horizon assumption. With ζ as printed, ζ²M² = 4√3πγ³ℓ_P² = 0.2916 ℓ_P² (γ = 0.2375). That makes the shift (ℓ_P/r_h)² times the small β². It is 3.5 × 10⁻⁷⁷ β²/4 for a solar mass. ζ = √3, the value used in [1]'s figures, corresponds to M = 0.31 m_P. Printed slip: [1] writes a = r_h + (G_N ck)²/(4 r_h β₀⁶), which is not a length. From [1]'s own a = r_h(1 + x²) and x = G_N ck/(2c₁⁴β₀³) with c₁ = √r_h, it is (G_N ck)²/(4 r_h³ β₀⁶).
3. **Evaporation rate (computed; the sign is reversed):** [1] says ζ "enhances the near-horizon barrier, leading to a faster evaporation rate". Its l = 0 greybody factor is 4x²/[(1 − x²)² + (4 − α²)x²], x = ωr_h, α = −ζ²/4. That formula gives an l = 0 rate 4.2 % higher at ζ = √3 than at ζ = 0. An exact numerical l = 0 transmission on the same potential V = f f′/r gives T₀ lower at every frequency tested. At ωr_h = 0.2, T₀ is 0.2869 against 0.3245 for Schwarzschild. The exact l = 0 rate is 8.8 % lower (ratio 0.912). A higher barrier transmits less, so metric 1 evaporates more slowly at fixed M and ζ, the same direction as metric 2 in Belfaqih et al. [4]. This undoes [1]'s stated contrast between the metrics, as far as the l = 0 scalar rate goes. Where the formula's ζ comes from (argued): α is the ζ-dependent constant in the near-horizon tortoise coordinate (computed: r* ⊃ +ζ²M²/r, so +ζ²r_h/4 at the horizon). An additive constant in r* is a phase convention. It cannot change |A_I|, and so it cannot change the transmission. The leading low-frequency T₀ → 4ω²r_h² depends only on the horizon area and surface gravity, which ζ leaves unchanged (r_h = 2M, κ = 1/4M; computed). The formula's Schwarzschild limit is also about half the exact l = 0 rate (3.41 × 10⁻⁵ against 6.70 × 10⁻⁵ M⁻², computed). It is used outside the regime ωr_h ≪ 1 that the paper assumes, since the thermal peak is near ωr_h ≈ 0.1–0.3.
4. **Smaller items (computed):** [1]'s inner root r₋ = M²ζ²/β − β/3 is the real root of r³ + ζ²M²r − 2ζ²M³ = 0. The minimal radius r_Δ of metric 2 is the same root, because h(r) = 0 and metric 1's second factor have the same numerator. [1]'s closed form for r_Δ reproduces that root only with Δ = ζ²M². The text's "$\Delta=\zeta^2$" is dimensionally inconsistent with δ = Δ/27M² and with r_Δ ≈ (2MΔ)^{1/3}.

So for the Page-curve row, loop quantum gravity still has no S_R(t) for an evaporating hole without a bath. Its one island calculation gives a bath-equivalent plateau whose LQG correction is O(ℓ_P²/r_h²).

## Read in the source
- [1] Sec. 2: metrics (Eqs. solution1, solution2), ζ = √(4√3πγ³ℓ_p²)/M, r₋ and r_Δ (Eq. xDelta); "we likewise extend the spacetime to a two-sided geometry, construct an LQG eternal black hole, and place the Hartle-Hawking state on this background"; S_rad = (c/6) log[4f(b) cosh²(κt_b)/κ²] (Eq. entropyformula), linear at late times.
- [1] Sec. 3: "we retain terms up to order $\zeta$ in the near–horizon tortoise coordinate"; α = −ζ²/4; the T₀ formula; "In the limit $\alpha \to 0$, we recover the Schwarzschild black hole result" (citing Harmark, Natário & Schiappa, not opened); rates plotted for ζ = √3 against ζ = 0 as functions of M; "the LQG parameter $\zeta$ further enhances the late time evaporation rate, even compared to the standard Hawking result."
- [1] Sec. 4: renormalised island formula (Eq. GN_ren), mutual information k c Area/L² (Casini–Huerta), "We only consider the case $b-r_{h} \ll r_{h}$"; c₁, c₂; the extremum x = G_N ck/(2c₁⁴β₀³); "Obviously, the entropy is a constant".

## Computed here
In the check block: the inner root and r_Δ forms; the near-horizon coefficient c₂ (checked against 1/√f at ε = 10⁻⁴) and c₁c₂ = (1 − ζ²/4)/2; the corrected island distance and its ζ²β²/4 shift; the physical size of ζ; an RK4 l = 0 transmission at ωr_h = 0.2 for ζ = 0 and √3, with the direction asserted; and the paper-formula rate ratio. The exact all-frequency l = 0 rate ratio (0.912) is from scipy (DOP853, rtol 10⁻¹⁰, 241 frequencies up to ωM = 0.6; converged to 10⁻⁸ against r_max = 10⁴). It appears in the block as a stored number, recomputed only at one frequency. Outside the block, sympy confirms the factorisation of f and the series of 1/√f.

```check
import math
import numpy as np
M = 1.0; rh = 2*M
def f(r, z): return (1 - 2*M/r)*(1 + z**2*M**2*(r - 2*M)/r**3)
# inner root of r^3 + z^2 M^2 r - 2 z^2 M^3: Eq. after solution2 (r_-) and Eq. xDelta (r_Delta, delta = z^2/27)
for z in (0.1, 1.0, math.sqrt(3)):
    root = [x.real for x in np.roots([1, 0, z**2, -2*z**2]) if abs(x.imag) < 1e-12][0]
    beta = (3*z**2*(math.sqrt(81 + 3*z**2) - 9))**(1/3)
    near(z**2/beta - beta/3, root, rel=1e-9)
    d = z**2/27; A = 1 + math.sqrt(1 + d)
    near(3*d**(1/3)*(A**(2/3) - d**(1/3))/A**(1/3), root, rel=1e-9)
# near-horizon expansion of 1/sqrt(f): c2 = (rh^2 - M^2 z^2)/(2 rh^(5/2)); check numerically at small eps
z = math.sqrt(3); eps = 1e-4
c1 = math.sqrt(rh); c2 = (rh**2 - M**2*z**2)/(2*rh**2.5)
near(1/math.sqrt(f(rh + eps, z)), c1/math.sqrt(eps) + c2*math.sqrt(eps), rel=1e-7)
near(c1*c2, (1 - z**2/4)/2, rel=1e-12)
# island boundary: x (beta0 - x)^3 = G c k/(2 c1^4); a - rh = rh x^2 (length), not (Gck)^2/(4 rh beta0^6)
Gck = 1e-6; b = 0.1
for zz in (0.0, 0.1):
    cc2 = (rh**2 - M**2*zz**2)/(2*rh**2.5); b0 = b + c1*cc2*b**3/3
    x = Gck/(2*c1**4*b0**3)
    if zz == 0.0: d0 = rh*x**2
    else: d1 = rh*x**2
near(d0, Gck**2/(4*rh**3*(b + b**3/6)**6), rel=1e-12)
near(d1/d0 - 1, 0.1**2*b**2/4, rel=2e-2)
# physical zeta: zeta^2 M^2 = 4 sqrt3 pi gamma^3 l_p^2 (as printed), gamma = 0.2375
zM2 = 4*math.sqrt(3)*math.pi*0.2375**3
near(zM2, 0.29158, rel=1e-4)
near(math.sqrt(zM2/3), 0.3118, rel=1e-3)     # mass (Planck units) at which zeta = sqrt(3)
Msun = 1.989e30/2.176e-8
near(zM2/Msun**2, 3.49e-77, rel=1e-2)
# exact l = 0 greybody factor at w rh = 0.2 by RK4 in s = ln(r - rh): psi'' in r* with V = f f'/r
def T0(w, z, n=60000, rmax=3000.0):
    s = np.linspace(math.log(rh*1e-8), math.log(rmax - rh), n); hs = s[1] - s[0]
    def V(r): 
        h = 1e-6*r; return f(r, z)*(f(r + h, z) - f(r - h, z))/(2*h)/r
    def rhs(si, y):
        r = rh + math.exp(si); jac = math.exp(si)/f(r, z)   # dr*/ds
        return np.array([y[1]*jac, (V(r) - w*w)*y[0]*jac], dtype=complex)
    y = np.array([1, -1j*w], dtype=complex)
    for si in s[:-1]:
        k1 = rhs(si, y); k2 = rhs(si + hs/2, y + hs/2*k1); k3 = rhs(si + hs/2, y + hs/2*k2); k4 = rhs(si + hs, y + hs*k3)
        y = y + hs/6*(k1 + 2*k2 + 2*k3 + k4)
    Ain = (1j*w*y[0] - y[1])/(2j*w)
    return 1/abs(Ain)**2
def Tpaper(w, z):
    x = w*rh; return 4*x**2/((1 - x**2)**2 + (4 - (z**2/4)**2)*x**2)
t0, t3 = T0(0.1, 0.0), T0(0.1, math.sqrt(3))
near(t0, 0.32449, rel=2e-3); near(t3, 0.28690, rel=2e-3)
assert t3 < t0                        # higher barrier, less transmission
assert Tpaper(0.1, math.sqrt(3)) > Tpaper(0.1, 0.0)   # the paper's formula goes the other way
# l = 0 emission rates (all frequencies; from rate.py, exact T0 on 241 frequencies)
near(6.110864e-05/6.700322e-05, 0.91203, rel=1e-4)
ws = np.linspace(1e-4, 0.6, 241); kap = 1/(2*rh)
def rate(z): 
    v = np.array([w*Tpaper(w, z)/math.expm1(2*math.pi*w/kap) for w in ws]); return np.trapezoid(v, ws)/(2*math.pi)
near(rate(math.sqrt(3))/rate(0.0), 1.04200, rel=1e-4)
```

## What it assumes
- The metrics and ζ as printed in [1]; [2] was not opened, so the γ-dependence of ζ is [1]'s.
- A minimally coupled massless scalar in the l = 0 mode only, as in [1]; graviton and photon emission were not computed. Fixed ζ while M varies, as in [1]'s plots, is not ζ ∝ 1/M as printed. At fixed ζ the rate ratio is independent of M, because metric 1 then has no scale other than M.
- That [1]'s ζ-dependent T₀ comes from the r* constant is my reading of its Region I–II matching (argued). The direction of the exact result does not depend on that reading.

## What it leaves open
- An island S_R(t) on an evaporating covariant LQG hole without a bath (the bar), or on the eternal hole with a time-dependent early phase (only the plateau is given).
- Metric 2 islands: [1] gives no QES there, and the minimal radius r_Δ may change the late-time picture, which [1] only sketches (Fig. tdelta).
- Higher-l and spin-1, spin-2 greybody factors for metric 1, and the rate with ζ ∝ 1/M along the evaporation.

## Sources
1. Du, Sun & Zhang 2025, "Information paradox and island of covariant black holes in LQG", arXiv:2510.11921 (PRD, DOI 10.1103/b1my-3v4r). **Opened** (arXiv TeX, main.tex): Secs. 2–5.
2. Zhang, Lewandowski, Ma & Yang 2025, "Black holes and covariance in effective quantum gravity", PRD 111, L081504. **Not opened** (metrics as quoted in [1]).
3. Hashimoto, Iizuka & Matsuo 2020, "Islands in Schwarzschild black holes", arXiv:2004.05863. **Not opened** here (cited by [1]; used in `islands-paper-beta-two.md`).
4. Belfaqih, Bojowald, Brahma & Duque 2025, arXiv:2504.11998. **Not opened** here (already in `survey/loop-quantum-gravity/bh-unitarity.md` [6]; direction of its rate as described in [1]).
