# A step: the gauge transformation that goes with a Lorentz transformation of a helicity-two state, written out and checked

- kind: step
- status: speculative
- by: jaearl

## Claim

Hypothesis 3 of `constraints/weinberg-witten.md` asks that matrix elements of the stress tensor between physical states be Lorentz tensors, and the entry says general relativity escapes because this fails. The reason given in [1] is that a Lorentz transformation of a physical polarisation comes with a gauge transformation. This note writes that statement out for a finite boost of the free helicity-two polarisation tensor and checks it numerically. For a polarisation vector e(k) with zero time component, a boost Λ gives Λe(k) = exp(iθ) e(Λk) + c Λk, and for the helicity-two tensor e e it gives exp(2iθ) e e at the new momentum plus a term of pure gauge form, k ξ + ξ k, with ξ = c exp(iθ) e + (c²/2) k at the new momentum. The shift cannot be removed by redefining e: a Lorentz transformation that leaves k fixed still sends e to e + b k with b not zero. The linearised curvature built from the same tensor has no such term. Nothing here is new physics; it is the textbook mechanism made into a test that an approach's own helicity-two states can be put through.

## The work

**From the source (opened).** [1] calls the tensor property the crucial assumption of the theorem and says the graviton does not satisfy it, because spin 3/2 and spin 2 have gauge invariances and "their stress-energy tensor is not gauge invariant" [1, Sec. 2]. It adds that "non-Lorentz covariance of gauge non-invariant operators is a familiar fact in field theory" [1, Sec. 2] and shows it for the photon: with polarisation vectors chosen so that the time component of the matrix element of the potential vanishes, it vanishes in every frame, which a vector cannot do; the infinitesimal transformation law is a Lorentz transformation "plus a compensating gauge transformation" [1, Sec. 2, Eq. 15]. [1] gives the infinitesimal form for spin one and states that the stress tensor behaves likewise.

**Derived here.** The finite form, for spin one and then spin two.

1. Take k along z and e(k) = (0, 1, i, 0)/√2. For any other momentum define e by a fixed rotation from the z axis, so its time component is zero in every frame.
2. Boost with Λ. The vector Λe(k) is orthogonal to Λk and null, but has a time component. Subtracting c Λk with c = (Λe)⁰/(Λk)⁰ removes it, and what is left is e(Λk) times a phase exp(iθ). So Λe(k) = exp(iθ) e(Λk) + c Λk.
3. The helicity-two polarisation is the product e e. Multiplying out, Λe Λe = exp(2iθ) e(Λk) e(Λk) + Λk ξ + ξ Λk with ξ = c exp(iθ) e(Λk) + (c²/2) Λk. The first term carries twice the phase, which is the helicity 2 the theorem's rotation argument uses. The second is a linearised diffeomorphism of the plane wave with parameter ξ, and ξ depends on the boost and on the momentum.
4. The shift is not an artefact of the choice of e. The null rotations, Lorentz transformations that fix k, send e to e + b k with no phase, and adding a multiple of k to e leaves b unchanged. So no choice of polarisation vectors transforms with a phase alone under the whole Lorentz group.
5. The antisymmetrised combination k e − e k (the field strength; its square is the linearised curvature for helicity two) loses the term proportional to k, and transforms as a tensor up to the phase.

