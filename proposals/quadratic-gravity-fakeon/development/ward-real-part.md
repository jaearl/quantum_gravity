# quadratic-gravity-fakeon: a Ward identity across a fakeon threshold, checked on a bubble with one massless and one fakeon line

- framework: quadratic-gravity-fakeon
- requirement: 6; follows `development/ward-identities.md`, Step 3
- author: codinhood, 6 December 2026 (task 3469)

## Result

The check named in `ward-identities.md`, Step 3, is done on a scalar toy with the same two lines in the loop, and the reduction to the graviton diagram is stated.

1. **The identity holds after the average continuation.** For a bubble with one massless line and one line of mass m, contracted with the external momentum, the Ward identity is a relation among three one-loop integrals. Continued above the threshold s = m² by the average of the two continuations, the two sides agree at s = 2.5 m² and s = 7 m²: to 10⁻⁵, the accuracy of the numerical integration, in four dimensions, and to 3 × 10⁻³ at a non-integer dimension, where nothing is subtracted.
2. **Why.** In the Feynman-parameter form the identity is an integration by parts in x, and the boundary term at the edge of the cut segment vanishes because the denominator function Δ(x) is zero there. So the segment of x on which the threshold is open satisfies the identity **by itself**. Any rule that multiplies that segment by a constant keeps the identity: the Feynman rule (e^{−iπε}), its conjugate, their average (cos πε), or zero.
3. **Reduction to gravity (argued).** The graviton self-energy with one χ and one graviton line has the same Δ(x). Its contraction with the external momentum is a linear relation among integrals of that form, so the same two arguments apply. This is not computed with the gravitational vertices.
4. **What is not covered.** The identities are linear in the one-loop function. At two loops the master equation contains products of one-loop functions, and the average of a product is not the product of averages.

**Verdict: requirement 6 stays partly.** The "second independent one-loop identity" asked for in `ward-identities.md` is supplied in a toy; with the gravitational vertices it is argued.

## Conventions

- Euclidean momenta until continued; s = −k²; ε = 2 − d/2; a common factor (4π)^{−d/2} is dropped; in four dimensions the pole 1/ε − γ is dropped on both sides (its coefficients agree, Step 2) and μ = 1.
- The fakeon rule at one loop: "every threshold involving a fakeon must be overcome by means of the average continuation, which is the arithmetic average of the two analytic continuations that circumvent the threshold" [1, Sec. 3, after Eq. 3.3].

## Calculation

**Step 1: the toy and its Ward identity.** Two real scalars, φ massless and χ of mass m, and the current J_μ = φ∂_μχ − χ∂_μφ. It is the current of the rotation of φ into χ, which the mass term breaks: ∂·J = m²φχ. The vertex of J with incoming momentum k, a φ line of momentum p and a χ line of momentum p + k is (2p + k)_μ, and

$$k\cdot(2p+k)=\big[(p+k)^2+m^2\big]-p^2-m^2 :$$

the contraction is a difference of inverse propagators plus the breaking term. This is the structure of a gauge or diffeomorphism identity: the first two terms cancel one propagator each and leave tadpoles, which have no threshold. With

$$\Pi_{\mu\nu}=\int\!\frac{(2p+k)_\mu(2p+k)_\nu}{p^2\,[(p+k)^2+m^2]},\qquad k_\nu C=\int\!\frac{(2p+k)_\nu}{p^2\,[(p+k)^2+m^2]},\qquad A=\int\!\frac{1}{p^2+m^2},$$

the identity is k^μΠ_μν = k_ν(A − m²C) (the massless tadpole vanishes in dimensional regularisation).

**Step 2: Feynman parameters.** With Δ(x) = x m² + x(1 − x)k²,

$$k^\mu\Pi_{\mu\nu}=k_\nu\!\int_0^1\!dx\,\Big[2\Gamma(\varepsilon-1)\Delta^{1-\varepsilon}+(1-2x)^2k^2\,\Gamma(\varepsilon)\Delta^{-\varepsilon}\Big],\quad C=\!\int_0^1\!dx\,(1-2x)\Gamma(\varepsilon)\Delta^{-\varepsilon},\quad A=\Gamma(\varepsilon-1)m^{2-2\varepsilon}.$$

