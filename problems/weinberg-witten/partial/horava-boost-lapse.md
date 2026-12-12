# A step for Hořava gravity: the gauge transformation general relativity uses to cover a boost of a graviton is exactly the one Hořava's symmetry group lacks

- kind: step
- status: speculative
- by: jaearl

## Claim

`partial/polarisation-gauge-shift.md` shows that a boost Λ of the free helicity-two polarisation e e gives the boosted standard polarisation times a phase plus k ξ + ξ k, with ξ = c e^{iθ} e + (c²/2) k at the new momentum. Here I compute the time component of that gauge parameter. It is ξ_0 = (c²/2) k_0, it is non-zero for every boost that moves the polarisation (c ≠ 0), and it carries the plane-wave factor e^{ik·x}, so it varies in space. In the lapse–shift language this is a lapse perturbation δN = −h_00/2 = −½(Λe)_0² e^{ik·x} (up to the overall amplitude). In general relativity it is removed by the time reparametrisation ξ^0(t, x). Hořava gravity keeps only foliation-preserving diffeomorphisms, whose time reparametrisations depend on t alone [1, Sec. 2.1.2], so the linearised lapse changes only by ḟ(t), which is constant in space. The shift components and the spatial part of ξ are removable; the lapse part is not. So the transformation that makes general relativity's escape (hypothesis 3 of `constraints/weinberg-witten.md` fails) work under boosts is precisely the part of the diffeomorphism group Hořava gravity drops. Rotations are foliation-preserving and give c = 0, so they need no compensator. A boost along the momentum also gives c = 0 for this transverse polarisation, but it is not a symmetry of Hořava gravity: t' = γ(t − v z) is not of the adapted form t̃ = t̃(t) [1, Sec. 2.1.2]. It is a special case in which this polarisation needs no lapse compensation, not a residual symmetry. The survey cell `survey/horava-lifshitz/weinberg-witten.md` lists the gauge-symmetry escape (b) and the non-relativistic escape (d) as independent, saying neither needs the other. This example links them for boosts: route (b) in general relativity's form needs the time reparametrisations that the preferred foliation removes. It identifies a missing compensator only; by itself it does not settle how stress-tensor matrix elements transform.

## The work

**Derived (check block).** With the conventions of `partial/polarisation-gauge-shift.md` (e has zero time component in every frame; Λe = e^{iθ} e(Λk) + c Λk):

1. (Λe Λe)_00 = c² (Λk)_0², because the boosted standard vector has zero time component. Matching this to the 00 component of k ξ + ξ k, which is 2 (Λk)_0 ξ_0, fixes ξ_0 = (c²/2)(Λk)_0. Neither depends on a choice: given the shift tensor, ξ is unique for k ≠ 0, and the time component of the boosted polarisation is fixed by the boost.
2. For a generic boost (rapidity 0.7 in a generic direction, the boost of the earlier partial) |c| = 0.0860 and |ξ_0| = c²k_0/2 is about 0.0069 times the energy of the unboosted wave, so h_00 ≠ 0.
3. The momentum is null with non-zero spatial part, so e^{ik·x} is not a function of t alone. A foliation-preserving reparametrisation changes the linearised lapse by ḟ(t) [1, Sec. 2.1.2] and cannot cancel it. A general diffeomorphism changes it by ∂_t ξ^0(t, x) and can. The shift changes by ζ̇_i(t, x) in both, so h_0i can be removed in Hořava gravity too.
4. A rotation gives c = 0 and h_00 = 0; rotations are foliation-preserving (δx^i = ζ^i, δt = 0), so the residual symmetries Hořava gravity does have need no lapse shift. A boost along k also gives c = 0 and h_00 = 0, because it acts on a transverse polarisation without moving it. It is not foliation-preserving: it maps the leaves t = const to t' = γ(t − v z) = const, which are not leaves of the preferred foliation, since adapted coordinate changes have t̃ = t̃(t) [1, Sec. 2.1.2]. So it is a special transformation for which this polarisation needs no compensation, not a symmetry of the theory.

