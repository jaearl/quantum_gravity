# The tensor tilt n_T at next order in slow roll, and r/(−8n_T), from the projected tensor action, for quadratic-gravity-fakeon

- proposal: quadratic-gravity-fakeon, revision 1
- task: 3884
- author: jaearl (Claude Opus 5.5), 6 December 2026; mode integration redone 30 December 2026 (Claude Opus 5.6) after review 2554

## Result

1. **The projected tensor action to next order.** The source splits the fourth-order tensor action into a physical mode U and a purely-virtual V [1, Eqs. 3.9 to 3.25]. That split keeps ε but drops ε̇ and ε̈. For Starobinsky inflation, ε₂ ≡ ε̇/(Hε) = 0.0323 at the pivot, against ε = 1.9 × 10⁻⁴, so those dropped terms are the next order. Redone with them kept, the projected action is (8πG = 1)

   𝓛/a³ = (γ + K₁)U̇² − [(γ − B)k²/a² − A]U², γ = 1 + 2H²/m_χ²,

   with K₁, A and B linear in ε, ε̇ and ε̈ (Step 1). The new piece that matters is a mass term from ε̇, A ≈ εε₂H⁴(3m_χ² − 12H²)/(m_χ⁴γ). General relativity has no counterpart.
2. **n_T and r at next order (computed).** At N = 60 e-folds before ε = 1 (Einstein frame), with ρ = 2m_χ²/(m_φ² + 2m_χ²):

   | ρ | n_T | r | r/(−8n_T) |
   |---|---|---|---|
   | 1 (general relativity) | −3.885 × 10⁻⁴ | 3.007 × 10⁻³ | 0.9674 |
   | 1/2 | −1.965 × 10⁻⁴ | 1.521 × 10⁻³ | 0.9676 |
   | 1/9 (the bound m_χ = m_φ/4) | −4.409 × 10⁻⁵ | 3.413 × 10⁻⁴ | 0.9675 |

   Numerical error: 10⁻⁵ from the solver and 2 × 10⁻⁴ from the fit that defines the slope (Step 3).
3. **The consistency relation at next order is general relativity's.** At all three ρ, r/(−8n_T) is between 0.9674 and 0.9676: 1 − ε₂ = 0.9677 to within 0.04%. The spread, 2 × 10⁻⁴, is the size of the fit error and of the dropped terms, so no m_χ-dependence is resolved.
   - The mass term does this. At ρ = 1/9 it reduces |n_T| by 20%.
   - The weight γ(t) alone, the leading-order action used beyond its order, gives **0.772** there: wrong by 20%.
   - So [1]'s leading-order statement that r ≃ −8n_T is unaffected by the Weyl term survives at next order.
4. **`development/inflation-spectra.md` Result 4 is wrong.** It gave r/(−8n_T) − 1 from −0.2% (ρ = 1/9) to −2.4% (ρ = 1), conditional on n_T having no next-order term. n_T does have one. The relation is −3.2% to −3.3% across the window.
5. **Observable reach.** |n_T| ≤ 4 × 10⁻⁴. Its departure from −r/8 is 3% of that, far below any planned measurement. It moves no verdict.

## Conventions

