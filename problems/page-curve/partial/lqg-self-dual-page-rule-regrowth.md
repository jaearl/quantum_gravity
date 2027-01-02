# Loop quantum gravity: Page's rule on the self-dual hole turns over, bottoms out at A_min/4 and then grows without bound

- kind: special-case
- status: speculative
- by: codinhood

## Claim
This file puts loop quantum gravity's self-dual ("loop") black hole of Modesto & Prémont-Schwarz [1] through Page's rule, S_R = min(S̃_rad, S_BH), the same way `page-2013-target-curve` treats Schwarzschild and `horava-ks-remnant-target-curve` treats the Hořava hole. It is a target, not a derivation. It is asymptotically flat and evaporates for ever, and it is not the two-sided covariant-metric hole of `lqg-covariant-island-eternal`. Units: G = c = ħ = 1, polymeric parameter δ_b → 0 (so 𝒫 = 0 and m is the ADM mass), lengths in units of √a₀ with a₀ = A_min/(8π), and x₀ = m₀²/a₀.

1. **The two entropy conventions part at the same point, m = √a₀/2.** [1] gives two candidates. With S_BH = A/4 = 4πm² + πa₀²/(4m²) (horizon area, [1] Eq. area), the entropy has a minimum A_min/4 = 2πa₀ at m = √a₀/2. It then grows as πa₀²/(4m²) as m → 0. With the first-law entropy S = ∫dm/T = 4πm² − πa₀²/(4m²) + const ([1] Eq. entropym), the entropy passes through zero at the same mass ([1]: "where $S$ is positive for $m>\sqrt{a_0}/2$, and negative otherwise", taking const = 0). Below that mass Page's rule has no meaning in this convention.
2. **The turn-over is Page's.** Take a constant β = 1.4847 and S̃_rad = β∫dm/T. In the first-law convention the peak is exactly β/(β + 1) = 0.59754 of S_BH(0) for any x₀. With A/4 it is 0.59804 at x₀ = 10 and 0.59754 (to five digits) at x₀ ≥ 100. Normalising the rate to Page's (P = K A T⁴ with K = 256π³/(3γ), so P = 1/(3γm²) on Schwarzschild), the Page time is 0.53995 γm₀³ (A/4) and 0.53897 γm₀³ (first law) at x₀ = 10. Both are 0.5381 by x₀ = 100. The corrections fall as 1/x₀², not 1/x₀ as for the Hořava hole, because a₀ enters T and A only through a₀²/m⁴.
3. **With A/4 the curve has no end. After a minimum of A_min/4 it grows again for ever.** For m < m_P we have S̃_rad − A/4 increasing as m falls, because β > 1. So S_R = A/4 for the rest of the evolution. It falls to 2πa₀ (about 1/(2x₀) of S_BH(0)) at t ≈ γm₀³ (1.0344 γm₀³ at x₀ = 10, 1.0012 at 100). It then rises as πa₀²/(4m²). The hole cools as T ≈ 2m³/(πa₀²), so dm/dt ≈ −16K m¹⁰/(π³a₀⁶) and m⁹ t → γa₀⁶/12288. So S_R ≈ (π/4)(12288 t/γ)^{2/9} (a₀ = 1) grows as t^{2/9} without bound. It is back at its initial value 4πm₀² when m = a₀/(4m₀), a time (64/3) γm₀⁹/a₀³ after the minimum. Under the rule, the late radiation is entangled with an interior whose horizon area grows without limit, behind a mass that goes to zero. This is the self-dual hole's "dual" region, the large sphere r → a₀/r inside a Planck-scale throat.
4. **The paper's evaporation formulas check out.** Integrating [1]'s Stefan-law luminosity, Eq. lumini, term by term reproduces all four ratios n₁/n₅, …, n₄/n₅ of Eq. v(m). The small-m inversion m ≈ (A_min⁶/αv)^{1/9} (after Eq. v(m)2) drops a factor (1/(9·4194304π³))^{1/9} = 0.0983, so it holds as a scaling only. The TeX source (v14) uses σ(δ_b) in Eqs. Temperatura, entropym and lumini but does not define it. It states only that σ√Ω → 1 as δ_b → 0. This file works in that limit.

