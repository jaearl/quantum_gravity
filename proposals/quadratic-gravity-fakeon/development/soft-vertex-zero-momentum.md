# The one-loop scalar–graviton vertex at zero graviton momentum, computed with the χ and φ poles in the loop: the coefficient of p^μp^ν is 1 for every species, for quadratic-gravity-fakeon

- proposal: quadratic-gravity-fakeon, revision 1
- task: 3883
- author: jaearl, 6 December 2026

## Result

No scorecard verdict or requirement row moves. `development/soft-factor-one-loop.md` argued, without computing, that loops with a χ line leave the q → 0 vertex of the massless graviton equal to κp^μp^ν/2 for every species. This file computes it for a scalar of mass m, with the full one-loop graviton propagator of the action (massless graviton, χ and φ together) in the loop.

1. **Identity, at the level of the loop integrand.** The sum of all one-loop diagrams with one zero-momentum graviton attached equals the derivative of the self-energy integrand with respect to a constant background metric. Checked diagram class by diagram class at random momenta, to 10⁻⁸, for this action and for general relativity (Step 2).
2. **Form of the vertex.** With Σ(p²) the one-loop self-energy, the vertex at q = 0 is, in Euclidean form,
   Γ^{μν}(p, p; 0) = ½ δ^{μν} [p² + m² + Σ(p²)] − p^μp^ν [1 + Σ′(p²)].
   On the mass shell the first bracket vanishes, and dividing by the wave-function factor 1/(1 + Σ′) of the two legs leaves −p^μp^ν: the tree vertex. **The species-independent constant is exactly 1**, with no (E/m_χ)² correction at q = 0.
3. **Before that division the loop is not universal.** The coefficient 1 + Σ′ depends on the species. At Euclidean p² = m_χ², Landau–de Donder gauge, m_φ²/m_χ² = 16.2:

   | m²/m_χ² | 16π² (M̄²/m_χ²) [Σ′(m²) − Σ′(m_χ²)] |
   |---|---|
   | 0.01 | −10.39 |
   | 0.1 | −9.22 |
   | 4 | +17.80 |

   With m_χ = 7.2 × 10¹² GeV these are differences of order 5 × 10⁻¹³ in the unrenormalised coefficient. They cancel in the physical vertex only through the factor of Result 2.
4. **Thresholds and the rule.** At q = 0 on shell the loop would need m > m + m_χ to cut the χ line: never. The on-shell vertex is the same with Feynman's rule and with the average continuation. Off shell, above p² = −(m + m_χ)², the continuation changes Σ, but Result 2 holds with the continued Σ, because the identity is linear in the loop function.
5. **Known case.** For general relativity the same identity gives F₁(0) = 1, the published value: "Conservation of energy and momentum requires" F₁(q² = 0) = 1, and the explicit one-loop F₁ is 1 + (Gq²/π)(…) [1, Sec. 3].

## Conventions

- Euclidean signature; M̄ = M̄_Pl = 1 in the code. S_E = ∫√g [−(M̄²/2)R + C²/(2f₂²) − R²/(6f₀²)], with C² replaced by 2R_{μν}R^{μν} − ⅔R² (Gauss–Bonnet dropped). Then m_χ² = f₂²M̄²/2 and m_φ² = f₀²M̄²/2 (Step 4).
- Matter: S = ∫√g (g^{μν}∂_μφ*∂_νφ + m²φ*φ), minimal coupling.
- g = ḡ + h. Background-field de Donder gauge: (1/α)√ḡ ḡ^{μν}F_μF_ν, F_μ = ∇̄^ρh_ρμ − ½∇̄_μh. Ghosts do not couple to the scalar at this order.
- The soft graviton is a constant change ε_μν of ḡ about δ_μν; the vertex is the coefficient of ε_μν. In the proposal's units the tree vertex is κp^μp^ν/2 times the numbers here.
- Regularisation: none needed for Results 1 and 3 (integrand identities, and an ultraviolet-finite difference). Result 2 assumes a regulator that respects constant linear changes of coordinates (dimensional regularisation does).

## Calculation

**Step 1: covariance.** For constant ḡ with ḡ⁻¹ = MMᵀ, the self-energy integrand obeys I(p, l; ḡ) = I(Mᵀp, Mᵀl; δ): the action, the gauge fixing and the vertices are all built from ḡ covariantly, and a constant ḡ is flat space in other coordinates. The check block confirms it to 10⁻⁹ for a random M. Changing variables in the loop integral, the measure gives 1/det M = √ḡ, so Σ̂(p; ḡ) = √ḡ Σ(ḡ^{αβ}p_αp_β): the quadratic effective action of the scalar on the background is ∫√ḡ φ*[ḡ^{αβ}p_αp_β + m² + Σ(ḡ^{αβ}p_αp_β)]φ.

