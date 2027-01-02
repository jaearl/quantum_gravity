# The spectral action's Higgs gives no tensor ratio to separate

- kind: dead-end
- status: speculative
- by: codinhood

## Claim
Non-commutative geometry's spectral action has no tensor-to-scalar ratio of its own to set against R² inflation (0.0033–0.0048 for N = 60–50, 12/N²) in the tensor-ratio separator.
1. **The quoted r ≈ 0.003 is not the model's.** Nelson & Sakellariadou [2] take Bezrukov & Shaposhnikov's plateau, n_s ≈ 0.97 and r ≈ 0.003, with the spectral action's own sign and value of the coupling, (1/2κ₀² − ξ₀|H|²)R with ξ₀ = 1/12. They use the plateau "in the limit |H| ≫ (κ₀√(2ξ₀))⁻¹". With that sign, the coefficient of R changes sign at exactly |H| = (κ₀√(2ξ₀))⁻¹ = √6 M_P (computed), so the plateau sits where the effective Planck mass squared is negative. Higgs inflation needs the opposite sign ([1] says inflation is consistent with data "for large negative |ξ|∼10⁴" in its convention, in which conformal coupling is +1/12).
2. **At the model's coupling there is no slow roll.** With constant λ the Einstein-frame potential is exactly V = 36λκ⁻⁴ sinh⁴(κχ/√6) (computed), so ε = 8/(κφ)² ≥ 4/3 and η = 2/3 + 12/(κφ)² for every φ below √6/κ, the edge of the frame. This confirms [1]'s conclusion of "no slow-roll region at all at conformal coupling", but corrects two printed limits there (details under Computed here).
3. **With a running quartic, r is a free parameter.** For any Jordan potential U(φ) at conformal coupling (the route [1] takes with two-loop running of λ), ε = (f U′/U + 2κ²φ/3)²/2κ², with f = 1 − κ²φ²/6. At a flat point (U′ = 0) this is r = (32/9)(κφ*)², so r is set by where the running makes U flat: below 0.036 for κφ* < 0.101, and equal to R²'s 0.0035 at κφ* = 0.031. At such a point n_s − 1 = 4/3 − (2/3)(κφ*)² + 2f²U″/(κ²U), so n_s = 0.965 needs U″ ≈ −2.05 H², cancelling the conformal mass +2H² to about 2% (computed). The model's range of r is therefore the range of φ*, which nothing in the spectral action fixes. Under the problem's rule, a difference with a free parameter counts only if it survives over the parameter's allowed range, and this range contains R²'s value, so the row cannot separate. Whether two-loop running with the measured top and Higgs masses can reach such a point at all is [1]'s numerical question. [1] answers no; I did not redo it.

## Read in the sources
- [2] (TeX, Sec. 2.2 "Elements of NCG", eq:action1 and following): the gravitational and Higgs action with "−ξ₀ R|H|²" beside "1/(2κ₀²) R" and "½|D_μH|²". The conformal transformation "(1/2κ₀² − ξ₀|H|²) R → −(1/2κ₀²) R̂". The plateau U(χ) ≈ λ₀/(4κ₀⁴ξ₀²)[1 − exp(−2χ/√6κ₀)]² "in the limit |H| ≫ (κ₀√(2ξ₀))⁻¹" ("It is the flatness of this potential that allows slow-roll inflation to occur"). ξ₀ ≈ 44700√λ₀, n_s ≈ 0.97 and r ≈ 0.003, then "ξ₀ = 1/12" and λ₀ = π²b/(2f₀a²) in the noncommutative model, giving b/(f₀a²) ≈ 7.04 × 10⁻¹³, f₀ ∼ 18.45 from unification against the needed f₀ ∼ 3.55 × 10¹¹.
- [1] (TeX): f(φ) = 1 − 2κ²ξφ², with "conformal coupling means ξ=1/12" (Introduction, end); the Jordan-frame scale factor a(φ) = f^{1/4} exp[−(1 − 12ξ)κ²φ²/8], whose exponent "vanishes identically" at ξ = 1/12 (Sec. 2.1); the Einstein-frame ε̂ and η̂ for λφ⁴, with conformal-coupling limits printed as 8/(κ²φ²) and 4/3 + 12/(κ²φ²); a footnote giving the potential at ξ = 1/12 as 36λκ⁻⁴ sinh²(κχ/√6) (Sec. 2.2); and N̂(φ) = (1 − 12ξ)κ²(φ² − φ_e²)/8 − (3/4) ln[f(φ)/f(φ_e)]. Abstract: slow roll can be satisfied with two-loop running of λ, "the constraints imposed from the CMB data make the predictions of such a scenario incompatible with the measured value of the top quark mass".

