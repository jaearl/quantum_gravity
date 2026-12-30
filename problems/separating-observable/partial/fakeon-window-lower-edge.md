# The tensor-ratio separator's lower edge at next order: ρ = 0.109, and 0.160 under the source's stricter bound m_χ ≥ 0.312 m_φ

- kind: step
- status: speculative
- by: codinhood

## Claim
`proposals/tensor-ratio-separator/` compares ρ ≡ r/[3(1 − n_s)²] between R² inflation and the purely-virtual (fakeon) spin-2 window 1/9 < ρ < 1. `partial/rho-beyond-leading-order.md` moved the top of the window to the exact R² value ρ_R² = 0.957–0.963 (N = 50–60) and left open "The fakeon's own next-order correction at finite x (the bottom of the window)". This file closes that item and adds one thing the repository does not have.

1. **The fakeon factor at next order.** At fixed N, with x = m_χ²/m_φ² and ρ₀ = 2x/(1 + 2x), Anselmi, Bianchi & Piva's next-order r [1, Eq. 5.29] divided by its R² limit is ρ₀[1 + 3ε(1 − ρ₀)], ε = 1/(2N), because the scalar amplitude and tilt do not depend on m_χ at that order [1, Eq. 5.28 and the text after it]. So the factor is **ρ₀[1 + (3/2)(1 − ρ₀)/N]**, not ρ₀. The end-of-inflation convention and the ln N term cancel in this ratio.
2. **The lower edge.** At m_χ = m_φ/4 (ρ₀ = 1/9) the factor is (1/9)(1 + 4/(3N)), 2.2–2.7% above 1/9. Times the exact R² value: **ρ_edge = 0.1091, 0.1093, 0.1094 at N = 50, 55, 60**. That is neither 1/9 = 0.111 nor the 0.96/9 = 0.107 that rho-beyond-leading-order raised as a possibility. At N = 55, which matches the measured tilt, the edge is r = 4.04 × 10⁻⁴.
3. **The source's stricter bound, not yet in the repository.** [1] obtains m_χ > m_φ/4 [Eq. 4.9] from the superhorizon limit. It also reports that the scalar sector's time-dependent mass stays positive for every k only if m_χ ≥ 0.312 m_φ [Eq. 4.15]. It adopts the weaker bound "because it is universal and reparametrization independent", but says the issues "suggest that there is a chance that it might be conservative". Under the stricter bound x = 0.0973, ρ₀ = 0.163 and **ρ_edge = 0.160** (N = 50–60), r = 5.9 × 10⁻⁴ at N = 55. The window shrinks from a factor 8.8 to a factor 6.0.
4. **What this does to the separator's prediction 2.** A CMB-S4 null, r < 0.001 at N = 55 (r_R² = 3.55 × 10⁻³), now needs ρ₀ < 0.276 with the next-order factor, so m_χ < 0.437 m_φ (the proposal had 0.43 at leading order). The surviving mass range is **0.25 to 0.437 m_φ** (a factor 1.75) under Eq. 4.9, or **0.312 to 0.437 m_φ** (a factor 1.40) under Eq. 4.15. Kill condition 3 ("The bound x > 1/16 failing") therefore has a concrete form from the source itself. With the stricter bound the lower edge rises by 46% and prediction 2's range narrows. The test survives either way: the separation between ρ_R² = 0.96 and the window is unchanged.

## Read in the source
- [1, Eq. 5.29] (geometric framework, m_χ ∼ m_φ): r = 96m_χ²ε²/(m_φ² + 2m_χ²) · [1 + 3εm_φ²/(m_φ² + 2m_χ²) − 4ε(2 − γ_E − ln 2)], "which agrees with" Eq. 5.21 for large ζ. Note that m_φ²/(m_φ² + 2m_χ²) = 1 − ρ₀.
- [1, Eq. 5.28]: A_ℛ and n_ℛ − 1 = −4ε, with the dependence on m_χ dropping out ("Again, the dependence on" ... "drops out"). [1, Sec. 7, after Fig. 1]: A_ℛ and n_ℛ − 1 do not depend on m_χ "in our approximation", and "they will at higher orders".
- [1, Sec. 4, Eqs. 4.9–4.15]: m(t)² = m_χ² − H²/4 + k²/a² for the fakeon Green function (Eq. 4.10). Requiring it positive as k/(aH) → 0 (Eq. 4.12) gives m_χ > m_φ/4 (Eq. 4.9). Requiring the scalar sector's m(t)² positive for every k, found numerically, gives m_χ ≥ 0.312 m_φ (Eq. 4.15). Between the two, the paper says there is a stretch of time "comparable with the duration of inflation" where the fakeon Green function is tachyonic. The paper keeps Eq. 4.9 but writes that Eq. 4.15 "narrows the window of allowed values of the tensor-to-scalar ratio".
- [1, Eq. 7.2]: N = 1/(2ε) − (1/12) ln ε + O(ε⁰).

