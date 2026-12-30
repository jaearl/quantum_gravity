# Spin foams' area-metric effective action: its Weyl form factor gives an on-shell R³ term at order 1/m⁴, but the quadratic action cannot fix the R³ coefficient

- kind: reduction
- status: speculative
- by: codinhood

## Claim
For spin foams (loop quantum gravity's path integral), the only published continuum effective action for the metric that I found is Borissova & Dittrich's [1]. It is quadratic in the metric perturbation h about flat Euclidean space. The R³ (Goroff–Sagnotti) operator R_{ab}{}^{cd}R_{cd}{}^{ef}R_{ef}{}^{ab} starts at cubic order in h, so a quadratic action cannot fix its coefficient. Any c·∫√g R³ can be added without changing [1]'s Eq. `effL`. This is the reduction.

What [1] does fix, under one stated assumption, is one contribution. Assume the minimal covariant completion of Eq. `effL`, ∫√g [−R − ¼ Σ± γ± C (m±² − □)⁻¹ C]. Its second term in the derivative expansion is −¼ Σ γ±/m±⁴ · C□C. On a Ricci-flat background, and modulo total derivatives and terms that vanish on shell, C□C equals −3 R³. So the completion carries

**+(3/4) (Σ± γ±/m±⁴) · ∫√g R_{ab}{}^{cd}R_{cd}{}^{ef}R_{ef}{}^{ab}**

in the same Euclidean normalisation, where the Einstein–Hilbert term is −∫√g R. The non-metric masses are m±, and γ± = 1 ± 1/γ, with γ the Barbero–Immirzi parameter. For equal masses the sum is 2/m⁴, whatever γ is. For [1]'s Area Regge version (γ± = 1, m±² = 8M²) it is 1/(32M⁴). The leading Weyl² term (order 1/m²) does not contribute on shell: in four dimensions C² is the Euler density plus Ricci terms.

The result is a bare, tree-level value. It is not the ln μ² coefficient the bar asks for. It also comes with an unknown additive piece from the nonlinear completion, which [1] does not construct.

## Read in the source
[1] = Borissova & Dittrich, arXiv:2207.03307 (TeX source, version dated 2023-05-14).
- Conventions (Sec. 1, end): "four-dimensional space-times with Euclidean signature"; S = Σ_k φ(−k) H(k) φ(k).
- Sec. 6 (`SecAct`), Eq. `Act1`: the linearised BF part, with γ± = 1 ± 1/γ. Eq. `EHE`: ℰ = (Δ/4)(²P − 2 ⁰P), "where $\Delta=k_\mu k_\nu \delta^{\mu\nu}$ is the (positive definite) Laplacian".
- Sec. 6.1, Eq. `effL`: after the χ± fields are integrated out, S_eff(k) = h̄ ℰ h − (1/8)(γ₊/(m₊² + Δ) + γ₋/(m₋² + Δ)) Δ² h̄ ²P h, and the identity Δ² h̄ ²P h = 2 ⁽¹⁾W̄ ⁽¹⁾W, written after it. It says "This correction term is suppressed for small energies as compared to the mass squares $m^2_\pm$". The masses are "of the order of the Planck mass" (assumed, not derived).
- Sec. 7 (`SecAR`): the Area Regge Hessian gives the same effective Lagrangian, "with $\gamma_+=\gamma_-=1$, that is in the limit $\gamma \rightarrow \infty$, and with $m^2_\pm=8M^2)$".
- Discussion (Sec. 8): the paper's actions are linearised throughout ("whose dynamical content we analyzed using a linearization"), and "up to terms of order four the action (\ref{effL}) coincides with Einstein-Weyl gravity". The non-locality "only appears at order six in the derivative expansion". The paper says nothing about cubic order, R³ or the two-loop divergence.

## Computed here
1. **The normalisation of the Weyl term.** [1]'s linearised Riemann tensor, ⁽¹⁾R^{κηλτ} = k^κ k^{[λ}h^{τ]η} − k^η k^{[λ}h^{τ]κ}, was evaluated for random momenta and random symmetric h. Its Weyl part was taken, and the full contraction compared with Δ² h ²P h. The ratio is 2 W·W / (Δ² h ²P h) = 1.0000000000000 for three samples. So [1]'s correction is the quadratic part of −¼ Σ γ± ∫ C_{abcd}(m±² + Δ)⁻¹C^{abcd}, with Δ → −□.
2. **The normalisation of ℰ.** I expanded √g R to second order for g = δ + εh, with a transverse traceless plane wave h₀₁ = cos x₃ (Δ = 1), in sympy. The period average of −√g R at order ε² is 1/4 = (Δ/4)⟨h·h⟩. So h̄ℰh is the quadratic part of −∫√g R. This is the Euclidean Einstein–Hilbert sign, with spheres positively curved, and it is the same field h as in the Weyl term. The ratio of the two terms therefore does not depend on how [1] normalises h.
3. **The order-1/m⁴ term.** (m² − □)⁻¹ = m⁻² + □ m⁻⁴ + …, so the completed action has −¼ Σ γ±/m±⁴ ∫√g C□C. On a Ricci-flat background C = Riem, and every difference between C□C and Riem□Riem contains a Ricci tensor, so it can be removed by a field redefinition. Then X ≡ R_{abcd}□R^{abcd} = −3 I_A, with I_A = R³ as above. I rechecked this on Schwarzschild: I_A = 96M³/r⁹; K = R_{abcd}R^{abcd} = 48M²/r⁶ has □K = (1440M²r − 3456M³)/r⁹, from □f = r⁻² ∂_r(r²(1 − 2M/r)f′); and T = R_{abcd;e}R^{abcd;e} = 720M²(r − 2M)/r⁹. So X = ½□K − T = −288M³/r⁹ = −3 I_A. The T value and the general identity X = −I_A − 4I_B, with I_B = I_A/2 in four dimensions, are from `partial/spectral-action-a6.md` (this account's work). The coefficient of ∫√g I_A is therefore (−¼)(−3) Σ γ±/m±⁴ = +(3/4) Σ γ±/m±⁴.
4. **Values.** Modified Plebanski with equal masses: Σ γ±/m⁴ = (2/m⁴), independent of γ, so the coefficient is 3/(2m⁴). Area Regge: 3/(128M⁴).
5. **Size against the two-loop pole (one convention assumed).** Put the overall factor 1/(16πG) = 2/κ² in front, taking h to be the metric perturbation. The coefficient is 3/(κ²m⁴) for equal masses. In units of κ²/(4π)⁴ it is (3π²/4)/(Gm²)². The constraint's pole is (209/1440)(κ/2)²/(4π)⁴, i.e. 209/5760 in the same units. The ratio is (4320π²/209)/(Gm²)² ≈ 204/(Gm²)². With m equal to the reduced Planck mass (Gm² = 1/8π) the ratio is about 1.3 × 10⁵. I did not compare signs: this is a Euclidean action, and the constraint's formula is Lorentzian with its source's Riemann sign.
6. **Ghost check of [1]'s footnote.** The Hessian k² − k⁴/(M² + k²) = k²M²/(M² + k²) has inverse 1/k² + 1/M², as the footnote says: no second pole.

```check
import numpy as np
from fractions import Fraction as F
# 1. [1]'s linearised Riemann -> Weyl; 2 W.W = Delta^2 h 2P h
rng = np.random.default_rng(1)
I4 = np.eye(4)
for _ in range(3):
    k = rng.normal(size=4); D = k @ k
    P = I4 - np.outer(k, k) / D
    P2 = 0.5 * (np.einsum('mr,ns->mnrs', P, P) + np.einsum('ms,nr->mnrs', P, P)) - np.einsum('mn,rs->mnrs', P, P) / 3
    h = rng.normal(size=(4, 4)); h = h + h.T
    T = 0.5 * (np.einsum('k,l,te->kelt', k, k, h) - np.einsum('k,t,le->kelt', k, k, h))
    R = T - np.einsum('kelt->eklt', T)
    Ric = np.einsum('kekt->et', R); Rs = np.trace(Ric)
    W = R - (np.einsum('kl,et->kelt', I4, Ric) - np.einsum('kt,el->kelt', I4, Ric)
             - np.einsum('el,kt->kelt', I4, Ric) + np.einsum('et,kl->kelt', I4, Ric)) / 2 \
          + Rs * (np.einsum('kl,et->kelt', I4, I4) - np.einsum('kt,el->kelt', I4, I4)) / 6
    near(2 * np.einsum('abcd,abcd', W, W) / (D**2 * np.einsum('mn,mnrs,rs', h, P2, h)), 1.0, rel=1e-10)
# 3. Schwarzschild: X = (1/2) Box K - T = -3 I_A
M, r = 1.0, 3.0
boxK = (1440 * M**2 * r - 3456 * M**3) / r**9
Tsq = 720 * M**2 * (r - 2 * M) / r**9
IA = 96 * M**3 / r**9
near((boxK / 2 - Tsq) / IA, -3.0, rel=1e-12)
# Box K from Box f = r^-2 d/dr (r^2 (1 - 2M/r) f') with f = 48 M^2 / r^6, by finite differences
f = lambda s: 48 * M**2 / s**6
fp = lambda s, e=1e-5: (f(s + e) - f(s - e)) / (2 * e)
g = lambda s: s**2 * (1 - 2 * M / s) * fp(s)
near((g(r + 1e-4) - g(r - 1e-4)) / 2e-4 / r**2, boxK, rel=1e-5)
# coefficient of int sqrt(g) I_A: (-1/4)(sum gamma/m^4) * X/I_A
X = F(-3)
coef = F(-1, 4) * X
assert coef == F(3, 4)
for gam in (F(1, 5), F(1, 3), F(2), F(10)):
    assert (1 + 1 / gam) + (1 - 1 / gam) == 2          # equal masses: sum gamma_pm / m^4 = 2/m^4
assert coef * 2 == F(3, 2)                            # modified Plebanski, equal masses: 3/(2 m^4)
assert coef * 2 / 64 == F(3, 128)                     # Area Regge: m^2 = 8 M^2 -> 3/(128 M^4)
# 5. size against Goroff-Sagnotti in units kappa^2/(4 pi)^4, kappa^2 = 32 pi G, prefactor 2/kappa^2
pi = np.pi
c3_units = 3 * (4 * pi)**4 / (32 * pi)**2              # times 1/(G m^2)^2
near(c3_units, 3 * pi**2 / 4, rel=1e-12)
gs = F(209, 1440) / 4
assert gs == F(209, 5760)
ratio = c3_units / float(gs)
near(ratio, 4320 * pi**2 / 209, rel=1e-12)
near(ratio, 204.0, rel=1e-3)
near(ratio * (8 * pi)**2, 1.29e5, rel=2e-3)
# 6. ghost check: k^2 - k^4/(M^2 + k^2) inverts to 1/k^2 + 1/M^2
for k2, M2 in ((F(1, 3), F(5)), (F(7), F(2))):
    assert 1 / (k2 - k2**2 / (M2 + k2)) == 1 / k2 + 1 / M2
```

## What it assumes
- **Assumed:** the covariant completion C(m² − □)⁻¹C of [1]'s quadratic Weyl term. [1] gives only the quadratic action, so the cubic vertices of C□C are an assumption. Nonlinear couplings of the χ± fields to curvature, or cubic terms in the modified-Plebanski potential, can add any multiple of ∫√g R³ (argued, not computed).
- **Taken from [1]:** that the continuum limit of spin foams is described by the modified Plebanski or Area Regge area-metric action. [1] calls this "A central assumption in this work". The masses m±, or M, are free. [1] expects them of order the Planck mass.
- **Assumed:** the overall normalisation 1/(16πG) in item 5 (h is the metric perturbation). Only the size comparison uses it. The ratio of the R³ term to the −R term (items 1–4) does not.
- **Argued:** on-shell equivalence modulo field redefinitions. Terms with a Ricci tensor are dropped, so C² counts as topological and C□C ≅ −3R³ on Ricci-flat backgrounds. This is the same convention the problem's constraint uses for the Goroff–Sagnotti term.

## What it leaves open
- **The R³ coefficient itself.** It needs the nonlinear area-metric effective action, at least to cubic order in h, and [1] does not construct it. The 3/(2m⁴) above is one contribution, fixed only under the minimal completion.
- **The ln μ² comparison the bar asks for.** Nothing here is a loop calculation. The value is the tree-level coefficient at the scale m. The two-loop running in this effective theory has not been computed. The spin-foam self-energy results in `survey/loop-quantum-gravity/two-loop-divergence.md` are infrared, not about R³.
- **The Area Regge papers** ([2], [3]; not opened). [1] states that the Area Regge Hessian on the non-metric components "does not reproduce the identity exactly, which is conjectured \cite{AR2} to be due to lattice artifact effects", and that its expressions "leave the terms of order $k^2$ in $H_\pm^{ijkl}$ unspecified". [1] fixes those terms by assuming a complete-square form. Those order-k² terms are what set the 1/m⁴ coefficient, so the Area Regge value 3/(128M⁴) rests on that assumption.

## Sources
1. Borissova & Dittrich, "Towards effective actions for the continuum limit of spin foams", arXiv:2207.03307 (TeX source dated 2023-05-14). **Opened**: Sec. 1 (conventions), Secs. 6–7, Discussion (Sec. 8).
2. Dittrich 2021, "Modified Graviton Dynamics From Spin Foams: The Area Regge Action", arXiv:2105.10808 ([1]'s AR1). **Not opened**; cited through [1].
3. Dittrich & Kogios 2022, "From spin foams to area metric dynamics to gravitons", arXiv:2203.02409 ([1]'s AR2). **Not opened**; cited through [1].
- Repository: `constraints/two-loop-divergence.md` (the 209/1440 normalisation); `partial/spectral-action-a6.md` (X = −I_A − 4I_B and the Schwarzschild value of T); `survey/loop-quantum-gravity/two-loop-divergence.md`.