**Step 2: the diagrams.** Differentiating the integrand −V₁ D V₁/K_φ(p + l) + ½ tr(V₂D) with respect to ḡ produces four classes of diagrams: the soft graviton on the scalar propagator, on either φφh vertex (the φφhh vertex with one soft leg), on the internal graviton line (the cubic vertex of the gravitational action with one leg at zero momentum, plus the change of the gauge-fixing term), and on the seagull (φφhhh with one soft leg). The cubic vertex is built independently, from three plane waves in √g(aR + bR_{μν}²+ cR²), and each φ vertex from the expansion of √g g^{μν}. At random p, l, ε, with m² = 0.4:

| | propagator | φφh vertices | graviton line | seagull | sum | ∂I/∂ḡ |
|---|---|---|---|---|---|---|
| this action (f₂² = ½, f₀² = ⅓) | −0.898699 | 1.289854 | −0.295041 | −0.202433 | −0.106319 | −0.106319 |
| general relativity | 1.458117 | −14.330754 | 2.216619 | 2.457434 | −8.198585 | −8.198585 |

No class is small; only the sum is a derivative. D contains the χ and φ poles, so the χ line is included in each class.

**Step 3: the vertex.** Differentiating √ḡ[ḡ^{αβ}p_αp_β + m² + Σ] at ḡ = δ gives Result 2 (∂√ḡ/∂ḡ_μν = ½δ^{μν}, ∂ḡ^{αβ}/∂ḡ_μν p_αp_β = −p^μp^ν). The check block does this numerically for a test Σ. On shell, p² + m² + Σ = 0 defines the physical mass, the residue of the propagator is 1/(1 + Σ′), and the amputated vertex times that residue is −p^μp^ν. The ratio to the tree vertex is 1 whatever m, and whatever sits in D.

**Step 4: the poles.** In this gauge the kinetic matrix of h is K(l) = l²K_a + l⁴K_b exactly (10 × 10). K_a − m²K_b has five null vectors at m² = f₂²M̄²/2 and one at m² = f₀²M̄²/2, none elsewhere: the five polarisations of χ and the scalar φ, both at negative Euclidean l², not tachyonic.

**Step 5: species dependence.** Σ′(p²) diverges logarithmically, but its difference between two scalar masses converges (as 1/l²; cutting the loop momentum at 80 m_χ in place of 400 m_χ moves the 0.1 entry by 0.013). At fixed m_χ and m_φ the propagator scales as 1/M̄², so the table is exact in f₂ and f₀ at one loop. Changing the gauge parameter from 10⁻⁷ to 10⁻⁴ moves −9.2170 to −9.2161: Σ′ off shell is gauge dependent, as expected; Result 2 is not.

**Step 6: the rule.** The purely-virtual rule defines the loop function in the Euclidean region and continues it by the average of the two analytic continuations around each χ threshold. Steps 1 to 3 hold in the Euclidean region; differentiation with respect to ḡ acts on the single variable ḡ^{αβ}p_αp_β and commutes with the average. So the continued vertex is Result 2 with the continued Σ. For an external leg on shell, p² = −m_phys², the nearest χ threshold is at −(m + m_χ)², further away; nothing is continued.

