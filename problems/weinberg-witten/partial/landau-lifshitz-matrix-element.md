# A step: the Landau–Lifshitz pseudotensor between two helicity-two gravitons gives the same escape as −G⁽²⁾

- kind: step
- status: speculative
- by: jaearl

## Claim

`partial/pseudotensor-matrix-element.md` (submission 1993, under review when this was written) computes one pseudotensor, −G⁽²⁾_{μν}/(8πG), between two free helicity-two gravitons. It leaves open whether the Landau–Lifshitz pseudotensor behaves the same way, and says the brick-wall zero "is not guaranteed" for it. This note does that calculation. The Landau–Lifshitz tensor is fixed here by the identity 8πG(−g)t_LL^{μν} = ½ ∂_α∂_β H^{μανβ} − (−g)G^{μν}, with H^{μανβ} = 𝔤^{μν}𝔤^{αβ} − 𝔤^{αν}𝔤^{μβ} and 𝔤^{μν} = √−g g^{μν}. Its vacuum form is the one [1, Sec. V] writes. The check block confirms that the right-hand side has no second derivatives, off shell. Between on-shell plane waves the two tensors then differ by the superpotential term −½∂∂H alone. Five results, all computed. (1) The Landau–Lifshitz element is conserved for any two momenta, and its forward value is the same −½p_μp_ν. (2) In the brick-wall frame its helicity +2 → +2 element is exactly zero, as for any tensor covariant under rotations about **q**. Its helicity-flip element differs from the −G⁽²⁾ one (largest component 0.5 against 2). (3) For the laboratory family of the earlier note, two gravitons of equal energy rotated apart by δ, the superpotential term vanishes identically. The Landau–Lifshitz values there are the −G⁽²⁾ values, tending to the forward value in proportion to δ. When the energies differ, the term is quadratic in the components of q in a fixed frame, since it is ½q_αq_β H^{μανβ}; it goes to zero as q → 0. It is not controlled by the invariant q²: on the sampled path its largest component tends to 0.5|q²|, but for collinear momenta of different energy q² = 0 while the term is 0.5(q⁰)². (4) The same states in the brick-wall frame's gauge give zero in the laboratory too. (5) A gauge shift of one polarisation leaves the forward element alone and changes an off-forward element by 0.295 (against 0.096 for −G⁽²⁾). So the choice between these two pseudotensors does not change how general relativity's graviton escapes the theorem. Hypothesis 3 fails in the same way and by the same amount near q = 0. What changes is the off-forward detail, quadratic in the components of q.

## The work

**From the sources (opened).** [1] writes the vacuum field equations in Lorentzian coordinates as ½[(−g)(g^{μν}g^{αβ} − g^{μα}g^{νβ})]_{,α,β} = κ(−g)t^{μν}_LL. It calls the Landau–Lifshitz pseudotensor times (−g) "the object most closely related to the derived energy-momentum tensor" [1, Sec. V]. Here κ = 8πG [1, Sec. III]. [2] gives the theorem's two steps used below. In the frame it calls "the ``brick wall'' frame" the element vanishes for s > 1 [2, Sec. 2, Eq. 14]. The conclusion reaches every frame only if T_{μν} "is a tensor under Lorentz transformations" [2, Sec. 2].

**Computed here** (exact, numerical, momentum space; the same bookkeeping as the earlier note).

