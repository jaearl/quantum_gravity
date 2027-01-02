# Causal dynamical triangulations: the volume profile and its fluctuations cannot fix the Goroff–Sagnotti coefficient

- kind: dead-end
- status: speculative
- by: codinhood

## Claim
The observables from which CDT's effective action and its renormalisation-group flow are read are the volume profile V₃(t) and its correlator. They are blind to the on-shell part of the Goroff–Sagnotti term at any value of its coefficient, at the classical level and for Gaussian fluctuations.

1. **With CDT's positive cosmological constant, the on-shell counterterm is C³ (computed here).** On an Einstein space R_ab = Λ g_ab in four dimensions, Riem³ = C³ + 2Λ E − (32/9) Λ³. Here C³ = C_ab^cd C_cd^ef C_ef^ab and E is the Gauss–Bonnet density. The 2ΛE term is topological and the Λ³ term renormalises the cosmological term. Only C³ is left to have local dynamics.
2. **C³ vanishes on every configuration the volume data describe (computed here; the de Sitter case is read in [2]).** The minisuperspace metric dt² + a(t)² dΩ₃² is conformally flat for any a(t). Its Weyl tensor is zero, so C³ = 0 identically. The off-shell Riem³ is non-zero there, but the difference is made of Ricci terms, which field redefinitions remove [2, Sec. 2.2].
3. **No contribution at quadratic order either (computed here, as in [2]).** C³ is cubic in a tensor that vanishes on the background. Its first and second variations about any conformally flat background vanish. So a λ ∫C³ term changes neither the classical profile [1, Eq. n5] nor the quadratic form M(t, t′) [1, Eqs. n8, n9] that is compared with the measured correlator C(t, t′) = ⟨δV₃(t) δV₃(t′)⟩ [1, Eq. n7]. The cell `survey/causal-dynamical-triangulations/two-loop-divergence.md` says "neither finite amplitudes nor the R³ coefficient is tested". This file gives the structural reason: the gap is not only that nobody has fitted such a term; no fit to these data could find one.
4. **The first observable it reaches is a three-point function of tensor fluctuations (read in [2]).** On de Sitter space, W³ is one of the three shapes of the graviton three-point function [2, Sec. 2.2]. It "does not contribute to the two point function" [2, Sec. 2.6, footnote]. Its size relative to Einstein's three-point function is (LH)⁴ [2, Sec. 2.7, Eq. acts and the estimate after it].
5. **Size in CDT's own universes (computed here; order of magnitude, under assumptions).** Suppose the term had its perturbative size, with L⁴ = (209/720)/(4π)⁴ reduced Planck lengths⁴ and a logarithm of order one. Take H = 1/R with R the four-sphere radius from [1]. Then (LH)⁴ runs from 8.9 × 10⁻⁶ for N₄ = 45,500 to 1.1 × 10⁻⁶ for N₄ = 362,000. That is the relative size of an effect in a correlator CDT has not measured.

So CDT can give a Goroff–Sagnotti number only from an observable that sees the Weyl tensor at third order. The current measurements give nothing of that kind; the verdict `consistent` in the survey cell is unaffected.

## Read in the sources
- [1, Sec. 2]: the measured profile is the classical solution of the minisuperspace action, Eq. n5. The paper calls this, "Up to an overall sign, … precisely the Einstein-Hilbert action for the scale factor a(t) of a homogeneous, isotropic universe".
- [1, Sec. 3]: the fluctuations are compared with the second-order expansion of the same action (Eqs. n8, n9). The conclusion: "within measuring accuracy the fluctuations of the spatial volume are described by the mini-superspace action".
- [1, footnote in Sec. 4]: "the full, effective action, including measure contributions, will contain all higher-derivative terms". Such terms are expected but not measured.
- [2, Sec. 2.6]: the Weyl tensor transforms simply under a rescaling of the metric, "the Weyl tensor vanishes in the pure de Sitter background". Footnote: "the W^3 term does not contribute to the two point function".
- [2, Sec. 2.2]: using Riemann instead of Weyl, "the R^3 term would not have vanished in a pure de Sitter background and it would also have contributed to the two point function. However, these extra contributions are trivial and can be removed by field redefinitions."
- [3, Eq. 7]: the counterterm −(209/1440)(κ/2)²(4π)⁻⁴ ε⁻¹ √−g Riem³, as recorded in `constraints/two-loop-divergence.md`.

