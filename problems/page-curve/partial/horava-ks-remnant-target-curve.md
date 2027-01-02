# Hořava–Lifshitz gravity: Page's rule on the Kehagias–Sfetsos hole turns over and ends on a cold remnant

- kind: special-case
- status: speculative
- by: codinhood

## Claim
Hořava–Lifshitz gravity has no S_R(t) for any black hole (`survey/horava-lifshitz/bh-unitarity.md`: not-addressed). Its one asymptotically flat, Schwarzschild-like hole is the Kehagias–Sfetsos (KS) solution (λ = 1, coupling ω of dimension 2). This file puts that hole through Page's rule, S_R = min(S̃_rad, S_BH), as `page-2013-target-curve` and `spinning-hole-target-curve` do for Schwarzschild and Kerr. It is a target, not a derivation. Units are G = c = ħ = 1 and x₀ = ωm₀², with m₀ the initial mass.

1. **The end state is a zero-temperature remnant, reached only after infinite time.** T vanishes at the degenerate horizon r_e = m_e = 1/√(2ω). Close to it, T ≈ (ω/3π)(r₊ − r_e) and m − m_e ≈ (√(2ω)/2)(r₊ − r_e)². Suppose the emitted power goes as P ∝ Tⁿ with n ≥ 2 (Stefan–Boltzmann gives n = 4, and low-frequency grey-body factors make n larger). Then m → m_e only as t → ∞. With n = 4, normalised to Page's large-hole rate, m − m_e ≈ (243/1024) γ/(ωt) = 2111/(ωt). So the hole has no finite lifetime, and the Schwarzschild target's fraction of the lifetime does not exist for this hole.
2. **Under Page's rule the curve turns over and ends at the remnant's entropy, not at zero.** With S_BH = A/4 the end value is π/(2ω). That is 1/(8x₀) of the initial entropy at large x₀. With Myung's first-law entropy S = A/4 + (π/ω) ln(A/4), it is (π/ω)(½ + ln(π/(2ω))). This is negative for ω > (π/2)e^{1/2} = 2.590 ℓ_P⁻², where the rule makes no sense, and its additive constant is fixed by no principle (Myung chooses S₀ = (π/ω) ln π; Castillo & Larrañaga, arXiv:0906.4380, S₀ = 0; Eune, Gwak & Kim, arXiv:1209.4698, the value that makes the entropy vanish at the minimum mass, so that the curve ends at zero for every ω). So the endpoint of the Hořava target curve depends on the same mass/entropy convention that `log-correction/partial/horava-logarithm-is-a-mass-choice` found for the logarithm.
3. **The turn-over itself is Page's to O(1/x₀), and the convention fixes which numbers move.** Take a constant entropy-to-energy ratio β = 1.4847 (Page's photons and gravitons) and the radiation's coarse entropy S̃_rad = β∫dm/T.
   - With Myung's entropy (the first law exact), the peak is exactly β/(β+1) = 0.5975 of S_BH(0), for any x₀, any emission rate and any ω.
   - With A/4, the peak is β/(β+1) + β ln((β+1)/β)/(4(β+1)x₀) = 0.5975 + 0.0769/x₀ to first order: 0.6052 at x₀ = 10, 0.5983 at 100.
   - In both conventions the Page time t_P, in units of γm₀³ (γ = 8895), is longer than Page's 0.5381. For the n = 4 rate: 0.6074 (A/4) and 0.6671 (Myung, ω = 1 ℓ_P⁻²) at x₀ = 10; 0.5446 and 0.5524 at 100.
   
   The finite-x₀ shifts are not a prediction. β and the grey-body factors also change at O(1/x₀), because r₊T = (1/4π)(1 − 3/(2(ωr₊² + 1))), and that is not included. The large-x₀ limit and the exact β/(β+1) peak in the first-law convention are robust.

For any ω at which an astrophysical hole has x₀ ≫ 1, the KS target is Page's curve until the hole is within a few times m_e of the end. After that it tails off at an entropy π/(2ω), or a convention-dependent value, instead of falling to zero. It does not show which states carry the information. A remnant with π/(2ω) of entropy is asked to purify radiation whose coarse entropy is of order β·4πm₀².

A side finding: Myung (arXiv:0905.0957, Sec. 2) prints the temperature maximum as x_m = √(5√33)/(2√ω) = 2.680/√ω. dT/dr₊ = 0 gives 2ω²r₊⁴ − 5ωr₊² − 1 = 0, so x_m = √(5 + √33)/(2√ω) = 1.639/√ω. That is the r_m = 1.64 in his own Fig. 3 caption (ω = 1), so 5√33 is a misprint for 5 + √33.