1. **The identity off shell.** Take g = η + a h₁e^{ik₁·x} + b h₂e^{ik₂·x} with arbitrary symmetric h₁, h₂ and arbitrary k₁, k₂. Expand 𝔤^{μν} to second order, keeping traces. Then compare the coefficient of ab with the exact determinant and inverse; they agree to 10⁻⁶ by finite differences. At first order, ½∂∂H⁽¹⁾ = G⁽¹⁾^{μν} holds to rounding. At second order, X = ½[∂∂H]_{ab} − [(−g)G^{μν}]_{ab} is homogeneous of degree one in k₁ and in k₂, to 10⁻¹⁴. Each piece separately is not, since each has k₁k₁ and k₂k₂ parts. So X contains only products of one first derivative of each wave. This is the defining property of the Landau–Lifshitz tensor, and it fixes the sign and factor of the relation above.
2. **On shell.** For transverse traceless plane waves G⁽¹⁾ = 0, so [(−g)G^{μν}]_{ab} is G⁽²⁾ with indices raised by η. In the earlier note's normalisation the matrix element is M^LL_{μν} = M_{μν} − ½η(∂∂H)_{ab}η, with ∂_α → iQ_α, Q = p − p′. The term is conserved identically, because H is antisymmetric under μ ↔ α.
3. **Results**, in the check block's units (energy 2 for p in steps 4 to 6, the earlier note's states and conventions).
   - Forward: M^LL = −½p_μp_ν to 10⁻¹⁵. Generic pair (energies 1 and 1.3): conserved to 10⁻¹⁶; largest component 0.617 (−G⁽²⁾: 0.657).
   - Brick-wall frame, p along ±z, equal energies: +2 → +2, every component zero to 10⁻³²; +2 → −2, largest component 0.5 (−G⁽²⁾: 2.0).
   - Laboratory, p′ rotated from p by δ at equal energy: superpotential term below 10⁻¹⁶ at δ = 0.5, 0.1, 0.02 and 0.004. So the distance from −½pp is the earlier note's 0.023 at δ = 0.004, falling as δ.
   - Laboratory with |p′| = (1 + δ)|p|: superpotential term 0.0199, 0.00080, 0.000032 at δ = 0.1, 0.02, 0.004, that is 0.45, 0.49, 0.498 times |q²| on this path (a property of the path, not a general bound). The distance from −½pp is 0.0244 for Landau–Lifshitz and 0.0244 for −G⁽²⁾ at δ = 0.004.
   - Collinear, |p′| = (1 + δ)|p| along the same direction: q² = 0 to 10⁻¹⁷, yet the superpotential term is 0.02, 0.0008, 0.000032 at δ = 0.1, 0.02, 0.004, that is 0.5(q⁰)². So the general estimate is in the components of q (reviewer's example in review 2054, reproduced here).
   - The brick-wall frame's polarisations carried back to the laboratory as tensors give M^LL zero, relative to the size of the polarisations squared, to 10⁻¹⁵. So M^LL is a covariant functional of h, like −G⁽²⁾.
   - A shift ε → ε + pξ + ξp with p·ξ = 0 (ξ random, seed 1): the forward element is unchanged to 10⁻¹⁵. The element with p′ of energy 2 along (0.5, 0.2, 0.8) changes by 0.295 in its largest component.

```check
import numpy as np
eta = np.diag([-1.0, 1.0, 1.0, 1.0])
KEYS = {(0, 0), (1, 0), (0, 1), (1, 1)}

def add(*qs):
    out = {}
    for q in qs:
        for k, v in q.items():
            out[k] = out.get(k, 0) + v
    return out

def scale(q, c):
    return {k: c * v for k, v in q.items()}

def mul(sub, A, B):
    out = {}
    for ka, va in A.items():
        for kb, vb in B.items():
            k = (ka[0] + kb[0], ka[1] + kb[1])
            if k in KEYS:
                out[k] = out.get(k, 0) + np.einsum(sub, va, vb)
    return out

def curv(h1, k1, h2, k2):
    # Ricci and Einstein tensors (lower) of g = eta + a h1 e^{i k1.x} + b h2 e^{i k2.x}, by order in a, b
    def d(A):
        out = {}
        for k, v in A.items():
            mom = k[0] * k1 + k[1] * k2
            if np.abs(mom).max() > 1e-14:
                out[k] = np.einsum('a,...->a...', 1j * mom, v)
        return out
    g = {(0, 0): eta.astype(complex), (1, 0): h1, (0, 1): h2}
    H = {(1, 0): eta @ h1 @ eta, (0, 1): eta @ h2 @ eta}
    ginv = add({(0, 0): eta.astype(complex)}, scale(H, -1), mul('ab,bc->ac', mul('ab,bc->ac', H, {(0, 0): eta}), H))
    low = {k: 0.5 * (np.einsum('msn->smn', v) + np.einsum('nsm->smn', v) - v) for k, v in d(g).items()}
    Gam = mul('rs,smn->rmn', ginv, low)
    dGam = d(Gam)
    Ric = add({k: np.einsum('rrmn->mn', v) for k, v in dGam.items()},
              scale({k: np.einsum('nrmr->mn', v) for k, v in dGam.items()}, -1),
              mul('l,lmn->mn', {k: np.einsum('rrl->l', v) for k, v in Gam.items()}, Gam),
              scale(mul('rnl,lmr->mn', Gam, Gam), -1))
    R = mul('mn,mn->', ginv, Ric)
    G = add(Ric, scale(mul('mn,->mn', g, R), -0.5))
    z = np.zeros((4, 4), complex)
    return G.get((1, 0), z), G.get((0, 1), z), G.get((1, 1), z)

def goth(h1, h2):
    # sqrt(-g) g^{mn}: parts in a, in b, and in ab
    t1, t2 = np.trace(eta @ h1), np.trace(eta @ h2)
    H1, H2 = eta @ h1 @ eta, eta @ h2 @ eta
    sc = 0.25 * t1 * t2 - 0.5 * np.einsum('ab,ab->', H1, h2)
    ga, gb = 0.5 * t1 * eta - H1, 0.5 * t2 * eta - H2
    gc = sc * eta - 0.5 * t1 * H2 - 0.5 * t2 * H1 + H1 @ h2 @ eta + H2 @ h1 @ eta
    return ga, gb, gc

def Hs(A, B):
    return np.einsum('mn,ab->manb', A, B) - np.einsum('an,mb->manb', A, B)

def ddH(h1, k1, h2, k2):
    # [d_a d_b H^{manb}], parts in a and in ab (upper indices)
    ga, gb, gc = goth(h1, h2)
    e = eta.astype(complex)
    Q = k1 + k2
    first = -np.einsum('a,b,manb->mn', k1, k1, Hs(ga, e) + Hs(e, ga))
    cross = -np.einsum('a,b,manb->mn', Q, Q, Hs(gc, e) + Hs(e, gc) + Hs(ga, gb) + Hs(gb, ga))
    return first, cross

def gG_cross(h1, k1, h2, k2):
    # ab part of (-g) G^{mn}
    G1a, G1b, G2 = curv(h1, k1, h2, k2)
    out = eta @ G2 @ eta
    for ha, Gb in ((h1, G1b), (h2, G1a)):
        ia = -eta @ ha @ eta
        out = out + np.trace(eta @ ha) * eta @ Gb @ eta + ia @ Gb @ eta + eta @ Gb @ ia
    return out

# 1. the identity, off shell: one-half dd H minus (-g)G has first derivatives only
rng = np.random.default_rng(3)
h1 = rng.normal(size=(4, 4)); h1 = h1 + h1.T
h2 = rng.normal(size=(4, 4)); h2 = h2 + h2.T
k1, k2 = rng.normal(size=4), rng.normal(size=4)
first, _ = ddH(h1, k1, h2, k2)
G1a, _, _ = curv(h1, k1, h2, k2)
near(1 + abs(0.5 * first - eta @ G1a @ eta).max(), 1, rel=1e-12)
def gfull(a, b):
    g = eta + a * h1 + b * h2
    return np.sqrt(-np.linalg.det(g)) * np.linalg.inv(g)
s = 1e-4
num = (gfull(s, s) - gfull(s, -s) - gfull(-s, s) + gfull(-s, -s)) / (4 * s * s)
near(1 + abs(num - goth(h1, h2)[2]).max(), 1, rel=1e-5)
X = lambda l1, l2: 0.5 * ddH(h1, l1 * k1, h2, l2 * k2)[1] - gG_cross(h1, l1 * k1, h2, l2 * k2)
x = X(1, 1)
for lam in (2.0, -3.0):
    near(1 + abs(X(lam, 1) - lam * x).max() / abs(x).max(), 1, rel=1e-12)
    near(1 + abs(X(1, lam) - lam * x).max() / abs(x).max(), 1, rel=1e-12)
    G2l = eta @ curv(h1, lam * k1, h2, k2)[2] @ eta
    assert abs(G2l - lam * eta @ curv(h1, k1, h2, k2)[2] @ eta).max() > 0.1   # G(2) alone is not

# 2, 3. matrix elements between on-shell helicity-two plane waves
def pol(n, hel):
    n = n / np.linalg.norm(n)
    th, ph = np.arccos(np.clip(n[2], -1, 1)), np.arctan2(n[1], n[0])
    e1 = np.array([np.cos(th) * np.cos(ph), np.cos(th) * np.sin(ph), -np.sin(th)])
    e2 = np.array([-np.sin(ph), np.cos(ph), 0.0])
    e = np.concatenate([[0.0], (e1 + 1j * hel * e2) / np.sqrt(2)])
    return np.outer(e, e)

def null(E, n):
    n = np.array(n, float)
    return np.concatenate([[E], E * n / np.linalg.norm(n)])

def M(p, e, pp, ep):          # -G(2) choice, as in the earlier note
    return curv(e, eta @ p, np.conj(ep), -(eta @ pp))[2]

def SPt(p, e, pp, ep):        # the superpotential part, lowered
    return -0.5 * eta @ ddH(e, eta @ p, np.conj(ep), -(eta @ pp))[1] @ eta

def MLL(p, e, pp, ep):
    return M(p, e, pp, ep) + SPt(p, e, pp, ep)

p = null(2.0, [0.3, 0.4, 0.86]); e = pol(p[1:], 1); pl = eta @ p
near(1 + abs(MLL(p, e, p, e) + 0.5 * np.outer(pl, pl)).max(), 1, rel=1e-12)
pa, pb = null(1.0, [0.2, 0.1, 1]), null(1.3, [0.5, -0.3, 1])
Mg = MLL(pa, pol(pa[1:], 1), pb, pol(pb[1:], 1))
near(1 + abs(np.einsum('m,mn->n', pa - pb, Mg)).max(), 1, rel=1e-12)
near(abs(Mg).max(), 0.617, rel=0.01)
near(abs(M(pa, pol(pa[1:], 1), pb, pol(pb[1:], 1))).max(), 0.657, rel=0.01)

pa, pb = null(1.0, [0, 0, 1]), null(1.0, [0, 0, -1])
near(1 + abs(MLL(pa, pol(pa[1:], 1), pb, pol(pb[1:], 1))).max(), 1, rel=1e-12)
near(abs(MLL(pa, pol(pa[1:], 1), pb, pol(pb[1:], -1))).max(), 0.5, rel=1e-9)
near(abs(M(pa, pol(pa[1:], 1), pb, pol(pb[1:], -1))).max(), 2.0, rel=1e-9)

def to_rest(P):
    beta = P[1:] / P[0]; b2 = beta @ beta; gm = 1 / np.sqrt(1 - b2)
    L = np.eye(4); L[0, 0] = gm; L[0, 1:] = L[1:, 0] = -gm * beta
    L[1:, 1:] += (gm - 1) * np.outer(beta, beta) / b2
    return L
n = p[1:] / np.linalg.norm(p[1:]); ax = np.cross(n, [1.0, 0, 0]); ax /= np.linalg.norm(ax)
K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]])
rot = lambda dl: np.eye(3) + np.sin(dl) * K + (1 - np.cos(dl)) * K @ K
for delta in (0.5, 0.1, 0.02, 0.004):
    pp = null(2.0, rot(delta) @ p[1:])                       # equal energies
    assert abs(SPt(p, pol(p[1:], 1), pp, pol(pp[1:], 1))).max() < 1e-15
    L = to_rest(p + pp); Li = np.linalg.inv(L)
    ec, eec = pol((L @ p)[1:], 1), pol((L @ pp)[1:], 1)
    back = lambda t: eta @ (Li @ (eta @ t @ eta) @ Li.T) @ eta
    ecl, eecl = back(ec), back(eec)
    near(1 + abs(MLL(p, ecl, pp, eecl)).max() / abs(ecl).max() ** 2, 1, rel=1e-12)
near(abs(MLL(p, pol(p[1:], 1), pp, pol(pp[1:], 1)) + 0.5 * np.outer(pl, pl)).max(), 0.023, rel=0.05)

ratio = []
for delta in (0.1, 0.02, 0.004):
    pp = null(2.0 * (1 + delta), rot(delta) @ p[1:])         # unequal energies
    q = p - pp
    ratio.append(abs(SPt(p, pol(p[1:], 1), pp, pol(pp[1:], 1))).max() / abs(q @ eta @ q))
near(ratio[0], 0.45, rel=0.01)
near(ratio[-1], 0.498, rel=0.002)
dLL = abs(MLL(p, pol(p[1:], 1), pp, pol(pp[1:], 1)) + 0.5 * np.outer(pl, pl)).max()
dG2 = abs(M(p, pol(p[1:], 1), pp, pol(pp[1:], 1)) + 0.5 * np.outer(pl, pl)).max()
near(dLL, 0.0244, rel=0.01)
near(dG2, 0.0244, rel=0.01)
for delta in (0.1, 0.02, 0.004):
    pp = null(2.0 * (1 + delta), p[1:])                      # collinear, unequal energies
    q = p - pp
    sp = abs(SPt(p, pol(p[1:], 1), pp, pol(pp[1:], 1))).max()
    assert abs(q @ eta @ q) < 1e-15
    near(sp / q[0] ** 2, 0.5, rel=1e-9)

# 5. a gauge shift of one polarisation
rng = np.random.default_rng(1)
xi = rng.normal(size=4) + 1j * rng.normal(size=4)
xi[0] = -(p[1:] @ xi[1:]) / p[0]
es = e + np.outer(pl, xi) + np.outer(xi, pl)
near(1 + abs(MLL(p, es, p, e) - MLL(p, e, p, e)).max(), 1, rel=1e-12)
pp = null(2.0, [0.5, 0.2, 0.8])
near(abs(MLL(p, es, pp, pol(pp[1:], 1)) - MLL(p, e, pp, pol(pp[1:], 1))).max(), 0.295, rel=0.01)
near(abs(M(p, es, pp, pol(pp[1:], 1)) - M(p, e, pp, pol(pp[1:], 1))).max(), 0.0956, rel=0.01)
```

## What this gives the problem (argued; my reading)

- The earlier note's conclusion does not hang on its choice of pseudotensor. For Landau–Lifshitz too, hypotheses 1, 2 and 4 of `constraints/weinberg-witten.md` hold. The selection rule holds in the brick-wall frame's gauge, and hypothesis 3 fails, through the gauge term that comes with the boost. Near the forward limit the two tensors agree up to terms that vanish there.
- The note's open worry, that the brick-wall zero "is not guaranteed" for other pseudotensors, is answered for this one: the zero holds. The reason is general (argued): the superpotential term is built covariantly from h and Q, so it is rotation-covariant about **q**, and the theorem's phase argument [2, Eq. 14] applies to it as to any such tensor.
- For an approach claiming general relativity's route, the test sketched in the earlier note does not depend on which classical pseudotensor its stress tensor is compared with. The helicity-flip element and off-forward values, quadratic in the components of q, do depend on it, so those are not a test.

## What it assumes

- The free linearised theory on flat space, at tree level, between on-shell transverse traceless plane waves.
- The Landau–Lifshitz tensor as defined by the identity in the Claim. [1] gives only the vacuum form. The off-shell form used here is fixed by step 1 of the work: it is the one combination whose right-hand side has first derivatives only. I did not open Landau and Lifshitz's book, so the explicit Christoffel formula for t_LL is not compared term by term.
- (−g)t_LL and t_LL agree at this order, since the difference is cubic in h.
- The polarisation convention of the earlier note: no time component in the frame where the element is evaluated, with helicity basis (θ̂ + iφ̂)/√2. The numbers at q ≠ 0 depend on it.
- Normalisation of states and of h is not tracked. The statements are about zeros, the forward value, ratios and scaling.

## What it leaves open

- Why the superpotential term vanishes for equal energies and equal helicities in this frame. It is observed numerically for four angles, not derived.
- Other pseudotensors (Einstein's canonical one, which is not symmetric; Møller's; Weinberg's), and whether any choice gives an element zero in every frame's gauge at q ≠ 0. By the theorem such a choice cannot also have the right forward value; not checked.
- Anything beyond tree level and the free theory, and any approach's own helicity-two states. Nothing here moves a survey or scorecard verdict.
- No search was made for a published component-level comparison of the two pseudotensors' one-graviton matrix elements.

## Sources

1. Babak & Grishchuk 1999, "The energy-momentum tensor for the gravitational field", arXiv:gr-qc/9907027, Phys. Rev. D 61, 024038 (2000). **Opened** in part (TeX source: the end of Sec. V, where the field equations are written in Lorentzian coordinates and the Landau–Lifshitz pseudotensor appears; the definition of κ in Sec. III).
2. Porrati 2008, "Universal Limits on Massless High-Spin Particles", arXiv:0804.4672v3, Sec. 2 (Eqs. 12–14 and the paragraph after Eq. 14). **Opened** (TeX source).