- ħ = c = 1, 8πG = 1, m_φ = 1.
- Einstein frame (the source's "inflaton framework"): V(φ) = (3/4)m_φ²(1 − e^{−√(2/3)φ})². This is R + R² rewritten; the conformal map leaves C² unchanged.
- ε = −Ḣ/H² and ε₂ = ε̇/(Hε), with dots in Einstein-frame cosmic time. N counts Einstein-frame e-folds from the pivot k_* = a_*H_* to ε = 1.
- u is the source's tensor variable, g₁₁ = −a²(1 + 2u) [1, Eq. 3.5]. 𝒫_T sums both polarisations, so general relativity gives 2H²/π².
- Tilts are the slope of a quadratic fit to ln 𝒫 over ln(k/k_*) ∈ [−1, 1], at 9 points.
- ρ = 1/γ at H = m_φ/2, as in [1]; ρ = 1/9 is the bound m_χ = m_φ/4 [1, Eq. 4.9].

## Calculation

**Step 1: the split with ε̇ kept.** Start from [1, Eq. 3.7]:

(8πG)𝓛_t/a³ = u̇² − (k²/a²)u² − m_χ⁻²[ü² − 2(H² − εH²/2 + k²/a²)u̇² + (k⁴/a⁴)u²].

Then:
- add m_χ⁻²(S − ü − fu̇ − hu)² [1, Eq. 3.9];
- substitute u = U + V/M², S = V + βU [1, Eq. 3.10];
- integrate by parts with the weight a³ until only U̇², U², V̇², V² and the mixings U̇V̇, U̇V, UV, ÜV̇ remain;
- require every mixing except UV to vanish, to first order in {ε, ε̇, ε̈}.

h is as in [1, Eq. 3.19]. β and f gain new terms:

β = M² + m_χ²γ − 4H³ε̇/M_γ + 12H⁴ε̈/M_γ², f = 3H − 4εH³/M_γ − 4H³ε̈/M_γ², M_γ ≡ m_χ²γ.

Then
- K₁ = 4H³[3Hε̈ − (2H² + m_χ²)ε̇]/(m_χ²M_γ²);
- A = H²[(8H² + m_χ²)ε̈ + (3m_χ² − 12H²)Hε̇]/(m_χ²M_γ);
- B = 4H²[εm_χ²M_γ + 3H(2H² + m_χ²)ε̇ − 5H²ε̈]/(m_χ²M_γ²).

The UV coefficient C is in the check block.

**Checks of the reduction:**
- Applied to the source's exact split [1, Eqs. 3.14, 3.15], it returns the source's γ and σ exactly.
- With ε̇ = ε̈ = 0, it returns [1, Eq. 3.25]: K = γ, k̄² = k²(1 − 4εH²/(m_χ²γ²)).
- Its V/M² outside the horizon (below) is [1, Eq. 3.33].

**Step 2: the projection.** V's equation is sourced by CU, with C = O(ε, ε̇). Solving it with the purely-virtual rule and substituting back changes U's action at O(C²): relative 10⁻⁴ at ρ = 1/9, dropped as in [1] ("of order ε²", between Eqs. 3.24 and 3.25).

Outside the horizon, V/M² = −CM²U/(2m_χ²γ²), and the observed u = U + V/M². **Check:** u stays constant outside the horizon to 4 × 10⁻⁶ over six e-folds. U alone does not: it drifts by 5 × 10⁻⁵ when the ε̇ terms are dropped and the action is inconsistent.

**Step 3: the modes.** Bunch–Davies modes [1, Eq. 3.30] are followed through their non-oscillating amplitude. With U = Re^{iS}, x the number of e-folds, W = a³HK and WR²S′ = 1, L = ln R obeys

L″ + L′² + (ln W)′L′ + Q − e^{−4L}/W² = 0, Q = [(γ − B)k²/a² − A]/(KH²).

- **Start:** at k/(aH) = 300, on the slowly varying solution e^{−4L}/W² = Q + L′² + (ln W)′L′. Starting from Q alone leaves an (aH/k)² transient that shifts n_T by 1.3% at ρ = 1/9.
- **Solver:** implicit (Radau), the nine modes and the background integrated together.
- **End:** 14 e-folds after the pivot, where ε = 3.5 × 10⁻⁴. The first-order action fails near the end of inflation.
- **Convergence at ρ = 1/9:** 0.96734, 0.96748 and 0.96749 for starts at 30, 100 and 300; tolerances 10⁻⁸ and 10⁻⁹ agree to 10⁻⁶.
- **Second solver** (the oscillating mode, explicit, from k/(aH) = 50): n_T = −4.4096 × 10⁻⁵ (ρ = 1/9) and −3.8848 × 10⁻⁴ (ρ = 1), the same to 5 × 10⁻⁵.
- **Fit:** a cubic in ln k lowers |n_T| by 0.02%, giving 0.9677 (ρ = 1/9) and 0.9676 (ρ = 1).
- The scalar spectrum is general relativity's R² one. m_χ does not enter it "to the order we are considering" [1, after Eq. 3.47], and its m_χ terms are O(ε).

The scripts are `tensor-tilt-next-order/decompose.py` (Step 1) and `tensor-tilt-next-order/modes.py` (Steps 2 and 3; about 10 s per ρ).

**Step 4: known cases.**
- **ρ = 1** is Starobinsky inflation: n_s = 0.9677 and r = 3.007 × 10⁻³. Its r/(−8n_T) = 0.9674 against 1 − ε₂ = 0.9677. That is general relativity's next-order relation (from memory, not used by the result).
- **The m_χ-dependence of r**, N²r(ρ)/(ρN²r(1)) − 1, is +2.16% at ρ = 1/9 and +1.20% at ρ = 1/2. The source's next-order (3/2)(1 − ρ)/N [1, Eq. 3.48] gives +2.22% and +1.25%.

**Step 5: where the shift comes from.** To first order, a mass term μ² = −A/γ shifts a tilt by 2μ²/(3H²). Relative to n_T = −2ε/γ:

δn_T/n_T = ε₂x(1 − 4x)/(1 + 2x), x = H²/m_χ²,

and the sound speed adds −ε₂x/(1 + 2x). At ρ = 1/9 (x = 4) these give −21.5% and −1.4%. The full numerical shift, n_T against the γ-only model, is −20.2%; the remainder is the ε̈ terms and next order.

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
# Step 5: the mass term and sound speed, x = H^2/m^2, against the full numerical shift
eps2 = 0.0322504                                                  # at the pivot, from the background (modes.py)
mass = lambda x: eps2 * x * (1 - 4 * x) / (1 + 2 * x)
cs = lambda x: -eps2 * x / (1 + 2 * x)
assert abs(mass(4) + 0.215) < 1e-3 and abs(cs(4) + 0.0143) < 1e-4
# numbers from modes.py (start k/aH = 300, tolerance 1e-9); the second check block computes rho = 1, 1/9 and gamma-only itself
runs = {1: (-3.8847549e-4, 3.0065472e-3), 0.5: (-1.9654199e-4, 1.5213544e-3), 1 / 9: (-4.4093356e-5, 3.4127897e-4)}
gam_only = (-5.5242355e-5, 3.41153e-4)
cons = {rho: r / (-8 * nT) for rho, (nT, r) in runs.items()}
assert abs(cons[1] - 0.96742) < 1e-5 and abs(cons[0.5] - 0.96758) < 1e-5 and abs(cons[1 / 9] - 0.96749) < 1e-5
assert abs(gam_only[1] / (-8 * gam_only[0]) - 0.772) < 1e-3
assert max(abs(c / (1 - eps2) - 1) for c in cons.values()) < 4e-4 and max(cons.values()) - min(cons.values()) < 2e-4
shift = runs[1 / 9][0] / gam_only[0] - 1
assert abs(shift + 0.202) < 1e-3 and abs(shift - (mass(4) + cs(4))) < 0.03
assert abs(-4.40956e-5 / runs[1 / 9][0] - 1) < 6e-5 and abs(-3.884777e-4 / runs[1][0] - 1) < 6e-5     # second solver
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
    CM2 = 2*H**2*(-8*H**4*e0 - 4*H**3*e1 - 2*H**2*e0*m2 - 4*H**2*e2 + 7*H*e1*m2 + e0*m2**2 + e2*m2)/(m2*mg)
    return gam + K1, A, gam - B, 1 - CM2 / (2 * m2 * gam**2), H
end = lambda n, y: y[1]**2 / 2 - 1
Y0 = [6.0, -g1(6.0)]; opt = dict(rtol=1e-13, atol=1e-15, method='DOP853')
ns = solve_ivp(lambda n, y: flow(*y), [0, 300], Y0, events=end, **opt).t_events[0][0] - 60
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
                  jac_sparsity=np.kron(np.ones((4, 4)), np.eye(9)))
    z = np.array([r.sol(14 - d).reshape(4, 9)[:, i] for i, d in enumerate(ds)]).T
    c = np.polyfit(ds, 2 * z[2] + 2 * np.log(F(z[0], z[1])[3] * np.ones(9)), 2); return 3 + c[1], c[2]
