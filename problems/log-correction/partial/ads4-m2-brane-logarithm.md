# M-theory's AdS₄ black-hole logarithm is a topological zero-mode number, so it cannot test the Schwarzschild coefficient

- kind: dead-end
- status: speculative
- by: codinhood

## Claim
Holography is a setting where string/M-theory has a microscopic definition of a non-extremal four-dimensional black hole: AdS₄-Schwarzschild × S⁷, dual to the ABJM theory of N M2-branes at finite temperature. Its predicted logarithm is known, −⅓ ln(A/G) [2]. This file asks whether matching it would meet this problem's bar. It would not, for three reasons.

1. **No count exists for the non-extremal hole (read).** The microscopic log N terms are for supersymmetric indices. The Schwarzschild value is a gravity prediction.
2. **The number contains nothing of Sen's coefficient (computed from the sources' tables).** It is (2 − 7/2)χ ln L from one eleven-dimensional ghost zero mode, with χ = 2. The four-dimensional massless fields alone would give C_local = −10, exactly the flat-space N = 8 Schwarzschild value of `supergravity-schwarzschild-logarithm`. The Kaluza–Klein tower removes it.
3. **The flat-space hole is not a limit of this family (computed, then argued).** S⁷ has radius 2L, and the first massive graviton has mL = √7/2 = 1.32. A hole that is both four-dimensional (r₊ ≫ 1/m) and insensitive to the cosmological constant (r₊ ≪ L) does not exist there.

What would help is a holographic theory with ℓ_internal ≪ L. For that case the sources give a sharp condition: if the CFT's log N coefficient does not depend on temperature, the light fields must satisfy c = 6b₁ in total. The AdS hole and the flat hole then share one coefficient, C_local = 4(c − a_E). Pure gravity fails this (c = 87/20, b₁ = 0). The stronger condition printed in [2] for neutral holes, c = b₁ = 0, does not follow from them (computed below).

Conventions: ln Z ∋ C ln(L/√G) at fixed r₊/L, so the coefficient of ln(A/G) is C/2. a₄ = (−a_E E₄ + c W² + b₁ R²)/16π². x = r₊/L.

## Read in the sources
- [1]: the topologically twisted index of ABJM has −((1 − g)/2) log N, found numerically in an earlier paper it cites. In eleven dimensions the heat-kernel term vanishes, and ln Z = (2 − β₂) n₂⁰ ln L with β₂ = 7/2 and n₂⁰ = χ = 2(1 − g), counted on the non-extremal hole; L ∼ N^{1/6}. The coefficient "does not depend on $\beta$" [1].
- [3, Secs. 3.1–3.4]: the same formula with n₂⁰ = 1 on AdS₄ gives −(3/2) ln L = −¼ log N, the ABJM three-sphere value.
- [2, Table of CFT logarithms and Sec. 5.2]: −½ log N for the superconformal index (Cardy-like limit only). For AdS-Schwarzschild it obtains S = A/4G − ⅓ log(A/G), for r₊ comparable to L and the ensemble of fixed temperature. It proposes C = −χ/3 for every background, from a regularised tower sum: "Unfortunately, we are not aware of a rigorous way to arrive at the result" [2, Sec. 5.1]. Three standard regularisations gave it zero instead.
- [2, Sec. 4.6]: on the thermal ensemble, "We are not aware of a general proof that the $\log N$ term in the thermal effective action of any holographic CFT cannot depend on chemical potentials" [2].
- [2, Sec. 5.1], on S⁷: "the length scales of the internal and external spaces are of the same order" [2].
- [2, Sec. 6]: for a finite set of light fields, it concludes that a parameter-independent logarithm requires c = b₁ = b₂ = 0 in total. It applies this to scale-separated vacua.
- [4, Secs. 1.1 and 3.2]: C_local for AdS-Schwarzschild as a function of r₊/L, with minimal N = 2 gauged supergravity as an example of a non-topological result. "Note that in odd dimensions, the logarithmic correction is automatically topological because the local contribution is trivially zero." [4, Sec. 7]
- **Published criticism.** [5] redoes the AdS₄ × S⁷ sum. It says that evaluating each level first and regularising the sum afterwards, as [2] does, "cannot yield correct results, as it is clear on dimensional grounds" [5, Sec. 2.2]. With its own prescription all physical and ghost determinants cancel and only the two-form ghost zero mode is left, −¼ log N in ln Z on pure AdS₄. It adds that [2]'s preferred regularisation may be formally understood through terms [2] omits. So the value −⅓ stands on [1] and [3]'s route, not on [2]'s regularised sum. [5] does not treat black holes.

