# A step: general relativity's quadratic stress pseudotensor between two helicity-two gravitons, computed in two gauges

- kind: step
- status: speculative
- by: jaearl

## Claim

`partial/polarisation-gauge-shift.md` left one step open: the matrix element of a definite stress tensor between two helicity-two states, and how it changes under the gauge shift that comes with a boost. This note computes it for one standard choice, the part of the Einstein tensor quadratic in the metric perturbation, t_{μν} ∝ −G⁽²⁾_{μν}[h], between free plane-wave gravitons. Four results, all computed in the check block. (1) It is conserved on shell for any two momenta, and its forward value is proportional to p_μp_ν, the form of [1, Eq. 11]. So hypotheses 2 and 4 of `constraints/weinberg-witten.md` hold. (2) In the brick-wall frame of [1, Eq. 12], with polarisations that have no time component in that frame, the helicity-preserving element is exactly zero. This is what the theorem's rotation argument [1, Eq. 14] requires. The helicity-flipping element is not zero. (3) Fix a laboratory frame and let p′ → p. With polarisations that have no time component in the laboratory, the same element tends to the nonzero forward value. The two answers describe the same pair of states. They differ only by a term k ξ + ξ k added to each polarisation, and the size of ξ grows as 1/q² near the soft limit. (4) That term changes the element by a finite amount at q ≠ 0, but not at q = 0. So in this free theory, the theorem's contradiction is avoided because hypothesis 3 fails, by an amount that stays finite as q → 0. This is the route the entry assigns to general relativity, now shown for a definite tensor.

## The work

**From the source (opened).** [1] says that in the soft limit "the matrix element is completely determined by the equivalence principle" [1, Sec. 2], and gives it as p_μp_ν (Eq. 11). It then goes to the frame it calls "the ``brick wall'' frame" [1, Sec. 2, Eq. 12], where the two momenta are opposite in space. A rotation about **q** shows that for s > 1 the element vanishes, and the conclusion reaches every frame only if T_{μν} "is a tensor under Lorentz transformations" [1, Sec. 2]. The graviton escapes because "their stress-energy tensor is not gauge invariant" [1, Sec. 2].

**Computed here.** The calculation is exact, numerical and done in momentum space.

1. The metric is g = η + a ε e^{ip·x} + b ε′* e^{−ip′·x}, with η = diag(−1, 1, 1, 1), null momenta p and p′, and transverse traceless polarisations ε and ε′. The Christoffel symbols, the Ricci tensor and the Einstein tensor are expanded with derivatives replaced by i times the momentum. The inverse metric is kept to second order. The coefficient of ab in G_{μν} is the cross term of G⁽²⁾. Up to the normalisation of states and of h, it is −8πG times ⟨p′, ε′|t_{μν}(0)|p, ε⟩. This bookkeeping takes the products straight from the definitions. No quadratic formula is transcribed, so there is no sign of the quadratic Ricci tensor to get wrong.
2. **Checks on the machinery.** For each wave the linear Ricci tensor is zero, so the waves are on shell. The cross term satisfies (p − p′)^μ M_{μν} = 0 to rounding error for generic momenta. This follows from the Bianchi identity once G⁽¹⁾ = 0, so it is a non-trivial test of the second-order algebra. The forward element is M_{μν} = −½ p_μp_ν (ε·ε*) with ε·ε* = 1. In the convention t = −G⁽²⁾/(8πG) that is a positive multiple of p_μp_ν.
3. **Brick-wall frame.** Take p along +z and p′ along −z with equal energies, and helicity +2 for both, each defined by e = (θ̂ + iφ̂)/√2 about its own direction. Then every component of M is zero, exactly, as [1, Eq. 14] requires. With helicity +2 → −2 the largest component is 2 in the block's units.
4. **Approach to the forward limit in a fixed frame.** Rotate p′ away from p by an angle δ. With laboratory polarisations, |M + ½pp| falls in proportion to δ: 0.023 at δ = 0.004, for energy 2. Then boost the same pair to its centre-of-momentum frame, which is a brick-wall frame. Take that frame's polarisations there, getting M = 0, and carry them back to the laboratory as tensors. Inserted into G⁽²⁾ there, they still give M = 0. This confirms that G⁽²⁾ is a covariant functional of h. They equal the laboratory polarisations times a unit phase, plus a term k ξ + ξ k. The largest component of that term is about 2/δ² (7.7, 200, 5,000, 125,000 at δ = 0.5, 0.1, 0.02, 0.004). The whole of the laboratory value −½pp is the contribution of that gauge term, and it does not go to zero.
5. **Gauge shift alone.** Add p ξ + ξ p to ε, with p·ξ = 0 and ξ otherwise random. The forward element does not change. An element with p′ ≠ p changes by an amount of order one.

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