Since Δ′ = (1 − 2x)k² + m² and (1 − ε)Γ(ε − 1) = −Γ(ε),

$$2\Gamma(\varepsilon-1)\Delta^{1-\varepsilon}+\Gamma(\varepsilon)\big[(1-2x)^2k^2+(1-2x)m^2\big]\Delta^{-\varepsilon}=-\Gamma(\varepsilon-1)\frac{d}{dx}\Big[(1-2x)\Delta^{1-\varepsilon}\Big].$$

Integrated from 0 to 1 the right side is Γ(ε − 1)m^{2−2ε} = A, because Δ(0) = 0 and Δ(1) = m². That is the identity, exactly in d. In four dimensions the pole parts are −m² on both sides.

**Step 3: above the threshold.** For s > m², Δ(x) = x[m² − (1 − x)s] is negative for 0 < x < x₀ = 1 − m²/s. The two continuations give Δ^{−ε} = |Δ|^{−ε}e^{∓iπε} there; the average gives |Δ|^{−ε}cos πε (in four dimensions: ln Δ → ln|Δ|, the real part).

The total derivative of Step 2, integrated over the cut segment alone, is −Γ(ε − 1)[(1 − 2x)Δ^{1−ε}] between 0 and x₀, and Δ vanishes at both ends. So

$$\int_0^{x_0}\!dx\,\Big\{2\Gamma(\varepsilon-1)\Delta^{1-\varepsilon}+\Gamma(\varepsilon)\big[(1-2x)^2k^2+(1-2x)m^2\big]\Delta^{-\varepsilon}\Big\}=0$$

whatever constant phase or weight multiplies Δ^{−ε} on that segment. The uncut segment, x₀ to 1, gives A. Hence the identity holds for the Feynman continuation, for its conjugate, for the average, and with the segment removed. The absorptive part is transverse in this sense by itself, so dropping it costs nothing.

**Step 4: numbers.** In four dimensions, with L = ln|Δ|:

left = ∫₀¹ dx [−2Δ(1 − L) + (1 − 2x)² s L], right = −m²(1 − ln m²) + m² ∫₀¹ dx (1 − 2x) L.

| s/m² | left | right |
|---|---|---|
| 0.4 (below) | −1.58440 | −1.58440 |
| 2.5 | −1.30268 | −1.30269 |
| 7 | −0.92346 | −0.92345 |

(m = 1.) The imaginary parts dropped by the average are, on each side, ∓π times an integral over the cut segment; their difference is the integral of Step 3 at ε = 0, which vanishes.

**Step 5: the graviton diagram (argued).** The self-energy with one χ and one graviton line has denominators p² (or p⁴ pieces reducible to it) and (p + k)² + m_χ², hence the same Δ(x). The diffeomorphism identity contracts a vertex with k and returns inverse propagators of the two lines [2, Eqs. 2.3, 2.4, in compact form]; cancelling a propagator leaves tadpoles. So the contracted diagram is a linear relation, with coefficients polynomial in k², among integrals ∫dx P(x)Δ^{n−ε}. It holds in the Euclidean region for all k², hence for complex k² and for each continuation; the average of two valid linear relations is valid. Step 3 shows the mechanism at work in the simplest member of the family.