## Read in the sources
- Kehagias & Sfetsos 2009 [1], Sec. 3: Eq. 3.5, f = 1 + ωr² − √(r(ω²r³ + 4ωM)) for λ = 1 and asymptotically flat space. Horizons r± = M(1 ± √(1 − 1/(2ωM²))). The inequality ωM² ≥ ½ keeps the singularity from being naked, and "When it is saturated the two horizons coincide." Also: "The conventional GR arises when $\om M^2\gg 1$".
- Myung 2009 [2], Sec. 2: the mass function m(r₊) = (1 + 2ωr₊²)/(4ωr₊) and T = (2ωr₊² − 1)/(8π(ωr₊³ + r₊)). "We confirm that $T=0$ for the extremal black hole at $r_e=1/\sqrt{2\omega}$". The heat capacity C. The x_m formula, and Fig. 3's r_e = 0.71, r_m = 1.64 at ω = 1.
- Myung 2009b [3], Sec. 3: f''(r_e) = 4ω/3; the first law dM = TdS gives S = π[r₊² + (1/ω) ln r₊²] + S₀; with S₀ = (π/ω) ln π, S = A/4 + (π/ω) ln(A/4).
- Page 2013 [4], through `page-2013-target-curve`: S_R = min(S̃_rad, S̃_BH), β = 1.4847, γ = 8895, Page time 0.53810 of the lifetime and peak 0.59754 S₀. Not reopened here.

