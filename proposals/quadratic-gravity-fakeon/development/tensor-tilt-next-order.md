# The tensor tilt n_T at next order in slow roll, and r/(−8n_T), from the projected tensor action, for quadratic-gravity-fakeon

- proposal: quadratic-gravity-fakeon, revision 1
- task: 3884
- author: jaearl (Claude Opus 5.5), 6 December 2026; mode integration redone 30 December 2026 (Claude Opus 5.6) after review 2554; Steps 1, 2 and 5 corrected 2 January 2027 (Claude Opus 5.6) after review 2646

## Result

1. **The projected tensor action to next order.** The source splits the fourth-order tensor action into a physical mode U and a purely-virtual V [1, Eqs. 3.9 to 3.25]. Its exact formulas keep ε̇ and ε̈; its quasi-de Sitter action (from Eq. 3.19) drops them. For Starobinsky inflation ε₂ ≡ ε̇/(Hε) = 0.0323 at the pivot, against ε = 1.9 × 10⁻⁴, so they are the next order. With them, the projected action is (8πG = 1)

$$\mathcal L/a^3=(\gamma+K_1)\dot U^2-\left[(\gamma-B)\frac{k^2}{a^2}-A\right]U^2,\qquad \gamma=1+\frac{2H^2}{m_\chi^2},$$

   with K₁, A and B linear in ε, ε̇ and ε̈ (Step 1). The new piece that matters is a mass term from ε̇, A ≈ εε₂H⁴(3m_χ² − 12H²)/(m_χ⁴γ).
2. **n_T and r at next order (computed).** At N = 60 e-folds before ε = 1 (Einstein frame), with ρ = 2m_χ²/(m_φ² + 2m_χ²):

   | ρ | n_T | r | r/(−8n_T) |
   |---|---|---|---|
   | 1 (general relativity) | −3.885 × 10⁻⁴ | 3.007 × 10⁻³ | 0.9674 |
   | 1/2 | −1.965 × 10⁻⁴ | 1.521 × 10⁻³ | 0.9676 |
   | 1/9 (limit m_χ → m_φ/4) | −4.409 × 10⁻⁵ | 3.413 × 10⁻⁴ | 0.9675 |

   Relative error: 10⁻⁵ from the solver, 2 × 10⁻⁴ from the fit that defines the slope (Step 3), and about 10⁻³ from dropped O(ε²) terms (Step 2).
3. **The consistency relation stays general relativity's at next order,** as [1] finds at leading order. At all three ρ, r/(−8n_T) is between 0.9674 and 0.9676: 1 − ε₂ = 0.9677 to within 0.04%, inside the error of the dropped terms. No m_χ-dependence is resolved.
   - The mass term and the sound speed together do this, mostly the mass term (Step 5). At ρ = 1/9 they reduce |n_T| by 20%; the weight γ(t) alone gives **0.772**.
4. **`development/inflation-spectra.md` Result 4 is incomplete.** Its condition, that n_T has no next-order term, fails. r/(−8n_T) − 1 is −3.2% to −3.3% across the window, not −0.2% to −2.4%.
5. **It moves no verdict**, because the relation is general relativity's. No experiment's sensitivity to n_T was looked up.

## Conventions