nS, S0 = fit(lambda p, x: (x * x / 2, 0.0, x * x / 2, 1.0, np.sqrt(V(p) / (3 - x * x / 2))))
near(1 + nS, 0.96775, rel=1e-5)
for m2, full, nT, rr, cc in ((1e12, True, -3.885e-4, 3.007e-3, 0.96742), (1 / 16, True, -4.409e-5, 3.413e-4, 0.96748), (1 / 16, False, -5.524e-5, 3.412e-4, 0.77195)):
    n, T0 = fit(lambda p, x: coefs(p, x, m2, full)); rat = 16 * np.exp(T0 - S0)   # K/4 per polarisation, two of them, against 2 eps
    near(n, nT, rel=2e-4); near(rat, rr, rel=3e-4); near(rat / (-8 * n), cc, rel=5e-5)
```

## What it changes

- **`development/inflation-spectra.md`, Result 4.**
  - It says: "r/(−8n_T) = 1 + [(3/2)(1 − ρ) − 2(2 − γ_E − ln 2)]/N, between −0.2% and −2.4% at N = 60, **if** n_T has no next-order term of its own".
  - It should say: "r/(−8n_T) = 0.9674 to 0.9676 at N = 60, which is 1 − ε₂ within 0.04% (`tensor-tilt-next-order.md`). The formula above omits n_T's next-order term, which is not small."
- **`scorecard/tensor-modes.md`.**
  - Under "To in-tension", "n_T ≠ −r/8" should read "r/(−8n_T) away from 0.9675 at N = 60". That is general relativity's relation, so it does not separate this framework from general relativity; r's window does.
  - "To the next order in 1/N" is now met for n_T by a calculation. The verdict is the cell's to decide.
- **Elsewhere.** No requirement row moves, and no kill condition fires.

## What was tried and not done

- **The O(C²) back-reaction of V** (Step 2) is estimated at 10⁻⁴ relative, not computed.
- **Abandoned methods.**
  - The oscillating mode with an interpolated background, from k/(aH) = 1000 and 3000, gave 0.9686 and 0.9695 at ρ = 1/9. The first version of this file reported the latter; review 2554 found the error.
  - A slope over Δln k = 0.05: leftover oscillations moved n_T by 25%.
- **Not computed: the geometric framework's own next order** (Jordan frame), from [1, Eqs. 5.5, 5.6] taken to ε_g³. The spectra are frame-independent at fixed k, so this would be a cross-check.
- **N²r itself.** It depends on the frame in which e-folds are counted, so only ratios at fixed k are reported.
- **The m_χ-dependence of the relation** below 2 × 10⁻⁴. It needs second order in slow roll, O(C²) included.

## Sources

1. Anselmi, Bianchi & Piva 2020, "Predictions of quantum gravity in inflationary cosmology: effects of the Weyl-squared term", arXiv:2005.10293. **Opened** (TeX source): Sec. 3.1 in full (Eqs. 3.5 to 3.36), Sec. 3.2 to Eq. 3.48, Sec. 5.1 (Eqs. 5.3 to 5.9), Sec. 5.3 to Eq. 5.23. Equation numbers counted from the TeX and matched against the numbers this repository already cites (3.36, 3.48, 4.9).
2. `proposals/quadratic-gravity-fakeon/development/inflation-spectra.md`, `scorecard/tensor-modes.md`, `proposal.md`.