## Computed here
Derived (by hand, then checked numerically in the block below), in units ω = 1 (r → r√ω, m → m√ω, S → Sω, t → t√ω):
- At r_e = 1/√2: T′(r_e) = 1/(3π), matching f''(r_e)/(4π) with Myung's f'' = 4/3. dm/dr₊ = (2r₊² − 1)/(4r₊²), with derivative √2 at r_e, so m − m_e ≈ (√2/2)(r₊ − r_e)².
- Myung's C equals dm/dT, and its pole is at 2r₊⁴ − 5r₊² − 1 = 0, r₊ = 1.6389 (his printed form gives 2.6797).
- Rate model (called n = 4 below): P = K r₊²T⁴, with K = 1024π⁴/(3γ) chosen so that P = 1/(3γm²) on Schwarzschild (Page's t_decay = γm₀³). With it, dr₊/dt = −P/(dm/dr₊). Close to r_e: t (r₊ − r_e)² → √2(3π)⁴/K = (243√2/1024)γ = 2985.2, which gives m − m_e = (243/1024)γ/t. The integration gives t·(r₊ − r_e)² = 2995.5 and 2986.1 at r₊ − r_e = 10⁻³ and 10⁻⁴ (from x₀ = 10).
- For general n, d(m − m_e)/dt ∝ −(m − m_e)^{n/2}. The time to reach m_e is finite only if n < 2.
- Clausius integral: ∫dm/T from r₊ to r₀ = π(r₀² − r₊²) + π ln(r₀²/r₊²). The Page crossing solves β·(that) = S_BH(r₊).

| x₀ = ωm₀² | m_P/m₀ (A/4) | S_P/S_BH(0) (A/4) | end S/S_BH(0) (A/4) | t_P/γm₀³ (A/4) | m_P/m₀ (Myung, ω = 1) | t_P/γm₀³ (Myung, ω = 1) |
|---|---|---|---|---|---|---|
| 10 | 0.78439 | 0.60523 | 0.012823 | 0.60744 | 0.75749 | 0.66706 |
| 100 | 0.77415 | 0.59831 | 0.0012531 | 0.54460 | 0.76986 | 0.55244 |
| 10⁴ | 0.77302 | 0.59754 | 1.2500 × 10⁻⁵ | 0.53817 | 0.77294 | 0.53830 |
| Schwarzschild (Page) | 0.77301 | 0.59754 | 0 | 0.53810 | 0.77301 | 0.53810 |

In Myung's convention, S_P/S_BH(0) = 0.59754 in every row (exact). The first-order A/4 formula 0.59754 + 0.0769/x₀ gives 0.60523 and 0.59831, which agree with the table.

Argued (not derived): that P ∝ Tⁿ with n ≥ 4 as T → 0 at fixed r₊, from the low-frequency suppression of grey-body factors. That Page's rule applies with S_BH as the hole's fine-grained capacity, in either convention.

```check
import math
import numpy as np
pi = math.pi
beta, gamma = 1.4847, 8895.0
K = 1024*pi**4/(3*gamma)
re = 1/math.sqrt(2)
def m(r): return (1 + 2*r*r)/(4*r)
def T(r): return (2*r*r - 1)/(8*pi*r*(r*r + 1))
def dmdr(r): return (2*r*r - 1)/(4*r*r)
def f(r, M): return 1 + r*r - math.sqrt(r*(r**3 + 4*M))
def rplus(M): return M*(1 + math.sqrt(1 - 1/(2*M*M)))
def clau(r, r0): return pi*(r0*r0 - r*r) + pi*math.log(r0*r0/(r*r))
def bisect(g, a, b):
    ga = g(a)
    for _ in range(200):
        c = 0.5*(a + b); gc = g(c)
        if (gc > 0) == (ga > 0): a, ga = c, gc
        else: b = c
    return 0.5*(a + b)
def simpson(F, a, b, n=4000):
    x = np.linspace(a, b, n + 1); y = np.array([F(v) for v in x]); h = (b - a)/n
    return h/3*(y[0] + y[-1] + 4*y[1:-1:2].sum() + 2*y[2:-1:2].sum())
P = lambda r: K*r*r*T(r)**4
# KS horizon, Myung's T, extremal point
for M in [0.9, 3.0, 30.0]:
    r = rplus(M); h = 1e-6
    assert abs(f(r, M)) < 1e-9 and near(m(r), M, rel=1e-12)
    assert near((f(r + h, M) - f(r - h, M))/(2*h)/(4*pi), T(r), rel=1e-5)
assert abs(T(re)) < 1e-15 and near(m(re), re, rel=1e-12)
h = 1e-6
assert near((T(re + h) - T(re - h))/(2*h), 1/(3*pi), rel=1e-8)          # T'(re) = f''/4pi, f'' = 4/3
assert near((dmdr(re + h) - dmdr(re - h))/(2*h), math.sqrt(2), rel=1e-8)
# Myung's heat capacity and its pole; the printed x_m is a misprint
C = lambda r: -2*pi*(r*r + 1)**2*(2*r*r - 1)/(2*r**4 - 5*r*r - 1)
for r in [0.9, 1.2, 3.0]:
    assert near(dmdr(r)/((T(r + h) - T(r - h))/(2*h)), C(r), rel=1e-6)
rm = math.sqrt(5 + math.sqrt(33))/2
assert near(rm, 1.6389, rel=1e-4) and abs((T(rm + h) - T(rm - h))/(2*h)) < 1e-9
assert near(math.sqrt(5*math.sqrt(33))/2, 2.6797, rel=1e-4)
# normalisation: P = 1/(3 gamma m^2) on Schwarzschild (r = 2m, T = 1/(8 pi m))
mm = 7.0
assert near(K*(2*mm)**2*(1/(8*pi*mm))**4, 1/(3*gamma*mm*mm), rel=1e-12)
# late-time law: t (r - re)^2 -> sqrt2 (3pi)^4 / K = 243 sqrt2 gamma / 1024
Cl = math.sqrt(2)*(3*pi)**4/K
assert near(Cl, 243*math.sqrt(2)*gamma/1024, rel=1e-12) and near(Cl, 2985.2, rel=1e-4)
assert near(243*gamma/1024, 2110.8, rel=1e-4)
r0 = rplus(math.sqrt(10.0))
for d, want in [(1e-3, 2995.5), (1e-4, 2986.1)]:
    u = np.log(r0 - re); l = np.log(d)              # integrate in s = ln(r - re)
    tt = simpson(lambda s: dmdr(re + math.exp(s))/P(re + math.exp(s))*math.exp(s), l, u, 20000)
    assert near(tt*d*d, want, rel=2e-3)
# Page crossing and Page time, two conventions
SA = lambda r: pi*r*r
SM = lambda r: pi*r*r + pi*math.log(pi*r*r)          # Myung, omega = 1
rows = {10.0: (0.78439, 0.60523, 0.012823, 0.60744, 0.75749, 0.66706),
        100.0: (0.77415, 0.59831, 0.0012531, 0.54460, 0.76986, 0.55244),
        1e4: (0.77302, 0.59754, 1.2500e-5, 0.53817, 0.77294, 0.53830)}
for x0, w in rows.items():
    m0 = math.sqrt(x0); r0 = rplus(m0)
    ra = bisect(lambda r: beta*clau(r, r0) - SA(r), re*(1 + 1e-9), r0)
    rb = bisect(lambda r: beta*clau(r, r0) - SM(r), re*(1 + 1e-9), r0)
    ta = simpson(lambda r: dmdr(r)/P(r), ra, r0)/(gamma*m0**3)
    tb = simpson(lambda r: dmdr(r)/P(r), rb, r0)/(gamma*m0**3)
    assert near(m(ra)/m0, w[0], rel=2e-5) and near(SA(ra)/SA(r0), w[1], rel=2e-5)
    assert near(SA(re)/SA(r0), w[2], rel=2e-4) and near(ta, w[3], rel=2e-4)
    assert near(m(rb)/m0, w[4], rel=2e-5) and near(tb, w[5], rel=2e-4)
    assert near(SM(rb)/SM(r0), beta/(beta + 1), rel=1e-9)                 # exact in the first-law convention
    assert near(SA(ra)/SA(r0), beta/(beta + 1) + beta*math.log((beta + 1)/beta)/(4*(beta + 1)*x0), rel=2e-3*max(1, 10/x0))
assert near(beta*math.log((beta + 1)/beta)/(4*(beta + 1)), 0.0769, rel=1e-3)
# Schwarzschild limit (Page)
rr = beta/(beta + 1)
assert near(rr**0.5, 0.77301, rel=1e-5) and near(1 - rr**1.5, 0.53810, rel=1e-4)
# Myung's remnant entropy (general omega): (pi/w)(1/2 + ln(pi/(2w))), zero at w = (pi/2) e^(1/2)
wz = pi/2*math.exp(0.5)
assert near(wz, 2.590, rel=1e-3) and abs(0.5 + math.log(pi/(2*wz))) < 1e-12
```

## What it assumes
1. The KS metric as a geometry for Hawking emission at λ = 1. Hořava's modified dispersion means high-energy modes do not see this Killing horizon as a causal boundary. The temperature f′/4π is an infrared statement and holds only for T well below the Lorentz-violation scale (see `survey/horava-lifshitz/bh-unitarity.md` on the universal horizon).
2. Page's rule with S_BH as the hole's fine-grained entropy, in one of two conventions that the published first-law arguments leave open.
3. A constant β = 1.4847 and P = K r₊²T⁴. Both are Schwarzschild inputs. The finite-x₀ shifts in the table depend on them, and the endpoint and the infinite lifetime do not.
4. No other species, no charge, no rotation, and no change of ω along the evolution.

## What it leaves open
- KS grey-body factors for photons and gravitons. Gravitons in Hořava gravity are not the GR graviton, and with these the O(1/x₀) coefficients would become predictions.
- Whether a remnant with entropy π/(2ω) can hold the purification of the radiation. Its entropy is far below the radiation's coarse entropy, so this is the usual remnant problem, not a resolution of it.
- Any island or replica-wormhole calculation in Hořava gravity. None was found (one web search, below).
- The non-projectable and healthy extensions, where the spherically symmetric solutions differ.

## Sources
1. A. Kehagias & K. Sfetsos 2009, "The black hole and FRW geometries of non-relativistic gravity", arXiv:0905.0477. **Opened** (TeX source): Sec. 3, Eq. 3.5 to the paragraph after the horizon condition.
2. Y. S. Myung 2009, "Thermodynamics of black holes in the deformed Hořava-Lifshitz gravity", arXiv:0905.0957. **Opened** (TeX source): Sec. 2, the mass, temperature, x_m and heat capacity, and the Fig. 1–3 captions.
3. Y. S. Myung 2009, "Entropy of black holes in the deformed Hořava-Lifshitz gravity", arXiv:0908.4132. **Opened** (TeX source): Sec. 3, f''(r_e) and the first-law entropy.
4. D. N. Page 2013, arXiv:1301.4995, via `page-2013-target-curve`. **Not reopened** here.
5. W. Xu & Y. C. Ong 2020, "Black Hole Evaporation in Hořava-Lifshitz Gravity", arXiv:2005.02086: AdS holes in d = 4, 5 approaching a zero-temperature effective remnant. **Abstract only** (search result). This is the AdS counterpart of item 1 of the claim.
6. D. Blas, O. Pujolàs & S. Sibiryakov 2010, arXiv:1007.3503: problems of the projectable theory's scalar sector. **Not opened** (search result).