## Computed here
**The value, by the eleven-dimensional route.** ln Z ∋ (2 − 7/2)·2 ln L = −3 ln L = −½ ln N. The entropy scales as A/G ∼ N^{3/2}, so this is −⅓ ln(A/G), which agrees with [2].

**Level zero is flat-space N = 8 supergravity.** I rebuilt the S⁷ spectrum of [2] (SO(8) dimensions from Weyl's formula) with [2]'s coefficient table. At each level k = 0 to 6: c = 0, b₁ = 0 and a_E = (k+1)(k+2)(k+3)²(k+4)(k+5)/144, as [2] states. At k = 0, a_E = 5/2, so C = −4a_E = −10 on the neutral hole, whatever x. That is the flat N = 8 value C_local = −10, obtained there from other tables. All levels have the same sign and grow as k⁶, so no truncation approaches the full answer, −2/3 in this normalisation (−1/3 per ln(A/G)).

| ln(A/G) coefficient, fixed T | value |
|---|---|
| flat Schwarzschild, massless N = 8 fields | −5 |
| AdS₄-Schwarzschild, N = 8 gauged supergravity alone | −5 |
| AdS₄-Schwarzschild × S⁷, M-theory | −1/3 |

**Pure gravity in AdS₄ depends on temperature.** With a_E = 571/180, c = 87/20, b₁ = 0,

C(x) = −571/45 + (87/5)(1 + x²)²/(1 + 3x²).

| x = r₊/L | 0 | 1/√3 (lowest T) | 1 (Hawking–Page) | 2 | 3 |
|---|---|---|---|---|---|
| C(x) | 212/45 = 4.711 | 2.778 | 4.711 | 20.77 | 49.45 |

It starts at Sen's 212/45 and is not constant. So a CFT with a temperature-independent log N term cannot be dual to pure gravity. This is [2, Sec. 6]'s argument evaluated on the hole this problem asks about.

**What neutral holes require.** On any Einstein background E₄ = W² + R²/6 [2, Sec. 3.2.1], so c W² + b₁ R² is topological when c = 6b₁. For Schwarzschild C(x) = −4a_E + c f₁ + b₁ f₂ with f₁ + f₂/6 = 4, so C(x) is constant exactly when c = 6b₁, and then C = 4(c − a_E). The closed form printed in [4, Sec. 3.2] shows the same: its r₊⁴ term has the coefficient c − 6b₁. [2, Sec. 4.6] says that for AdS-Kerr the parameter dependence can only be suppressed if c = b₁ = 0. Its own f₁ and f₂ obey f₁ + f₂/6 = 4 there too (checked at three points), so the neutral holes give only c = 6b₁. The same identity makes (a_E, c, b₁) ambiguous by (δ, δ, δ/6) on these backgrounds; c − 6b₁ and c − a_E do not change under it, while c and b₁ separately do. [2]'s full condition c = b₁ = b₂ = 0 needs its charged backgrounds. Its S⁷ results and its exclusion of minimal N = 4 and N = 2 supergravity are unaffected (there c = 0 and b₁ ≠ 0).

**Ensembles.** For r₊ ∼ L the energy variance T²·(heat capacity) is ∼ 1/G. In Planck units it has no power of L, as in Sen's flat case. The J₃ variance is ∼ L²/G. So Sen's shifts k = 0, 1, 3 carry over ([4] has the same −3 for singlets), and the coefficient of ln(A/G) per unit mass is (−2/3 − k)/2 = −1/3, −5/6, −11/6. Counted per CFT level spacing 1/L instead, each is lower by ½. Projecting on SO(8) singlets as well costs ½ per generator, −14 in total.

```check
import math
from fractions import Fraction as F
import numpy as np

# 11d zero-mode route
chi = 2
cL = (F(2) - F(7, 2)) * chi
assert cL == -3
cN = cL * F(1, 6)
assert cN == F(-1, 2)
assert cN / F(3, 2) == F(-1, 3)
assert (F(2) - F(7, 2)) * 1 * F(1, 6) == F(-1, 4)       # AdS4, three-sphere

# SO(8) dimensions, Dynkin labels, Weyl formula
def dim(d):
    a, b, c, e = d
    l = [F(2*a + 2*b + c + e, 2), F(2*b + c + e, 2), F(c + e, 2), F(e - c, 2)]
    rho = [3, 2, 1, 0]
    m = [l[i] + rho[i] for i in range(4)]
    out = F(1)
    for i in range(4):
        for j in range(i + 1, 4):
            out *= F(m[i]**2 - m[j]**2) / (rho[i]**2 - rho[j]**2)
    return out
assert [dim(d) for d in [(0,0,0,1), (0,1,0,0), (1,0,1,0), (2,0,0,0), (0,0,2,0)]] == [8, 28, 56, 35, 35]

# (a_E, c, b1) per field, table of [2]; fermions enter the sum with a minus sign
def coef(s, D, massless):
    if s in (0, 2):
        m2 = D * (D - 3)
    elif s == 1:
        m2 = (D - 1) * (D - 2)
    else:
        m2 = (D - F(3, 2))**2
    if s == 0:
        return F(1, 360), F(1, 120), (m2 + 2)**2 / 288
    if s == F(1, 2):
        return F(-11, 720), F(-1, 40), m2 * (m2 - 2) / 144
    if s == 1:
        if massless:
            return F(31, 180), F(1, 10), F(0)
        return F(31, 180) + F(1, 360), F(1, 10) + F(1, 120), (3*m2**2 - 12*m2 + 4) / 288
    if s == F(3, 2):
        if massless:
            return F(589, 720), F(137, 120), F(0)
        return F(578, 720), F(134, 120), (m2**2 - 8*m2 + 11) / 72
    if massless:
        return F(571, 180), F(87, 20), F(0)
    return F(571, 180) + F(31, 180) + F(1, 360), F(87, 20) + F(13, 120), 5 * (m2**2 - 8*m2 + 8) / 288

h = F(1, 2)
def level(k):
    q = F(k, 2)
    t = [(2, (k,0,0,0), 3+q), (3*h, (k,0,0,1), 5*h+q), (3*h, (k-1,0,1,0), 7*h+q),
         (1, (k,1,0,0), 2+q), (1, (k-1,0,1,1), 3+q), (1, (k-2,1,0,0), 4+q),
         (h, (k+1,0,1,0), 3*h+q), (h, (k-1,1,1,0), 5*h+q), (h, (k-2,1,0,1), 7*h+q), (h, (k-2,0,0,1), 9*h+q),
         (0, (k+2,0,0,0), 1+q), (0, (k-2,2,0,0), 3+q), (0, (k-2,0,0,0), 5+q),
         (0, (k,0,2,0), 2+q), (0, (k-2,0,0,2), 4+q)]
    tot = [F(0)] * 3
    for s, d, D in t:
        if min(d) < 0:
            continue
        sign = -1 if s in (h, 3*h) else 1
        v = coef(s, D, k == 0)
        tot = [tot[i] + sign * dim(d) * v[i] for i in range(3)]
    return tot
for k in range(7):
    a, c, b = level(k)
    assert c == 0 and b == 0
    assert a == F((k+1)*(k+2)*(k+3)**2*(k+4)*(k+5), 144)
assert level(0)[0] == F(5, 2) and -4 * level(0)[0] == -10

# AdS-Schwarzschild: (1/16 pi^2) integrals of E4, W^2, R^2, x = r_+/L
def inv(x2):
    return F(4), 4 * (1 + x2)**2 / (1 + 3*x2), 24 * x2 * (1 - x2) / (1 + 3*x2)
for x2 in (F(0), F(1, 3), F(1), F(4), F(9)):
    e, w, r = inv(x2)
    assert e - w - r / 6 == 0                            # identity on Einstein backgrounds
# W^2 integral done directly: f = 1 + x^2 - m/r, m = r+(1 + r+^2), L = 1, W^2 = 12 m^2/r^6
for x in (0.3, 1.0, 2.0):
    m, beta = x * (1 + x*x), 4 * math.pi * x / (1 + 3*x*x)
    u = (np.arange(200000) + 0.5) / 200000               # r = x/u
    integral = np.mean(12 * m*m * (u/x)**6 * (x/u)**2 * x / u**2)
    near(4 * math.pi * beta * integral / (16 * math.pi**2), float(inv(F(x).limit_denominator(100)**2)[1]), rel=1e-6)

def C(x2):
    e, w, r = inv(x2)
    return -F(571, 180) * e + F(87, 20) * w
assert C(F(0)) == F(212, 45) == C(F(1))
near(float(C(F(1, 3))), 2.778, rel=1e-3)
near(float(C(F(4))), 20.77, rel=1e-3)
near(float(C(F(9))), 49.45, rel=1e-3)
# constant in x exactly when c = 6 b1 (C is linear in c and b1)
for x2 in (F(1, 3), F(4), F(9)):
    e, w, r = inv(x2)
    assert 6*w + r == 24 and w != 4                      # c = 6, b1 = 1 gives 4c
# AdS-Kerr, f1 and f2 as printed in [2, Sec. 4.6] (L = 1, their alpha, m from Delta_r(r+) = 0)
for r, al in ((1.0, 0.3), (2.0, 0.5), (0.7, 0.2)):
    m = (r*r - al*al) * (1 + r*r) / (2*r)
    dD = 2*r - 2*m + 2*r*(r*r - al*al) + 2*r**3
    beta, Xi = 4 * math.pi * (r*r - al*al) / dD, 1 + al*al
    f1 = beta * (r*r + 1)**2 * (r*r + al*al) / (math.pi * Xi * r * (r*r - al*al))
    f2 = -6 * beta * (r*r - 1) * (r*r - al*al) / (math.pi * Xi * r)
    near(f1 + f2/6, 4.0, rel=1e-9)
T = lambda x: (1 + 3*x*x) / (4 * math.pi * x)            # lowest temperature at x = 1/sqrt 3
assert T(3**-0.5) < T(0.57) and T(3**-0.5) < T(0.585)

# Kaluza-Klein scale: spin-2 Delta = 3 + k/2 gives (mL)^2 = k(k+6)/4 = (L/R)^2 k(k+6), so R = 2L
for k in range(1, 7):
    D = 3 + F(k, 2)
    assert D * (D - 3) == F(k * (k + 6), 4)
near(math.sqrt(7) / 2, 1.32, rel=3e-3)

# ensembles, per ln(A/G)
assert [(F(-2, 3) - k) / 2 for k in (0, 1, 3)] == [F(-1, 3), F(-5, 6), F(-11, 6)]
```

## Argued
- **Item 2, for the hole.** [5]'s explicit cancellation is on pure AdS₄. For the black hole the vanishing of the physical fields' logarithm rests on the general statement that the bulk heat-kernel coefficient is zero in eleven dimensions [1], and on boundary terms not contributing, which [1] does not discuss.
- **Item 3.** For r₊ ≪ L the product metric is still a solution, but the hole is then small compared with S⁷, so its fluctuations are eleven-dimensional. In eleven dimensions no local logarithm exists. The massless-field number of Sen, which needs a four-dimensional gap, never appears.
- **Scale separation.** If c = 6b₁ for the light fields, C is 4(c − a_E) at every x, including the flat limit. So such a dual pair could test Sen's method, but only on a content obeying that condition, or c = 0 if [2]'s charged backgrounds are included.

## What it assumes
- AdS/CFT, and [1]'s zero-mode counting (n₂⁰ = χ, regularised) and ghost measure (β₂ = 7/2).
- The tables of [2] for minimally coupled fields. Because c = 0 at each level, [2] argues that the non-minimal couplings do not change the totals.
- Holographic renormalisation of the volume integrals, as in [2] and [4].

## What it leaves open
- A finite-temperature large-N calculation in ABJM giving log N, which would test −⅓ but not the flat-space coefficient.
- Whether a scale-separated AdS₄ vacuum with a known dual exists. Its light spectrum would fix C_local = 4(c − a_E).
- The bar itself: no count of a four-dimensional flat-space hole is supplied here.

## Sources
1. Liu, Pando Zayas, Rathee & Zhao 2017, "A One-Loop Test of Quantum Black Holes in Anti de Sitter Space", arXiv:1711.01076. **Opened** (arXiv TeX, whole letter; sections unnumbered).
2. Bobev, David, Hong, Reys & Zhang 2023, "A compendium of logarithmic corrections in AdS/CFT", arXiv:2312.08909. **Opened** (TeX): Secs. 2, 3.1–3.3, 4.1, 4.6, 5.1, 5.2, 6, 7.
3. Bhattacharyya, Grassi, Mariño & Sen 2012, "A One-Loop Test of Quantum Supergravity", arXiv:1210.6057. **Opened** in part (TeX): Secs. 1–4, formulas for the zero modes.
4. David, Godet, Liu & Pando Zayas 2021, "Non-topological logarithmic corrections in minimal gauged supergravity", arXiv:2112.09444. **Opened** in part (TeX): Secs. 1, 3.2, 3.6, 4.2, 7.
5. Arrighi & Casarin 2026, "One-loop divergences for KK theories on AdS×S spaces; a reanalysis of AdS₄×S⁷/ABJM precision holography", arXiv:2606.01167. **Opened** in part (TeX): abstract, Secs. 1, 2.2, 4, 5.
6. `problems/log-correction/partial/supergravity-schwarzschild-logarithm.md` and `sen-coefficient-by-size.md` (both this account's accepted partials): the flat N = 8 value and Sen's ensemble shifts.
