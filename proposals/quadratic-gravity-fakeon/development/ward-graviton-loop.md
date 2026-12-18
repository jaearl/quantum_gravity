# The three-graviton identity with the action's own vertices: contracting the χ–graviton loop cancels a propagator, so the identity holds for the real part, for quadratic-gravity-fakeon

- proposal: quadratic-gravity-fakeon, revision 1
- task: 3769
- author: jaearl, 6 December 2026

## Result

`development/ward-real-part.md`, Step 5 argued the form of the graviton diagram; this file computes it with the vertices of the action.

1. **Vertex identity, computed.** With V the cubic vertex (one background graviton of momentum p, two quantum legs of momenta l₁, l₂) of the action plus the background-covariant gauge-fixing term, K the kinetic matrix and L_ξ the Lie derivative,

   V(L_ξδ; A, B) = −A·K(l₁)·(L_ξB) − (L_ξA)·K(l₂)·B.

   At the seeded random complex momenta of the check block it holds to 2 × 10⁻¹⁶ of the vertex's size (the block asserts 10⁻¹²), for the gravitational action and for the gauge-fixing term separately.
2. **On the cut.** Put the χ leg on its mass shell (a polarisation in the five-dimensional null space of K(l₂) at l₂² = −m_χ²; the check block takes a fixed vector projected on that space, so the numbers do not depend on the basis the SVD returns), above the threshold. Then the contracted vertex is −K(l₁)Λ with Λ = L_ξB, and multiplying by the propagator of the other line gives −Λ: finite as l₁² → 0, although the propagator itself grows as 1/l₁⁴ (measured exponent 1.99) and a vertex with a generic background grows with it. The same holds with the legs exchanged. With both legs on shell the amplitudes for a pure-gauge background are below 10⁻¹⁴ (largest singular value over the two null spaces), against 22 for a generic one.
3. **Consequence for the rule.** p_μ times the loop integrand with one χ and one graviton line is a sum of two terms, each with one propagator only. Neither has the two-particle cut. So the contraction of the diagram has no discontinuity at the χ threshold: the two analytic continuations of p_μΠ^{μν,ρσ} agree, their average equals each, and **the identity that holds for the Feynman amplitude holds unchanged for the real part**. The part the rule removes (half the discontinuity) is transverse by itself, point by point in phase space.
4. **Verdict.** This is "the three-graviton identity, under the rule" of `scorecard/weinberg-witten.md`'s route to reproduces, at one loop, in one family of gauges, for the threshold with one χ line. I recommend the cell's reviewers consider moving it; I do not move it. `requirements.md` row 6: its open part (the identity with gravitational vertices) is computed for this diagram.

## Conventions

- Euclidean signature, M̄ = 1. S_E = ∫√g [−R/2 + C²/(2f₂²) − R²/(6f₀²)], C² → 2R_{μν}² − ⅔R². Test values f₂² = ½, f₀² = 8: m_χ² = ¼, m_φ² = 4.
- g = ḡ + h; gauge fixing (1/2α)√ḡ ḡ^{μν}F_μF_ν, F_μ = ∇̄^ρh_ρμ − ½∇̄_μh, with α = 0.9 and 0.3. Ghosts do not enter the diagram with a χ line.
- A, B are polarisation tensors; K_AB(l) is the coefficient of A(l)B(−l) in the quadratic action; the propagator is K⁻¹.
- L_ξX_μν = ξ^λ∂_λX_μν + X_λν∂_μξ^λ + X_μλ∂_νξ^λ; a pure-gauge background is L_ξδ = i(p_μξ_ν + p_νξ_μ).
- On-shell momenta are Euclidean vectors with imaginary fourth component: l₁ = (k n, iE₁), l₂ = (−k n, iE₂), p = −l₁ − l₂, E₂ = √(k² + m_χ²), s = (E₁ + E₂)² > m_χ².
- The rule: the average of the two analytic continuations around each threshold with a χ line (`ward-real-part.md`, Conventions).

## Calculation

