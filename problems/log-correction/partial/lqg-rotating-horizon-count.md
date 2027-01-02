# Loop quantum gravity's rotating-horizon count: with real γ the Kerr leading term falls below A/4 (0.994 at a/M = 0.7) and the logarithm is −½ ln A for every fixed spin, not the −2 the model's authors announce

- kind: step
- status: speculative
- by: codinhood

## Claim
The bar allows "Kerr in a stated limit". No partial here treats a loop quantum gravity count for a rotating hole; the survey cell says "No derivation for Kerr was opened here." The one diffeomorphism-invariant model is that of Frodden, Pérez, Pranzetti & Röken [1]. Its admissible states are intertwiners from the puncture spins j₁…j_n to the hole's spin J̄ = J/ℓ_P², and the area is fixed as usual. [1] states, without a calculation, that the leading term is unchanged and that the logarithm is "of the form $-2 \log(A)$". The details were referred to a paper listed as "to appear", which one web search did not find. The stated limit here is a non-extremal hole at fixed a* = 8πJ/A = a/r₊, with A → ∞.

1. **Leading term (computed; agrees with [2]).** With real γ fixed by Schwarzschild (γ₀ = 0.27407 for this count, all spins allowed), the rule gives S = σ(a*) A/4, where σ(a*) = 1 − 0.0356 a*² + … < 1. Numerically σ = 0.99407 at a/M = 0.7 and 0.96375 at extremality. [2] found the same J-dependence in a one-colour model. Its formula, recomputed, gives 0.99414 and 0.96459.
2. **Logarithm (derived, with an exact check).** Counted per unit area, the rule gives −½ ln A at every fixed a* > 0 and −3/2 ln A at J = 0, where it is the usual singlet count. In neither case is it −2, and the −3/2 at J = 0 contradicts [1]'s statement that the logarithm changes "even in the non rotating-case". Per unit mass at fixed J, the count gives 0 · ln A for every a* > 0. Sen's non-extremal Kerr value at fixed J₃ is (C_local − 1) ln a = 167/90 ln A for pure gravity, so the gap is the same as for the Schwarzschild J₃ count (`lqg-values-two-ensembles`).
3. **Where −2 could come from (arithmetic, not a derivation).** If [1]'s −2 ln A is per unit area, then per unit mass it is −3/2 ln A = −3 ln a. That is the ensemble (zero-mode) part of Sen's singlet value (C_local − 3) ln a, which fits [1]'s phrase "as far as non-local corrections are concerned". The printed rule does not produce it.
4. **Self-dual continuation [2] (checked numerically).** At γ = ±i the leading term is A/4 for every J [2]. Its saddle-point formula (Eq. 349) lacks a factor 2⁻ⁿ: the modulus of the exact contour integral is (2⁻ⁿ)·e^{δ} times the printed one, with δ = −0.57, −0.38, −0.13 at n = 21, 41, 81. [2] gives no ln A coefficient for the rotating case.

The route does not meet the bar. With real γ the leading term is wrong for Kerr. The γ = ±i version has no logarithm. In both, the count does not depend on the massless fields, while Sen's value does.

