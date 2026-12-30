# The horizon threshold at second order in Gm: it moves down from 1.904 to about 1.45, for entire-form-factor-gravity

- proposal: entire-form-factor-gravity, revision 2
- task: 3882
- author: jaearl, 6 December 2026

## Result

`horizon-threshold.md` found a horizon first at GmM = 1.904 in an approximation that keeps the form factor on the source only, and gave no error bound. This file computes the first dropped order: the complete O((Gm)²) term of g^{RR} for a static point mass, from the cubic vertex of the action.

1. **First order reproduced.** Gm_MS = Gm·P(MR/2), threshold 1.904 at R = 3.02/M.
2. **Second order.** With μ = GmM, m the mass at infinity and R the areal radius,

   g^{RR} = 1 − μ A(R) − μ² B(R) + O(μ³), A = 2P(MR/2)/(MR).

   B is positive at every radius computed (0.3/M to 12/M), with maximum 0.141 at R = 2.10/M and B = 0.0948 at R = 3.02/M. At the old threshold the second-order term is 0.34, so g^{RR} = −0.34 there: a horizon already exists.
3. **Threshold at this order: GmM = 1.447**, i.e. 2Gm ≥ 2.89/M, at R = 2.57/M. It is 0.76 of the first-order value.
4. **Not controlled.** At the new threshold the second-order term is 0.27 against 0.73 for the first: a ratio of 0.36. Two other ways of cutting the same series give 1.30 (a [1/1] Padé in μ at fixed R) and 1.231 (truncating at fixed isotropic radius, where the terms are 0.55 and 0.45). The third order was not computed. I read the result as **GmM = 1.4 ± 0.2, below 1.904 and above the linear g_tt value 0.886**.
5. **Sign.** The energy of the field outside a radius is negative, so the mass inside is larger than the mass at infinity; the same effect gives the second-order mass at infinity, −3/(2√π) (Gm)²M, which the calculation reproduces to 12 digits (Step 4).

## Conventions

- c = ħ = 1; signature (−, +, +, +); units M = 1 in the calculation, so momenta are in units of M and τ = 1/M² = 1.
- Action [1, Eq. 2, with F₃ = 0 and 2F₁ = −F₂]: S = (16πG)⁻¹ ∫√−g [R + G^{μν} F(□) R_μν], F(□) = (e^{−□/M²} − 1)/□. Its quadratic part is Einstein's with a(□) = 1 + F□ = e^{−□/M²} (Step 1).
- First-order solution: h_μν = −2Φ δ_μν (isotropic coordinates, Φ = Ψ), Φ = −(Gm/r) erf(Mr/2).
- Field equations: 𝔈^{μν} ≡ −16πG δS/δg_μν = 8πG √−g T^{μν}. For a particle at rest √−g T^{00} = m u⁰ δ³(x).
- Areal radius R; Misner–Sharp mass from g^{RR} = 1 − 2Gm_MS/R, and Gm_MS(R) = −½∫₀^R G^t_t R′² dR′, an identity for any static spherical metric.

## Calculation

**Step 1: the cubic vertex.** Put g = η + Σᵢ εᵢ Aᵢ e^{ipᵢ·x} with three plane waves, p₁ + p₂ + p₃ = 0, and keep the term in ε₁ε₂ε₃. Every operator is then algebraic. The one non-trivial piece is F(□) on the first-order Ricci tensor at second order: □ = □₀ + δ□, and between plane waves with □₀ eigenvalues λ_in and λ_out

$$ \delta F=\frac{F(\lambda_{\rm out})-F(\lambda_{\rm in})}{\lambda_{\rm out}-\lambda_{\rm in}}\;\delta\Box , $$

with δ□ the first-order change of g^{αβ}∇_α∇_β on a rank-2 tensor. Two tests are in the check block, part A: the cubic term is invariant under a diffeomorphism of the two-wave metric to 10⁻¹⁰ of its size, for generic momenta and polarisations; and the F = 0 vertex gives √−g G^{00} = 2∇²Φ + 3|∇Φ|² + …, which I derived separately from the conformally flat form of the metric. Two more were run outside it: without the δF term the invariance fails at order one, and the quadratic term of the same code gives a(□) = 1 + F□.