**Step 1: the identity.** The action S[ḡ + h] and the gauge-fixing term are invariant when ḡ and h are both transformed as tensors: δḡ = L_ξḡ, δh = L_ξh. At first order in ξ and second in h about ḡ = δ this is Result 1. The vertices are built by inserting three plane waves in the curvature tensors (gravity) and in ∇̄h with the Christoffel symbols of ḡ (gauge fixing); the check block evaluates both sides. Sizes: the gravitational vertex is of order 3 × 10⁴ at the test point and the sum of the three terms 7 × 10⁻¹²; for the gauge-fixing term 1.4 × 10³ and 10⁻¹³.

**Step 2: the χ leg on shell.** K(l₂) at l₂² = −m_χ² has exactly five null vectors (singular values: five below 10⁻¹⁵, the next 0.035). For B one of them the second term of Result 1 vanishes and V(L_ξδ; ·, B) = −K(l₁)Λ. The check block confirms it to 10⁻¹⁵ and then multiplies by K(l₁)⁻¹ at l₁² = −0.34, −10⁻², −10⁻⁴:

| l₁² | largest entry of K(l₁)⁻¹ | K⁻¹·V, pure-gauge background | K⁻¹·V, generic background |
|---|---|---|---|
| −0.34 | 96 | 2.0 (= Λ) | 6.2 × 10² |
| −9.8 × 10⁻³ | 2.1 × 10⁴ | 1.7 (= Λ) | 7.2 × 10⁴ |
| −9.8 × 10⁻⁵ | 2.0 × 10⁸ | 1.7 (= Λ) | 6.6 × 10⁸ |

The propagator's 1/l⁴ growth comes from its gauge parts (terms l_μl_ν/l⁴ and beyond), the "1/p⁴ parts" of the task. They are cancelled with the rest: the identity is a matrix statement and does not distinguish physical from gauge components. The cancellation is of the χ-line product only: in Step 4 the term that keeps D(l₁) still carries the massless line's 1/l⁴ gauge parts, which is harmless for the χ threshold because it is one line.

**Step 3: the massless leg on shell.** K(l₁) at l₁² = 0 has six null vectors (two physical, four gauge). For A one of them and the χ leg off shell, V(L_ξδ; A, ·) = −K(l₂)Λ′, and K(l₂)⁻¹ times it is −Λ′ (10⁻¹⁰).

**Step 4: the loop.** With D = K⁻¹, Result 1 gives for the bubble's integrand, contracted on one vertex,

V(L_ξδ)_{AB} D(l₁)^{AA′} D(l₂)^{BB′} V′_{A′B′} = −(L_ξ)_B{}^{A′} D(l₂)^{BB′}V′_{A′B′} − (L_ξ)_A{}^{B′} D(l₁)^{AA′}V′_{A′B′}.

Each term has one propagator. A two-particle discontinuity needs both lines singular together; neither term has that. After the shift of the loop momentum that dimensional regularisation allows, each term is a polynomial in p times a one-line integral: no branch point at s = m_χ². Therefore p_μΠ₊ = p_μΠ₋ for the two continuations Π± of this diagram, and p_μ(Π₊ + Π₋)/2 = p_μΠ₊: the average continuation satisfies the identity that the Feynman amplitude does. Whatever closes that identity (the seagull diagram, the ghost loop, the one-point function) is a polynomial in p and is the same for both.

**Step 5: gauge parameter.** Steps 1 to 3 are repeated at α = 0.3 with the same outcome.