## Read in the sources
- **The model [1, Sec. 1 and Sec. "Quantization"].** The horizon is an SU(2) Chern–Simons theory with two extra conical defects at the poles, each of strength J/2. "the total spin contribution of spin network punctures must add up to $J$ (modulo $k/2$)". Admissible states are coherent states with Σ m(p) = [J̄]_k and total Casimir J̄(J̄ + 1). In the Chern–Simons picture they span "the intertwiner space $j_{1}\otimes j_2\otimes\cdots\otimes j_n\to \bar J$", with the area 8πγℓ_P² Σ√(j_p(j_p + 1)) in [A − ε, A + ε].
- **The level [1, Sec. "rotating horizons"].** After fixing γ̄ = √((2 + γ)/γ), k = A/(8πℓ_P²) − J/ℓ_P². It vanishes at extremality, A = 8πJ.
- **The claims [1].** "It can be seen that the leading order contribution of the entropy is not affected, yet logarithmic corrections are." The conclusion says "the logarithmic correction of the entropy for isolated horizons is corrected by the inclusion of angular momentum even in the non rotating-case" and gives the correction as "of the form $-2 \log(A)$". It calls this consistent with Sen 1205.0971 "as far as non-local corrections are concerned". The calculation is attributed to Frodden, Noui & Perez, "to appear".
- **Ben Achour, Noui & Perez [2].** The counts for the model of [1] (and for Livine–Terno and Bianchi) give an entropy that depends explicitly on J: "This result is incompatible with the Bekenstein-Hawking area law." [2, Sec. III] takes one colour, j = 1/2, and the Verlinde formula at large k. It gets S = −[α ln α + (1 − α) ln(1 − α)]/(πγ√3) · a_H/4 with α = 1/2 + J/n, so matching A/4 would need a J-dependent γ: "Of course, such a condition is not physically acceptable." [2, Sec. II] continues to γ = ±i with one colour s. The leading term is a_H/4 + i2πJ, whose phase drops because J is an integer. The count oscillates in n, and [2] makes it real by allowing only odd n.
- **Nanda 2026 [3]** quantizes rotating (type II) horizons ring by ring. It gets S = A/4 + β(γ)J/ℓ_P² + O(J², ln A) for small J, and leaves the logarithm schematic: its coefficient is model-dependent and "must be computed case-by-case".

## Computed here
**Leading term with every spin allowed (real γ, large k).** Write a = A/(8πγℓ_P²) for the area in units of the gap scale. Each puncture carries a pair (j, m), with weight e^{−β√(j(j+1)) + μm}. Let β(μ) solve F(β, μ) = Σ_j e^{−β√(j(j+1))} χ_j(μ) = 1, where χ_j(μ) = Σ_m e^{μm}. At μ = 0 this is the Ghosh–Mitra equation, with β₀ = 1.72201 and γ₀ = β₀/2π = 0.27407. The number of states with Σm = M at fixed area grows as e^{a σ(x)}, with x = M/a and σ(x) = β(μ) − μx at β′(μ) = x (a Legendre transform). The multiplicity of spin J̄ is D(J̄) − D(J̄ + 1) = (1 − e^{−μ}) D(J̄), so it has the same rate. For Kerr, J̄ = a* A/(8πℓ_P²), so x = γ₀ a*, and S/(A/4) = σ(γ₀a*)/β₀:

| a/M | a* = a/r₊ | S/(A/4), all spins | S/(A/4), one colour j = ½ [2] |
|---|---|---|---|
| 0.3 | 0.1535 | 0.99916 | — |
| 0.5 | 0.2679 | 0.99745 | — |
| 0.7 | 0.4084 | 0.99407 | 0.99414 |
| 0.9 | 0.6268 | 0.98596 | — |
| 0.99 | 0.8676 | 0.97288 | — |
| 1 | 1 | 0.96375 | 0.96459 |

