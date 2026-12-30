# Non-commutative Schwarzschild: the logarithm is one scalar's trace anomaly, and θ drops out

- kind: step
- status: speculative
- by: codinhood

## Claim
Non-commutative geometry's one published Schwarzschild logarithm (Banerjee, Gangopadhyay & Modak 2009, smeared-source "Voros" black hole, tunnelling method) is S = A_θ/4 + (1/90)(1 + (4M/√(πθ)) e^{−M²/θ}) ln A_θ [1, Eq. corr_entr2]. It is not a count of states. Its 1/90 is the integrated trace anomaly of one free scalar on the hole, which is Sen's weight for one massless scalar (2/90 per ln a = 1/90 per ln A) [2, Eq. 1.2]. It has no graviton term (Sen's 424/90 per ln a) and no ensemble term. Its θ-dependent factor is not part of the coefficient of ln A. On the regular Euclidean section, Gauss–Bonnet fixes the integrated anomaly at 1/45 + X, with X = ∫(3Ric² − R²)/(2880π²) ≥ 0 of order e^{−2M²/θ}. The paper's factor 1 + (4M/√(πθ))e^{−M²/θ} is (M/ω_h)(8πM/β), which equals (2M/r_h)² exactly. Its first part, 8πM/β, is what the anomaly integral gives if Euclidean time runs over the commutative period 8πM instead of the regular period β = 4π/f′(r_h) (my reading of where the factor comes from). In either case the θ-dependent part integrates through the first law to a bounded constant (at most (4/90) erfc(M₀/√θ)), not to a logarithm. So the coefficient of ln A at large A is exactly 1/90 and does not depend on θ, contrary to the abstract. For a solar-mass hole with √θ = ℓ_P the factor is e^{−8.4 × 10⁷⁵}. In the bar's terms, this strand has no microstate count to compare with the Euclidean value. Its logarithm is the commutative one-scalar Euclidean term on a model metric.

## Read in the source
- [1, Sec. 2, Eqs. massden, metric_coef, 1.06]: Gaussian source ρ_θ = M e^{−r²/4θ}/(4πθ)^{3/2}, f_θ = 1 − (4M/(r√π)) γ(3/2, r²/4θ), r_h ≃ 2M(1 − (2M/√(πθ)) e^{−M²/θ}), "Keeping upto the leading order" in e^{−M²/θ}.
- [1, Sec. 3, Eqs. 1.10–1.13, corr_entr]: T_H from the surface gravity, S from dS = dM/T_H; the corrected law S = A_θ/4ħ + 2πβ̃₁ ln A_θ − 16π²β̃₂ħ²/A_θ, obtained by treating β̃₁ as a constant. On all orders in θ: "we shall not address this issue in this paper".
- [1, Sec. 4, Eqs. coeff_1, trace_anomaly, coeff_1a, komar1b, coeff_1b, corr_entr2]: β̃₁ = −(M/4πω) Im ∫ d⁴x √−g ⟨T^μ_μ⟩⁽¹⁾ with t from 0 to iβ (β not defined in the section); "The one loop trace anomaly of the stress tensor for the scalar fields" is 1/(2880π²) × (R_abcd R^abcd − R_ab R^ab + ∇²R). The result is β̃₁ = (M/180πω)[1 + (2M/√(πθ))(1 − 2M²/θ) e^{−M²/θ}]. With the Komar energy at the horizon, ω = M[1 − (2M/√(πθ))(1 + 2M²/θ) e^{−M²/θ}], this becomes β̃₁ = (1/180π)[1 + (4M/√(πθ)) e^{−M²/θ}]. The paper then says: "The coefficient of the logarithmic correction is different from the standard Schwarzschild black hole" because of θ. Its abstract says "its coefficient involves the noncommutative parameter".
- [2, Eq. 1.2] (as transcribed in `sen-coefficient-by-size.md`; not reopened this run): C_local = (1/90)(2n_S − 26n_V + 7n_F − (233/2)n_{3/2} + 424) per ln a, and S = S_BH + (C_local − k) ln a with k by ensemble.

## Computed here
1. **Commutative value.** With β = 8πM, ∫_{2M}^∞ 4πr²(48M²/r⁶) dr = 8π/M and the prefactor 1/(2880π²), the integrated anomaly is 64 / 2880 = 1/45 per ln a. Since ln a = ½ ln A, this is 1/90 per ln A, which is 2πβ̃₁ for β̃₁ = 1/(180π) and is also Sen's n_S weight 2/90 per ln a, halved. The paper's θ → 0 coefficient is therefore one scalar's C_local, without the graviton's 424/90 and without Sen's −k.
2. **Gauss–Bonnet on the NC section.** For any f(r), R_abcd² = [r⁴f″² + 4r²f′² + 4(f − 1)²]/r⁴, R_ab² = [r²(rf″ + 2f′)² + 4(rf′ + f − 1)²]/(2r⁴) and R = (2 − 2f − 4rf′ − r²f″)/r² (sympy, own script). With the regular period β = 4π/f′(r_h), the Euler density integrates to χ = 2 to 10⁻⁹ for M/√θ = 3, 4, 5. The integrated anomaly is therefore 1/45 + X, X = (β·4π/2880π²)∫r²(3R_ab² − R²) dr ≥ 0. The ∇²R term is a boundary term that vanishes at both ends (f(r_h) = 0, Gaussian fall-off). Numerically 45X = 8.9 × 10⁻⁵, 6.4 × 10⁻¹⁰ and 5.4 × 10⁻¹⁷ at M/√θ = 3, 4, 5, against the paper's (4M/√(πθ))e^{−M²/θ} = 8.4 × 10⁻⁴, 1.0 × 10⁻⁶ and 1.6 × 10⁻¹⁰. X is of order e^{−2M²/θ}. A conformal or a minimal coupling changes the integrand only by R² terms, which are of the same order.
3. **Where the paper's factor comes from.** The paper's bracket in Eq. coeff_1a, 1 + (2M/√(πθ))(1 − 2M²/θ)e^{−M²/θ}, equals 8πM/β to leading order (within 1% at M/√θ = 3, 4, 5). That is the ratio produced by integrating over 8πM instead of β. Its Komar energy at the horizon is ω_h = r_h² f′(r_h)/2 (Eq. komarsimp). The final factor (M/ω_h)(8πM/β) is then identically (2M/r_h)², and to leading order it is 1 + (4M/√(πθ))e^{−M²/θ}: 8.87 × 10⁻⁴ against the printed 8.36 × 10⁻⁴ at M/√θ = 3, closing to 2% at 5. The identity does not depend on which β the paper meant.
4. **Not a coefficient of ln A.** Through the first law the θ-term adds ∫ (1/90)(4x/√π)e^{−x²} d ln x², with x = M/√θ. That is (4/90) erfc(x₀) from x₀ to ∞: a convergent constant, at most 9.8 × 10⁻⁷ for x₀ = 3. So dS/d ln A → 1/90, and the large-A coefficient carries no θ. (Paper's own formula, with its own β̃₁(M).)
5. **Size.** A solar-mass hole with √θ = ℓ_P has M/√θ = 9.1 × 10³⁷, so the factor is e^{−8.4 × 10⁷⁵}.

```check
import math
import numpy as np
from fractions import Fraction as F

# Units G = hbar = c = 1, theta = 1, so x = M/sqrt(theta) = M.
def P32(z):  # regularised lower incomplete gamma P(3/2, z)
    return math.erf(math.sqrt(z)) - 2*math.sqrt(z/math.pi)*math.exp(-z)

def parts(M, r):
    m = M*P32(r*r/4)
    m1 = M*r*r*math.exp(-r*r/4)/(2*math.sqrt(math.pi))
    m2 = m1*(2/r - r/2)
    f = 1 - 2*m/r
    f1 = 2*m/r**2 - 2*m1/r
    f2 = -4*m/r**3 + 4*m1/r**2 - 2*m2/r
    K = (r**4*f2**2 + 4*r**2*f1**2 + 4*(f - 1)**2)/r**4          # Riem^2
    Ric2 = (r**2*(r*f2 + 2*f1)**2 + 4*(r*f1 + f - 1)**2)/(2*r**4)  # Ric^2
    R = (-r**2*f2 - 4*r*f1 - 2*f + 2)/r**2
    return f, f1, K, Ric2, R

def horizon(M):
    lo, hi = 1.5*M, 2.0*M + 1e-12
    for _ in range(200):
        mid = (lo + hi)/2
        if parts(M, mid)[0] > 0: hi = mid
        else: lo = mid
    return (lo + hi)/2

xg, wg = np.polynomial.legendre.leggauss(80)
def integral(M, h, R0=60.0, n=60):
    rh = horizon(M)
    edges = np.linspace(rh, R0, n + 1)
    tot = 0.0
    for a, b in zip(edges[:-1], edges[1:]):
        rr = (b - a)/2*xg + (a + b)/2
        tot += (b - a)/2*sum(w*r*r*h(*parts(M, r)[2:]) for r, w in zip(rr, wg))
    return rh, tot

def data(M):
    rh = horizon(M)
    f1h = parts(M, rh)[1]
    beta = 4*math.pi/f1h                     # period of the regular Euclidean section
    tail = 16*M**2/60.0**3                   # int_60^inf r^2 48M^2/r^6 dr (Schwarzschild there)
    _, GB = integral(M, lambda K, Ric2, R: K - 4*Ric2 + R*R)
    _, A = integral(M, lambda K, Ric2, R: K - Ric2)
    _, X = integral(M, lambda K, Ric2, R: 3*Ric2 - R*R)
    c = beta*4*math.pi/(2880*math.pi**2)
    return rh, beta, f1h, c*(GB + tail)*2880*math.pi**2/(32*math.pi**2), c*(A + tail), c*X

# 1. Commutative limit: integrated scalar anomaly = 1/45 per ln a, i.e. 1/90 per ln A
#    beta = 8 pi M, int_{2M}^inf 4 pi r^2 (48 M^2/r^6) dr = 8 pi/M, prefactor 1/(2880 pi^2)
assert F(8*4*2, 2880) == F(1, 45)
sen_scalar_per_ln_a = F(2, 90)               # Sen Eq. 1.2, weight of n_S
assert sen_scalar_per_ln_a/2 == F(1, 90)
assert F(2, 180) == F(1, 90)                 # 2 pi beta1 with beta1 = 1/(180 pi)

for x in (3.0, 4.0, 5.0):
    rh, beta, f1h, chi, I, X = data(x)
    # 2. Gauss-Bonnet: Euler number 2 on the regular NC section
    assert near(chi, 2.0, rel=1e-9)
    # 3. integrated anomaly = 1/45 + X (Gauss-Bonnet), X = int (3 Ric^2 - R^2) >= 0
    assert abs((I - 1/45) - X) <= 1e-6*X + 1e-15   # double precision floor ~1e-17
    assert X > 0
    # 4. X is O(e^{-2x^2}): far below the paper's O(e^{-x^2}) term
    paper = 4*x/math.sqrt(math.pi)*math.exp(-x*x)
    assert 45*X < {3.0: 0.11, 4.0: 1e-3, 5.0: 1e-6}[x]*paper
    # 5. the paper's Eq. coeff_1a bracket is 8 pi M/beta to leading order
    assert near(8*math.pi*x/beta - 1, 2*x/math.sqrt(math.pi)*(1 - 2*x*x)*math.exp(-x*x), rel=0.01)
    # 6. its final factor is (M/omega_h)(8 pi M/beta) = (2M/r_h)^2 exactly, omega_h = r_h^2 f'(r_h)/2
    omega = rh**2*f1h/2
    assert near((x/omega)*(8*math.pi*x/beta), (2*x/rh)**2, rel=1e-12)
    assert near((2*x/rh)**2 - 1, paper, rel=0.07)

# 7. the theta-dependent piece integrates to a constant, not a logarithm:
#    int_{x0}^inf (1/90)(4x/sqrt(pi)) e^{-x^2} d(ln x^2) = (4/90) erfc(x0)
x0 = 3.0
xs = np.linspace(x0, 12, 200001)
g = (1/90)*(4*xs/math.sqrt(math.pi))*np.exp(-xs**2)*2/xs
num = float(np.sum((g[1:] + g[:-1])/2*np.diff(xs)))
assert near(num, 4/90*math.erfc(x0), rel=1e-6)
assert 4/90*math.erfc(x0) < 1e-5

# 8. solar mass with sqrt(theta) = Planck length: x^2 ~ 8.4e75
x_sun = 1.989e30/2.176e-8
assert near(x_sun**2, 8.36e75, rel=0.01)
```

## What it assumes
- The sign of β̃₁. With Im ∫₀^{iβ} dt = β, the prefactor −M/(4πω) in [1, Eq. coeff_1] would make β̃₁ negative. [1] prints it positive, following its Ref. Modakex, which I did not open. The magnitude 1/90 is reproduced here; its sign is taken from [1].
- That the anomaly integral is the right object. The tunnelling rule that turns β̃₁ into an integrated trace anomaly is [1]'s (from Modakex), not derived here. Item 2 uses only the regular Euclidean section and Gauss–Bonnet.
- Sen's field weights come from `sen-coefficient-by-size.md` (Sen 2012 opened there, not reopened here).

## What it leaves open
- Whether any non-commutative strand counts states. The spectral action and κ-Minkowski strands in `survey/non-commutative-geometry/bh-entropy.md` have no Schwarzschild count either, so this problem's comparison is still unavailable for the approach.
- The regime M ≲ 5√θ, where [1]'s expansion fails and the NC metric approaches its extremal radius. There the prefactor in [1, Eq. corr_entr2] is not a coefficient of ln A at all.
- Adding gravitons in the same tunnelling scheme. If the rule is the integrated anomaly, it would give Sen's C_local (424/90 per ln a for the graviton) but still no ensemble term k. Not checked.

## Sources
1. Banerjee, Gangopadhyay & Modak 2009/2010, "Voros product, Noncommutative Schwarzschild Black Hole and Corrected Area Law", arXiv:0911.2123v2 (TeX e-print vorosNC.tex). **Opened** (whole text: Secs. 2–4 and the abstract).
2. Sen 2012, "Logarithmic Corrections to Schwarzschild and Other Non-extremal Black Hole Entropy in Different Dimensions", arXiv:1205.0971, Eq. 1.2. **Not opened this run**; used as transcribed and checked in `partial/sen-coefficient-by-size.md`.
3. Banerjee & Modak 2009 (Ref. Modakex of [1]), the tunnelling–trace-anomaly rule. **Not opened.**