```check
import numpy as np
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
I4 = np.eye(4, dtype=complex)
class Ctx:
    def __init__(self, moms):
        self.P = {m: sum((moms[i] for i in range(3) if m >> i & 1), np.zeros(4, complex)) for m in range(8)}
    def d(self, A): return {m: 1j * np.multiply.outer(self.P[m], x) for m, x in A.items() if m}
def inv_sqrt(h):
    """inverse and sqrt(det) of delta + h, to third order."""
    ginv = {0: I4}
    for _ in range(3): ginv = add((1, {0: I4}), (-1, mul('ab,bc->ac', h, ginv)))
    M2 = mul('ab,bc->ac', h, h); M3 = mul('ab,bc->ac', M2, h)
    L = add((1, tr('aa->', h)), (-0.5, tr('aa->', M2)), (1 / 3, tr('aa->', M3))); L2 = mul(',->', L, L)
    return ginv, add((1, {0: np.array(1 + 0j)}), (0.5, L), (1 / 8, L2), (1 / 48, mul(',->', L2, L)))
def christoffel(ctx, g, ginv):
    dg = ctx.d(g); return mul('ls,smn->lmn', ginv, add((0.5, tr('msn->smn', dg)), (0.5, tr('nsm->smn', dg)), (-0.5, dg)))
def S_grav(ctx, h, a, b, c):
    """dict mask -> coefficient of sqrt(g)(a R + b Ric^2 + c R^2) for g = delta + h."""
    ginv, sq = inv_sqrt(h); g = add((1, {0: I4}), (1, h)); Gam = christoffel(ctx, g, ginv)
    dG = ctx.d(Gam); GG = mul('rml,lns->rsmn', Gam, Gam)
    Ric = tr('rsrn->sn', add((1, tr('mrns->rsmn', dG)), (-1, tr('nrms->rsmn', dG)), (1, GG), (-1, tr('rsnm->rsmn', GG))))
    R = mul('sn,sn->', ginv, Ric); Ricup = mul('ma,an->mn', ginv, mul('ab,bn->an', Ric, ginv))
    return mul(',->', sq, add((a, R), (b, mul('mn,mn->', Ricup, Ric)), (c, mul(',->', R, R))))
def S_gf(ctx, e, h, alpha):
    """(1/2 alpha) sqrt(gbar) gbar^{mn} F_m F_n, gbar = delta + e, F_m = gbar^{rs} nabla_r h_sm - (1/2) d_m (gbar^{rs} h_rs)."""
    ginv, sq = inv_sqrt(e); gb = add((1, {0: I4}), (1, e)); Gam = christoffel(ctx, gb, ginv)
    Dh = add((1, ctx.d(h)), (-1, mul('lrs,lm->rsm', Gam, h)), (-1, mul('lrm,sl->rsm', Gam, h)))      # nabla_r h_sm
    F = add((1, mul('rs,rsm->m', ginv, Dh)), (-0.5, ctx.d(mul('rs,rs->', ginv, h))))
    return mul(',->', sq, mul('m,m->', mul('mn,n->m', ginv, F), F)), 1 / (2 * alpha)
def lie(ctx, xi, X):
    """Lie derivative of the symmetric tensor field X along xi (flat indices): xi^l d_l X_mn + X_ln d_m xi^l + X_ml d_n xi^l."""
    dX = ctx.d(X); dxi = ctx.d(xi)
    out = add((1, mul('ln,ml->mn', X, dxi)), (1, mul('ml,nl->mn', X, dxi)))
    if dX: out = add((1, out), (1, mul('l,lmn->mn', xi, dX)))
    return out
def total(moms, xi, A, B, par, with_lie=(True, True, True)):
    """mask-7 coefficient of S_grav + S_gf for gbar = delta + L_xi delta, h = A + B + L_xi(A + B) (pieces switchable)."""
    a, b, c, alpha = par; ctx = Ctx(moms); X = {1: xi.astype(complex)}
    hA, hB = {2: A.astype(complex)}, {4: B.astype(complex)}
    e = lie(ctx, X, {0: I4}) if with_lie[0] else {}
    h = add((1, hA), (1, hB))
    if with_lie[1]: h = add((1, h), (1, lie(ctx, X, hA)))
    if with_lie[2]: h = add((1, h), (1, lie(ctx, X, hB)))
    Sg = S_grav(ctx, add((1, e), (1, h)), a, b, c).get(7, 0)
    gf, w = S_gf(ctx, e, h, alpha); return Sg, w * gf.get(7, 0)

BASIS = []
for i in range(4):
    for j in range(i, 4):
        e_ = np.zeros((4, 4)); e_[i, j] = e_[j, i] = 1.0; BASIS.append(e_)
coords = lambda Tn: np.array([Tn[i, j] for i in range(4) for j in range(i, 4)])
tens = lambda c: sum(ci * e_ for ci, e_ in zip(c, BASIS))
def kin(l, par):                                   # K_AB(l): A carries l, B carries -l; gravity + gauge fixing, flat background
    a, b, c, alpha = par; z = np.zeros(4, complex); ctx = Ctx([z, l, -l]); K = np.zeros((10, 10), complex)
    for i, A in enumerate(BASIS):
        for j, B in enumerate(BASIS):
            h = {2: A.astype(complex), 4: B.astype(complex)}
            gf, w = S_gf(ctx, {}, h, alpha); K[i, j] = S_grav(ctx, h, a, b, c).get(6, 0) + w * gf.get(6, 0)
    return K
def vertex(moms, eps, A, B, par):                  # cubic vertex: background wave eps, quantum legs A, B
    a, b, c, alpha = par; ctx = Ctx(moms); e = {1: eps.astype(complex)}; h = {2: A.astype(complex), 4: B.astype(complex)}
    gf, w = S_gf(ctx, e, h, alpha); return S_grav(ctx, add((1, e), (1, h)), a, b, c).get(7, 0) + w * gf.get(7, 0)
rng = np.random.default_rng(3); cplx = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
sym = lambda: (lambda x: x + x.T)(cplx(4, 4))
# Step 1: the identity at generic complex momenta, gravity and gauge fixing separately
par = (-0.5, 2.0, -2 / 3 - 1 / 48, 0.9)            # S_E = -R/2 + C^2/(2 f2^2) - R^2/(6 f0^2), f2^2 = 1/2, f0^2 = 8: m_chi^2 = 1/4, m_phi^2 = 4
l1, l2, xi, A, B = cplx(4), cplx(4), cplx(4), sym(), sym(); p = -l1 - l2
Sg, Sf = total([p, l1, l2], xi, A, B, par); Vg, Vf = total([p, l1, l2], xi, A, B, par, (True, False, False))
assert abs(Sg) < 1e-12 * abs(Vg) and abs(Sf) < 1e-12 * abs(Vf) and abs(Vg) > 1 and abs(Vf) > 1
# Steps 2, 3: chi on its mass shell, the massless line approaching its own, above the threshold
rng = np.random.default_rng(11); m2 = 0.25; n = rng.normal(size=3); n /= np.linalg.norm(n); k = 0.7
xi = cplx(4); epsg = rng.normal(size=(4, 4)); epsg = epsg + epsg.T; E2 = np.sqrt(k * k + m2)
assert (k + E2)**2 > m2                            # s = (E1 + E2)^2 above m_chi^2
for alpha in (0.9, 0.3):
    par = (-0.5, 2.0, -2 / 3 - 1 / 48, alpha); l2 = np.array([*(-k * n), 1j * E2])
    sv = np.linalg.svd(kin(l2, par)); nullB = sv[2][5:].conj(); assert sv[1][4] > 1e-3 and sv[1][5] < 1e-12       # five polarisations of chi
    pick = lambda N, v: (lambda u: u / np.linalg.norm(u))(N.T @ (N.conj() @ v))   # fixed vector projected on the null space: independent of the SVD's basis
    Bn = tens(pick(nullB, np.arange(1.0, 11.0))); norms = []
    for delta in (0.3, 1e-2, 1e-4):
        l1 = np.array([*(k * n), 1j * k * (1 + delta)]); p = -l1 - l2; K1 = kin(l1, par); D1 = np.linalg.inv(K1)
        X = np.array([vertex([p, l1, l2], 1j * (np.outer(p, xi) + np.outer(xi, p)), EA, Bn, par) for EA in BASIS])
        lam = coords(lie(Ctx([p, l1, l2]), {1: xi}, {4: Bn.astype(complex)})[5])
        assert abs(X + K1 @ lam).max() < 1e-12 and abs(X).max() > 0.1                       # p.V = -K(l1) Lambda
        G = np.array([vertex([p, l1, l2], epsg, EA, Bn, par) for EA in BASIS])
        norms.append((abs((l1 @ l1).real), abs(D1).max(), abs(D1 @ G).max(), abs(lam).max()))
        if delta > 1e-3: assert abs(D1 @ X + lam).max() < 1e-6 * abs(lam).max() and abs(lam).max() > 0.5   # the propagator is cancelled
    slope = np.log(norms[2][1] / norms[1][1]) / np.log(norms[1][0] / norms[2][0])
    assert near(slope, 2, abs=0.05) and norms[2][2] > 1e3 * norms[1][2]                      # D(l1) grows as 1/l1^4; a generic vertex feels it
    if alpha == 0.9:                                                                         # the table
        for row, st in zip(norms, ((0.34, 96, 6.2e2, 2.0), (9.8e-3, 2.1e4, 7.2e4, 1.7), (9.8e-5, 2.0e8, 6.6e8, 1.7))):
            assert all(near(v, w_, rel=0.05) for v, w_ in zip(row, st))
        assert near(slope, 1.99, abs=0.01) and near(sv[1][4], 0.035, rel=0.02)
    # both lines on shell: amplitudes into the null vectors of both kinetic matrices
    l1 = np.array([*(k * n), 1j * k]); p = -l1 - l2; s1 = np.linalg.svd(kin(l1, par)); nA = int((s1[1] < 1e-10).sum()); assert nA == 6
    nullA = s1[2][10 - nA:].conj(); eps_xi = 1j * (np.outer(p, xi) + np.outer(xi, p))
    amp = lambda eps: np.linalg.norm(np.array([[vertex([p, l1, l2], eps, tens(a_), tens(b_), par) for b_ in nullB] for a_ in nullA]), 2)   # largest singular value: basis-independent
    Mg, Mv = amp(eps_xi), amp(epsg)
    assert Mg < 1e-12 and Mv > 5 and near(Mv, 22, rel=0.03)
    # massless leg on shell, chi leg off shell
    l2o = np.array([*(-k * n), 1j * E2 * 1.3]); po = -l1 - l2o; A0 = tens(pick(nullA, np.arange(1.0, 11.0))); K2 = kin(l2o, par)
    Y = np.array([vertex([po, l1, l2o], 1j * (np.outer(po, xi) + np.outer(xi, po)), A0, EB, par) for EB in BASIS])
    lam = coords(lie(Ctx([po, l1, l2o]), {1: xi}, {2: A0.astype(complex)})[3])
    assert abs(Y + K2 @ lam).max() < 1e-12 and abs(np.linalg.inv(K2) @ Y + lam).max() < 1e-10 and abs(Y).max() > 1
```