For an astrophysical hole (x₀ ~ 10⁷⁶ for a solar mass at a₀ ≈ 0.2ℓ_P²) the target is Page's curve to about 10⁻¹⁵². The self-dual hole changes only what happens after t ≈ γm₀³. In the first-law convention the curve ends at zero, at a finite time, on a Planck-mass object that never finishes evaporating. With A/4 the curve re-rises without bound. Neither shows which states carry the information. The first is the remnant problem: an object of entropy ≤ 0 purifying radiation of coarse entropy ~β·4πm₀². The second asks the throat's interior to hold unbounded entanglement.

## Read in the source
- [1] Sec. 1, Eq. metricabella: the metric with g_tt = −(r − r₊)(r − r₋)(r + r⋆)²/(r⁴ + a₀²), r₊ = 2m, r₋ = 2m𝒫², r⋆ = 2m𝒫, H = r² + a₀²/r², a₀ = A_min/(8π).
- [1] Sec. 3.1 (Thermodynamics), Eq. Temperatura: T = 128πσ√Ω m³/(1024π²m⁴ + A_min²). [1] says T "tends to zero and does not diverge for $m\rightarrow 0$". The maximum is at m* = 3^{1/4}√A_min/√(32π).
- [1] Eq. entropym: S = (1024π²m⁴ − A_min²)/(256πm²σ√Ω) + const, from S_BH = ∫dm/T. Eq. area: A = 16πm² + A_min²/(64πm²). Eq. entropyarea: S = ±√(A² − A_min²)/(4σ√Ω). The area is smallest, A = A_min, at m = √(A_min/32π).
- [1] Evaporation paragraph: luminosity 𝓛 = αA T⁴ (α = π²/60), Eq. lumini, the integrated Eq. v(m) with n₁ … n₅, and "we see the mass evaporate in an infinite time".
- Page 2013 through `page-2013-target-curve`: β = 1.4847, γ = 8895, Page time 0.53810 of the lifetime, peak 0.59754 S₀. Not reopened.

## Computed here
Derived by hand and checked in the block (a₀ = 1):
- At δ_b = 0, f = g = r³(r − 2m)/(r⁴ + a₀²), so T = f′(2m)/(4π) = 2m³/(π(16m⁴ + a₀²)). This is Eq. Temperatura with A_min = 8πa₀ and σ√Ω = 1. The maximum is at 16m⁴ = 3a₀², which is [1]'s m*. dm/T integrates to 4πm² − πa₀²/(4m²).
- Eq. area with A_min = 8πa₀ gives A/4 = 4πm² + πa₀²/(4m²), with its minimum 2πa₀ at m = √a₀/2, where the first-law S vanishes.
- After the Page crossing, d(S̃_rad − A/4)/dm = −8π(β + 1)m − (β − 1)π a₀²/(2m³) < 0, so there is no second crossing.
- Late times: P → K(πa₀²/m²)(2m³/(πa₀²))⁴ = 16Km¹⁰/(π³a₀⁶), so m⁻⁹ = 144K t/(π³a₀⁶) and m⁹t = γa₀⁶/12288 (since 144K = 12288π³/γ). The time from m = √a₀/2 to m = a₀/(4m₀) is 4⁹γm₀⁹/(12288a₀³) = (64/3)γm₀⁹/a₀³ at leading order.
- Eq. v(m): ∫D³/(4194304π³α m¹⁰)dm with D = A_min² + 1024π²m⁴ gives the coefficients 1/9, 3072/5, 3·1024² and 1024³/3 over 4194304. These equal n₁/n₅ … n₄/n₅.

| x₀ = m₀²/a₀ | m_P/m₀ (A/4) | S_P/S_BH(0) (A/4) | t_P/γm₀³ (A/4) | S_min/S_BH(0) (A/4) | t_min/γm₀³ | m_P/m₀ (first law) | t_P/γm₀³ (first law) |
|---|---|---|---|---|---|---|---|
| 10 | 0.77290 | 0.59804 | 0.53995 | 0.049969 | 1.03443 | 0.77344 | 0.53897 |
| 100 | 0.77300 | 0.59754 | 0.53812 | 0.0050000 | 1.00121 | 0.77301 | 0.53811 |
| 10⁴ | 0.77301 | 0.59754 | 0.53810 | 5.0000 × 10⁻⁵ | 1.00000 | 0.77301 | 0.53810 |
| Schwarzschild (Page) | 0.77301 | 0.59754 | 0.53810 | 0 | 1 | 0.77301 | 0.53810 |

