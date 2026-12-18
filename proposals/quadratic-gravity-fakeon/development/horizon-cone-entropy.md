# Entanglement entropy across a Rindler horizon with the graviton, φ and χ on the cone: χ enters with weight −13, and the cone's logarithm is not the published running of 1/G, for quadratic-gravity-fakeon

- proposal: quadratic-gravity-fakeon, revision 1
- task: 3957
- author: jaearl, 6 December 2026

## Result

No verdict moves: `scorecard/bh-entropy.md` stays **not-addressed**. Its route to partial ("the entanglement entropy across the horizon computed with the graviton, φ and the purely-virtual χ, showing how the divergence is absorbed in the four inputs") was computed on the flat cone and does not close. In units of the minimal scalar's cone entropy, u(m) = (A/48π) ∫_{ε²}^∞ ds s⁻² e^{−m²s}:

| Field | modes | tip part | cone entropy | weight in the smooth heat kernel |
|---|---|---|---|---|
| graviton (m = 0) | 2 | −12 | −10 | −22 |
| χ (m_χ) | 5 | −18 | −13 | −25 |
| φ (m_φ) | 1 | 0 | +1 | +1 |

1. **The rule does not act on the cone.** The cone's partition function is Euclidean, where no continuation is taken. χ enters as five modes with the ordinary sign, plus a tip part: total −13 u(m_χ). It is counted although it is not a state.
2. **The cone entropy is negative in total**: −10 − 13 + 1 = −22 units at leading order; the mode-counting part alone is +8 (+3 if χ is left out).
3. **Spin 2 breaks the match with the renormalisation of 1/G.** For the rank-2 operator the cone gives −14, the smooth heat kernel −26: the difference of 12 is the published one, "entropy divergences which cannot be removed under the standard renormalization of the Newton constant" [1, Sec. 1]. It enters the graviton and χ rows.
4. **The logarithm.** The regulator-independent part is the m² ln ε term. The cone gives (4π)² dM̄²/d ln μ = ⅓ Σ w m² = M̄²(−13f₂² + f₀²)/6. The published one-loop running is M̄²(2f₀²/3 − 5f₂⁴/(3f₀²) + 2X), X gauge dependent [2, Sec. 3.2.2]. With the proposal's masses: 9.4 × 10⁻¹² against 1.87 × 10⁻¹⁰ (X = 0), a factor 20, and of a different form: the published φ term is a weight 4 where the cone has 1, and −5f₂⁴/(3f₀²) ∝ m_χ⁴/m_φ² is not a sum over free fields at all.
5. **Finite area coefficient.** S = A/4G to within the logarithm, whose relative size per e-fold of scale is 5.9 × 10⁻¹⁴ on the cone and 1.2 × 10⁻¹² in the published running. The obstruction is one of principle, not of size.
6. **Against `development/euler-counterterm.md`** (task 3779): agreement. It finds that χ "still runs in the loop" under the rule; here χ is in the cone's partition function for the same reason.

## Conventions

- Euclidean; cone C_β × R², α = β/2π, horizon area A; S = (1 − β∂_β) ln Z at β = 2π, derivative taken from α < 1; ln Z = ½ ∫_{ε²}^∞ ds/s Tr K per real boson.
- S_E = ∫√g [−(M̄²/2)R + C²/(2f₂²) − R²/(6f₀²)]; m_χ² = f₂²M̄²/2, m_φ² = f₀²M̄²/2; M̄ = 2.435 × 10¹⁸ GeV, m_χ = 7.2 × 10¹² GeV, m_φ = 2.9 × 10¹³ GeV. S_BH = A/4G = 2πM̄²A.
- "Plane spin" j of a tensor component: its weight under rotation in the cone's plane.
- [2]'s variable τ carries the 1/(4π)²; its matter term ⅓m² fixes the normalisation against Step 4.

## Calculation

**Step 1: one component of plane spin j on the cone.** In a Cartesian frame the operator off the tip is −∂² on each component; single-valuedness in the rotating frame gives Bessel orders ν = |n/α + j|. With ∫₀^∞ e^{−x}(I_ν − I_μ) dx = μ − ν (as in `proposals/zero-action-gravity/development/cone-entropy.md`, Step 1; checked here by quadrature), the cone term of the trace is