```check
import numpy as np
from math import pi
from numpy.polynomial.legendre import leggauss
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
def metric_parts(gbar, pol):                       # g = gbar + waves (bits 0,1,2): g, inverse, sqrt(det), multilinear
    G0 = {0: gbar.astype(complex)}; Gi = {0: np.linalg.inv(gbar).astype(complex)}
    h = {1 << i: p.astype(complex) for i, p in enumerate(pol) if p is not None}
    ginv = Gi
    for _ in range(3): ginv = add((1, Gi), (-1, mul('ab,bc->ac', Gi, mul('ab,bc->ac', h, ginv))))
    M = mul('ab,bc->ac', Gi, h); M2 = mul('ab,bc->ac', M, M); M3 = mul('ab,bc->ac', M2, M)
    L = add((1, tr('aa->', M)), (-0.5, tr('aa->', M2)), (1 / 3, tr('aa->', M3))); L2 = mul(',->', L, L)
    sq = add((1, {0: np.array(1 + 0j)}), (0.5, L), (1 / 8, L2), (1 / 48, mul(',->', L2, L)))
    return add((1, G0), (1, h)), ginv, {m: np.sqrt(np.linalg.det(gbar)) * a for m, a in sq.items()}
def grav(gbar, pol, moms, a, b, c):                # mask -> coefficient of sqrt(g)(a R + b Ric^2 + c R^2)
    g, ginv, sq = metric_parts(gbar, pol)
    Pm = {m: sum((moms[i] for i in range(3) if m >> i & 1), np.zeros(4, complex)) for m in range(8)}
    d = lambda A: {m: 1j * np.multiply.outer(Pm[m], x) for m, x in A.items() if m and np.any(Pm[m] != 0)}
    dg = d(g); Gam = mul('ls,smn->lmn', ginv, add((0.5, tr('msn->smn', dg)), (0.5, tr('nsm->smn', dg)), (-0.5, dg)))
    dG = d(Gam); GG = mul('rml,lns->rsmn', Gam, Gam)
    Ric = tr('rsrn->sn', add((1, tr('mrns->rsmn', dG)), (-1, tr('nrms->rsmn', dG)), (1, GG), (-1, tr('rsnm->rsmn', GG))))
    R = mul('sn,sn->', ginv, Ric); Ricup = mul('ma,an->mn', ginv, mul('ab,bn->an', Ric, ginv))
    return mul(',->', sq, add((a, R), (b, mul('mn,mn->', Ricup, Ric)), (c, mul(',->', R, R))))
def gauge_fix(gbar, A, B, l, alpha):               # (1/alpha) sqrt(gbar) gbar^{mn} F_m F_n, F_m = l^r A_rm - l_m A^r_r / 2
    gi = np.linalg.inv(gbar); lu = gi @ l
    FA = lu @ A - 0.5 * l * np.einsum('ab,ab->', gi, A); FB = lu @ B - 0.5 * l * np.einsum('ab,ab->', gi, B)
    return np.sqrt(np.linalg.det(gbar)) * (FA @ gi @ FB) / alpha
BASIS = []
for i in range(4):
    for j in range(i, 4):
        e = np.zeros((4, 4)); e[i, j] = e[j, i] = 1.0; BASIS.append(e)
def kinetic(gbar, l, par, soft=None):              # 10x10 kinetic matrix of h, or (soft given) the cubic vertex with one zero-momentum leg
    a, b, c, alpha = par; K = np.zeros((10, 10), complex); z = np.zeros(4, complex)
    for i, A in enumerate(BASIS):
        for j, B in enumerate(BASIS):
            if soft is None: K[i, j] = grav(gbar, [None, A, B], [z, l, -l], a, b, c).get(6, 0) + gauge_fix(gbar, A, B, l, alpha)
            else: K[i, j] = grav(gbar, [soft, A, B], [z, l, -l], a, b, c).get(7, 0)
    return K
def matter(gbar, pol, p1, p2, m2):                 # mask -> coefficient of sqrt(g)(g^{mn} p1_m p2_n + m^2)
    g, ginv, sq = metric_parts(gbar, pol)
    return mul(',->', sq, add((1, {m: np.einsum('ab,a,b->', x, p1, p2) for m, x in ginv.items()}), (m2, {0: np.array(1 + 0j)})))
def pieces(gbar, p, l, m2, par):
    D = np.linalg.inv(kinetic(gbar, l, par))
    V1a = np.array([matter(gbar, [A, None, None], p, p + l, m2).get(1, 0) for A in BASIS])
    V1b = np.array([matter(gbar, [A, None, None], p + l, p, m2).get(1, 0) for A in BASIS])
    V2 = np.array([[matter(gbar, [A, B, None], p, p, m2).get(3, 0) for B in BASIS] for A in BASIS])
    return D, V1a, V1b, V2, matter(gbar, [None] * 3, p + l, p + l, m2)[0]
def integrand(gbar, p, l, m2, par):                # self-energy integrand: rainbow + seagull
    D, V1a, V1b, V2, Kphi = pieces(gbar, p, l, m2, par)
    return (-(V1a @ D @ V1b) / Kphi + 0.5 * np.einsum('ab,ba->', V2, D)).real
def vertex(p, l, m2, par, eps, h=1e-5):            # the four classes of diagrams with a zero-momentum graviton eps
    d = np.eye(4); D, V1a, V1b, V2, Kphi = pieces(d, p, l, m2, par)
    dKgf = np.array([[(gauge_fix(d + h * eps, A, B, l, par[3]) - gauge_fix(d - h * eps, A, B, l, par[3])) / (2 * h) for B in BASIS] for A in BASIS])
    dD = -D @ (kinetic(d, l, par, soft=eps) + dKgf) @ D
    dV1a = np.array([matter(d, [A, eps, None], p, p + l, m2).get(3, 0) for A in BASIS])
    dV1b = np.array([matter(d, [A, eps, None], p + l, p, m2).get(3, 0) for A in BASIS])
    dV2 = np.array([[matter(d, [A, B, eps], p, p, m2).get(7, 0) for B in BASIS] for A in BASIS])
    dKphi = matter(d, [eps, None, None], p + l, p + l, m2).get(1, 0)
    return np.array([(V1a @ D @ V1b) * dKphi / Kphi**2, -(dV1a @ D @ V1b + V1a @ D @ dV1b) / Kphi,
                     -(V1a @ dD @ V1b) / Kphi + 0.5 * np.einsum('ab,ba->', V2, dD), 0.5 * np.einsum('ab,ba->', dV2, D)]).real
rng = np.random.default_rng(7); I4 = np.eye(4); h = 1e-5
QG, GR = (-0.5, 2.0, -2 / 3 - 0.5, 0.9), (-0.5, 0.0, 0.0, 0.9)
for par, stated in ((QG, (-0.898699, 1.289854, -0.295041, -0.202433)), (GR, (1.458117, -14.330754, 2.216619, 2.457434))):
    p, l = rng.normal(size=4), rng.normal(size=4); eps = rng.normal(size=(4, 4)); eps = eps + eps.T
    parts = vertex(p, l, 0.4, par, eps)
    fd = (integrand(I4 + h * eps, p, l, 0.4, par) - integrand(I4 - h * eps, p, l, 0.4, par)) / (2 * h)
    assert all(near(x, s, abs=2e-6) for x, s in zip(parts, stated))            # Step 2: the classes, one by one
    assert near(parts.sum(), fd, rel=1e-6)                                     # Step 2: sum = derivative of the self-energy integrand
# Step 1: covariance of the integrand under a constant change of the background metric
M = I4 + 0.3 * rng.normal(size=(4, 4)); gb = np.linalg.inv(M @ M.T)
assert near(integrand(gb, p, l, 0.4, QG), integrand(I4, M.T @ p, M.T @ l, 0.4, QG), rel=1e-9)
# Step 3: tree vertex and the form of the one-loop one, from sqrt(g)(g^{ab} p_a p_b + m^2 + Sigma)
pp = p @ p; S, dS = 0.37, 0.21; f = lambda g: np.sqrt(np.linalg.det(g)) * (p @ np.linalg.inv(g) @ p + 0.4 + S + dS * (p @ np.linalg.inv(g) @ p - pp))
assert near((f(I4 + h * eps) - f(I4 - h * eps)) / (2 * h), 0.5 * np.trace(eps) * (pp + 0.4 + S) - (p @ eps @ p) * (1 + dS), rel=1e-7)
# Step 4: poles of the propagator
def setup(f2sq, f0sq, alpha):                      # S_E = -R/2 + C^2/(2 f2^2) - R^2/(6 f0^2), Mbar = 1; K(l) = l^2 Ka + l^4 Kb
    par = (-0.5, 1 / f2sq, -1 / (3 * f2sq) - 1 / (6 * f0sq), alpha); e4 = np.array([0, 0, 0, 1.0])
    K1 = kinetic(I4, e4, par).real; K2 = kinetic(I4, 2 * e4, par).real; Kb = (K2 - 4 * K1) / 12
    return K1 - Kb, Kb
Ka, Kb = setup(0.5, 8.0, 0.9); sv = lambda m2: np.sort(np.linalg.svd(Ka - m2 * Kb, compute_uv=False))
assert sv(0.25)[4] < 1e-9 < 1e-3 < sv(0.25)[5] and sv(4.0)[0] < 1e-9 < 1e-3 < sv(4.0)[1] and sv(1.0)[0] > 1e-3   # m_chi^2 = f2^2/2 (x5), m_phi^2 = f0^2/2
# Step 5: species dependence of Sigma' before the wave-function factor is divided out
E = np.array(BASIS); TR = np.array([e.trace() for e in BASIS]); EE = np.einsum('aij,bjk->abik', E, E); EtE = np.einsum('aij,bji->ab', E, E)
def fast(P, s, cth, m2, D):                        # the same integrand with the vertices written out, l along axis 4
    l = np.array([0, 0, 0, np.sqrt(s)]); p = np.sqrt(P) * np.array([np.sqrt(1 - cth * cth), 0, 0, cth]); q = p + l
    V1 = 0.5 * TR * (p @ q + m2) - np.einsum('aij,i,j->a', E, p, q); Ep = np.einsum('aij,i,j->a', E, p, p)
    V2 = (0.25 * np.outer(TR, TR) - 0.5 * EtE) * (P + m2) - 0.5 * (np.outer(TR, Ep) + np.outer(Ep, TR)) + np.einsum('abik,i,k->ab', EE, p, p) + np.einsum('baik,i,k->ab', EE, p, p)
    return -(V1 @ D @ V1) / (q @ q + m2) + 0.5 * np.einsum('ab,ba->', V2, D)
p2, l2 = rng.normal(size=4), rng.normal(size=4); par = (-0.5, 2.0, -2 / 3 - 1 / 48, 0.9); Ka, Kb = setup(0.5, 8.0, 0.9); s = l2 @ l2
assert near(fast(p2 @ p2, s, (p2 @ l2) / np.sqrt(s * (p2 @ p2)), 0.4, np.linalg.inv(s * Ka + s * s * Kb)), integrand(I4, p2, l2, 0.4, par), rel=1e-9)
def dSigma(m2, ref, Ka, Kb, P0=1.0, dP=0.02, nl=20, nth=10):     # 16 pi^2 [Sigma'(P0; m2) - Sigma'(P0; ref)]
    xs, ws = leggauss(nl); xt, wt = leggauss(nth); tot = 0.0
    for a, b in ((0, 0.5), (0.5, 2), (2, 6), (6, 20), (20, 80), (80, 400)):
        for x, w1 in zip(0.5 * (b - a) * xs + 0.5 * (a + b), 0.5 * (b - a) * ws):
            D = np.linalg.inv(x * x * Ka + x**4 * Kb)
            for c, w2 in zip(xt, wt):
                v = sum(sg * fast(P0 + sp * dP, x * x, c, mm, D) for sg, sp, mm in ((1, 1, m2), (-1, -1, m2), (-1, 1, ref), (1, -1, ref))) / (2 * dP)
                tot += w1 * w2 * x**3 * np.sqrt(1 - c * c) * v
    return 16 * pi**2 * 4 * pi * tot / (2 * pi)**4
Ka, Kb = setup(2.0, 32.4, 1e-7)                    # m_chi = 1, m_phi^2 = 16.2 m_chi^2, Landau-de Donder
assert near(dSigma(0.1, 1.0, Ka, Kb), -9.217, abs=0.01) and near(dSigma(4.0, 1.0, Ka, Kb), 17.80, abs=0.02)
assert near(9.217 * (7.2e12 / 2.435e18)**2 / (16 * pi**2), 5.1e-13, rel=0.02)
```