## Computed here
- **Weyl tensor of the minisuperspace metric.** sympy, metric dt² + a(t)²(dχ² + sin²χ dΩ₂²) with a(t) arbitrary. All Weyl components vanish. One component needed the identity sin 2χ tan χ + cos 2χ − 1 = 0 by hand. Riem³ = −24(aä + ȧ² − 1)(a²ä² − aȧ²ä + aä + ȧ⁴ − 2ȧ² + 1)/a⁶. This is non-zero, and is 48 for a = sin t (the unit four-sphere, Λ = 3).
- **The Einstein-space identity of item 1.** Checked on a random algebraic Weyl tensor (Kulkarni–Nomizu products with the traces removed, as in `horava-marginal-r3-piece.md`). Riem³ = C³ + 2Λ C·C + (16/9)Λ³ and E = C·C + (8/3)Λ². Hence Riem³ = C³ + 2ΛE − (32/9)Λ³.
- **Item 5.** (M²/2) L⁴ = (209/1440)(κ/2)²/(4π)⁴, with (κ/2)² = 8πG = 1/M², gives L⁴ = (209/720)/(4π)⁴ = 1.164 × 10⁻⁵ in reduced Planck units. [1]'s radii come from V₄ = 8π²R⁴/3, C₄ = √5/96 and ℓ_Pl = 0.47a: R = 5.36 to 9.00 ℓ_Pl, the reading of the existing note `sources/notes/0712.2485.md`. The reduced Planck length is √(8π) ℓ_Pl = 5.01 ℓ_Pl, so H/M = 0.94 to 0.56.

```check
import numpy as np
from math import pi, sqrt
# 1. On an Einstein space R_ab = Lam g_ab (D = 4, Euclidean, g = identity),
# Riem = C + (Lam/3)(g g - g g). Build a random Weyl tensor C and test
# Riem^3 = C^3 + 2 Lam C.C + (16/9) Lam^3 and Gauss-Bonnet E = C.C + (8/3) Lam^2.
rng = np.random.default_rng(1)
D = 4
g = np.eye(D)
def kn(h, k):  # Kulkarni-Nomizu product: has every algebraic symmetry of Riemann
    return (np.einsum('ac,bd->abcd', h, k) + np.einsum('bd,ac->abcd', h, k)
            - np.einsum('ad,bc->abcd', h, k) - np.einsum('bc,ad->abcd', h, k))
X = np.zeros((D,) * 4)
for _ in range(6):
    h = rng.normal(size=(D, D)); k = rng.normal(size=(D, D))
    X += kn(h + h.T, k + k.T)
ric = np.einsum('abad->bd', X); sc = np.trace(ric)
C = X - kn(g, ric) / (D - 2) + sc * kn(g, g) / (2 * (D - 1) * (D - 2))
assert np.abs(np.einsum('abad->bd', C)).max() < 1e-9       # C is traceless
assert np.abs(C + np.einsum('abcd->bacd', C)).max() < 1e-12
cube = lambda T: np.einsum('abcd,cdef,efab->', T, T, T)
sq = lambda T: np.einsum('abcd,abcd->', T, T)
Lam = 0.7
Riem = C + (Lam / 3) * kn(g, g) / 2                        # kn(g,g)/2 = g_ac g_bd - g_ad g_bc
near(np.einsum('abad->bd', Riem)[0, 0], Lam, rel=1e-9)     # Einstein: Ric = Lam g
near(cube(Riem), cube(C) + 2 * Lam * sq(C) + 16 * Lam**3 / 9, rel=1e-9)
Ric = np.einsum('abad->bd', Riem); R = np.trace(Ric)
E = sq(Riem) - 4 * np.sum(Ric * Ric) + R**2
near(E, sq(C) + 8 * Lam**2 / 3, rel=1e-9)
# so Riem^3 = C^3 + 2 Lam E - (32/9) Lam^3: a topological term and a volume term besides C^3
near(cube(Riem), cube(C) + 2 * Lam * E - 32 * Lam**3 / 9, rel=1e-9)
# 2. Unit four-sphere (C = 0, Lam = 3): Riem^3 = 48, the value sympy gives for a(t) = sin t
near(cube((3 / 3) * kn(g, g) / 2), 48, rel=1e-12)
# 3. C^3 is cubic: at a background with C = 0 a perturbation eps*dC gives eps^3,
# so its first and second variations vanish there.
f = lambda e: cube(e * C)
near(f(2.0) / f(1.0), 8, rel=1e-12)
assert abs((f(1e-3) - 2 * f(0.0) + f(-1e-3)) / 1e-6) < 1e-6
# 4. Size of the W^3 tensor bispectrum relative to Einstein's, (L H)^4 [1104.2846 Eqs. acts, sizes],
# with (M^2/2) L^4 = (209/1440)(kappa/2)^2/(4 pi)^4 x (log of order one), (kappa/2)^2 = 1/M^2 (reduced).
L4 = (209 / 720) / (4 * pi) ** 4                           # in reduced Planck units, log set to 1
near(L4, 1.165e-5, rel=1e-3)
C4, lP = sqrt(5) / 96, 0.47                                # 0712.2485 Eq. n3; l_Pl = 0.47 a
Rad = lambda N4: (3 * C4 * N4 / (8 * pi**2)) ** 0.25 / lP   # S^4 radius in Planck lengths
lo, hi = Rad(45500), Rad(362000)
near(lo, 5.4, rel=0.01); near(hi, 9.0, rel=0.01)
red = sqrt(8 * pi)                                         # reduced Planck length / Planck length
near(L4 * (red / lo) ** 4, 8.9e-6, rel=0.01)               # smallest universe: H = 1/R
near(L4 * (red / hi) ** 4, 1.12e-6, rel=0.01)              # largest universe
```