t_min is the time at which A/4 reaches A_min/4. In the first-law convention, it is also when S_R reaches zero.

Argued, not derived: that Page's rule applies with either entropy as the hole's fine-grained capacity, and that P = K A T⁴ with constant β holds down to T → 0. Low-frequency grey-body suppression would make the late decay slower than m^{−9} ∝ t, which leaves the unbounded growth in item 3 qualitatively in place.

```check
import math
import numpy as np
pi = math.pi
beta, gamma = 1.4847, 8895.0
K = 256*pi**3/(3*gamma)
T = lambda m: 2*m**3/(pi*(16*m**4 + 1))          # a0 = 1, delta_b = 0
A = lambda m: 16*pi*m*m + pi/(m*m)
SA = lambda m: A(m)/4
S1 = lambda m: 4*pi*m*m - pi/(4*m*m)
P = lambda m: K*A(m)*T(m)**4
def bisect(g, a, b):
    ga = g(a)
    for _ in range(200):
        c = 0.5*(a + b); gc = g(c)
        if (gc > 0) == (ga > 0): a, ga = c, gc
        else: b = c
    return 0.5*(a + b)
def tint(a, b, n=20000):                          # time to go from m = b down to m = a
    s = np.linspace(math.log(a), math.log(b), n + 1); m = np.exp(s); y = m/P(m); h = s[1] - s[0]
    return h/3*(y[0] + y[-1] + 4*y[1:-1:2].sum() + 2*y[2:-1:2].sum())
h = 1e-6
# temperature from the metric at delta_b = 0, and Eq. Temperatura with A_min = 8 pi a0
f = lambda r, m: r**3*(r - 2*m)/(r**4 + 1)
for m in [0.3, 0.9, 4.0]:
    assert near((f(2*m + h, m) - f(2*m - h, m))/(2*h)/(4*pi), T(m), rel=1e-6)
    Amin = 8*pi
    assert near(128*pi*m**3/(1024*pi**2*m**4 + Amin**2), T(m), rel=1e-12)
    assert near(16*pi*m*m + Amin**2/(64*pi*m*m), A(m), rel=1e-12)                 # Eq. area
    assert near((1024*pi**2*m**4 - Amin**2)/(256*pi*m*m), S1(m), rel=1e-12)       # Eq. entropym, const = 0
    assert near((S1(m + h) - S1(m - h))/(2*h), 1/T(m), rel=1e-6)
    assert near(math.sqrt(A(m)**2 - Amin**2)/4, abs(S1(m)), rel=1e-9)             # Eq. entropyarea
ms = 3**0.25/2
assert near(ms, 3**0.25*math.sqrt(8*pi)/math.sqrt(32*pi), rel=1e-12)
assert abs((T(ms + h) - T(ms - h))/(2*h)) < 1e-8
# both conventions single out m = sqrt(a0)/2
assert abs(S1(0.5)) < 1e-12 and near(SA(0.5), 2*pi, rel=1e-12)
assert abs((SA(0.5 + h) - SA(0.5 - h))/(2*h)) < 1e-6
# normalisation to Page's rate on Schwarzschild
mm = 7.0
assert near(K*16*pi*mm**2*(1/(8*pi*mm))**4, 1/(3*gamma*mm*mm), rel=1e-12)
# table
rows = {10.0: (0.77290, 0.59804, 0.53995, 0.049969, 1.03443, 0.77344, 0.53897),
        100.0: (0.77300, 0.59754, 0.53812, 0.0050000, 1.00121, 0.77301, 0.53811),
        1e4: (0.77301, 0.59754, 0.53810, 5.0000e-5, 1.00000, 0.77301, 0.53810)}
for x0, w in rows.items():
    m0 = math.sqrt(x0)
    ma = bisect(lambda m: beta*(S1(m0) - S1(m)) - SA(m), 0.5, m0)
    mb = bisect(lambda m: beta*(S1(m0) - S1(m)) - S1(m), 0.5 + 1e-9, m0)
    assert near(ma/m0, w[0], rel=2e-5) and near(SA(ma)/SA(m0), w[1], rel=2e-5)
    assert near(tint(ma, m0)/(gamma*m0**3), w[2], rel=1e-4)
    assert near(SA(0.5)/SA(m0), w[3], rel=1e-4) and near(tint(0.5, m0)/(gamma*m0**3), w[4], rel=1e-4)
    assert near(mb/m0, w[5], rel=2e-5) and near(tint(mb, m0)/(gamma*m0**3), w[6], rel=1e-4)
    assert near(S1(mb)/S1(m0), beta/(beta + 1), rel=1e-9)                     # exact, first-law convention
    # no second crossing: radiation minus A/4 grows as m falls below m_P
    for m in np.geomspace(1e-3, ma*0.999, 50):
        assert beta*(S1(m0) - S1(m)) > SA(m)
assert near(beta/(beta + 1), 0.59754, rel=1e-5)
# late-time law m^9 t -> gamma/12288, and the regrowth time (64/3) gamma m0^9
assert near(144*K, 12288*pi**3/gamma, rel=1e-12)
for d in [1e-2, 1e-3]:
    assert near(tint(d, 0.5, 40000)*d**9, gamma/12288, rel=2e-3)
for x0 in [100.0, 1e4]:
    m0 = math.sqrt(x0)
    mr = bisect(lambda m: SA(m) - SA(m0), 1e-7, 0.5)
    assert near(mr, 1/(4*m0), rel=1e-3)
    assert near(tint(mr, 0.5, 40000)/(gamma*m0**9), 64/3, rel=1e-3)
assert near(4**9/12288, 64/3, rel=1e-12)
# Eq. v(m): n1..n5 against the term-by-term integral of Eq. lumini
N = 4194304
n1, n2, n3, n4, n5 = 5, 27648, 141557760, 16106127360, 188743680
assert near(n1/n5, 1/(9*N), rel=1e-12) and near(n2/n5, 3072/(5*N), rel=1e-12)
assert near(n3/n5, 3*1024**2/N, rel=1e-12) and near(n4/n5, 1024**3/(3*N), rel=1e-12)
assert near(128**4*pi**4/(64*pi), N*pi**3, rel=1e-12)                       # (128 pi)^4/(64 pi) = 4194304 pi^3
assert near((1/(9*N*pi**3))**(1/9), 0.0983, rel=1e-3)
```