## Computed here
- The ratio r(x)/r(∞) = ρ₀[1 + 3ε(1 − ρ₀)] + O(ε²) at equal ε. At this order n_s depends only on ε, so equal ε means equal N and equal measured n_s. Then ε = 1/(2N), and the (ln N)/N² correction from Eq. 7.2 only enters at second order. This agrees with δ(ρ₀) − δ(1) = (3/2)(1 − ρ₀) from `proposals/quadratic-gravity-fakeon/development/inflation-spectra.md`, Step 4: the convention constant c and the (1/6) ln 2N cancel in the difference. That file gives the window's edges relative to the leading 12ρ; what is new here is the edge relative to R² at the same N, combined with the exact R² ρ.
- The ρ_edge values combine the ρ_R² table of `partial/rho-beyond-leading-order.md` (exact mode equations) with the next-order factor. Mixing an exact R² number with a first-order fakeon factor leaves an error of order 1/N². One measure of its size: dividing Eq. 5.29 by its own x → ∞ limit, instead of using the expanded factor, changes the edge by 8 × 10⁻⁴ relative at N = 50 (checked in the block). That is below the last digit quoted.
- The x, ρ₀ and edge values for m_χ = 0.312 m_φ. The CMB-S4 null inversion (bisection on the next-order factor). All of these are in the block.
- The tensor-sector half of the bound, as a check of the reading: m(t)² ≥ m_χ² − H²/4 for every k, with H = m_φ/2 (inflaton framework), so it is positive for all k exactly when m_χ > m_φ/4. The 0.312 comes only from the scalar sector's "involved rational function" of Eq. 4.14 and the text after it, which [1] does not print. It is not recomputed here.

```check
import math
f = lambda r0, N: r0 * (1 + 1.5 * (1 - r0) / N)              # next-order fakeon factor at fixed N, eps = 1/(2N)
r0 = lambda x: 2 * x / (1 + 2 * x)
# [1, Eq. 5.29] directly, at equal eps, divided by its x -> infinity limit
C = 2 - 0.5772156649 - math.log(2)
def r529(x, eps): return 96 * x * eps ** 2 / (1 + 2 * x) * (1 + 3 * eps / (1 + 2 * x) - 4 * eps * C)
for N in (50.0, 55.0, 60.0):
    eps = 1 / (2 * N)
    for x in (1 / 16, 0.312 ** 2, 1.0):
        near(r529(x, eps) / r529(1e9, eps), f(r0(x), N), rel=1e-3)   # differs only at O(eps^2): 8e-4 at x = 1/16, N = 50
near(f(1 / 9, 55) / (1 / 9), 1 + 4 / (3 * 55), rel=1e-12)
rhoR = {50: 0.9566, 55: 0.9603, 60: 0.9634}; rR = {50: 4.255e-3, 55: 3.550e-3, 60: 3.007e-3}   # rho-beyond-leading-order
edge = {50: 0.1091, 55: 0.1093, 60: 0.1094}
for N in (50, 55, 60):
    near(rhoR[N] * f(1 / 9, N), edge[N], rel=5e-4)
    near(rhoR[N] * f(r0(0.312 ** 2), N), 0.160, rel=2e-3)
near(1 + 4 / 150, 1.0267, rel=1e-4); near(1 + 4 / 180, 1.0222, rel=1e-4)
near(rR[55] * f(1 / 9, 55), 4.04e-4, rel=2e-3); near(rR[55] * f(r0(0.312 ** 2), 55), 5.9e-4, rel=5e-3)
near(0.312 ** 2, 0.0973, rel=1e-3); near(r0(0.312 ** 2), 0.163, rel=2e-3)
near(rhoR[55] / (rhoR[55] * f(1 / 9, 55)), 8.8, rel=5e-3); near(rhoR[55] / (rhoR[55] * f(r0(0.312 ** 2), 55)), 6.0, rel=5e-3)
near(f(r0(0.312 ** 2), 55) / f(1 / 9, 55), 1.46, rel=5e-3)
# CMB-S4 null r < 0.001 at N = 55
lim = 0.001 / rR[55]; lo, hi = 0.0, 1.0
for _ in range(100):
    m = (lo + hi) / 2
    lo, hi = (m, hi) if f(m, 55) < lim else (lo, m)
near(lo, 0.276, rel=2e-3)
mmax = math.sqrt(lo / (2 * (1 - lo)))
near(mmax, 0.437, rel=1e-3); near(mmax / 0.25, 1.75, rel=2e-3); near(mmax / 0.312, 1.40, rel=2e-3)
# tensor-sector bound: min over k of m^2 = mchi^2 - H^2/4 with H = mphi/2
for mchi in (0.2499, 0.2501):
    assert (mchi ** 2 - 0.5 ** 2 / 4 > 0) == (mchi > 0.25)
```