## What it changes

- **`development/ward-real-part.md`**: its Step 5 ("argued") and its "Not computed: the graviton diagram with its own vertices and the 1/p⁴ parts of the propagators" are now computed at the level of the integrand.
- **`scorecard/weinberg-witten.md`**: see Result 4. The cell is partial; this supplies the second of its two routes to reproduces. Left to the cell's reviewers.
- **`requirements.md` row 6**: the open part is narrowed to what is listed below.
- **Kill conditions**: none fires. "To in-tension: attack 3410 finding that the prescription breaks them" is not what is found.

## What was tried and not done

- Not done: the integrated self-energy and its real part as numbers. The diagram is quartically divergent by power counting, and the argument does not need its value.
- Not done: the closure of the Feynman-amplitude identity itself (seagull, ghost loop, one-point function), which is the standard statement of background-field invariance with a regulator that allows shifts; assumed, not recomputed.
- Not done: gauges that are not background covariant, where the identity has extra terms with ghosts; a fourth-order gauge-fixing term; two loops; thresholds with two χ lines (the same identity applies line by line, not run).
- The on-shell test uses test values of f₂² and f₀², not the proposal's (10⁻¹¹): the identity is exact in the couplings.
- Tried: reading the cancellation off very close to the shell (l₁² = 10⁻⁶). The matrix inversion loses all digits there (condition number 10¹²); the table stops at 10⁻⁴.

## Sources

1. `proposals/quadratic-gravity-fakeon/development/ward-real-part.md` (codinhood): the rule as quoted there from Anselmi & Piva, arXiv:1806.03605, Sec. 3, and Step 5. The paper was **not reopened** for this file.
2. `proposals/quadratic-gravity-fakeon/scorecard/weinberg-witten.md`; `requirements.md`.
- No paper was opened: the calculation is from the action. Disclosure: the plane-wave method is the one of my file `development/soft-vertex-zero-momentum.md` (task 3883, pending review).