## What it assumes
1. The self-dual metric of [1] at δ_b → 0, used as a fixed geometry for Hawking emission, with m(t) slowly varying (the paper's own Vaidya-type step). For δ_b ≠ 0 the ADM mass is m(1 + 𝒫)², and σ(δ_b) is not defined in the source. Neither is used here.
2. Page's rule with S_BH equal to A/4 or to the first-law entropy (const = 0). [1] gives both and does not choose.
3. Constant β = 1.4847 and P = K A T⁴ normalised to Page's γ. These are Schwarzschild inputs. The x₀ = 10 shifts depend on them. The minimum at √a₀/2, the zero of the first-law entropy, the unbounded A/4 growth and the infinite lifetime do not.
4. No other species, no charge, no rotation, and a₀ fixed during the evolution.

## What it leaves open
- Grey-body factors on the self-dual metric for photons and gravitons. Below m ~ √a₀ the horizon area is large while T is small, so these differ from Schwarzschild's.
- Which entropy is the fine-grained capacity. The A/4 reading makes the hole a store with no bound. The first-law reading ends the curve at zero on a Planck-mass object that still radiates, with negative entropy below m = √a₀/2.
- Whether an island or replica-wormhole calculation on this metric reproduces either branch. None was found (one web search, below). `lqg-covariant-island-eternal` covers a different LQG hole, eternal and two-sided.
- Alesci & Modesto's particle-creation calculation [2], which argues the process is unitary. It was not opened.

## Sources
1. L. Modesto & I. Prémont-Schwarz 2009, "Self-dual black holes in LQG: theory and phenomenology", arXiv:0905.3170 (PRD 80, 064041). **Opened** (TeX source, v14): Sec. 1 Eq. metricabella; Sec. 3.1 Temperature, Entropy and Evaporation paragraphs (Eqs. Temperatura, entropym, area, entropyarea, lumini, v(m), v(m)2).
2. E. Alesci & L. Modesto 2011, "Particle creation by loop black holes", arXiv:1101.5792. **Not opened** (search result snippet only).
3. D. N. Page 2013, arXiv:1301.4995, via `page-2013-target-curve`. **Not reopened.**
4. S. Hossenfelder, L. Modesto & I. Prémont-Schwarz 2012, arXiv:1202.0412, cited in `survey/loop-quantum-gravity/hawking-temperature.md` for T → 0 at small mass. **Not opened** here.
