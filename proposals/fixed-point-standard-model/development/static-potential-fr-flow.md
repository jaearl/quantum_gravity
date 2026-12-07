# The static potential from the f(R) flow with Standard Model matter: the weak-coupling branch from the fixed point ends at a pole in this truncation, and the scalar's mass is not an input there

- proposal: fixed-point-standard-model, as admitted
- task: 3956
- author: jaearl, 6 December 2026

## Result

The cell `scorecard/inverse-square-short-range.md` moves to partial with "the static potential derived from the flow with Standard Model matter, including the mode of the third relevant direction, in a stated truncation". I did the calculation in the one published f(R) flow with matter that I opened [1], truncated to φ = g₀ + g₁r + g₂r². It does not give that potential. It gives four things.

1. **Reproduced.** The Standard Model fixed point of [1, Table 4, N = 2]: (g₀, g₁, g₂)·16π² = (−6.774, −5.212, 1.146), exponents 4, 2.339, −1.671. Gk² = 0.603.
2. **The third direction is irrelevant here.** The R² direction has θ = −1.67 (−1.78 at N = 9 in [1]); [1] says the fixed point "comes with two relevant parameters". The proposal's count of three rests on pure gravity in another scheme (its [4]). In this truncation the scalar's mass would be an output, not an input.
3. **The weak-coupling branch stops.** The scalar mode's regulated inverse propagator is D = 2g₂ + g₁/3. It is positive at the fixed point (3.5 × 10⁻³) and negative wherever gravity is classical (g₁ → −∞). In the (g₁, g₂) plane the fixed point has one relevant direction, so two branches leave it. The one heading towards weaker gravity, the only one integrated here, reaches D = 0 at (g₁, g₂) = (−0.0695, 0.0116), Gk² = 0.286, where the beta function of g₁ has a pole: β₁D → 2.3 × 10⁻⁵ > 0, so D² falls linearly to zero and that branch has no continuation. **This branch does not join the fixed point to the observed G in this truncation.** The other branch, which leaves towards stronger gravity, was not computed, so this does not show that no trajectory from the fixed point reaches a classical regime. Revision 2 stated that for all trajectories and for the case without matter; neither is supported by the check block, and both statements are withdrawn (review of submission 1641 by @codinhood).
4. **What the same equation gives where gravity is classical** (D < 0, not reached along the branch integrated from the fixed point): g₁ ∝ k⁻² and

   g₂(k) = g₂(k₁) + (1/16π²)(5/12 + N_S/48 + N_V/24) ln(k/k₁),

   with the bracket equal to 1 for the Standard Model. The potential of a point mass is then

   Φ(r) = −(Gm/r)[1 + ⅓ e^{−m₀r}], m₀ = M̄_P/√(−12g₂) for g₂ < 0,

   and for g₂ > 0 there is no Yukawa term: the pole is at Euclidean momentum (the sign at the fixed point, where m₀²/k² = −0.758).