At small spin, β(μ) = β₀ + Bμ² with B = Σ e^{−β₀q}(2j + 1)j(j + 1)/6 ÷ Σ e^{−β₀q}(2j + 1)q (q = √(j(j+1))). This gives σ = 1 − c a*² with c = γ₀²/(4Bβ₀) = 0.0356. There is no linear term, because the weights are symmetric under m → −m. (In [3]'s ring model the first correction is linear in J; that is a different model.)

**Logarithm.** D(M) is a contour integral over μ around the pole F = 1. At fixed x the saddle is Gaussian and gives D ∝ e^{aσ} a^{−1/2}, with a fixed area window. For x > 0 the saddle μ* is nonzero, so the multiplicity (1 − e^{−μ*})D keeps a^{−1/2}: −½ ln A. At x = 0 the difference D(J̄) − D(J̄ + 1) is a derivative of the Gaussian, which brings a further a^{−1}: −3/2 ln A. The crossover is at J̄ ~ √A. An exact check in the one-colour model, where the multiplicity of spin J in (½)^{⊗n} is C(n, n/2 − J) − C(n, n/2 − J − 1), gives slopes of ln N − nH(α) against ln n of −1.49992 (J = 0) and −0.50010, −0.50001 (J/n = 0.1, 0.25) between n = 16 000 and 64 000.

**Per unit mass.** At fixed J, dA/dM = 4/T ∝ M, so converting adds +½ ln A (as in `loop-count-interval-is-area`).

| ensemble | count per unit area | per unit mass | Sen, pure gravity | gap |
|---|---|---|---|---|
| FPPR rule, any fixed a* > 0 | −½ | 0 | +167/90 (fixed J₃, (C_local − 1) ln a) | 167/90 |
| FPPR rule, J = 0 (singlets) | −3/2 | −1 (= −2 ln a, Sen Eq. 4.3) | +77/90 (singlet, (C_local − 3) ln a) | 167/90 |
| [1]'s announced −2, if per unit area | −2 | −3/2 (= −3 ln a) | — | — |

All entries are per ln A, with C_local = 424/90 per ln a.

**Slips in [2].**
- Eq. closedf as printed, 2(J + 1)/(n + 2(J + 1)) · C(n, n/2 + J), is not the multiplicity, which is 2(2J + 1)/(n + 2J + 2) · C(n, n/2 + J). At (n, J) = (10, 2) the printed form gives 45 and the true value is 75. Eq. dimr's 1/(2π) normalisation gives a quarter of the multiplicity (18.75). Neither affects the leading term.
- Eq. 349: at the saddle z = iπ + ε, sinh(isz) ≈ −e^{πs − isε}/2, so Φ¹ should contain −ln 2. A direct contour integral (circle of radius |ε| about iπ, 20 000 points) gives the modulus ratio exact/printed = 2⁻ⁿe^{δ}, with δ → 0 as n grows (table above). At J = 0 the two saddles cancel to leading order and the exact count is a further 1/s smaller, which is [2]'s non-rotating s⁻³ prefactor (`lqg-complex-gamma-logarithm`). The printed formula needs a*n ≫ 1. The sign of the real part came out opposite to Eq. 349 in all three rotating cases; I did not trace why.

**The level.** If J̄ is a level-k label it must satisfy J̄ ≤ k/2. With [1]'s k this means a* ≤ 1/3, that is a/M ≤ 3/5. [1]'s "modulo $k/2$" is what lets faster holes in; how the reduction acts on the count is not spelled out. The table above uses classical SU(2) (large k), as [2] does.

```check
import math
import numpy as np
from fractions import Fraction as Fr
pi, log, sqrt = math.pi, math.log, math.sqrt
# all spins j = 1/2 ... 2000, real gamma, classical SU(2) (large level)
js = np.arange(1, 4001) / 2.0
q = np.sqrt(js * (js + 1)); d = 2 * js + 1
def F(b, mu):        # sum_j e^{-b q_j} chi_j(mu), chi_j(mu) = sum_m e^{mu m}
    if mu == 0: return float(np.sum(d * np.exp(-b * q)))
    return float(np.sum(np.exp(d * mu / 2 - b * q) * (-np.expm1(-d * mu)))) / (2 * math.sinh(mu / 2))
def beta(mu):
    lo, hi = mu + 1e-9, mu + 40.0
    for _ in range(70):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if F(m, mu) > 1 else (lo, m)
    return (lo + hi) / 2
b0 = beta(0.0); g0 = b0 / (2 * pi)
near(g0, 0.27407, rel=1e-4)                     # gamma fixed by Schwarzschild in this count
def sigma(x):        # Legendre transform: max entropy per unit a at fixed M/a = x
    h = 1e-5
    bp = lambda mu: (beta(mu + h) - beta(mu - h)) / (2 * h)
    lo, hi = 0.0, 1.0
    for _ in range(36):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if bp(m) < x else (lo, m)
    mu = (lo + hi) / 2
    return beta(mu) - mu * x
def ratio(aM):       # S / (A/4) for Kerr at a/M, J/hbar = a* A / (8 pi l_p^2), a* = a / r_+
    ast = aM / (1 + sqrt(1 - aM**2))
    return sigma(g0 * ast) / b0
near(ratio(0.7), 0.99407, rel=2e-5)
near(ratio(1.0), 0.96375, rel=2e-5)
# small spin: S/(A/4) = 1 - c a*^2, c = g0^2 / (4 B b0), B = beta''(0)/2
B = float(np.sum(np.exp(-b0 * q) * d * js * (js + 1) / 6) / np.sum(np.exp(-b0 * q) * d * q))
c = g0**2 / (4 * B * b0)
near(c, 0.0356, rel=0.01)
near((1 - ratio(0.3)) / (0.3 / (1 + sqrt(1 - 0.09)))**2, c, rel=0.01)
# one colour j = 1/2 ([2] Sec. III): alpha = 1/2 + J/n, gamma1 = ln2/(pi sqrt3)
H = lambda al: -(al * log(al) + (1 - al) * log(1 - al))
g1 = log(2) / (pi * sqrt(3))
near(H(0.5 + sqrt(3) * g1 / 2) / log(2), 0.96459, rel=1e-4)    # extremal, a* = 1
# exact one-colour count: multiplicity of spin J in (1/2)^n
def mult(n, J):
    k = n // 2 - J
    return math.comb(n, k) - (math.comb(n, k - 1) if k >= 1 else 0)
def slope(x, n1, n2):
    f = lambda n: log(mult(n, round(x * n))) - n * H(0.5 + round(x * n) / n)
    return (f(n2) - f(n1)) / log(n2 / n1)
near(slope(0.0, 16000, 64000), -1.5, rel=1e-3)                 # a* = 0: singlet count
near(slope(0.1, 16000, 64000), -0.5, rel=1e-3)                 # any fixed a* > 0
near(slope(0.25, 16000, 64000), -0.5, rel=1e-3)
# [2] Eq. closedf as printed against the exact multiplicity, and [2] Eq. dimr (1/2pi) = mult/4
closed = lambda n, J: 2 * (J + 1) / (n + 2 * (J + 1)) * math.comb(n, n // 2 + J)
assert mult(10, 2) == 75 and round(closed(10, 2)) == 45
assert mult(20, 3) == 2 * (2 * 3 + 1) * math.comb(20, 13) // (20 + 2 * 3 + 2)
th = (np.arange(200000) + 0.5) * pi / 200000
Jint = float(np.sum(np.sin(th) * np.sin(5 * th) * (2 * np.cos(th))**10) * (pi / 200000) / (2 * pi))
near(Jint, 75 / 4, rel=1e-6)
# [2] Eq. 349 (gamma = +-i) against the contour integral: modulus short by 2^-n
def lsinh(w):
    sg = np.where(w.real >= 0, 1.0, -1.0); u = w * sg
    return u + np.log(-np.expm1(-2 * u)) - log(2) + np.where(sg < 0, 1j * pi, 0)
def lnratio(n, s, J, M=20000):
    ast = 2 * J / (n * s); r = 1 / (s * sqrt(1 + ast**2))
    t = 2 * pi * (np.arange(M) + 0.5) / M; z = 1j * pi + r * np.exp(1j * t)
    L = lsinh(z) + lsinh((2 * J + 1) * z) + n * (lsinh(1j * s * z) - lsinh(z)) + np.log(r * np.exp(1j * t))
    m = float(np.max(L.real)); v = 2 * np.mean(np.exp(L - m))
    assert abs(v.imag) < 1e-9 * abs(v.real)
    phi = math.atan2(1, ast)
    e349 = log(sqrt(2 / (n * pi)) * abs(math.sin(n * phi)) / (s**2 * (1 + ast**2))) + pi * n * s + n * (log(sqrt(1 + ast**2)) + 1 + log(s))
    return log(abs(v.real)) + m - e349
for (n, s, J, res) in [(21, 40, 210, -0.567), (41, 60, 615, -0.384), (81, 80, 1620, -0.132)]:
    near(lnratio(n, s, J) + n * log(2), res, rel=0.01)       # residual -> 0 as n grows
near(lnratio(81, 80, 0) + 81 * log(2), log(1 / 80), rel=0.01) # J = 0: a further 1/s
# printed level k = A/(8 pi) - J (Planck units): a spin-J label needs J <= k/2
t = Fr(1, 3)                                     # a* <= 1/3
assert 2 * t / (1 + t * t) == Fr(3, 5)           # i.e. a/M <= 0.6
# logarithms in units of ln A; per unit mass adds +1/2 (dA/dM at fixed J = 4/T, A ~ M^2)
C_local = Fr(424, 90)                            # Sen, pure gravity, per ln a
sen_kerr = (C_local - 1) / 2                     # fixed J3, per unit mass
assert sen_kerr == Fr(167, 90)
rule_rot = Fr(-1, 2) + Fr(1, 2); rule_J0 = Fr(-3, 2) + Fr(1, 2)
assert rule_rot == 0 and sen_kerr - rule_rot == Fr(167, 90)
assert rule_J0 * 2 == -2                         # -2 ln a: Sen's Eq. 4.3 singlet value
assert Fr(-2) + Fr(1, 2) == Fr(-3, 1) / 2        # FPPR's -2 ln A, if per unit area, = Sen's -3 ln a
```

## What it assumes
- Admissible states are counted as in [1]: distinguishable punctures, every spin allowed, classical SU(2) at large level, and a fixed area window. With J̄ ∝ A the large-k approximation needs k = (1 − a*)A/(8πℓ_P²) ≫ √A, which fails only within ~A^{−1/2} of extremality.
- γ is fixed once, by the J = 0 count (γ₀ = 0.27407). [2] instead lets γ depend on J, which it calls unacceptable.
- The general −½ and −3/2 rest on a Gaussian saddle (argued); the exact check covers the one-colour model only.
- The per-unit-mass conversion and the reading of Sen's ensembles follow `loop-count-interval-is-area` and `kerr-logarithms-join`.

## What it leaves open
- The calculation [1] refers to (Frodden, Noui & Perez) was not found, so the origin of its −2 is unknown. Reading 3 is arithmetic only.
- How [1]'s "modulo $k/2$" reduction changes the count for a/M > 0.6.
- A ln A coefficient for the γ = ±i rotating count (all colours, with [2]'s oscillation removed), along the lines of `lqg-complex-gamma-logarithm`.
- Whether a version of the model with an area-law leading term for every J exists at real γ.

## Sources
1. E. Frodden, A. Pérez, D. Pranzetti & C. Röken, "Modelling black holes with angular momentum in loop quantum gravity", arXiv:1212.5166 (2012). **Opened** (arXiv TeX, rotatingFinal.tex): Sec. 1, Sec. "rotating horizons" (the level), Sec. "Quantization" (admissible states), the conclusions, and the bibliography entry "to appear".
2. J. Ben Achour, K. Noui & A. Pérez, "Analytic continuation of the rotating black hole state counting", arXiv:1607.02380 (2016). **Opened** (arXiv TeX, main.tex): Secs. I–IV in full, including Eqs. Verlinde, dimf, 342, 349, dimr and closedf.
3. A. Nanda, "Microstate Counting for rotating (type II) isolated horizons", arXiv:2603.19763 (2026). **Opened** in part (arXiv TeX, main.tex): the small-J result and the subsection on logarithmic corrections.
4. A. Sen, "Logarithmic Corrections to Schwarzschild and Other Non-extremal Black Hole Entropy in Different Dimensions", arXiv:1205.0971. **Not opened** this time; C_local = 424/90, the fixed-J₃ Kerr value and Eq. 4.3 are taken from `kerr-logarithms-join`, `lqg-values-two-ensembles` and `loop-count-interval-is-area`.
5. `survey/loop-quantum-gravity/bh-entropy.md` (repository) for the statement that no Kerr derivation had been opened.