Tr K_β − α Tr K_2π = (A/4πs) [B₂(a)/(2α) − α/12], a = 1 − |j|(1 − α), B₂(a) = a² − a + 1/6,

from the Hurwitz zeta function at −1. The check block sums the modes directly (4 × 10⁵ of them) and agrees to 10⁻⁶ for j = 0, 1, 2. Then S = (1 − 3|j|) u: 1, −2, −5.

**Step 2: operators.** Counting components by plane spin: a vector has j = ±1, 0, 0, so −2 − 2 + 1 + 1 = −2; a symmetric rank-2 tensor has j = ±2 (two), ±1 (four), 0 (four), so −10 − 8 + 4 = −14. In [1]'s form: the surface terms are 2(β − 2π) for the vector and 2(d + 2)(β − 2π) + 8π for the Lichnerowicz operator [1, Sec. 2], which give −6 and −24 beside the 4 and 10 scalar parts: the same −2 and −14. The 8π does not vanish at β = 2π; without it the term is the smooth heat kernel's tr E = −6R, that is −36 and a total of −26. The mode sum of Step 1 reproduces [1]'s entropy, not the smooth value.

**Step 3: fields.** On flat space, in de Donder gauge, the 10 × 10 kinetic matrix of h is K = l²K_a + l⁴K_b with det K ∝ (l²)¹⁰ (l² + m_χ²)⁵ (l² + m_φ²): computed in the check block from three plane waves in the action. With the ghosts (two vectors, (l²)⁻⁸) that is 2 + 5 + 1 modes. In covariant form on a Ricci-flat background: graviton = tensor − 2 vectors; χ = tensor − vector − scalar at mass m_χ (transverse-traceless part); φ = scalar. Hence −14 + 4 = −10, −14 + 2 − 1 = −13, +1. The assignment of the gauge parts to vector and scalar operators is by counting, not derived on the cone.

**Step 4: the logarithm.** ∫_{ε²}^∞ ds s⁻² e^{−m²s} = 1/ε² − m² ln(1/m²ε²) + …, so the cone entropy is 2πA times (1/96π²) Σ w [1/ε² − m² ln(1/m²ε²)]. Keeping S fixed with μ = 1/ε gives (4π)² dM̄²/d ln μ = ⅓ Σ w m². For a scalar this is [2]'s ⅓m². For χ and φ it is the first expression of Result 4.

**Step 5: why the two differ.** (a) The spin-2 tip term of Step 2. (b) The curvature at the tip is off shell, and the coefficient of R in the one-loop action is gauge dependent off shell: "the RGEs of massive parameters are gauge dependent as the unit of mass is gauge dependent" [2, Sec. 3.2.2]. (c) On a curved background the fourth-order operator does not factor into the three fields; the −5f₂⁴/(3f₀²) term has m_φ² in the denominator and cannot come from Step 4. Only (a) is computed here.