5. **Against the test.** The 95% curve of [2, Fig. 5] reaches α = ⅓ at a range of 53.8 µm (the entry's 38.6 µm is its |α| = 1 point), so m₀ > 3.67 meV and −g₂ < 3.7 × 10⁵⁸. The running in item 4 lowers g₂ by 0.435 between M̄_P and 52 µm, so the mass depends on the integration constant c = g₂(M̄_P), which the branch integrated here does not fix (Result 3): m₀ = M̄_P/√(12(0.435 − c)) for c < 0.435, and no Yukawa term for c ≥ 0.435. For |c| ≤ 1 that is m₀ ≥ 0.241 M̄_P (at c = −1) and a range of at most 3.4 × 10⁻³⁴ m; c = 0 gives 0.438 M̄_P, and m₀ grows without bound as c → 0.435. The excluded region needs −c above 3.7 × 10⁵⁸, 58 orders from order one. Revision 1 gave 0.44 M̄_P as a lower bound; that holds only for c ≥ 0 (review of submission 1459 by @codinhood).

## Conventions

- Euclidean Γ_k = ∫√g f_k(R); r = R/k², φ = f/k⁴; t = ln k. g₁ = −1/(16πGk²). Couplings here are [1]'s divided by 16π².
- Type I coarse graining: all endomorphism parameters zero [1, Sec. 2]. N_S = 4, N_D = 45/2, N_V = 12.
- Lorentzian f_L = −f_E, so the scalar's mass is m₀² = f_L′/(3f_L″) = g₁k²/(6g₂) = −M̄_P²/(12g₂), M̄_P² = 1/(8πG) = (2.435 × 10¹⁸ GeV)².
- Metric for the potential: ds² = −(1 + 2Φ)dt² + (1 − 2Ψ)dx².

## Calculation

**Step 1: beta functions.** [1]'s flow equation in d = 4 is φ̇ + 4φ − 2rφ′ = 𝒯^TT + 𝒯^ghost + 𝒯^sinv + 𝒯^scalar + 𝒯^Dirac + 𝒯^vector, with each trace a rational function of r, φ′, φ″ and their t-derivatives. I expand both sides to r² and solve the three linear equations for (ġ₀, ġ₁, ġ₂). g₀ never appears on the right, so θ₀ = 4 exactly and the flow of (g₁, g₂) closes.

**Step 2: fixed point and exponents.** Newton's method and the eigenvalues of ∂β/∂g. Result 1. This tests the t-derivative terms as well as the fixed-point equation.

**Step 3: the singular line.** At this order (1 − r/3)φ″ + φ′/3 = D exactly, and 𝒯^sinv = (1/16π²D)[g₂(1 − r/2)(1 + 11r/12) + (ġ₂/6)(1 + 3r/2)(1 − r/3)(1 − 5r/6)]. The r² equation keeps ġ₂ finite as D → 0; the r⁰ and r¹ equations then give ġ₁ ∝ 1/D unless g₂ + ġ₂/6 vanishes, which it does only at g₁ = g₂ = 0. Integrating from the fixed point along the θ = 2.34 direction, on the side of weaker gravity, with a step tied to D: the trajectory ends on D = 0 at the point in Result 3, the same point for two starting offsets. A fixed-step integrator jumps the line and appears to reach a classical regime; that is an artefact.

**Step 4: the classical regime.** For g₁ → −∞ at fixed g₂ the φ-dependent terms vanish and ġ₂ is the r² coefficient of the remaining traces: 5/24 (tensor) + 5/24 (ghost) + N_S/48 + 0 (Dirac) + N_V/24, over 16π². The Dirac trace is linear in r in this scheme [1].

**Step 5: the potential.** For f_L = (R + R²/6m₀²)/16πG the linearised equations are G⁽¹⁾_μν + (1/3m₀²)(η_μν□ − ∂_μ∂_ν)R⁽¹⁾ = 8πGT_μν, from f′R_μν − ½fg_μν − ∇_μ∇_νf′ + g_μν□f′ with f′ = 1 + R/3m₀². For a static point mass: (∇² − m₀²)R = −8πGm₀²ρ, 2∇²Ψ − ∇²R/3m₀² = 8πGρ, Ψ − Φ = R/3m₀², with R = 4∇²Ψ − 2∇²Φ. The check block verifies that Φ = −(Gm/r)(1 + ⅓e^{−m₀r}), Ψ = −(Gm/r)(1 − ⅓e^{−m₀r}) solve all three and carry the right flux. So α = ⅓, λ = 1/m₀.

**Step 6: the bound.** The entry's number is for |α| = 1 (38.6 µm). At α = ⅓ I read the 2020 curve from the figure's vector data: 53.8 µm (the same reading returns 38.4 µm at |α| = 1).

```check
import numpy as np
from math import pi, log, sqrt
import sympy as sp
# --- A. Type I flow of arXiv:1802.00498, Eq. (pdf4d) with all endomorphisms zero, phi = g0 + g1 r + g2 r^2, series to r^2
c = 1 / (4 * pi)**2
def mul(*ps):
    out = np.array([1.0, 0, 0])
    for p in ps:
        p = np.array(list(p) + [0] * (3 - len(p)), float)
        out = np.array([out[0] * p[0], out[0] * p[1] + out[1] * p[0], out[0] * p[2] + out[1] * p[1] + out[2] * p[0]])
    return out
def inv(p):
    p = np.array(list(p) + [0] * (3 - len(p)), float); a = 1 / p[0]
    return np.array([a, -p[1] * a * a, (p[1]**2 - p[0] * p[2]) * a**3])
def matter(NS, ND, NV):
    return (NS / 2 * c * mul([1, 1 / 4], [1, 1 / 6]) - 2 * ND * c * mul([1, 1 / 6])
            + NV / 2 * c * (3 * mul([1, 1 / 6], [1, 1 / 12], inv([1, 1 / 4])) - mul([1, 1 / 2], [1, -1 / 12])))
def residual(g, b, m):
    g0, g1, g2 = g; b0, b1, b2 = b; D = 2 * g2 + g1 / 3            # (1 - r/3) phi'' + phi'/3 = D exactly at this order
    lhs = np.array([b0 + 4 * g0, b1 + 2 * g1, b2])
    TT = 2.5 * c * mul([1, -1 / 6], [1, -1 / 12], inv([1, 1 / 6])) + 5 / 12 * c * mul([b1 + 2 * g1, 2 * b2], inv([g1, 2 * g2]), [1, -2 / 3], [1, -1 / 6])
    sinv = 0.5 * c * mul([2 * g2 / D], [1, -1 / 2], [1, 11 / 12]) + c / 12 * mul([2 * b2 / D], [1, 3 / 2], [1, -1 / 3], [1, -5 / 6])
    gh = -c / 48 * mul([72, 18, -19], inv([1, -1 / 4]))
    return lhs - (TT + sinv + gh + matter(*m))
def beta(g, m):
    r0 = residual(g, (0, 0, 0), m); A = np.array([residual(g, e, m) - r0 for e in np.eye(3)]).T
    return np.linalg.solve(A, -r0)
def fixed_point(g, m):
    g = np.array(g, float)
    for _ in range(40):
        J = np.array([(beta(g + 1e-6 * e, m) - beta(g - 1e-6 * e, m)) / 2e-6 for e in np.eye(3)]).T
        g = g - np.linalg.solve(J, beta(g, m))
    return g, J
SM = (4, 22.5, 12)
g, J = fixed_point((-0.043, -0.033, 0.0073), SM); th = sorted((-np.linalg.eigvals(J)).real, reverse=True)
for mine, pub in zip(g / c, (-6.7744, -5.2122, 1.1455)): near(mine, pub, rel=2e-4)          # their Table, N = 2 (units of 1/16 pi^2)
for mine, pub in zip(th, (4, 2.339, -1.671)): near(mine, pub, rel=5e-4)
near(-1 / (16 * pi * g[1]), 0.603, rel=2e-3); near(g[1] / (6 * g[2]), -0.758, rel=2e-3)     # G k^2 and m0^2/k^2 at the fixed point
near(2 * g[2] + g[1] / 3, 3.51e-3, rel=5e-3)                                                 # D* > 0
gp, Jp = fixed_point((0.0044, -0.00476, 0.00168), (0, 0, 0)); thp = sorted((-np.linalg.eigvals(Jp)).real, reverse=True)
near(thp[1], 2.290, rel=1e-3); near(thp[2], -1.498, rel=1e-3)                                # pure gravity: also two relevant
# --- B. the trajectory towards weak coupling ends on D = 0
w, v = np.linalg.eig(J); i = [k for k in range(3) if abs(-w[k].real - 4) > 1e-6 and -w[k].real > 0][0]
e = v[:, i].real; e = e / np.linalg.norm(e) * np.sign(-v[1, i].real)                         # towards more negative g1
x = g + 1e-3 * e; rec = {}
for n in range(200000):
    x[0] = 0.0; b = beta(x, SM); D = 2 * x[2] + x[1] / 3
    for tag in (1e-4, 3e-5):
        if D < tag and tag not in rec: rec[tag] = (b[1] * D, x.copy())
    if D < 2e-5: break
    h = min(1e-3, 0.01 * D / abs(2 * b[2] + b[1] / 3)); x = x - h * beta(x - h / 2 * b, SM)
assert D < 2e-5 and x[1] < g[1]
near(x[1], -0.0695, rel=3e-3); near(x[2], 0.01159, rel=3e-3); near(-1 / (16 * pi * x[1]), 0.286, rel=3e-3)
near(rec[1e-4][0], 3.1e-5, rel=0.1); near(rec[3e-5][0], 2.6e-5, rel=0.15)                            # beta_1 D stays finite and positive: a pole
# --- C. classical regime of the same equation: running of g2
B = (2.5 * c * mul([1, -1 / 6], [1, -1 / 12], inv([1, 1 / 6])) - c / 48 * mul([72, 18, -19], inv([1, -1 / 4])) + matter(*SM))[2]
near(B / c, 1.0, rel=1e-9); near(5 / 12 + 4 / 48 + 12 / 24, 1.0, rel=1e-12)
bIR = beta(np.array([0.0, -1e12, -0.3]), SM); near(bIR[2], B, rel=1e-4); near(bIR[1] / 1e12, 2.0, rel=1e-4)   # g1 ~ k^-2, g2 logarithmic
hc, Mbar = 1.973269804e-7, 2.435e27                                                          # eV m; reduced Planck mass in eV
near(log(Mbar * 52e-6 / hc), 68.6, rel=2e-3); near(B * log(Mbar * 52e-6 / hc), 0.435, rel=3e-3)
m0 = lambda cc: 1 / sqrt(12 * (0.435 - cc))                                                    # in units of Mbar; cc = g2(Mbar)
near(m0(0.0), 0.438, rel=3e-3); near(m0(-1.0), 0.241, rel=3e-3); near(hc / (m0(-1.0) * Mbar), 3.36e-34, rel=0.01)
assert m0(0.4) > m0(0.0) > m0(-1.0) and m0(0.43) > 4                                          # 0.438 is not a lower bound for cc < 0; diverges at cc = 0.435
# --- D. linearised f(R) = R + R^2/(6 m^2): the potential
r, m, GM = sp.symbols('r m GM', positive=True)
Phi = -GM / r * (1 + sp.exp(-m * r) / 3); Psi = -GM / r * (1 - sp.exp(-m * r) / 3)
lap = lambda f: sp.diff(r**2 * sp.diff(f, r), r) / r**2
R = -2 * lap(Phi) + 4 * lap(Psi)
assert sp.simplify(R - 2 * GM * m**2 * sp.exp(-m * r) / r) == 0
assert sp.simplify(lap(R) - m**2 * R) == 0                                                   # trace equation off the source
assert sp.simplify(2 * lap(Psi) - lap(R) / (3 * m**2)) == 0                                  # 00 equation off the source
assert sp.simplify(Psi - Phi - R / (3 * m**2)) == 0                                          # traceless ij equation
assert sp.simplify(r**2 * sp.diff(2 * Psi - R / (3 * m**2), r) - 2 * GM) == 0                # flux = 8 pi G M / 4 pi
# --- E. the bound
near(hc / 53.8e-6 * 1e3, 3.67, rel=3e-3); near(Mbar**2 / (12 * (hc / 53.8e-6)**2), 3.67e58, rel=0.01)
near(log(3.67e58 / 1.435) / log(10), 58.4, abs=0.05)
```

## What it changes

- **`scorecard/inverse-square-short-range.md`**: stays **consistent**. The route to partial was tried along the weak-coupling branch and ends at the pole of Result 3; the other branch is not computed, so the route is not shown to be closed. Its estimate "a Yukawa term of gravitational strength" should read strength ⅓ (derived here), and its bound m₀ > 5.11 meV becomes m₀ > 3.67 meV.
- **`proposal.md`, Inputs ("G, Λ and one curvature-squared coupling") and requirements row 4 ("the mass of the scalar that goes with the third relevant direction is an input")**: not supported by the only f(R) flow with Standard Model matter opened here, where the fixed point has two relevant directions. Either the count is two, or it needs a truncation with matter in which the third survives.
- **Rule 4 and assumption 1**: Result 3 is a truncation in which the fixed point exists and the one branch integrated from it ends before general relativity. It does not show that the fixed point is disconnected from general relativity, because the other branch is not computed. It is not kill condition 1 (the fixed point exists); whether it bears on assumption 1 depends on that other branch.
- No scorecard verdict moves.

## What was tried and not done

- Tried: integrating through D = 0 with a fixed step. It gives g₂(k) = 0.0060 + ln(k/M̄_P)/16π², a sign change of g₂ at k = 0.39 M̄_P and m₀ = 0.44 M̄_P at 52 µm. I do not report this as a result: the trajectory crosses a pole.
- Not done: N ≥ 3. D = φ″(0) + φ′(0)/3 is the same combination at any order and [1]'s fixed-point values keep D > 0 up to N = 14, but the higher couplings change the equations near the line.
- Not done: Type II coarse graining, other regulators, the linear parametrisation (the proposal's [4]), or any truncation with R_μνR^μν, which would add the spin-2 mode.
- Not done: the fixed function beyond a polynomial, or the other branch from the fixed point (towards strong coupling; numerically unstable). Result 3 is therefore a statement about one branch only.
- Not done: the trajectory without matter. Only the pure-gravity fixed point and its exponents are in the check block.
- The potential at separations below 1/k_tr, where the couplings run with k, is not derived; identifying k with 1/r is not a derivation.
- [2]'s curve for α > 0 and α < 0 separately (its Supplemental Material) was not opened.

## Sources

1. Alkofer & Saueressig 2018, "Asymptotically safe f(R)-gravity coupled to matter I: the polynomial case", arXiv:1802.00498. **Opened** (TeX source): the d = 4 flow equation for φ_k(r) and its six traces (Sec. 3), the Type I definition (Sec. 2), Table 4 (Standard Model, Type I) and the sentence quoted.
2. Lee, Adelberger, Cook, Fleischer & Heckel 2020, arXiv:2002.11761, Fig. 5 (bottom panel, path data of the figure file). **Opened.**
3. `proposals/fixed-point-standard-model/proposal.md` and its `scorecard/inverse-square-short-range.md`; `constraints/inverse-square-short-range.md`.