**Step 2: the 00 equation at second order.** For two legs −2Φδ_μν with static momenta p, q (k = p + q, P = p², Q = q², X = p·q, K = k²), the bilinear part of 𝔈^{00} is ∫d³p/(2π)³ V Φ(p)Φ(q) with

$$ V=-3X+F_pP(P+5X+\tfrac52Q)+F_qQ(Q+5X+\tfrac52P)+F_k(6X^2+6(P+Q)X+P^2+4PQ+Q^2)+\tfrac12D_{pq}PQK-D_{pk}P\,W(P,Q)-D_{qk}Q\,W(Q,P), $$

W(P,Q) = 12X² + 12QX + 3Q² + 10PX + 5PQ + 2P², F_p = F(−P), D_{ij} the divided difference of F between legs i and j. The polynomials were fitted to the numerical vertex at 40 random momenta (residual 10⁻¹¹) and are re-tested in the check block. The second-order equation is

e^{−∇²}(√−g G^{00})⁽¹⁾[h₂] + 𝔑[Φ,Φ] = c · 8πGm δ³,

where 𝔑 is the bilinear term and c is a number from u⁰ at the particle. So the second-order part of √−g G^{00} is

𝔊₂(k) = 𝔑_GR(k) − e^{−K} 𝔑(k) + (a multiple of the first-order source).

Every term is finite: Φ(p) = −4πGm e^{−P}/P, and F grows only as e^{K}/K, which the prefactor e^{−K} removes. No position-space object such as e^{−∇²} acting on Φ′² is ever formed.

**Step 3: the mass function.** G^t_t = −(1 + 4Φ)√−g G^{00} to this order, and R = r(1 − Φ). Then Gm_MS = μP + μ²[m₂(r) + …] with

m₂(r) = ½∫₀^r r′² [𝔊₂ + 2Φ∇²Φ − 2r′Φ′∇²Φ] dr′ (per μ², Φ per unit Gm).

The multiple of the first-order source adds a multiple of P; it is fixed by requiring Gm_MS(∞) = Gm, which defines m as the mass at infinity. Expanding at fixed areal R,

B(R) = (2/R)[m₂(R) − m₂(∞)P + R³Φ∇²Φ].

**Step 4: a test that uses the non-local terms.** The energy of a static source to second order is m + ½mΦ(0) = m(1 − μ/(2√π)). The source term contributes c = −Φ(0), i.e. +μ/√π, so the field must contribute m₂(∞) = −3/(2√π) = −0.846284375. Computed: −0.846284375322. Of this, −0.4957 is ∫𝔊₂, which is dominated by the non-local terms of V (at k = 1.5 they give 7.27 against −0.22 from the Einstein term). A wrong coefficient in V would show here.

**Step 5: threshold.** The smallest μ at which max_R(μA + μ²B) = 1. Numbers in Result 2 to 4.

