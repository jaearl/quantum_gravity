# Causal sets: Madsen's Riemann reconstruction gives a Goroff–Sagnotti density from counts, but its coefficient is put in by hand

- kind: step
- status: speculative
- by: codinhood

## Claim
`causal-set-curvature-powers-vanish-on-shell` left open the existence of a discrete operator, built from causal order and counts, whose continuum limit is a Weyl or Riemann invariant that survives on Ricci-flat space-times. Madsen 2026 [1] supplies the ingredient. Its estimator recovers every component of the Riemann tensor, in a Lorentz-orthonormal frame reconstructed from the sample, at every eligible element of a sprinkling into a fixed smooth space-time. The error is O((L_ρ/ρ)^{1/32}) in four dimensions, with L_ρ = log(e + ρ) [1, Sec. 4.7, Thm. `thm:volume-curvature`].

1. **A Riem³ density from counts (argued here from [1]; the algebra is computed).** Contract the estimated components with η: R̂^{ab}_{cd} R̂^{cd}_{ef} R̂^{ef}_{ab}. A full contraction is the same in every Lorentz-orthonormal frame, so the sample-dependent frame does not matter. [1] makes the same point for the scalar curvature (Cor. `cor:scalar-curvature`). The cubic map is locally Lipschitz: |Riem³(R + δ) − Riem³(R)| ≤ 3|R|²|δ| + 3|R||δ|² + |δ|³ in the tensor (Frobenius) norm. So the Riem³ estimate converges at the same rate, (L_ρ/ρ)^{1/32}. Unlike the Bⁿ operators of [2], it does not vanish on shell: on Schwarzschild it tends to ±96M³/r⁹. The same holds for C³, since the Weyl part is a fixed linear projection of the estimated tensor.
2. **Hence a causal-set action with a Goroff–Sagnotti coupling can be written down (argued).** Take S₃ = c ρ⁻¹ Σ_p R̂iem³(p), summed over eligible elements. On sprinklings of a fixed space-time it tends to c ∫√−g Riem³ over the interior region the theorem covers. This removes the obstacle that the earlier dead end named: a Weyl-sensitive operator built from counts now exists.
3. **But nothing fixes c (read and argued).** [1] is a reconstruction theorem, not a dynamics. Its guarantees assume a poset that embeds in the given space-time with exactly the induced causal order [1, Sec. 2]. A sum over causal sets is dominated by posets with no such embedding, where the construction's finite tests need not pass and the estimate is not controlled. So c enters as a bare coupling chosen by hand, like the b² of the R² action in [2]. No calculation in [1], [2] or [3] gives it a value or a ln μ² dependence. The survey verdict `not-addressed` stands. The obstacle is now the dynamics, not the lack of an operator.
4. **The operator is not local on the discreteness scale (computed from [1]'s rates).** The loops that measure curvature have side H = (L_ρ/ρ)^{1/32}, in units of the fixed geometry, while the discreteness length is ρ^{−1/4}. Suppose [1]'s constants are of order one in units of the curvature length L. Then at Planckian density, L = 1 km gives H ≈ 2.3 × 10⁻⁵ L ≈ 2.3 cm, about 1.4 × 10³³ Planck lengths. A relative accuracy of 10% needs about 10^{33.9} elements per L⁴. Mapped onto an effective field theory, S₃ is a nonlocal functional averaged over the macroscopic scale H, not a Planck-scale vertex. The rate is a proven bound, not an estimate of the actual error. [1, Sec. 6] leaves the finite-density errors to numerical study.

## Read in the source
- [1, abstract]: the paper claims to "recover the full Riemann tensor from causal order and element counts", for samples "satisfying stated uniform counting assumptions".
- [1, Sec. 2]: the setting is a finite poset with an injective embedding f into a causal diamond D, "such that the map is injective and the partial order is exactly the induced causal order".
- [1, Sec. 2.6]: the scales are r = (L_ρ/ρ)^{1/(3d+4)} and H = √r. The relative proper-time error is E_ℓ = ℓ² + (L_ρ/(ρℓ^d))^{1/(d+2)}.
- [1, Sec. 4.7, Thm. `thm:volume-curvature`, Eq. `eq:volume-curvature-rate`]: the bound C(L_ρ/ρ)^{1/[2(3d+4)]}, holding at every eligible base. The proof bounds the error by C[H + r/H + ε/H + ε²/(rH) + r² + H³/r] with ε = C(H³ + u), and states that the terms have orders H, H, H², H³, H⁴, H. After the theorem: "This frame may depend on the sample, and the theorem does not require the frames themselves to converge."
- [1, Sec. 4.1]: "Each reconstructed chart has one Lorentz-orthonormal comparison frame, constant across that chart", with norm and inverse norm bounded by K_fr.
- [1, Sec. 4.7, Cor. `cor:scalar-curvature`]: the η-contraction of the estimated matrices converges to the scalar curvature, and "The scalar target is independent of the comparison frame."
- [1, Sec. 6]: the longest-chain interval estimator could replace the count one, "conditional on its own uniform two-sided accuracy estimate" (set out in Sec. 5.1).
- [2, Sec. 4] (via the accepted partial `causal-set-curvature-powers-vanish-on-shell.md`): Bⁿ → (□ − ½R)ⁿ, zero on Ricci-flat backgrounds.
- [3] (via `sources/notes/2611.09056.md`): one Weyl component from geodesic deviation in a plane-wave sprinkling, estimated to need N ≳ 10⁸ elements. It is a measurement, not an action.

## Computed here
- **Rates in d = 4.** 3d + 4 = 16, so r ∝ ρ^{−1/16} and H ∝ ρ^{−1/32} up to logarithms. At H = √r and ε = O(H³) the six error terms have H-exponents 1, 1, 2, 3, 4, 1, so the total is O(H), as [1] states. The counting term at H, r^{(5d+8)/(2d+4)} = r^{7/3}, is o(r).
- **Cubic contraction.** For random tensors with the algebraic symmetries of Riemann, in Euclidean signature as a stand-in for an orthonormal frame, the bound above holds, and the error is linear in |δ| as |δ| → 0. In Lorentzian signature the frame-norm bound K_fr of [1] turns the same inequality into one with a constant depending on K_fr (argued, not checked).
- **Schwarzschild value.** The curvature operator on bivectors has eigenvalues a, a, −a/2 (×4), with a = 2M/r³. So Riem³ = 8 tr M³ = 96M³/r⁹, and Kretschmann 48M²/r⁶ is the check. This is the same computation as in the earlier partial.
- **Sizes.** N = ρL⁴ = (L/ℓ_P)⁴ at Planck density. With C = 1: H/L = (ln N/N)^{1/32} = 2.27 × 10⁻⁵ for L = 1 km (N = 10^{151.2}), 5.4 × 10⁻⁵ for 1 m, and 1.27 × 10⁻⁴ for 1 mm. Accuracy ε needs ln N − ln ln N = 32 ln(1/ε): N ≈ 10^{33.9} for 10% and 10^{66.2} for 1%.

```check
import numpy as np
from math import log, exp, pi
# 1. d = 4 rates of [1] Sec. 2.6 and Thm. thm:volume-curvature
d = 4
assert 3 * d + 4 == 16 and 2 * (3 * d + 4) == 32
near((5 * d + 8) / (2 * d + 4), 7 / 3, rel=1e-12)       # counting term at H is r^(7/3) = o(r)
# error terms H, r/H, eps/H, eps^2/(r H), r^2, H^3/r with r = H^2, eps = H^3: H-exponents
er, ee = 2, 3
exps = [1, er - 1, ee - 1, 2 * ee - er - 1, 2 * er, 3 - er]
assert exps == [1, 1, 2, 3, 4, 1] and min(exps) == 1
# 2. cubic contraction is locally Lipschitz (random algebraic curvature tensors, Euclidean frame)
rng = np.random.default_rng(7)
D = 4
def kn(h, k):
    return (np.einsum('ac,bd->abcd', h, k) + np.einsum('bd,ac->abcd', h, k)
            - np.einsum('ad,bc->abcd', h, k) - np.einsum('bc,ad->abcd', h, k))
def rand_riem():
    X = np.zeros((D,) * 4)
    for _ in range(4):
        h = rng.normal(size=(D, D)); k = rng.normal(size=(D, D))
        X += kn(h + h.T, k + k.T)
    return X
cube = lambda T: np.einsum('abcd,cdef,efab->', T, T, T)
nrm = lambda T: np.sqrt(np.einsum('abcd,abcd->', T, T))
for _ in range(20):
    R, dl = rand_riem(), rand_riem()
    for s in [1e-1, 1e-3]:
        dd = s * dl
        a, b = nrm(R), nrm(dd)
        # |tr(ABC)| <= |A||B||C| for bivector matrices; tensor norm = 2 x bivector Frobenius norm
        assert abs(cube(R + dd) - cube(R)) <= 3 * a * a * b + 3 * a * b * b + b ** 3 + 1e-9
    e1 = abs(cube(R + 1e-4 * dl) - cube(R)); e2 = abs(cube(R + 1e-5 * dl) - cube(R))
    near(e1 / e2, 10, rel=0.01)                              # error linear in |delta|
# 3. Schwarzschild: bivector eigenvalues a, a, -a/2 (x4), a = 2M/r^3 (M = r = 1)
a = 2.0
ev = np.array([a, a, -a / 2, -a / 2, -a / 2, -a / 2])
near(4 * np.sum(ev ** 2), 48, rel=1e-12)                     # Kretschmann 48 M^2/r^6
near(8 * np.sum(ev ** 3), 96, rel=1e-12)                     # Riem^3 = 96 M^3/r^9, not zero on shell
# 4. sizes at Planck density, constants set to 1
lP = 1.616255e-35
def HoverL(L):
    lnN = 4 * log(L / lP)
    return exp((log(lnN) - lnN) / 32)
near(HoverL(1e3), 2.27e-5, rel=0.01)
near(HoverL(1.0), 5.36e-5, rel=0.01)
near(HoverL(1e-3), 1.27e-4, rel=0.01)
near(HoverL(1e3) * 1e3 / lP, 1.40e33, rel=0.01)            # H in Planck lengths for L = 1 km
near(HoverL(1e3) * 1e3, 0.0227, rel=0.01)                  # metres
def log10N(eps):                                           # solve ln N - ln ln N = 32 ln(1/eps)
    x = 100.0
    for _ in range(200):
        x = 32 * log(1 / eps) + log(x)
    return x / log(10)
near(log10N(0.1), 33.9, rel=0.002)
near(log10N(0.01), 66.2, rel=0.002)
```

## What it assumes
- **The estimator as stated.** The rate, the frames and the eligible bases are taken from [1]'s theorem as printed. The proof was not checked line by line. The paper is a recent preprint, and one web search found no comment on it.
- **Item 1's frame invariance** needs the comparison frames to be Lorentz-orthonormal, which [1, Sec. 4.1] states. The Lipschitz constant in Lorentzian signature depends on K_fr (argued).
- **Item 2's limit** turns a uniform pointwise bound into convergence of a sum over elements, using the volume conditions that make ρ⁻¹Σ approximate ∫√−g. This is argued here, not proved in [1]. Boundary layers are excluded, since the theorem covers only interior bases.
- **Item 4's sizes** set [1]'s geometry-dependent constants to one in units of the curvature length. They illustrate the scaling only.

## What it leaves open
- A dynamics: any sum over causal sets that includes S₃, or any effective coupling for it. This is what the `Solved when` bar needs, and nothing here computes it.
- Whether a cheaper local operator exists, built from interval abundances in the style of Benincasa–Dowker, whose mean converges to C³ or Riem³ at Planckian nonlocality. [2, Sec. 6] calls for one. The ℓ-suppressed remainders of [2]'s Bⁿ are still uncomputed.
- Finite-density numerics for [1]'s estimator, and its behaviour on non-manifoldlike posets.

## Sources
1. Madsen 2026, "Reconstruction of the Riemann tensor from causal order and element counts", arXiv:2610.36695v1, TeX source: abstract; Secs. 1, 2 (opening), 2.6, 3.3, 4.1, 4.4, 4.7, 5.1, 6 (section numbers counted from the TeX). **Opened** in part.
2. de Brito, Eichhorn & Pfeiffer 2023, arXiv:2301.13525, through the accepted partial `problems/two-loop-divergence/partial/causal-set-curvature-powers-vanish-on-shell.md`. **Not opened** in this run (opened in that one).
3. Ibrahim & Bombelli 2026, arXiv:2611.09056, through `sources/notes/2611.09056.md`. **Not opened** here.
4. `survey/causal-sets/two-loop-divergence.md`, `constraints/two-loop-divergence.md` (repository files). **Opened.**