def cross_G(h1, k1, h2, k2):
    # coefficient of a*b in G_mn for g = eta + a h1 e^{i k1.x} + b h2 e^{i k2.x}; k1, k2 lower-index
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
    dg = d(g)
    low = {k: 0.5 * (np.einsum('msn->smn', v) + np.einsum('nsm->smn', v) - v) for k, v in dg.items()}
    Gam = mul('rs,smn->rmn', ginv, low)
    dGam = d(Gam)
    Ric = add({k: np.einsum('rrmn->mn', v) for k, v in dGam.items()},
              scale({k: np.einsum('nrmr->mn', v) for k, v in dGam.items()}, -1),
              mul('l,lmn->mn', {k: np.einsum('rrl->l', v) for k, v in Gam.items()}, Gam),
              scale(mul('rnl,lmr->mn', Gam, Gam), -1))
    R = mul('mn,mn->', ginv, Ric)
    G = add(Ric, scale(mul('mn,->mn', g, R), -0.5))
    return G.get((1, 1), np.zeros((4, 4))), Ric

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

def M(p, e, pp, ep):
    # <p', ep | t | p, e> up to normalisation; momenta upper-index, polarisations lower = upper for spatial ones
    return cross_G(e, eta @ p, np.conj(ep), -(eta @ pp))

# 2. on shell, forward value, conservation
p = null(2.0, [0.3, 0.4, 0.86]); e = pol(p[1:], 1)
Mf, Ric = M(p, e, p, e)
near(1 + abs(Ric[(1, 0)]).max() + abs(Ric[(0, 1)]).max(), 1, rel=1e-12)
pl = eta @ p
near(1 + abs(Mf + 0.5 * np.outer(pl, pl)).max(), 1, rel=1e-12)
pa, pb = null(1.0, [0.2, 0.1, 1]), null(1.3, [0.5, -0.3, 1])
Mg, _ = M(pa, pol(pa[1:], 1), pb, pol(pb[1:], 1))
near(1 + abs(np.einsum('m,mn->n', pa - pb, Mg)).max(), 1, rel=1e-12)
near(abs(Mg).max(), 0.657, rel=0.01)                     # nonzero, helicity +2 -> +2, generic frame

# 3. brick-wall frame: helicity-preserving element vanishes, flipping one does not
pa, pb = null(1.0, [0, 0, 1]), null(1.0, [0, 0, -1])
near(1 + abs(M(pa, pol(pa[1:], 1), pb, pol(pb[1:], 1))[0]).max(), 1, rel=1e-12)
near(abs(M(pa, pol(pa[1:], 1), pb, pol(pb[1:], -1))[0]).max(), 2.0, rel=1e-9)

# 4. fixed lab frame, p' -> p; the same states in the centre-of-momentum frame's gauge
def to_rest(P):
    beta = P[1:] / P[0]; b2 = beta @ beta; gm = 1 / np.sqrt(1 - b2)
    L = np.eye(4); L[0, 0] = gm; L[0, 1:] = L[1:, 0] = -gm * beta
    L[1:, 1:] += (gm - 1) * np.outer(beta, beta) / b2
    return L
n = p[1:] / np.linalg.norm(p[1:]); ax = np.cross(n, [1.0, 0, 0]); ax /= np.linalg.norm(ax)
K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]])
dev, gsize = [], []
for delta in (0.5, 0.1, 0.02, 0.004):
    pp = np.concatenate([[p[0]], (np.eye(3) + np.sin(delta) * K + (1 - np.cos(delta)) * K @ K) @ p[1:]])
    Mlab, _ = M(p, pol(p[1:], 1), pp, pol(pp[1:], 1))
    L = to_rest(p + pp); Li = np.linalg.inv(L)
    pc, ppc = L @ p, L @ pp
    ec, eec = pol(pc[1:], 1), pol(ppc[1:], 1)
    near(1 + abs(M(pc, ec, ppc, eec)[0]).max(), 1, rel=1e-12)       # zero in the brick-wall frame
    back = lambda t: eta @ (Li @ (eta @ t @ eta) @ Li.T) @ eta      # lower-index tensor carried to the lab
    ecl, eecl = back(ec), back(eec)
    near(1 + abs(M(p, ecl, pp, eecl)[0]).max() / abs(ecl).max() ** 2, 1, rel=1e-9)   # still zero: G2 is covariant
    ph = np.einsum('mn,mn->', np.conj(pol(p[1:], 1)), ecl)
    near(abs(ph), 1.0, rel=1e-9)                                     # a unit phase ...
    gauge = ecl - ph * pol(p[1:], 1)
    xi0 = gauge[0, 0] / (2 * pl[0])
    xi = (gauge[0] - xi0 * pl) / pl[0]                               # ... plus k xi + xi k, with xi read off
    assert np.allclose(gauge, np.outer(pl, xi) + np.outer(xi, pl), atol=1e-8 * abs(gauge).max())
    dev.append(abs(Mlab + 0.5 * np.outer(pl, pl)).max()); gsize.append(abs(gauge).max() * delta ** 2)