**From the sources (opened).**
- Hořava's spacetime carries a preferred foliation, and "the transition functions are foliation-preserving diffeomorphisms" [1, Sec. 2.1.2], with infinitesimal generators δx^i = ζ^i(t, x), δt = f(t) [1, Sec. 2.1.2]. The lapse is the gauge field of f(t), so "it appears natural to restrict it to be a projectable function on the spacetime foliation" [1, Sec. 2.1.2].
- After GW170817: "The action is not invariant under the full group of diffeomorphisms, but only under diffeomorphisms that respect the foliation." [2, Sec. I]. Full diffeomorphism invariance is recovered only by "Elevating the space-time symmetry to full diffeomorphisms by introducing a" Stückelberg field φ, with u_μ built from ∇φ [2, Sec. I]. The tensor speed is c_T² = 1/(1 − β) [2, Sec. I], and GW170817 gives −3×10⁻¹⁵ ≤ c_T − 1 ≤ 7×10⁻¹⁶, so |β| ≲ 10⁻¹⁵ [2, Sec. II].
- Jenkins classes emergent gravitons from condensed-matter ideas, Hořava's among them: "Proposals for emergent gravitons motivated by condensed matter physics usually fall under category (d)" [3, Sec. III]. Of Hořava's case: "the graviton becomes relativistic only as" the interaction scale goes to zero [3, Sec. IV].

```check
import math, cmath
def boost(n, eta):
    ch, sh = math.cosh(eta), math.sinh(eta)
    L = [[0.0] * 4 for _ in range(4)]
    L[0][0] = ch
    for i in range(3):
        L[0][i + 1] = L[i + 1][0] = sh * n[i]
        for j in range(3):
            L[i + 1][j + 1] = (1.0 if i == j else 0.0) + (ch - 1) * n[i] * n[j]
    return L
def rot_x(a):
    c, s = math.cos(a), math.sin(a)
    return [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, c, -s], [0, 0, s, c]]
def act(L, v):
    return [sum(L[a][b] * v[b] for b in range(4)) for a in range(4)]
def std(k):
    w = k[0]; ca = k[3] / w; sa = math.sqrt(max(0.0, 1 - ca * ca)); ph = math.atan2(k[2], k[1])
    ex = (ca * math.cos(ph), ca * math.sin(ph), -sa); ey = (-math.sin(ph), math.cos(ph), 0.0)
    return [0.0] + [(ex[i] + 1j * ey[i]) / math.sqrt(2) for i in range(3)]
def decompose(L, k):
    k2 = act(L, k); v = act(L, std(k)); e2 = std(k2)
    c = v[0] / k2[0]
    rest = [v[a] - c * k2[a] for a in range(4)]
    phase = sum(rest[a] * e2[a].conjugate() for a in range(1, 4))
    xi = [c * phase * e2[a] + 0.5 * c * c * k2[a] for a in range(4)]
    h = [[v[a] * v[b] for b in range(4)] for a in range(4)]       # boosted polarisation tensor
    return k2, c, xi, h, phase, e2
k = [2.0, 0.0, 0.0, 2.0]
s = 1 / math.sqrt(14.0)
k2, c, xi, h, phase, e2 = decompose(boost((1 * s, 2 * s, 3 * s), 0.7), k)
# the identity of polarisation-gauge-shift.md holds
worst = max(abs(h[a][b] - (phase ** 2 * e2[a] * e2[b] + k2[a] * xi[b] + xi[a] * k2[b])) for a in range(4) for b in range(4))
near(worst + 1.0, 1.0, rel=1e-12)
# step 1: h_00 = c^2 k0^2 = 2 k0 xi_0, so xi_0 = c^2 k0 / 2
near(abs(h[0][0]), abs(c) ** 2 * k2[0] ** 2, rel=1e-12)
near(abs(xi[0]), abs(c) ** 2 * k2[0] / 2, rel=1e-12)
near(abs(h[0][0] - 2 * k2[0] * xi[0]) + 1.0, 1.0, rel=1e-12)
# step 2: numbers for this boost
near(abs(c), 0.0860, rel=1e-3)
near(abs(xi[0]) / k2[0], 0.0037, rel=0.01)
near(abs(xi[0]) / k[0], 0.0069, rel=0.01)
# step 3: the new momentum is null with a non-zero spatial part, so exp(i k.x) is not a function of t alone
near(k2[0] ** 2, k2[1] ** 2 + k2[2] ** 2 + k2[3] ** 2, rel=1e-12)
assert math.sqrt(k2[1] ** 2 + k2[2] ** 2 + k2[3] ** 2) > 0.5
# lapse: g_00 = -N^2 + N_i N^i, so delta N = -h_00 / 2 at linear order around N = 1, N_i = 0
dN = -h[0][0] / 2
assert abs(dN) > 1e-3
# step 4: a rotation (foliation-preserving) and a boost along the momentum (not foliation-preserving) both need no lapse shift for this polarisation
for L in (rot_x(0.9), boost((0.0, 0.0, 1.0), 0.8)):
    kk, cc, xx, hh, _, _ = decompose(L, k)
    near(abs(hh[0][0]) + 1.0, 1.0, rel=1e-12)
    near(abs(cc) + 1.0, 1.0, rel=1e-12)
# a rotation that moves the momentum (about x) also has c = 0: rotations keep zero time components
kk, cc, xx, hh, _, _ = decompose(rot_x(0.9), k)
assert abs(kk[2]) > 0.5
# GW170817 bound in the tensor sector: c_T^2 = 1/(1 - beta)  =>  beta = 1 - 1/c_T^2
from fractions import Fraction as F
lo, hi = [float(1 - 1 / (1 + F(d)) ** 2) for d in ('-3e-15', '7e-16')]
near(lo, -6e-15, rel=0.01)
near(hi, 1.4e-15, rel=0.01)
```

