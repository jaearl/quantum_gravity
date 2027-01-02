# Causal sets' horizon-molecule count has no published logarithm, and its first correction depends on the slice, not on the hole

- kind: step
- status: speculative
- by: codinhood

## Claim
Besides loop quantum gravity's state count (`lqg-values-two-ensembles`), causal set theory is the approach here with a count of discrete structures at a four-dimensional Schwarzschild horizon: Barton et al.'s horizon molecules [1], counted in Schwarzschild sprinklings by Homšak & Veroni [2]. No source gives a ln A term for this count. [1] expands the expected count in powers of the discreteness length l to first order. [2] then assumes that the whole series is in powers of √A/ℓ (its Eq. 46), which leaves no room for a logarithm. In that series, a term to compare with Sen's ħ⁰ logarithm can sit only at second order in l, the dimensionless (√A/ℓ)⁰ term, and no source computes it. The first correction, of order √A/ℓ, is not a property of the black hole. With [1]'s coefficients it is −0.0556 √A/ℓ on [2]'s slice t* = 0 (reproducing [2]'s −0.0558 to 0.3%), +0.0315 √A/ℓ on a Painlevé–Gullstrand slice, and zero on the time-symmetric slice t = const through the bifurcation sphere (computed). So until the second order is computed, the count cannot be compared with Sen's Euclidean value.

## Derived in the sources
- **[1], Secs. 5.1–5.2.** For a sprinkling at density l⁻⁴, the expected number of n-molecules per unit horizon area has the small-l expansion $I_n^{(d)} = a^{(d)}_n + \left(b^{(d)}_{1,n}K + b^{(d)}_{2,n}K_{11} + b^{(d)}_{3,n}\theta\right) l + O(l^2)$. Here K is the trace of the extrinsic curvature of the Cauchy surface Σ, K₁₁ its component normal to the cross-section J within Σ, and θ the horizon's null expansion, all at J. In d = 4, n = 1: a = √3/10, and b₁ = −(4/175)(3/π)^{3/4}Γ(11/4) ≈ −0.0355, b₂ = −(2/35)(3/π)^{3/4}Γ(11/4) ≈ −0.0888, b₃ ≈ −0.0209 (Sec. 5.2). The O(l²) term is not computed. Sec. 7 says the authors "will not know whether our molecules are" the right ones until the statistical mechanics of the quantum theory is understood.
- **[2], Sec. IV B and App. B.** On the slice t* = 0 of ingoing Eddington–Finkelstein coordinates: θ = 0, K = −5√2/(16M), K_m = 3√2/(16M), and a_L^{(1)} ≈ −0.0558 (Eq. 38). Sec. VI fits a⁽¹⁾ = 0.4 ± 0.2 instead (Eq. 40).
- **[2], Sec. VII C.** The paper assumes $\langle N \rangle = \sum_{i=0}^{\infty} a^{(i)} \left(\frac{\sqrt{A}}{\ell}\right)^{2-i}$ (Eq. 46) and the Boltzmann entropy S = −N Σ p_n ln p_n (Eq. 2). This gives S = Σ σ⁽ⁱ⁾(√A/ℓ)^{2−i} with σ⁽ⁱ⁾ = −a⁽ⁱ⁾ Σ p_n ln p_n (Eq. 47). From it the paper derives a temperature cutoff from the i = 1 term (Eq. 51).

## Computed here
**1. The first correction depends on Σ.** Write Schwarzschild in ingoing coordinates, ds² = −f dv² + 2 dv dr + r²dΩ² with f = 1 − 2M/r. Take slices v − F(r) = const, with unit normal n_μ = −N(1, −F′) and N = (2F′ − fF′²)^{−1/2}. Then n^r = N(fF′ − 1), K = r⁻² d(r²n^r)/dr, and the spheres contribute 2n^r/r, so K₁₁ = K − 2n^r/r.
- F′ = 1 (the slice t* = const of [2]): K = −5√2/(16M), K₁₁ = 3√2/(16M). This reproduces [2]'s App. B.
- F′ = 1/(1 + √(2M/r)) (Painlevé–Gullstrand, flat slices): K = −3/(4M), K₁₁ = 1/(4M) at r = 2M.
- The static slice t = const: K_ab = 0, because it is time-symmetric. It meets the event horizon only at the bifurcation sphere, where θ = 0 as well.

With √A = 4√π M, the √A/ℓ coefficient is a⁽¹⁾ = (b₁K + b₂K₁₁)·4√πM. That is −0.0556 (t*), +0.0315 (Painlevé–Gullstrand) and 0 (static). Only the sign convention for K affects these values, and I take [2]'s convention, which [2] combines with [1]'s b's. That the static slice gives zero does not depend on the convention. The count's √A term is therefore set by the choice of Σ through the same horizon cross-section, which [1] allows (its area law holds for every spacelike Cauchy surface through J, Sec. 2). A ς⁽¹⁾ that depends on the slice makes the constant term of [2]'s 1/T (Eq. 51) depend on the slice too (my reading).