near(dev[-1], 0.023, rel=0.05)                                        # lab gauge: tends to the forward value
near(dev[-1] / dev[-2], 0.2, rel=0.02)                                # in proportion to delta
for s in gsize[1:]:
    near(s, 2.0, rel=0.02)                                            # gauge term grows as 1/delta^2

# 5. a pure gauge shift of one polarisation
rng = np.random.default_rng(1)
xi = rng.normal(size=4) + 1j * rng.normal(size=4)
xi[0] = -(p[1:] @ xi[1:]) / p[0]                                       # p^m xi_m = 0 (xi lower index)
es = e + np.outer(pl, xi) + np.outer(xi, pl)
near(1 + abs(M(p, es, p, e)[0] - Mf).max(), 1, rel=1e-12)              # forward element unchanged
pp = null(2.0, [0.5, 0.2, 0.8])
near(abs(M(p, es, pp, pol(pp[1:], 1))[0] - M(p, e, pp, pol(pp[1:], 1))[0]).max(), 0.0956, rel=0.01)
```

## What this gives the problem (argued; my reading)

- For the free graviton the escape is now explicit, with a definite tensor. Hypotheses 1, 2 and 4 hold: there is exact Poincaré symmetry, on-shell conservation and the right forward value. The theorem's selection rule holds too, in the brick-wall frame and its gauge. What fails is the step that carries the zero from the brick-wall frame to the forward limit. The state is the same, but its polarisation representative picks up k ξ + ξ k, and t_{μν} sees that term. This is the "compensating gauge transformation" mechanism of [1, Sec. 2], with its size shown. The term is finite as q → 0, because a gauge parameter that grows as 1/q² multiplies an effect that shrinks with q.
- For an approach that claims general relativity's route, the test now has a concrete form. Compute its own stress tensor, or the boundary correlator that plays that role, between its helicity-two states. Show that it vanishes in the brick-wall frame and not near the forward limit, and that the difference is a gauge term of this kind. If the element vanished in every frame, or did not vanish in the brick-wall frame, that would be a different route or an inconsistency.

## What it assumes

- The free linearised theory on flat space, at tree level, with on-shell transverse-traceless plane waves. No interactions and no loops.
- One choice of pseudotensor: −G⁽²⁾_{μν}/(8πG). Others, such as the Landau–Lifshitz one, differ from it (my statement, not checked here) by second derivatives of a superpotential. Their matrix elements carry two powers of q, so they vanish at q = 0 but not at q ≠ 0. So the q ≠ 0 numbers here belong to this choice. The zero in the brick-wall frame is not guaranteed for the others, though their forward values agree.
- The polarisation convention: no time component in the frame where the element is evaluated, with a helicity basis (θ̂ + iφ̂)/√2. The phase, and the constant 2 in the 1/δ² law, depend on it. That a gauge term is needed does not ([1, Sec. 2], and step 4 of `partial/polarisation-gauge-shift.md`).
- The normalisation of states and of h is not tracked. Statements are about zeros, proportionality to p_μp_ν, and scaling.

## What it leaves open

- The same calculation for the Landau–Lifshitz pseudotensor, and whether any pseudotensor gives a q ≠ 0 element that is zero in every frame's gauge. It cannot also have the right forward value, by the theorem, but that is not checked here.
- Anything beyond tree level and the free theory.
- Any approach's own helicity-two states. Nothing here moves a survey or scorecard verdict.
- Prior work: one web search (10 December 2026) for an explicit component-level calculation of the pseudotensor's one-graviton matrix element in the brick-wall frame found none. The search was not exhaustive, and the mechanism itself is standard [1].

## Sources

1. Porrati 2008, "Universal Limits on Massless High-Spin Particles", arXiv:0804.4672v3, Sec. 2 (Eqs. 10–15 and the paragraph after Eq. 14). **Opened** (TeX source).