```check
import numpy as np
from math import erf, sqrt, pi, exp
from numpy.polynomial.legendre import leggauss
# --- A. cubic vertex by multilinear plane waves: g = eta + sum_i eps_i A_i e^{i p_i x}; a field is {mask: array}
eta = np.diag([-1.0, 1, 1, 1]).astype(complex)
def mul(spec, A, B):
    out = {}
    for m1, a in A.items():
        for m2, b in B.items():
            if not m1 & m2: out[m1 | m2] = out.get(m1 | m2, 0) + np.einsum(spec, a, b)
    return out
def add(*terms):
    out = {}
    for c, A in terms:
        for m, a in A.items(): out[m] = out.get(m, 0) + c * a
    return out
def tr(spec, A): return {m: np.einsum(spec, a) for m, a in A.items()}
def action(moms, g, F):
    """coefficient of eps_0 eps_1 eps_2 in sqrt(-g) [R + G^{mn} F(Box) R_mn]; F(lambda) acts on Box eigenvalue lambda"""
    Pm = {m: sum((moms[i] for i in range(3) if m >> i & 1), np.zeros(4, complex)) for m in range(8)}
    d = lambda A: {m: 1j * np.multiply.outer(Pm[m], a) for m, a in A.items() if m}
    E = {0: eta.copy()}; h = {m: a for m, a in g.items() if m}; ginv = E
    for _ in range(3): ginv = add((1, E), (-1, mul('ab,bc->ac', E, mul('ab,bc->ac', h, ginv))))
    M = mul('ab,bc->ac', E, h); M2 = mul('ab,bc->ac', M, M); M3 = mul('ab,bc->ac', M2, M)
    L = add((1, tr('aa->', M)), (-0.5, tr('aa->', M2)), (1 / 3, tr('aa->', M3)))
    L2 = mul(',->', L, L); sq = add((1, {0: np.array(1 + 0j)}), (0.5, L), (1 / 8, L2), (1 / 48, mul(',->', L2, L)))
    dg = d(g); Gam = mul('ls,smn->lmn', ginv, add((0.5, tr('msn->smn', dg)), (0.5, tr('nsm->smn', dg)), (-0.5, dg)))
    dG = d(Gam); GG = mul('rml,lns->rsmn', Gam, Gam)
    Ric = tr('rsrn->sn', add((1, tr('mrns->rsmn', dG)), (-1, tr('nrms->rsmn', dG)), (1, GG), (-1, tr('rsnm->rsmn', GG))))
    R = mul('sn,sn->', ginv, Ric); G = add((1, Ric), (-0.5, mul('mn,->mn', g, R)))
    lam = lambda m: -(Pm[m] @ eta @ Pm[m])
    X = {m: F(lam(m)) * a for m, a in Ric.items() if m not in (0, 7)}
    for k in (1, 2, 4):                                  # first-order change of F(Box): divided difference times delta Box
        T = {k: Ric[k]}
        DT = add((1, d(T)), (-1, mul('lam,ln->amn', Gam, T)), (-1, mul('lan,ml->amn', Gam, T)))
        DDT = add((1, d(DT)), (-1, mul('lba,lmn->bamn', Gam, DT)), (-1, mul('lbm,aln->bamn', Gam, DT)), (-1, mul('lbn,aml->bamn', Gam, DT)))
        for m, a in mul('ba,bamn->mn', ginv, DDT).items():
            if m not in (k, 7): X[m] = X.get(m, 0) + (F(lam(m)) - F(lam(k))) / (lam(m) - lam(k)) * a
    Gup = mul('ma,an->mn', ginv, mul('ab,bn->an', G, ginv))
    return mul(',->', sq, add((1, R), (1, mul('mn,mn->', Gup, X)))).get(7, 0)
rng = np.random.default_rng(1); F = lambda x: (np.exp(-x) - 1) / x
sym = lambda: (lambda a: (a + a.T).astype(complex))(rng.normal(size=(4, 4)))
p, q = rng.normal(size=4).astype(complex), rng.normal(size=4).astype(complex)      # gauge invariance, generic legs
g0 = {0: eta.copy(), 1: sym(), 2: sym()}; xi = {4: rng.normal(size=4).astype(complex)}
Pm = {4: -p - q, 5: -q, 6: -p, 1: p, 2: q}; d = lambda A: {m: 1j * np.multiply.outer(Pm[m], a) for m, a in A.items() if m}
Lie = add((1, mul('l,lmn->mn', xi, d(g0))), (1, mul('ln,ml->mn', g0, d(xi))), (1, mul('ml,nl->mn', g0, d(xi))))
size = abs(action([p, q, -p - q], {**g0, 4: sym()}, F))
assert abs(action([p, q, -p - q], add((1, g0), (1, Lie)), F)) < 1e-10 * size
I4 = np.eye(4, dtype=complex); e00 = np.zeros((4, 4), complex); e00[0, 0] = 1
phi = lambda P: -np.expm1(P) / P                        # F at Box = -P
def V(P, Q, X, fp, fq, fk, dpq, dpk, dqk):               # the 00 vertex for two legs h = -2 Phi delta_{mu nu}
    return (-3 * X + fp * P * (P + 5 * X + 2.5 * Q) + fq * Q * (Q + 5 * X + 2.5 * P)
            + fk * (6 * X**2 + 6 * (P + Q) * X + P**2 + 4 * P * Q + Q**2) + dpq * P * Q * (P + Q + 2 * X) / 2
            - dpk * P * (12 * X**2 + 12 * Q * X + 3 * Q**2 + 10 * P * X + 5 * P * Q + 2 * P**2)
            - dqk * Q * (12 * X**2 + 12 * P * X + 3 * P**2 + 10 * Q * X + 5 * P * Q + 2 * Q**2))
for _ in range(3):
    p = np.array([0, *rng.normal(size=3)], complex); q = np.array([0, *rng.normal(size=3)], complex)
    P, Q, X = (p @ p).real, (q @ q).real, (p @ q).real; K = P + Q + 2 * X
    val = -action([p, q, -p - q], {0: eta.copy(), 1: -2 * I4, 2: -2 * I4, 4: e00}, F).real / 2
    dd = lambda a, b: (phi(a) - phi(b)) / (b - a)
    near(val, V(P, Q, X, phi(P), phi(Q), phi(K), dd(P, Q), dd(P, K), dd(Q, K)), rel=1e-9)
    near(-action([p, q, -p - q], {0: eta.copy(), 1: -2 * I4, 2: -2 * I4, 4: e00}, lambda x: 0 * x).real / 2, -3 * X, rel=1e-9)
# --- B. second-order source in momentum space (M = 1, G m = mu): G2(k)/mu^2
def fe(P, s): return np.where(P < 1e-8, -np.exp(-s), -(np.exp(P - s) - np.exp(-s)) / np.where(P < 1e-8, 1, P))
def de(a, b, s):
    c = np.abs(a - b) < 1e-3 * (1 + a + b); m = 0.5 * (a + b); ms = np.where(m < 1e-3, 1, m)
    lim = np.where(m < 1e-3, (0.5 + m / 3) * np.exp(-s), (np.exp(m - s) * (m - 1) + np.exp(-s)) / ms**2)
    return np.where(c, lim, (fe(a, s) - fe(b, s)) / np.where(c, 1, b - a))
def integrand(P, Q, X, K):
    s = K + P + Q
    return -3 * X * (np.exp(-P - Q) - np.exp(-s)) - (V(P, Q, X, fe(P, s), fe(Q, s), fe(K, s), de(P, Q, s), de(P, K, s), de(Q, K, s)) + 3 * X)
xs, ws = leggauss(40)
def G2(k):
    tot = 0.0
    for a, b in ((0, k / 2), (k / 2, k / 2 + 3), (k / 2 + 3, k / 2 + 9)):
        for pp, wp in zip(0.5 * (b - a) * xs + 0.5 * (a + b), 0.5 * (b - a) * ws):
            cm = min(1.0, k / (2 * pp)); c = 0.5 * (cm + 1) * xs + 0.5 * (cm - 1)
            P = pp * pp; Q = P + k * k - 2 * pp * k * c
            tot += wp * np.sum(0.5 * (cm + 1) * ws * integrand(P, Q, pp * k * c - P, k * k) / Q)
    return 8 * tot
x2, w2 = leggauss(200); pz = 6 * (x2 + 1)
G20 = 8 * np.sum(6 * w2 * integrand(pz**2, pz**2, -pz**2, 0 * pz) / pz**2)
near(G20 / (4 * pi), -0.4957, rel=1e-3)
# --- C. mass function
Phi = lambda r: -erf(r / 2) / r
dPhi = lambda r: erf(r / 2) / r**2 - exp(-r * r / 4) / (sqrt(pi) * r)
lap = lambda r: exp(-r * r / 4) / (2 * sqrt(pi))
Pf = lambda r: erf(r / 2) - r / sqrt(pi) * exp(-r * r / 4)
def local(r):
    t = 0.5 * r * (x2 + 1)
    return sum(0.5 * r * w * u * u * (2 * Phi(u) * lap(u) - 2 * u * dPhi(u) * lap(u)) for u, w in zip(t, w2))
minf = 0.5 * (G20 / (4 * pi) + local(40.0))
near(minf, -1.5 / sqrt(pi), rel=1e-6)                   # ADM mass = m + m Phi(0)/2: the self-energy of the source
kn, kw = leggauss(16); kk = np.concatenate([0.25 * (kn + 1) + a for a in np.arange(0, 8, 0.5)]); kwt = np.tile(0.25 * kw, 16)
Gk = np.array([G2(k) for k in kk])
m2 = lambda r: 0.5 * (float(np.sum(kwt * Gk * (np.sin(kk * r) - kk * r * np.cos(kk * r)) / kk)) / (2 * pi**2) + local(r))
rs = np.linspace(0.3, 12, 500); A = np.array([2 * Pf(r) / r for r in rs]); mm = np.array([m2(r) for r in rs])
near(mm[-1], minf, rel=1e-3)
Bi = np.array([2 * (mm[i] - minf * Pf(r) + Phi(r) * Pf(r)) / r for i, r in enumerate(rs)])                # fixed isotropic r
Ba = np.array([2 * (mm[i] - minf * Pf(r) + r**3 * Phi(r) * lap(r)) / r for i, r in enumerate(rs)])        # fixed areal R
def thr(B):
    lo, hi = 0.1, 6.0
    for _ in range(50):
        mid = 0.5 * (lo + hi); lo, hi = (lo, mid) if (mid * A + mid * mid * B).max() > 1 else (mid, hi)
    i = (hi * A + hi * hi * B).argmax(); return hi, rs[i], hi * A[i], hi * hi * B[i]
near(1 / A.max(), 1.904, rel=1e-3); near(rs[A.argmax()], 3.02, rel=0.01)       # first order, reproduced
ta, ti = thr(Ba), thr(Bi)
near(ta[0], 1.447, rel=2e-3); near(ta[1], 2.57, rel=0.02); near(ta[2], 0.73, abs=0.01); near(ta[3], 0.27, abs=0.01)
near(ti[0], 1.231, rel=2e-3); near(ti[1], 2.10, rel=0.02); near(ti[2], 0.55, abs=0.01); near(ti[3], 0.45, abs=0.01)
near((1 / (A + Ba / A)).min(), 1.30, rel=5e-3)                                  # [1/1] Pade in mu at fixed R
near(Ba.max(), 0.141, rel=0.01); near(rs[Ba.argmax()], 2.10, rel=0.02); assert Ba.min() > -1e-3
near(np.interp(3.022, rs, Ba), 0.0948, rel=0.01); near(1.904**2 * 0.0948, 0.344, rel=0.01)
near(ta[3] / ta[2], 0.36, abs=0.01); near(2 * 1.447, 2.89, rel=2e-3); near(1.447 / 1.904, 0.76, abs=0.005)
```