```check
import numpy as np
from math import pi, sinh, log
from scipy.special import ive
from scipy.integrate import quad
# Step 1: int_0^inf e^{-x}(I_nu - I_mu) dx = mu - nu
for nu, mu in ((0.3, 1.7), (2.0, 0.5)):
    f = lambda x: ive(nu, x) - ive(mu, x)
    assert near(quad(f, 0, 50, limit=200)[0] + quad(f, 50, np.inf, limit=400)[0], mu - nu, abs=1e-8)
def T(alpha, j, e=2e-3, N=200000):                 # (1/2) sum_n int e^{-px} I_{|n/alpha + j|}, p = cosh e
    n = np.arange(-N, N + 1); return 0.5 * np.exp(-e * np.abs(n / alpha + j)).sum() / sinh(e)
g = lambda alpha, j: T(alpha, j) - alpha * T(1.0, 0)
units = {}
for j in (0, 1, 2):
    for a in (0.9, 0.8):
        d = j * (1 - a); assert near(g(a, j), (d * d - d + 1 / 6) / (2 * a) - a / 12, abs=1e-6)
    h = 1e-2; dg = (3 * g(1.0, j) - 4 * g(1 - h, j) + g(1 - 2 * h, j)) / (2 * h)       # derivative from alpha < 1
    units[j] = 6 * (g(1.0, j) - dg); assert near(units[j], 1 - 3 * j, abs=5e-3)
# Step 2: operators and fields, by plane spin of the components
S0, V1, T2 = 1, 2 * (1 - 3) + 2, 2 * (1 - 6) + 4 * (1 - 3) + 4
assert (S0, V1, T2) == (1, -2, -14)
grav, chi, phi = T2 - 2 * V1, T2 - V1 - S0, S0
assert (grav, chi, phi) == (-10, -13, 1) and (10 - 8, 10 - 4 - 1) == (2, 5) and grav + chi + phi == -22
# the published surface terms [1]: unit = (b d/db - 1) of (b/6)((2 pi/b)^2 - 1) at b = 2 pi
b = 2 * pi; unit = b * (-(2 * pi / b)**2 - 1) / 6 - 0
assert near(unit, -2 * pi / 3, rel=1e-12)
assert near((b * 2 - 0) / unit, -6, rel=1e-12)                      # vector: 2(b - 2 pi)
assert near((b * 12 - 8 * pi) / unit, -24, rel=1e-12)               # Lichnerowicz, d = 4: 2(d+2)(b - 2 pi) + 8 pi
assert near(b * 12 / unit, -36, rel=1e-12) and 10 - 36 == -26       # the part that the smooth heat kernel has: tr E = -6R
# Step 3: the propagator's determinant on flat space (engine: three plane waves in sqrt(g)(aR + b Ric^2 + c R^2))
def mul(spec, A, B):
    out = {}
    for m1, a in A.items():
        for m2, b_ in B.items():
            if not m1 & m2: out[m1 | m2] = out.get(m1 | m2, 0) + np.einsum(spec, a, b_)
    return out
def add(*terms):
    out = {}
    for c, A in terms:
        for m, a in A.items(): out[m] = out.get(m, 0) + c * a
    return out
def tr(spec, A): return {m: np.einsum(spec, a) for m, a in A.items()}
def quad_action(A, B, l, a, b_, c):                # coefficient of A(l) B(-l) in sqrt(g)(a R + b Ric^2 + c R^2), flat background
    I = np.eye(4, dtype=complex); h = {1: A.astype(complex), 2: B.astype(complex)}; P = {1: l, 2: -l, 3: 0 * l}
    ginv = add((1, {0: I}), (-1, h), (1, mul('ab,bc->ac', h, h)))
    L = add((1, tr('aa->', h)), (-0.5, tr('aa->', mul('ab,bc->ac', h, h)))); sq = add((1, {0: np.array(1 + 0j)}), (0.5, L), (1 / 8, mul(',->', L, L)))
    d = lambda X: {m: 1j * np.multiply.outer(P[m], x) for m, x in X.items() if m in (1, 2)}
    dg = d(h); Gam = mul('ls,smn->lmn', ginv, add((0.5, tr('msn->smn', dg)), (0.5, tr('nsm->smn', dg)), (-0.5, dg)))
    dG = d(Gam); GG = mul('rml,lns->rsmn', Gam, Gam)
    Ric = tr('rsrn->sn', add((1, tr('mrns->rsmn', dG)), (-1, tr('nrms->rsmn', dG)), (1, GG), (-1, tr('rsnm->rsmn', GG))))
    R = mul('sn,sn->', ginv, Ric); Ricup = mul('ma,an->mn', ginv, mul('ab,bn->an', Ric, ginv))
    return mul(',->', sq, add((a, R), (b_, mul('mn,mn->', Ricup, Ric)), (c, mul(',->', R, R)))).get(3, 0)
BASIS = []
for i in range(4):
    for k in range(i, 4):
        e = np.zeros((4, 4)); e[i, k] = e[k, i] = 1.0; BASIS.append(e)
def kinetic(l, f2sq, f0sq, alpha=0.9):             # S_E = -R/2 + C^2/(2 f2^2) - R^2/(6 f0^2), Mbar = 1, de Donder gauge fixing
    F = lambda A: l @ A - 0.5 * l * np.trace(A)
    return np.array([[(quad_action(A, B, l, -0.5, 1 / f2sq, -1 / (3 * f2sq) - 1 / (6 * f0sq)) + F(A) @ F(B) / alpha).real for B in BASIS] for A in BASIS])
e4 = np.array([0, 0, 0, 1.0]); K1, K2 = kinetic(e4, 0.5, 8.0), kinetic(2 * e4, 0.5, 8.0); Kb = (K2 - 4 * K1) / 12; Ka = K1 - Kb
assert near(np.abs(kinetic(1.5 * e4, 0.5, 8.0) - 2.25 * Ka - 2.25**2 * Kb).max(), 0, abs=1e-9) and np.linalg.matrix_rank(Kb, tol=1e-9) == 6
r = [np.linalg.det(Ka + s * Kb) / ((s + 0.25)**5 * (s + 4.0)) for s in (0.3, 1.7, 9.0)]
assert near(r[0], r[1], rel=1e-9) and near(r[1], r[2], rel=1e-9)   # det K = const s^10 (s + f2^2/2)^5 (s + f0^2/2)
# Step 4: the logarithm, cone against the published running
Mb, mchi, mphi = 2.435e18, 7.2e12, 2.9e13; f2, f0 = 2 * (mchi / Mb)**2, 2 * (mphi / Mb)**2
assert near(f2, 1.75e-11, rel=0.01) and near(f0, 2.84e-10, rel=0.01)
cone, smooth, pub = (chi * f2 + phi * f0) / 6, ((chi - 12) * f2 + phi * f0) / 6, 2 * f0 / 3 - 5 * f2**2 / (3 * f0)
assert near(cone, 9.4e-12, rel=0.02) and near(smooth, -2.56e-11, rel=0.02) and near(pub, 1.87e-10, rel=0.01) and near(pub / cone, 20, rel=0.03)
assert near((2 * f0 / 3) / (f0 / 6), 4, rel=1e-12) and near(5 * f2**2 / (3 * f0), 1.8e-12, rel=0.02)
assert near(cone / (16 * pi**2), 5.9e-14, rel=0.03)                 # relative change of the area coefficient per e-fold of scale
assert near(pub / (16 * pi**2), 1.2e-12, rel=0.03)
```