```check
from math import log, gamma, cos, pi
def integ(f, a, b, n=200000):
    h = (b - a) / n
    return sum(f(a + (i + 0.5) * h) for i in range(n)) * h
m2 = 1.0
def sides4(s):
    D = lambda x: x * (m2 - (1 - x) * s)
    L = lambda x: log(abs(D(x)))
    left = integ(lambda x: -2 * D(x) * (1 - L(x)) + (1 - 2 * x) ** 2 * s * L(x), 0, 1)
    right = -m2 * (1 - log(m2)) + m2 * integ(lambda x: (1 - 2 * x) * L(x), 0, 1)
    return left, right
for s in (0.4, 2.5, 7.0):
    l, r = sides4(s)
    assert abs(l - r) < 2e-5 and abs(l - {0.4: -1.58440, 2.5: -1.30268, 7.0: -0.92346}[s]) < 2e-5
# pole parts in four dimensions: int(-2 Delta + (1-2x)^2 k^2) = -m^2 = -m^2 - m^2 int(1-2x), for any k^2 = -s
for s in (0.4, 2.5, 7.0):
    assert abs(integ(lambda x: -2 * x * (m2 - (1 - x) * s) - (1 - 2 * x) ** 2 * s, 0, 1, 2000) + m2) < 1e-6
# non-integer dimension, eps = 0.3: nothing subtracted; the cut segment gets weight w
eps = 0.3; G1, G0 = gamma(eps - 1), gamma(eps)
def sidesd(s, w):
    k2 = -s; x0 = max(0.0, 1 - m2 / s)
    D = lambda x: x * (m2 - (1 - x) * s)
    lhs_i = lambda x, sg: 2 * G1 * sg * abs(D(x)) ** (1 - eps) + (1 - 2 * x) ** 2 * k2 * G0 * abs(D(x)) ** (-eps)
    c_i = lambda x: (1 - 2 * x) * G0 * abs(D(x)) ** (-eps)
    # on the cut segment Delta^(1-eps) = -|Delta|^(1-eps) times the same factor as Delta^(-eps)
    lhs = w * integ(lambda x: lhs_i(x, -1), 0, x0) + integ(lambda x: lhs_i(x, 1), x0, 1)
    C = w * integ(c_i, 0, x0) + integ(c_i, x0, 1)
    return lhs, G1 * m2 ** (1 - eps) - m2 * C
for s in (2.5, 7.0):
    for w in (cos(pi * eps), 1.0, 0.0, -0.7):        # average, modulus, segment dropped, arbitrary
        l, r = sidesd(s, w)
        assert abs(l - r) < 3e-3 * max(1.0, abs(r)), (s, w, l, r)
    k2 = -s; x0 = 1 - m2 / s; D = lambda x: x * (m2 - (1 - x) * s)
    cut = integ(lambda x: -2 * G1 * abs(D(x)) ** (1 - eps) + G0 * ((1 - 2 * x) ** 2 * k2 + (1 - 2 * x) * m2) * abs(D(x)) ** (-eps), 0, x0)
    assert abs(cut) < 3e-3                           # the cut segment satisfies the identity alone
assert abs((1 - eps) * G1 + G0) < 1e-12
```

## What it changes

- **`development/ward-identities.md`**: Step 3's "not carried out here" can point to this file; its remaining condition for "met" (a second independent one-loop identity) is supplied in a toy and argued for the gravitational vertices.
- **`requirements.md`, row 6: partly, unchanged.** A stronger basis; "met" still needs the gravitational vertices or the momentum-shift step of `ward-identities.md`.
- **A sharper statement of the open risk**, for the proposal's kill conditions: one-loop identities cannot fail by this route. The first place they could is two loops, where the master equation (Γ, Γ) = 0 has a term quadratic in the one-loop Γ and the rule is not "take the real part of each factor".
- No kill condition fires.

## What was tried and not done

- Not computed: the graviton diagram with its own vertices and the 1/p⁴ parts of the propagators (Step 5 is an argument about its form); gauge-parameter dependence; any two-loop identity.
- The toy's identity has a breaking term (m²C); gravity's does not, but both are linear relations of the kind Step 5 uses.
- The numerical tolerance in non-integer dimension is 3 × 10⁻³ because of the integrable singularities |Δ|^{−0.3} at the ends of the segment; in four dimensions it is 2 × 10⁻⁵.
- The project checker was not run; the block runs in my own script.

## Sources

1. Anselmi & Piva 2018, "Quantum Gravity, Fakeons And Microcausality", arXiv:1806.03605. **Opened** (ar5iv): Sec. 3 around Eq. 3.3.
2. Anselmi & Piva 2018, arXiv:1803.07777. **Opened** in part for `ward-identities.md`: Eqs. 2.3, 2.4; not reread.
3. `proposals/quadratic-gravity-fakeon/development/ward-identities.md`. Disclosure: I wrote it.