## What it changes

- **`development/horizon-threshold.md`, Results 3 and 5**: its threshold 1.904 is an overestimate at the next order; the dropped terms lower it by about a quarter, and they are not small (ratio 0.36). "I cannot bound them" becomes: one further order computed, expansion parameter 0.36 at the threshold.
- **`proposal.md`, kill condition "Non-linear solutions with horizons below the threshold"**: the threshold there is the linear g_tt value, GmM = 0.886. The second-order value 1.4 ± 0.2 is above it, so the condition is still not met, with a margin of 1.6 instead of 2.15. A perturbative series is not a solution; the condition stays open in the full theory.
- **`requirements.md`, rows 7 and 8**: unchanged.
- No scorecard verdict moves.

## What was tried and not done

- Not computed: the third order (it needs the quartic vertex and the second-order metric h₂, not only its 00 source); the ± 0.2 is the spread of three truncations, not a bound.
- Not computed: h₂ itself, g_tt at second order, or the surface gravity. Only the 00 equation was needed for g^{RR}.
- Not done: the alternative in the task, a truncation of F at finite order in □. The series of e^{−t□} on the first-order curvature (a Gaussian of width 1/M²) has radius of convergence exactly t = 1/M², the value needed, so a truncation in □ does not converge on this solution.
- Tried first: the field equations of [1] expanded directly. Abandoned for the action, because gauge invariance of the cubic term is then a complete test.
- The exponential form factor only. The proposal's H (a power-law form factor) has a different F and was not treated.
- The Riemann-squared function F₃ is zero, as in the proposal; a non-zero F₃ changes V.

## Sources

1. Biswas, Conroy, Koshelev & Mazumdar 2013, "Generalized ghost-free quadratic curvature gravity", arXiv:1308.2319. **Opened** (TeX source): Eq. 2 (the action) and the field-equation section, used for the form of the action only; the vertex here is derived from the action.
2. `proposals/entire-form-factor-gravity/development/horizon-threshold.md` (codinhood, task 3777): the first-order solution, P(x), the threshold 1.904.
3. `proposals/entire-form-factor-gravity/proposal.md`: the rule (a = c, F₃ = 0) and the kill condition.