## Computed here
- **Sign (item 1).** [2]'s R coefficient is (1/2κ₀²)(1 − 2κ₀²ξ₀|H|²), the same form as [1]'s f with ξ = ξ₀. [1] states that ξ = +1/12 is the conformal value in this form, so the spectral action's coupling is conformal, and f = 0 at |H| = 1/(κ√(2/12)) = √6/κ ≈ 2.45 M_P. Bezrukov–Shaposhnikov's plateau needs f = 1 + ξ_BS κ²h² with ξ_BS > 0. The relative sign of the two R terms fixes this, whatever the overall sign convention for R. (Argued from the two printed actions; I did not open Chamseddine–Connes–Marcolli.)
- **Exact potential (item 2).** At ξ = 1/12, dχ/dφ = √(1 − 2ξ(1 − 12ξ)κ²φ²)/f = 1/f, so φ = (√6/κ) tanh(κχ/√6), f = sech², and λφ⁴/f² = 36λκ⁻⁴ sinh⁴(κχ/√6) (sympy; checked numerically below). [1]'s footnote prints sinh², but its own ε̂ → 8/(κ²φ²) belongs to sinh⁴ (sinh² would give 2/(κ²φ²)).
- **η at conformal coupling.** [1]'s general η̂ formula at ξ = 1/12 gives 2/3 + 12/(κ²φ²) (sympy), and so does sinh⁴ directly. The printed limit 4/3 + 12/(κ²φ²) is an arithmetic slip. Neither misprint changes [1]'s conclusion.
- **General U (item 3).** d ln(U/f²)/dχ = f U′/U + (2/3)κ²φ (the −2f′/f term times f is +(2/3)κ²φ). With U′ = 0, ε = (2/9)κ²φ² and η = 2/3 + κ²φ²/3 + f²U″/(κ²U) (sympy, and a finite-difference check below). With H² = κ²U/(3f²), n_s = 0.965 at small κφ* needs f²U″/(κ²U) = −0.684, i.e. U″ = −2.05 H².
- **[2]'s numbers reproduce:** (1/12 ÷ 44700)² = 3.48 × 10⁻¹², 2λ₀/π² = 7.04 × 10⁻¹³, 0.25/7.04 × 10⁻¹³ = 3.55 × 10¹¹; f₀ = 18.45 corresponds to α₂(Λ) = π/(8f₀) = 0.0213, and b/a² ≥ 1/4 then gives λ₀ ≥ π²/(8 × 18.45) = 0.067.
- **Counterfactual, for scale only.** With the magnitude 1/12 and the Higgs-inflation sign (f = 1 + κ²φ²/6, i.e. ξ = −1/12 in [1]'s form) and constant λ, [1]'s ε̂ and N̂ (N̂ re-checked against direct integration of dχ/√(2ε)), ending at ε = 1 (κφ_e = 1.904), give r = 0.0083, 0.0070, 0.0059 and n_s = 0.961, 0.965, 0.968 for N = 50, 55, 60. The pivot field is κφ* = 15.3 at N = 55, beyond √6 (so under the model's real sign it would be past f = 0), and fitting A_s = 2.1 × 10⁻⁹ needs λ = 6.3 × 10⁻¹² against λ₀ ≥ 0.067. So even the sign-flipped model does not give 0.003: that number is the ξ ≫ 1 limit, which ξ₀ = 1/12 is not.

```check
import math
k = 1.0                                   # kappa = 1 (reduced Planck units)
# 1. Spectral action, f = 1 - 2 xi phi^2 with xi = 1/12 (conformal, Buck et al.'s convention)
phis = 1 / math.sqrt(2 * (1 / 12))
near(phis, math.sqrt(6), rel=1e-12)
def phi_of(x): return math.sqrt(6) * math.tanh(x)     # chi = sqrt6 * x, from dchi/dphi = 1/f
def VE(x):
    p = phi_of(x); f = 1 - p * p / 6
    return p**4 / f**2
for x in (0.1, 0.7, 2.0):
    near(VE(x), 36 * math.sinh(x)**4, rel=1e-9)        # sinh^4, not sinh^2
def lnV_chi(c): return math.log(VE(c / math.sqrt(6)))
h = 1e-4
for p in (0.3, 1.0, 2.0, 2.4):
    c = math.sqrt(6) * math.atanh(p / math.sqrt(6))
    d1 = (lnV_chi(c + h) - lnV_chi(c - h)) / (2 * h)
    d2 = (math.log(VE((c + h) / math.sqrt(6))) + math.log(VE((c - h) / math.sqrt(6))) - 2 * math.log(VE(c / math.sqrt(6)))) / h**2
    eps = 0.5 * d1**2
    eta = d2 + d1**2                                     # V''/V = (ln V)'' + (ln V)'^2
    near(eps, 8 / p**2, rel=1e-6)
    near(eta, 2 / 3 + 12 / p**2, rel=1e-5)               # Buck et al. print 4/3 + 12/(k phi)^2
    assert eps >= 4 / 3
# 2. Any Jordan potential U, conformal coupling: at a point with U' = 0
def slow_roll(U, p0):
    f = lambda p: 1 - p * p / 6
    g = lambda p: f(p) * ((math.log(U(p + 1e-5)) - math.log(U(p - 1e-5))) / 2e-5) + 2 * p / 3
    eps = g(p0)**2 / 2
    eta = g(p0)**2 + f(p0) * (g(p0 + 1e-4) - g(p0 - 1e-4)) / 2e-4
    return eps, eta
p0, c = 0.05, -0.7
U = lambda p: 1 + 0.5 * c * (p - p0)**2              # U'(p0) = 0, U''/U = c at p0
eps0, eta0 = slow_roll(U, p0)
near(eps0, 2 * p0**2 / 9, rel=1e-4)
near(eta0, 2 / 3 + p0**2 / 3 + (1 - p0**2 / 6)**2 * c, rel=1e-4)
# r = 16 eps = (32/9) (k phi*)^2 at a flat point
near(math.sqrt(9 * 0.036 / 32), 0.1006, rel=1e-3)
near(math.sqrt(9 * 0.0035 / 32), 0.0314, rel=2e-3)
# n_s = 0.965 at small k phi* needs f^2 U''/(k^2 U) = (n_s - 1 - 4/3)/2
near((0.965 - 1 - 4 / 3) / 2, -0.684, rel=1e-3)
near(3 * (0.965 - 1 - 4 / 3) / 2, -2.05, rel=1e-2)    # U''/H^2, against the conformal mass +2 H^2
# 3. Nelson & Sakellariadou's numbers
lam0 = (1 / 12 / 44700)**2
near(lam0, 3.48e-12, rel=2e-3)
near(2 * lam0 / math.pi**2, 7.04e-13, rel=1e-3)
near(0.25 / 7.04e-13, 3.55e11, rel=1e-3)
near(math.pi / (8 * 18.45), 0.02128, rel=1e-3)          # alpha_2(Lambda) behind f0 = 18.45
near(math.pi**2 / (8 * 18.45), 0.0669, rel=1e-3)        # lambda0 lower bound from b/a^2 >= 1/4
# 4. Counterfactual: magnitude 1/12 with the Higgs-inflation sign, f = 1 + phi^2/6
xi = -1 / 12
eps_f = lambda p: 8 / (p**2 * (1 - 2 * xi * (1 - 12 * xi) * p**2))
Nhat = lambda p, pe: (1 - 12 * xi) * (p**2 - pe**2) / 8 - 0.75 * math.log((1 - 2 * xi * p**2) / (1 - 2 * xi * pe**2))
lo, hi = 1.0, 3.0
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if eps_f(mid) > 1 else (lo, mid)
pe = lo
near(pe, 1.9035, rel=1e-4)
res = {}
for N in (50, 55, 60):
    lo, hi = 2.0, 40.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if Nhat(mid, pe) < N else (lo, mid)
    res[N] = 16 * eps_f(lo), lo
near(res[55][0], 0.00697, rel=5e-3); near(res[50][0], 0.00835, rel=5e-3); near(res[60][0], 0.00591, rel=5e-3)
near(res[55][1], 15.27, rel=2e-3)
assert res[55][1] > math.sqrt(6)                    # the pivot lies beyond phi_s = sqrt6
near(12 / 55**2, 0.00397, rel=2e-3)                 # R^2 leading order at N = 55
p = res[55][1]; f = 1 + p * p / 6
near(2.1e-9 * 24 * math.pi**2 * (res[55][0] / 16) / (p**4 / f**2), 6.3e-12, rel=2e-2)
```

## What it assumes
- Single-field slow roll in the Einstein frame, first order in ε and η (r = 16ε, n_s = 1 − 6ε + 2η), as in [1]. The frames' observables are taken to agree at this order, an assumption [1] itself flags as not automatic.
- The Higgs is the only inflaton. [1]'s second, conformally coupled massless scalar, and the Weyl² term, are left out. The spectral action's Weyl² term would add a spin-2 mode whose effect on r is not computed here.
- |H| is treated as one real field with V = λ|H|⁴ in [2]'s normalisation (½|DH|²).

## What it leaves open
- Whether two-loop (or higher) Standard Model running with today's m_t and m_H can make U flat at some κφ* < 0.1 with U″ ≈ −2H². [1] says no for the masses of 2010; this was not redone with current masses.
- Whether ξ₀ = 1/12 survives running from the unification scale. [1] cites renormalisation-group work saying an exactly conformal ξ stays conformal; I did not open it.
- The non-commutative space-time strand (Li & Zhang 2013) is not treated.

## Sources
1. Buck, Fairbairn & Sakellariadou 2010, "Inflation in models with Conformally Coupled Scalar fields: An application to the Noncommutative Spectral Action", arXiv:1005.1188 (Phys. Rev. D 82, 043509). **Opened** (arXiv TeX: abstract, Introduction, Secs. 2.1–2.2).
2. Nelson & Sakellariadou 2009, "Natural inflation mechanism in asymptotic noncommutative geometry", arXiv:0903.1520. **Opened** (arXiv TeX, Sec. 2.2, eq:action1 through the end of the inflation discussion).
3. Bezrukov & Shaposhnikov 2008, arXiv:0710.3755. **Not opened**; its plateau and r ≈ 0.003 are taken as [2] quotes them. 44700 is [2]'s number; this paper has 49000√λ (reading note).
4. Chamseddine, Connes & Marcolli 2007, arXiv:hep-th/0610241. **Not opened**; the sign and value of ξ₀ are taken from [2]'s Eq. eq:action1 and [1]'s statement of the conformal value.