## What it changes

- **`development/soft-factor-one-loop.md`**: its Step 1 ("the vertex at q → 0 … fixed by the diffeomorphism identity", shown there for a toy) and Step 3 (decoupling, argued) are now computed at q = 0 for a scalar with the gravitational vertices of this action. The (E/m_χ)² terms it allows are absent at q = 0; they can enter only at order q.
- **`scorecard/graviton-spin2.md`** and **`requirements.md` row 10**: not moved. Row 10 asks for universality derived for two kinds of matter; this is one kind (a scalar), at one loop, with minimal coupling put in. Row 6's open part (the identity with gravitational vertices) is checked here at zero momentum only.
- **Kill conditions**: none fires.

## What was tried and not done

- Not done: the on-shell value of Σ′ (infrared divergent through the massless graviton, as in general relativity), the vertex at q ≠ 0, the corrections to S⁽¹⁾ and S⁽²⁾, fermions and vectors, and the graviton's own vertex.
- Not done: the tadpole diagram (a loop attached by a zero-momentum graviton line). It is proportional to δ^{μν} and is removed with the cosmological-constant counterterm that keeps the background flat.
- Not done: non-minimal coupling ξRφ². At q = 0 on a constant background R = 0, so it does not change Result 2.
- Gauges other than background de Donder were not run. In a gauge that does not respect the background symmetry Step 1 fails and the identity holds only on shell.
- Tried: a first covariance test with an extra factor √ḡ on one side failed; the correct statement has none (the factor comes from the measure).
- [1] was used for the definition and normalisation of F₁ only; its one-loop integrals were not re-derived.

## Sources

1. Bjerrum-Bohr, Donoghue & Holstein 2002, "Quantum Corrections to the Schwarzschild and Kerr Metrics", arXiv:hep-th/0211071. **Opened** (TeX source): Sec. 3, the form-factor decomposition of ⟨p₂|T_μν|p₁⟩ and the one-loop F₁, F₂.
2. `proposals/quadratic-gravity-fakeon/development/soft-factor-one-loop.md` (codinhood, task 3765): the argument this file computes at q = 0; values of m_χ, m_φ.
3. Anselmi & Piva 2018, arXiv:1806.03605, as cited in [2] for the average continuation. **Not reopened** for this file.