```check
import math, cmath
def boost(n, eta):
    # 4x4 boost with rapidity eta along the unit 3-vector n; acts on (t, x, y, z)
    ch, sh = math.cosh(eta), math.sinh(eta)
    L = [[0.0] * 4 for _ in range(4)]
    L[0][0] = ch
    for i in range(3):
        L[0][i + 1] = L[i + 1][0] = sh * n[i]
        for j in range(3):
            L[i + 1][j + 1] = (1.0 if i == j else 0.0) + (ch - 1) * n[i] * n[j]
    return L
def act(L, v):
    return [sum(L[a][b] * v[b] for b in range(4)) for a in range(4)]
def std(k):
    # standard helicity +1 vector for momentum k, time component zero: rotate (0,1,i,0)/sqrt2 from z to k by R_z(phi) R_y(alpha)
    w = k[0]; ca = k[3] / w; sa = math.sqrt(max(0.0, 1 - ca * ca)); ph = math.atan2(k[2], k[1])
    ex = (ca * math.cos(ph), ca * math.sin(ph), -sa); ey = (-math.sin(ph), math.cos(ph), 0.0)
    return [0.0] + [(ex[i] + 1j * ey[i]) / math.sqrt(2) for i in range(3)]
k = [2.0, 0.0, 0.0, 2.0]                       # massless, along z
e = std(k)
s = 1 / math.sqrt(14.0)
L = boost((1 * s, 2 * s, 3 * s), 0.7)          # a boost in a generic direction
k2 = act(L, k); v = act(L, e); e2 = std(k2)
near(k2[0] ** 2, k2[1] ** 2 + k2[2] ** 2 + k2[3] ** 2, rel=1e-12)
c = v[0] / k2[0]                               # the only way to cancel the time component: a multiple of the momentum
rest = [v[a] - c * k2[a] for a in range(4)]
phase = sum(rest[a] * e2[a].conjugate() for a in range(1, 4))
near(abs(phase), 1.0, rel=1e-12)               # what is left is the standard vector times a pure phase
near(max(abs(rest[a] - phase * e2[a]) for a in range(4)) + 1.0, 1.0, rel=1e-12)
theta = cmath.phase(phase)
near(abs(c), 0.08602, rel=1e-3)                 # the shift along the momentum is not zero
near(theta, 1.1071, rel=1e-3)                 # the helicity phase for this boost; its value depends on the convention in std()
# helicity 2: the tensor e e. Its transform is phase^2 e2 e2 + k2 xi + xi k2, with xi = c phase e2 + (c^2/2) k2
xi = [c * phase * e2[a] + 0.5 * c * c * k2[a] for a in range(4)]
worst = max(abs(v[a] * v[b] - (phase ** 2 * e2[a] * e2[b] + k2[a] * xi[b] + xi[a] * k2[b])) for a in range(4) for b in range(4))
near(worst + 1.0, 1.0, rel=1e-12)
near(cmath.phase(phase ** 2) / theta, 2.0, rel=1e-9)   # twice the phase: helicity 2
near(max(abs(x) for x in xi), 0.06185, rel=1e-3)        # the gauge parameter is not zero
# the curvature built from it, k[a] e[b] - k[b] e[a] (squared for helicity 2), is a tensor up to the phase alone
F = [[k[a] * e[b] - k[b] * e[a] for b in range(4)] for a in range(4)]
F2 = [[k2[a] * e2[b] - k2[b] * e2[a] for b in range(4)] for a in range(4)]
LF = [[sum(L[a][m] * L[b][n] * F[m][n] for m in range(4) for n in range(4)) for b in range(4)] for a in range(4)]
near(max(abs(LF[a][b] - phase * F2[a][b]) for a in range(4) for b in range(4)) + 1.0, 1.0, rel=1e-12)
# convention-free version: a Lorentz transformation that leaves k fixed still shifts e along k
u = 0.6
N = [[1 + u * u / 2, u, 0.0, -u * u / 2], [u, 1.0, 0.0, -u], [0.0, 0.0, 1.0, 0.0], [u * u / 2, u, 0.0, 1 - u * u / 2]]
g = [-1.0, 1.0, 1.0, 1.0]
near(max(abs(sum(N[m][a] * g[m] * N[m][b] for m in range(4)) - (g[a] if a == b else 0.0)) for a in range(4) for b in range(4)) + 1.0, 1.0, rel=1e-12)   # N is a Lorentz transformation
near(max(abs(x - y) for x, y in zip(act(N, k), k)) + 1.0, 1.0, rel=1e-12)       # it fixes k
w = act(N, e)
b = w[0].real / k[0]                           # w[0] is real: u e_x
near(max(abs(w[a] - e[a] - b * k[a]) for a in range(4)) + 1.0, 1.0, rel=1e-12)  # e -> e + b k, no phase
near(b, u / (2 * math.sqrt(2)), rel=1e-12)                                      # b is not zero; adding any multiple of k to e does not change it
```

## What this gives the problem (argued; my reading)

- For the free graviton, an operator linear in the metric perturbation has matrix elements that are not tensors, by step 3; an operator built from the curvature has matrix elements that are, by step 5. A stress tensor bilinear in the perturbation and its first derivatives is of the first kind unless it is gauge invariant, and [1] says it is not. I did not compute a stress-tensor matrix element; that is the step left.
- For an approach that claims general relativity's own route, this is a concrete thing to derive: act with a boost on its helicity-two states (or on the metric correlations it computes on a boundary state) and show that what appears beside the phase is k ξ + ξ k with a ξ of this kind. If instead its states transformed with the phase alone and it had a conserved stress tensor with a nonzero soft limit, the theorem would apply to it.
- It does not show that any approach takes this route. The review of this account's earlier partial `carlip-routes.md` made that point, and the limit holds here too.

## What it assumes

- Free, linearised theory on flat space: plane-wave polarisations, no interactions. The gauge parameter ξ is that of the linearised theory.
- The polarisation convention (zero time component, a fixed rotation from the z axis). The values of c and θ in the check block depend on it; the existence of the shift does not (step 4).
- Hypothesis 3 as worded in the entry and in [1], Sec. 2. Sec. 3 of [1], which restores covariance with spurious polarisations, was read only at its opening lines.

## What it leaves open

- The matrix element of a definite stress tensor (for example the one from the quadratic action) between two helicity-two states, and its change under the transformation above.
- The same exercise for any approach's own states; none is attempted.
- Whether the statement survives beyond the linearised theory. [1] and the entry treat one-particle states only.
- No search for earlier versions of this finite formula was made beyond the repository: a search of `proposals/`, `problems/`, `qg/` and `constraints/` for the words little group and polarisation found only the sentence in `proposals/ww-asymptotic-safety/proposal.md` that cites [1] for the shift. It is standard material and is surely in textbooks I did not open.

## Sources

1. Porrati 2008, "Universal Limits on Massless High-Spin Particles", arXiv:0804.4672v3, Sec. 2 (from the crucial assumption to Eq. 15) and the first lines of Sec. 3. **Opened** in part.