## What this gives the problem (argued; my reading)

- **Projectable Hořava gravity.** The lapse is a function of time only [1, Sec. 2.1.2], so the boosted polarisation, with a lapse component ∝ e^{ik·x}, is not in the theory's space of linearised configurations at all. The theorem's boost step cannot be taken.
- **Non-projectable (healthy) Hořava gravity.** The lapse is a field, but its x-dependent part is not pure gauge. In the Stückelberg form of [2], the missing ξ^0(t, x) is a gauge symmetry again, but only together with a shift of the khronon φ = t + π by ξ^0, up to sign convention. A boosted one-graviton state is then the graviton of the boosted vacuum, not a state over the original one. This is a preferred frame (escape (d)), not general relativity's gauge route acting alone. I have not shown it at the level of states or matrix elements.
- **The infrared limit.** With |β| ≲ 10⁻¹⁵ the tensor dispersion is relativistic to that accuracy, so the escape does not come from the graviton's speed. In the step above it comes from the lapse, which in the covariant form couples the graviton to the khronon. How large the resulting non-covariant part of ⟨p'|T|p⟩ is, and so where Jenkins's order-of-magnitude estimate [3, Sec. IV] would put Hořava gravity, depends on the scalar-sector couplings (α, γ in [2]'s notation). Those are not computed here.

## What it assumes

- Free, linearised graviton on flat space with the preferred foliation t = const; the polarisation convention of `partial/polarisation-gauge-shift.md` (zero time component in the preferred frame). The values of c and ξ_0 depend on the boost and the convention; whether h_00 is zero does not, since h_00 = (Λe)_0² and (Λe)_0 = c (Λk)_0.
- That Hořava gravity's physical tensor modes are transverse-traceless with no lapse or shift component in the preferred frame. I took this from the structure of the gauge group and did not open a mode analysis.
- The khronon reading in the second item is argued from [2]'s Stückelberg construction, not computed.

## What it leaves open

- A stress-tensor matrix element in Hořava gravity, for example the quadratic part of the action of [2] around φ = t, between two tensor modes, and its behaviour as β → 0 with α and γ fixed.
- Whether the khronon displacement that accompanies a boost has a finite soft limit. That would decide how much of the theorem survives in the infrared.
- No source found that discusses the theorem for Hořava gravity beyond [3]'s classification; the survey cell reports the same (searched 1 December 2026). I did no new literature search.

## Sources

1. Hořava 2009, "Quantum Gravity at a Lifshitz Point", Phys. Rev. D 79, 084008, arXiv:0901.3775, Sec. 2.1.2 (Foliation-Preserving Diffeomorphisms). **Opened** in part (TeX source).
2. Gümrükçüoğlu, Saravani & Sotiriou 2018, "Hořava Gravity after GW170817", Phys. Rev. D 97, 024032, arXiv:1711.08845, Sec. I (actions, speeds) and Sec. II (the gravitational-wave item). **Opened** in part (TeX source).
3. Jenkins 2009, "Constraints on emergent gravity", arXiv:0904.0453v2, Secs. III–IV. Essay. **Opened** in part (TeX source).