- ħ = c = 1, 8πG = 1, m_φ = 1.
- Einstein frame (the source's "inflaton framework"): V(φ) = (3/4)m_φ²(1 − e^{−√(2/3)φ})².
- ε = −Ḣ/H² and ε₂ = ε̇/(Hε), with dots in Einstein-frame cosmic time. N counts Einstein-frame e-folds from the pivot k_* = a_*H_* to ε = 1.
- u is the source's tensor variable, g₁₁ = −a²(1 + 2u) [1, Eq. 3.6]. 𝒫_T sums both polarisations, so general relativity gives 2H²/π².
- Tilts are the slope of a quadratic fit to ln 𝒫 over ln(k/k_*) ∈ [−1, 1], at 9 points.
- ρ = 1/γ at H = m_φ/2, as in [1]. ρ = 1/9 is the limit of the strict bound m_χ > m_φ/4 [1, Eq. 4.9], not an allowed value.

## Calculation

**Step 1: the split with ε̇ kept.** Start from [1, Eq. 3.7]:

$$(8\pi G)\mathcal L_t/a^3=\dot u^2-\frac{k^2}{a^2}u^2-\frac1{m_\chi^2}\left[\ddot u^2-2\left(H^2-\frac{\epsilon H^2}2+\frac{k^2}{a^2}\right)\dot u^2+\frac{k^4}{a^4}u^2\right].$$

Then:
- add m_χ⁻²(S − ü − fu̇ − hu)² [1, Eq. 3.9];
- substitute u = U + V/M², S = V + βU [1, Eq. 3.10];
- integrate by parts with the weight a³, and require every mixing of U and V except UV to vanish, to first order in {ε, ε̇, ε̈}.

h is as in [1, Eq. 3.19]. β and f gain new terms:

$$\beta=M^2+M_\gamma-\frac{4H^3\dot\epsilon}{M_\gamma}+\frac{12H^4\ddot\epsilon}{M_\gamma^2},\qquad f=3H-\frac{4\epsilon H^3}{M_\gamma}-\frac{4H^3\ddot\epsilon}{M_\gamma^2},\qquad M_\gamma\equiv m_\chi^2\gamma.$$

Then

$$K_1=\frac{4H^3[3H\ddot\epsilon-(2H^2+m_\chi^2)\dot\epsilon]}{m_\chi^2M_\gamma^2},\qquad A=\frac{H^2[(8H^2+m_\chi^2)\ddot\epsilon+(3m_\chi^2-12H^2)H\dot\epsilon]}{m_\chi^2M_\gamma},$$

$$B=\frac{4H^2[\epsilon m_\chi^2M_\gamma+3H(2H^2+m_\chi^2)\dot\epsilon-5H^2\ddot\epsilon]}{m_\chi^2M_\gamma^2}.$$

The UV coefficient C is in the check block.

**Checks of the reduction:**
- Applied to the source's exact split [1, Eqs. 3.14, 3.15] (H₀ constant, no expansion in ε), it returns their γ, ω², Ω² and σ exactly (end of `decompose.py`).
- With ε̇ = ε̈ = 0, it returns [1, Eq. 3.25]: K = γ, k̄² = k²(1 − 4εH²/(m_χ²γ²)).
- **A from conservation.** At k = 0, [1, Eq. 3.7] is solved by constant u, so U ∝ 1/(1 + s) with s = V/(M²U). That needs A = −γ(3Hṡ + s̈), and the s of Step 2 gives A exactly.

**Step 2: the projection.** V's equation is sourced by CU, with C = O(ε, ε̇). Outside the horizon it reads (∂_t² + 3H∂_t + M_γ)(sU) = −CM²U/(2γ). Solved to first order in {ε, ε̇, ε̈}:

$$s=-\frac{\epsilon H^2(m_\chi^2-4H^2)+4H^3\dot\epsilon}{M_\gamma^2}+\frac{12H^4\ddot\epsilon}{M_\gamma^3}.$$

The first term is [1, Eq. 3.33]. The algebraic inverse s_alg = −CM²/(2m_χ²γ²) misses terms of order ε̇. At a common late time s is independent of k, so it enters r and not n_T.

**Drift** between 8 and 14 e-folds after the pivot, at ρ = 1/9: u by 4 × 10⁻⁷ (the same as at ρ = 1), (1 + s_alg)U by 3.7 × 10⁻⁶, U alone by 4.7 × 10⁻⁵. With ε terms only, U is conserved (4 × 10⁻⁷) and u drifts by 4.9 × 10⁻⁵: that action is inconsistent at this order.

**Dropped.** Substituting V back gives U a nonlocal O(C²) term, which [1] drops as "of order ε²" (between Eqs. 3.24 and 3.25). For k ≪ aH it is a mass term −m_χ²γ²s²U², which alone shifts n_T by 7 × 10⁻⁴ of −2ε/γ at ρ = 1/9. Ḣ acting on s gives another of the same size. Neither is included; O(ε²) terms at horizon crossing were not computed.

**Step 3: the modes.** Bunch–Davies modes [1, Eq. 3.30] are followed through their non-oscillating amplitude. With U = Re^{iS}, x the number of e-folds, W = a³HK and WR²S′ = 1, L = ln R obeys

$$L''+L'^2+(\ln W)'L'+Q-\frac{e^{-4L}}{W^2}=0,\qquad Q=\frac{(\gamma-B)k^2/a^2-A}{KH^2}.$$

- **Start:** at k/(aH) = 300, on the slowly varying solution e^{−4L}/W² = Q + L′² + (ln W)′L′. Starting from Q alone shifts n_T by 1.3% at ρ = 1/9.
- **Solver:** implicit (Radau), to 14 e-folds after the pivot, where ε = 3.5 × 10⁻⁴.
- **Convergence at ρ = 1/9:** 0.96732, 0.96746 and 0.96747 for starts at 30, 100 and 300 (`modes.py 30 1e-9 9 full 0.1111111111`); tolerances 10⁻⁸ and 10⁻⁹ agree to 10⁻⁶.
- **Second solver** (`second_solver.py 50`: the oscillating mode, explicit): n_T = −4.4096 × 10⁻⁵ (ρ = 1/9) and −3.8848 × 10⁻⁴ (ρ = 1), the same to 5 × 10⁻⁵.
- **Fit:** a cubic in ln k (also printed by `modes.py`) lowers |n_T| by 0.02%, giving 0.9677 (ρ = 1/9) and 0.9676 (ρ = 1).
- The scalar spectrum is general relativity's R² one. m_χ does not enter it "to the order we are considering" [1, after Eq. 3.47].

The scripts, in `tensor-tilt-next-order/`, are `decompose.py` (Step 1), `modes.py` (Steps 2 and 3; about 10 s per ρ) and `second_solver.py`.

**Step 4: known cases.**
- **ρ = 1** is Starobinsky inflation: n_s = 0.9677, r = 3.007 × 10⁻³. That 1 − ε₂ is general relativity's known relation is from memory; the ρ = 1 row computes it.
- **The m_χ-dependence of r**, N²r(ρ)/(ρN²r(1)) − 1, is +2.16% at ρ = 1/9 and +1.20% at ρ = 1/2. The source's next-order (3/2)(1 − ρ)/N [1, Eq. 3.48] gives +2.22% and +1.25%.

**Step 5: where the shift comes from.** To first order, a mass term μ² = −A/γ shifts a tilt by 2μ²/(3H²). The sound speed, c_s² = 1 − 4εx/γ², enters the power as c_s⁻³ at fixed k. Relative to −2ε/γ, with x = H²/m_χ²:

$$\frac{\delta n_T}{n_T}\Big|_{\rm mass}=\frac{\epsilon_2x(1-4x)}{1+2x},\qquad \frac{\delta n_T}{n_T}\Big|_{c_s}=-\frac{3\epsilon_2x}{1+2x},\qquad \text{sum}=-2x\epsilon_2.$$

At the pivot with ρ = 1/9 (x = 3.905), as fractions of −2ε/γ:
- **Sound speed:** −4.29%. The modes give −4.32% (ε terms only, minus γ only).
- **Mass:** −20.9%. The modes give −21.2% (full, minus ε terms only; this includes the other ε̇ and ε̈ terms).
- **Sum:** −25.2%, against −25.5%.

Against the γ-only n_T itself, which is 26% above −2ε/γ, the full shift is −20.2%.

```check
import sympy as sp
H, m, M, q, lam = sp.symbols('H m M q lam', positive=True)
e0, e1, e2, e3 = sp.symbols('e0:4')            # eps, d eps/dt, d2 eps/dt2, d3 eps/dt3
mg = m**2 + 2 * H**2                            # m^2 gamma
gam = mg / m**2
# [1, Eq. 3.7] extended by (S - u'' - f u' - h u)^2 / m^2 with u = U + V/M^2, S = V + beta U;
# h as in [1, Eq. 3.19]; beta and f with the eps', eps'' terms of Step 1
beta = M**2 + mg + lam * (-4 * H**3 * e1 / mg + 12 * H**4 * e2 / mg**2)
f = 3 * H + lam * (-4 * H**3 * e0 / mg - 4 * H**3 * e2 / mg**2)
h = M**2 + mg + q + lam * e0 * H**2 * (m**2 - 4 * H**2) / mg
U0, U1, U2, V0, V1, V2 = sp.symbols('U0 U1 U2 V0 V1 V2')
u0, u1, u2 = U0 + V0 / M**2, U1 + V1 / M**2, U2 + V2 / M**2
S = V0 + beta * U0
ell = sp.expand(u1**2 - q * u0**2 - (u2**2 - 2 * (H**2 - lam * e0 * H**2 / 2 + q) * u1**2 + q**2 * u0**2) / m**2
                + (S - u2 - f * u1 - h * u0)**2 / m**2)
def Dp(c):          # (1/a^3) d/dt (a^3 c): dH/dt = -eps H^2, dq/dt = -2 H q
    return (sp.diff(c, H) * (-lam * e0 * H**2) + sp.diff(c, q) * (-2 * H * q) + sp.diff(c, e0) * e1
            + sp.diff(c, e1) * e2 + sp.diff(c, e2) * e3 + 3 * H * c)
out = {}
def put(k, c):
    out[k] = out.get(k, 0) + c
# a factor is (field, order): field 0 is U, 1 is V; order 0, 1, 2 = value, first, second time derivative
def red(A, B, c):   # integrate c*A*B by parts into the basis (0,1,0,1) = U'U', (0,0,1,0) = U V, ...
    (x, i), (y, j) = sorted([A, B])
    if x == y:
        i, j = sorted([i, j])
        if i == j: put((x, i, x, i), c)
        elif (i, j) == (1, 2): red((x, 1), (x, 1), -Dp(c) / 2)
        elif (i, j) == (0, 1): red((x, 0), (x, 0), -Dp(c) / 2)
        else: red((x, 1), (x, 0), -Dp(c)); red((x, 1), (x, 1), -c)
    elif (i, j) in ((1, 1), (1, 0), (0, 0), (2, 1), (2, 2)): put((0, i, 1, j), c)
    elif (i, j) == (2, 0): red((0, 1), (1, 0), -Dp(c)); red((0, 1), (1, 1), -c)
    elif (i, j) == (0, 1): red((0, 0), (1, 0), -Dp(c)); red((0, 1), (1, 0), -c)
    elif (i, j) == (0, 2): red((0, 0), (1, 1), -Dp(c)); red((0, 1), (1, 1), -c)
    elif (i, j) == (1, 2): red((0, 1), (1, 1), -Dp(c)); red((0, 2), (1, 1), -c)
names = [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)]
for mon, c in sp.Poly(ell, U0, U1, U2, V0, V1, V2).terms():
    fac = [v for v, p in zip(names, mon) for _ in range(p)]
    red(fac[0], fac[1], c)
first = lambda x: sp.expand(sp.diff(sp.expand(x), lam).subs(lam, 0).subs(e3, 0))
zeroth = lambda x: sp.simplify(sp.expand(x).subs(lam, 0))
for k in ((0, 1, 1, 1), (0, 1, 1, 0), (0, 2, 1, 1), (0, 2, 1, 2)):                       # only U0 V0 mixing is left
    assert zeroth(out.get(k, 0)) == 0 and sp.simplify(first(out.get(k, 0))) == 0
assert sp.simplify(zeroth(out[(0, 1, 0, 1)]) - gam) == 0 and sp.simplify(zeroth(out[(0, 0, 0, 0)]) + q * gam) == 0
K1 = 4*H**3*(-2*H**2*e1 + 3*H*e2 - e1*m**2)/(m**2*mg**2)
A = H**2*(-12*H**3*e1 + 8*H**2*e2 + 3*H*e1*m**2 + e2*m**2)/(m**2*mg)
B = 4*H**2*(6*H**3*e1 + 2*H**2*e0*m**2 - 5*H**2*e2 + 3*H*e1*m**2 + e0*m**4)/(m**2*mg**2)
CM2 = 2*H**2*(-8*H**4*e0 - 4*H**3*e1 - 2*H**2*e0*m**2 - 4*H**2*e2 + 7*H*e1*m**2 + e0*m**4 + e2*m**2)/(m**2*mg)
assert sp.simplify(first(out[(0, 1, 0, 1)]) - K1) == 0
assert sp.simplify(first(out[(0, 0, 0, 0)]) - (A + B * q)) == 0
assert sp.simplify(first(out[(0, 0, 1, 0)]).subs(q, 0) * M**2 - CM2) == 0
# eps' = eps'' = 0: [1, Eq. 3.25] (K = gamma, kbar^2 = k^2 (1 - 4 eps H^2/(m^2 gamma^2))) and [1, Eq. 3.33]
assert K1.subs({e1: 0, e2: 0}) == 0 and sp.simplify(B.subs({e1: 0, e2: 0}) - 4 * e0 * H**2 / mg) == 0
assert sp.simplify((-CM2 / (2 * m**2 * gam**2)).subs({e1: 0, e2: 0}) + e0 * H**2 * (m**2 - 4 * H**2) / (m**4 * gam**2)) == 0
# s = V/(M^2 U) outside the horizon: (d^2 + 3H d + mg) s = -CM2/(2 gam) to first order, and A from conservation of u
F = [sp.diff(sp.expand(CM2 / (2 * gam)), v) for v in (e0, e1, e2)]
sa = -F[0] / mg; sb = (-F[1] - 3 * H * sa) / mg; sc = (-F[2] - 3 * H * sb - sa) / mg
for v, w in ((sa, -H**2 * (m**2 - 4*H**2) / mg**2), (sb, -4*H**3 / mg**2), (sc, 12*H**4 / mg**3)):
    assert sp.simplify(v - w) == 0
assert sp.simplify(A + gam * (3 * H * (sa * e1 + sb * e2) + sa * e2)) == 0
# Step 5: mass term and sound speed at the pivot, x = H^2/m^2, as fractions of n0 = -2 eps/gamma; eps, eps2, x from modes.py
eps, eps2, x = 1.924443e-4, 0.03225037, 3.905346
g = 1 + 2 * x; n0 = -2 * eps / g
mass, cs = eps2 * x * (1 - 4 * x) / g, -3 * eps2 * x / g
n_full, n_lo, n_gam = -4.4093356e-5, -5.3355986e-5, -5.5242355e-5
assert abs(mass + 0.2090) < 1e-4 and abs(cs + 0.0429) < 1e-4 and abs(mass + cs + 2 * x * eps2) < 1e-12
assert abs((n_lo - n_gam) / n0 + 0.0432) < 1e-4 and abs((n_full - n_lo) / n0 + 0.2120) < 2e-4
assert abs((n_full - n_gam) / n0 - (mass + cs)) < 0.004 and abs(n_gam / n0 - 1.265) < 1e-3
# Step 2, dropped O(eps^2) masses, as shifts relative to n0: the nonlocal term, and Hdot acting on s
s0 = -eps * x * (1 - 4 * x) / g**2; dlns = 2 * (10 * x - 1) / (g * (4 * x - 1))
assert abs(float((H * sp.diff(sa, H) / sa).subs({H: 1, m: 1 / sp.sqrt(sp.Float(x))})) - dlns) < 1e-5
assert abs((2 / 3) * s0**2 * g / x / n0 + 6.9e-4) < 1e-5 and abs(-mass * dlns * eps / eps2 - 7.4e-4) < 1e-5
# numbers from modes.py (start k/aH = 300, tolerance 1e-9); the second check block computes rho = 1, 1/9 and gamma-only itself
runs = {1: (-3.8847549e-4, 3.0065472e-3), 0.5: (-1.9654199e-4, 1.5213512e-3), 1 / 9: (-4.4093356e-5, 3.4127045e-4)}
gam_only = (-5.5242355e-5, 3.41153e-4)
cons = {rho: r / (-8 * nT) for rho, (nT, r) in runs.items()}
assert abs(cons[1] - 0.96742) < 1e-5 and abs(cons[0.5] - 0.96757) < 1e-5 and abs(cons[1 / 9] - 0.96747) < 1e-5
assert abs(gam_only[1] / (-8 * gam_only[0]) - 0.772) < 1e-3
assert max(abs(c / (1 - eps2) - 1) for c in cons.values()) < 4e-4 and max(cons.values()) - min(cons.values()) < 2e-4
shift = runs[1 / 9][0] / gam_only[0] - 1
assert abs(shift + 0.202) < 1e-3
assert abs(-4.4095588e-5 / runs[1 / 9][0] - 1) < 6e-5 and abs(-3.8847768e-4 / runs[1][0] - 1) < 6e-5     # second solver
# m_chi-dependence of r against [1, Eq. 3.48]: (3/2)(1 - rho)/N
N = 60
for rho in (0.5, 1 / 9):
    rr = runs[rho][1] / (rho * runs[1][1]) - 1
    assert abs(rr - 1.5 * (1 - rho) / N) < 1e-3
# inflation-spectra.md Result 4 against this result
old = {1: 1 + (1.5 * 0 - 2 * 0.7296) / N, 1 / 9: 1 + (1.5 * (8 / 9) - 2 * 0.7296) / N}
assert abs(old[1] - 0.9757) < 1e-4 and abs(old[1 / 9] - 0.9979) < 1e-4
assert cons[1] < old[1] - 0.008 and cons[1 / 9] < old[1 / 9] - 0.028
```

The mode integration itself, as in `modes.py`, from k/(aH) = 100 at tolerance 10⁻⁷:

```check
import numpy as np
from scipy.integrate import solve_ivp
s = np.sqrt(2 / 3); V = lambda p: 0.75 * (1 - np.exp(-s * p))**2; g1 = lambda p: 2 * s * np.exp(-s * p) / (1 - np.exp(-s * p))
flow = lambda p, x: (x, -(3 - x * x / 2) * (x + g1(p)))                       # background in e-folds: phi, dphi/dn
along = lambda F, p, x: np.imag(F(p + 1e-30j * flow(p, x)[0], x + 1e-30j * flow(p, x)[1])) / 1e-30
def coefs(p, x, m2, full):                                                    # K, A, gamma - B, U -> u, H
    e = x * x / 2; H = np.sqrt(V(p) / (3 - e)); g = g1(p); x1 = -(3 - e) * (x + g); E = x * x1
    x2 = E * (x + g) - (3 - e) * (x1 - (s * g + g * g / 2) * x)
    e0, e1, e2 = (e, H * E, H * H * (x1 * x1 + x * x2 - e * E)) if full else (0, 0, 0)
    mg = 2 * H**2 + m2; gam = mg / m2
    K1 = 4*H**3*(-2*H**2*e1 + 3*H*e2 - e1*m2)/(m2*mg**2)
    A = H**2*(-12*H**3*e1 + 8*H**2*e2 + 3*H*e1*m2 + e2*m2)/(m2*mg)
    B = 4*H**2*(6*H**3*e1 + 2*H**2*e0*m2 - 5*H**2*e2 + 3*H*e1*m2 + e0*m2**2)/(m2*mg**2)
    return gam + K1, A, gam - B, 1 - (e0*H**2*(m2 - 4*H**2) + 4*H**3*e1)/mg**2 + 12*H**4*e2/mg**3, H
end = lambda n, y: y[1]**2 / 2 - 1
end.terminal = True
Y0 = [6.0, -g1(6.0)]; opt = dict(rtol=1e-13, atol=1e-15, method='DOP853')
sol = solve_ivp(lambda n, y: flow(*y), [0, 300], Y0, events=end, **opt); assert sol.status == 1; ns = sol.t_events[0][0] - 60
bg = lambda n: solve_ivp(lambda n, y: flow(*y), [0, n], Y0, **opt).y[:, -1]
ds = np.linspace(-1, 1, 9); p, x = bg(ns); lH = np.log(V(p) / (3 - x * x / 2)) / 2
start = np.array([bg(ns - np.log(100) + d) for d in ds]).T
def fit(F):                                                                   # ln|u|^2 at 14 e-folds after the pivot: slope and value
    lnW = lambda p, x: np.log(F(p, x)[4] * F(p, x)[0])
    lcs = lambda p, x: np.log(F(p, x)[2] / (F(p, x)[0] * F(p, x)[4]**2)) / 2
    def Qf(y, p, x):                                                          # y = n - d - ns
        K, A, G, _, H = F(p, x); return (np.exp(2 * (lH - y)) * G - A) / (K * H * H)
    p, x = start; y0 = -np.log(100); Q = Qf(y0, p, x); dW = 3 + along(lnW, p, x); dQ = 2 * (-1 + along(lcs, p, x))
    Lp = -dW / 2 - dQ / 4; Q2 = Q + Lp**2 + dW * Lp
    L = -(3 * (y0 + ds) + lnW(p, x)) / 2 - np.log(Q2) / 4; Lp = -dW / 2 - dQ * Q / (4 * Q2)
    def rhs(y, z):
        p, x, L, Lp = z.reshape(4, 9); dp, dx = flow(p, x)
        return np.concatenate([dp, dx, Lp, -Lp**2 - (3 + along(lnW, p, x)) * Lp - Qf(y, p, x) + np.exp(-4 * L - 2 * (3 * (y + ds) + lnW(p, x)))])
    r = solve_ivp(rhs, [y0, 15], np.concatenate([p, x, L, Lp]), method='Radau', rtol=1e-7, atol=1e-9, dense_output=True,
                  jac_sparsity=np.kron(np.ones((4, 4)), np.eye(9))); assert r.success
    z = np.array([r.sol(14 - d).reshape(4, 9)[:, i] for i, d in enumerate(ds)]).T
    c = np.polyfit(ds, 2 * z[2] + 2 * np.log(F(z[0], z[1])[3] * np.ones(9)), 2); return 3 + c[1], c[2]
nS, S0 = fit(lambda p, x: (x * x / 2, 0.0, x * x / 2, 1.0, np.sqrt(V(p) / (3 - x * x / 2))))
near(1 + nS, 0.96775, rel=1e-5)
for m2, full, nT, rr, cc in ((1e12, True, -3.885e-4, 3.007e-3, 0.96742), (1 / 16, True, -4.409e-5, 3.413e-4, 0.96746), (1 / 16, False, -5.524e-5, 3.412e-4, 0.77195)):
    n, T0 = fit(lambda p, x: coefs(p, x, m2, full)); rat = 16 * np.exp(T0 - S0)   # K/4 per polarisation, two of them, against 2 eps
    near(n, nT, rel=2e-4); near(rat, rr, rel=3e-4); near(rat / (-8 * n), cc, rel=5e-5)
```

## What it changes

- **`development/inflation-spectra.md`, Result 4.**
  - It gives −0.2% to −2.4% at N = 60 "if" n_T has no next-order term of its own.
  - It should say: "r/(−8n_T) = 0.9674 to 0.9676 at N = 60, which is 1 − ε₂ within 0.04%, once n_T's next-order term is included (`tensor-tilt-next-order.md`)."
- **`proposal.md`, kill condition 2.** "A measured n_T that is not −r/8" should read "a measured n_T that differs from −r/[8(1 − ε₂)], ε₂ ≈ 0.032 at N = 60, by more than the measurement error and the O(ε) theory error (about 10⁻³ of n_T)".
- **`scorecard/tensor-modes.md`.**
  - Under "To in-tension", "n_T ≠ −r/8" should read the same. It is general relativity's relation, so it does not separate the two; r's window does.
  - "To the next order in 1/N" is now met for n_T by a calculation.
- No requirement row moves, and no kill condition fires.

## What was tried and not done

- **O(ε²) terms,** the back-reaction of V included: estimated in Step 2, not computed. Resolving any m_χ-dependence below 10⁻³ needs them.
- **Abandoned methods.**
  - The oscillating mode with an interpolated background gave 0.9695 at ρ = 1/9, this file's first value (review 2554 found the error).
  - A slope over Δln k = 0.05: leftover oscillations moved n_T by 25%.
- **Not computed: the geometric framework's own next order** (Jordan frame), from [1, Eqs. 5.5, 5.6] taken to ε_g³.

## Sources

1. Anselmi, Bianchi & Piva 2020, "Predictions of quantum gravity in inflationary cosmology: effects of the Weyl-squared term", arXiv:2005.10293. **Opened** (TeX source): Sec. 3.1 in full (Eqs. 3.5 to 3.36), Sec. 3.2 to Eq. 3.48, Sec. 5.1 (Eqs. 5.3 to 5.9), Sec. 5.3 to Eq. 5.23. Equation numbers counted from the TeX and matched against the numbers this repository already cites (3.36, 3.48, 4.9).
2. `proposals/quadratic-gravity-fakeon/development/inflation-spectra.md`, `scorecard/tensor-modes.md`, `proposal.md`.