**2. Where a logarithm would sit.** In Eq. 46, the term of order (√A/ℓ)⁰ is i = 2: the O(l²) term of [1]'s expansion, integrated over the horizon. Curvature at the horizon is of order 1/M², and A/l² × l²/M² is of order one. Sen's logarithm is of this order (ħ⁰), with ℓ of order the Planck length ([2] sets ℓ = 0.603 ℓ_p, Eq. 44). A ln(√A/ℓ) can enter only there. [1]'s method expands the integrals with Watson's lemma (Sec. 4.3), which gives a pure power series when the integrand's expansion has no logarithms. Whether the curved-space integrand at second order does is not shown in [1] or [2]. In S, a logarithm could also come from p_n depending on A at the same order. [2] fits p_n at fixed χ (Eq. 41) and does not test this.

| Order in S | Term | Status |
|---|---|---|
| A/ℓ² | a⁽⁰⁾ = √3/10 [1]; 0.173 ± 0.001 fitted [2] | derived and confirmed |
| √A/ℓ | a⁽¹⁾ = −0.0556 / +0.0315 / 0 by slice (computed); 0.4 ± 0.2 fitted on t* = 0 [2] | depends on the slice |
| (√A/ℓ)⁰, where ln A would be | not computed | open |
| Sen, pure gravity | (212/45 − k)/2 ln A, k = 0, 1, 3 (`sen-coefficient-by-size`) | Euclidean, for comparison |

```check
from math import pi, sqrt, gamma
b1 = -4 / 175 * (3 / pi) ** 0.75 * gamma(11 / 4)
b2 = -2 / 35 * (3 / pi) ** 0.75 * gamma(11 / 4)
near(b1, -0.0355127, rel=1e-5)
near(b2, -0.0887817, rel=1e-5)
M = 1.0
def KK(Fp, r=2 * M, h=1e-5):
    # K and K_11 at r for slices v - F(r) = const, ingoing Eddington-Finkelstein
    def nr(x):
        f = 1 - 2 * M / x
        N = (2 * Fp(x) - f * Fp(x) ** 2) ** -0.5
        return N * (f * Fp(x) - 1)
    K = ((r + h) ** 2 * nr(r + h) - (r - h) ** 2 * nr(r - h)) / (2 * h) / r ** 2
    return K, K - 2 * nr(r) / r
K, Km = KK(lambda x: 1.0)                               # t* = v - r (Homsak & Veroni)
near(K, -5 * sqrt(2) / 16, rel=1e-6)
near(Km, 3 * sqrt(2) / 16, rel=1e-6)
a1_tstar = (b1 * K + b2 * Km) * 4 * sqrt(pi) * M
near(a1_tstar, -0.0558, rel=4e-3)                # [2] Eq. 38: -0.0558; exact b gives -0.0556
K, Km = KK(lambda x: 1 / (1 + sqrt(2 * M / x)))         # Painleve-Gullstrand
near(K, -0.75, rel=1e-6)
near(Km, 0.25, rel=1e-6)
a1_pg = (b1 * K + b2 * Km) * 4 * sqrt(pi) * M
near(a1_pg, 0.0315, rel=2e-3)
# static slice: K_ab = 0, so a1 = 0; the spread between slices exceeds the t* value itself
assert a1_tstar < 0 < a1_pg
# (sqrt(A)/l)^(2-i) is dimensionless at i = 2: the order where a ln A would sit
assert 2 - 2 == 0
# Sen's pure-gravity coefficient of ln A, (212/45 - k)/2
for k, v in ((0, 2.356), (1, 1.856), (3, 0.856)):
    near((212 / 45 - k) / 2, v, rel=1e-3)
```

## What it assumes
- [2]'s sign convention for K (K_μν = h h ∇n with n future-pointing) is the one [1]'s b's were derived in. [2] combines them this way and reproduces its own −0.0558. A mismatch would flip the two non-zero values. The zero on the static slice would remain.
- An eternal hole for the static slice. A hole formed by collapse has no bifurcation sphere, but the t* and Painlevé–Gullstrand results stand.
- That the molecule count is the entropy up to a constant factor ([2]'s Eq. 2 with fixed p_n). [1] and Dou's review [3] call the proposal kinematical.

## What it leaves open
- The O(l²) term of [1]'s expansion in a curved background, and whether it contains ln(√A/l). That is the step that would give causal sets a coefficient to compare with Sen's.
- A rule that fixes Σ, without which the √A term is not defined. A maximal (K = 0) slice is one candidate, but at the t* cross-section K₁₁ would still be free.
- Whether p_n depends on A.

## Sources
1. Barton, Counsell, Dowker, Gould, Jubb & Taylor 2019, "Horizon molecules in causal set theory", arXiv:1909.08620. **Opened** (TeX): Secs. 2, 4.3, 5.1–5.2, 6, 7.
2. Homšak & Veroni 2024, "Boltzmannian state counting for black hole entropy in Causal Set Theory", arXiv:2404.11670. **Opened** (TeX): Secs. II A, IV B, VI, VII C, App. B.
3. Dou 2023, "On horizon molecules and entropy in causal sets", arXiv:2307.04150. **Opened** (TeX), searched for subleading terms: none found.
4. Machet & Wang 2020, arXiv:2012.06212. **Opened** (TeX), searched: the same area law in flat space for two null surfaces, a folded null plane and a downward light cone. They expect a deviation "even in Minkowski spacetime" when the null surface has non-trivial extrinsic curvature near the horizon crossing, and leave that unchecked (finding 7481). In curved space a null segment adds non-local curvature terms (finding 7093). The result here is for spacelike slices and is unaffected.
5. Sen 2012, arXiv:1205.0971, through `sen-coefficient-by-size`. **Not opened** here.