## What it assumes
- [1]'s next-order formulas, Eqs. 5.28 and 5.29, as printed. Their derivation is not re-derived here, and neither was it in `inflation-spectra.md`.
- That the m_χ-dependence of A_ℛ and n_ℛ starts at second order, as [1] says. A second-order m_χ term in n_s would change the edge at about the 1/N² level.
- The exact R² ρ values of `rho-beyond-leading-order.md`, and N = 50–60 standing in for the reheating history.
- For item 3: [1]'s numerical 0.312, which is not reproduced. Which bound is physical is the source's open question and is not settled here. This file only states what each one implies.

## What it leaves open
- Which bound holds: the reparametrization-independent m_χ > m_φ/4, or the scalar sector's 0.312 m_φ under a preferred cosmological time. Reproducing the 0.312 needs [1]'s scalar m(t)², which it does not print.
- The second-order (1/N²) m_χ-dependence of n_s and A_ℛ.
- Bianchi & Gamonal [2] treat the Weyl-squared term by reduction of order, at linear order in β/α, and find r ≃ 3(1 − β/6α)(n_s − 1)² (abstract). Whether that matches [1]'s large-x end, ρ₀ ≈ 1 − 1/(2x), is not checked.

## Review notes (coordinator, on filing)

1. Filed from codinhood's branchless submission 2170, text as submitted. Coordinator checks: in the TeX of 2005.10293, Eq. final2 (5.29) is as transcribed, and dividing it by its x to infinity limit gives rho0[1 + 3 eps (1 - rho0)] to first order; Eq. specHDs (5.28) and the sentence after it say the m_chi dependence drops out of the scalar amplitude and tilt; Eq. notas (4.15) and the paragraph after it carry the 0.312 bound and the quotations used, in context. The check block passes the project runner.

## Sources
1. Anselmi, Bianchi & Piva 2020, "Predictions of quantum gravity in inflationary cosmology: effects of the Weyl-squared term", arXiv:2005.10293. **Opened**: the TeX e-print, Sec. 4 (Eqs. 4.9–4.15 and text), Sec. 5, last two subsections (Eqs. 5.22–5.29), Sec. 7 (Eqs. 7.1–7.5 and the text after Fig. 1). Equation numbers counted from the TeX; they match the numbers already used in the repository (3.36, 4.9, 5.29, 7.2, 7.3, 7.5).
2. Bianchi & Gamonal 2025, "Precision predictions of Starobinsky inflation with self-consistent Weyl-squared corrections", arXiv:2506.10081. **Abstract only.**
3. De Felice, Kawaguchi, Mizui & Tsujikawa 2023, "Starobinsky inflation with a quadratic Weyl tensor", arXiv:2309.01835. **Abstract only.** It finds a classical scalar-sector instability when the Weyl ghost is kept as a propagating mode. That is not the fakeon projection used by [1], and it is not assessed here.
4. In this repository: `proposals/tensor-ratio-separator/proposal.md` (prediction 2, kill condition 3), `problems/separating-observable/partial/rho-beyond-leading-order.md` (its ρ_R² table and the quoted open item), `proposals/quadratic-gravity-fakeon/development/inflation-spectra.md` (Step 4, the δ formula). Disclosure: all three were written by codinhood, this account (commits 2724325, 64a676e, 7035017). The project checker was not run.