## What it changes

- **`scorecard/bh-entropy.md`**: stays not-addressed. Its first "to partial" route needs rewording: on the cone the divergence is not absorbed "in the four inputs" by the same combination as the running, and the quantity is not a count (χ is in it; the total is negative).
- **`proposals/fakeon-black-hole/proposal.md`**, S3 and kill condition 3 ("S3 computed with a non-zero share for χ"): χ's share is not zero on the cone (−13 u(m_χ)) nor in the published running (−5f₂⁴/(3f₀²)). I do not edit that note; its reviewers should decide whether the condition has fired.
- **`requirements.md` row 7**: not moved.
- **Kill conditions of this proposal**: none fires.

## What was tried and not done

- Not done: the cone with the full fourth-order operator, including the terms where the tip's curvature mixes h's sectors; Step 5(c) says they matter. A definition of the quantum theory of the metric on a singular background is missing: "one must first formulate the quantum theory for the metric perturbations on singular backgrounds" [1, Sec. 5.3].
- Not done: Schwarzschild in place of Rindler; a physical (gauge-invariant) version of the comparison, such as the running of m_χ²/M̄².
- Not done: X of [2] in the gauge used here.
- The derivative at β = 2π is taken from α < 1. From α > 1 the |j| term changes sign (the mode sum has a kink at α = 1 for j ≠ 0); [1] continues analytically from one side, as here.
- Tried: reading the spin-2 tip term from tr E = −6R of the Lichnerowicz operator. It gives −3j² per component where the modes give −3|j|; they agree for j = 1 and differ for j = 2 (Step 2).

## Sources

1. Fursaev & Miele 1996, "Cones, Spins and Heat Kernels", arXiv:hep-th/9605153. **Opened** (TeX source): abstract, Sec. 1, the surface terms of Sec. 2, Sec. 3.2, Sec. 5.2 and 5.3.
2. Salvio 2018, "Quadratic Gravity", arXiv:1804.09944. **Opened** (TeX source): Sec. 3.2.2, the equation for M̄² and the two sentences on X.
3. `proposals/zero-action-gravity/development/cone-entropy.md` (codinhood, task 3165): the scalar's cone term and the identity used in Step 1.
4. `proposals/quadratic-gravity-fakeon/development/euler-counterterm.md` (task 3779); `scorecard/bh-entropy.md`; `proposals/fakeon-black-hole/proposal.md`.