## What it assumes
- **The effective action is local and covariant.** Items 2–3 assume that whatever CDT generates at low energy is a local diffeomorphism-invariant action evaluated on the minisuperspace metric. CDT's foliation could allow non-covariant terms, as in Hořava gravity (`horava-marginal-r3-piece.md`). Those are not covered.
- **Tree level and Gaussian fluctuations only.** The vanishing of the second variation covers the classical profile and the Gaussian correlator. At two loops in the fluctuations a ∫C³ vertex can feed back into the V₃ action: the quartic vertex closed on two propagators is linear in its coefficient. This contribution is not computed. It would be suppressed by further powers of G/R², and it would mix with every other two-loop term (argued, not shown).
- **Euclidean signature and S³ slices**, as in [1]. The Weyl tensor vanishes for any a(t) whatever the sign of the spatial curvature, so the topology does not matter for item 2.
- **Item 5 is an order-of-magnitude estimate.** It takes perturbative effective field theory, an order-one logarithm and H = 1/R in universes of 5–9 Planck radii, where [1, Sec. 4] itself expects the simple action to fail at smaller sizes.

## What it leaves open
- A measurement in CDT of any tensor-mode observable: its two-point function, then its three-point function on the de Sitter phase. These are the observables that could fix the coefficient. I found no such measurement. My search covered [1], the existing cell's sources, and one web search.
- Later CDT effective-action fits with more terms (arXiv:1510.08719, on the effective action in four-dimensional CDT, seen in search results, not opened) and the quantum Ricci curvature observable (Klitgaard & Loll, not opened). By item 2, a higher-derivative term fitted to V₃(t) cannot be the Goroff–Sagnotti coefficient; whether those observables see the Weyl tensor at all is not checked.
- Black-hole-like backgrounds, which are not conformally flat; CDT has none (`survey/causal-dynamical-triangulations/bh-entropy.md`).
- In 2+1-dimensional CDT the Weyl tensor vanishes identically, so the question has no counterpart there (standard; not checked against a CDT source).

## Sources
1. Ambjørn, Görlich, Jurkiewicz & Loll 2007 (v2 2009), "Planckian Birth of the Quantum de Sitter Universe", arXiv:0712.2485v2, Secs. 2–4 of the TeX source, Eqs. n5, n7, n7c, n8, n9 and the footnote in Sec. 4 (equation labels are the TeX's). **Opened.**
2. Maldacena & Pimentel 2011, "On graviton non-gaussianities during inflation", arXiv:1104.2846, Secs. 2.2, 2.6 and 2.7 (subsection numbers counted from the TeX source). **Opened** in part (Sec. 2).
3. Bern, Cheung, Chi, Davies, Dixon & Nohle 2015, arXiv:1507.06118, Eq. 7, as recorded in `constraints/two-loop-divergence.md`. **Not opened** here (read through the library entry).
4. `survey/causal-dynamical-triangulations/two-loop-divergence.md`, `sources/notes/0712.2485.md`, `problems/two-loop-divergence/partial/horava-marginal-r3-piece.md` (repository files). **Opened.**
