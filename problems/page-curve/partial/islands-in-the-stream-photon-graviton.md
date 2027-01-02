# The islands-in-the-stream rule with photon and graviton partial waves: ξ is Page's β, so the turn-over is at 0.538, and the quantum extremal surface equations stay finite

- kind: step
- status: speculative
- by: codinhood

## Claim
`islands-in-the-stream-greybody.md` leaves open the island calculation of Hollowood, Kumar, Legramandi & Talwar [1] for photons and gravitons, which have no s-wave. [1] works with one s-wave scalar mode. This file carries [1]'s formulas over to the full tower of photon (l ≥ 1) and graviton (l ≥ 2) partial waves, treating each angular-momentum mode as a separate copy of [1]'s one-dimensional mode, as [1, Sec. 2] says can be done. Three results:

1. **ξ is Page's β.** Summed over modes, [1]'s grey-body coefficient ξ (Eq. rry) is the transmitted entropy rate divided by |Ṁ|/T. That is Page's β by definition. From the barrier transmissions I get ξ = 1.50034 for photons, 1.34816 for gravitons and 1.48476 for the two together. Page prints 1.5003, 1.3481 and 1.4847 [2]. [1]'s Page curve (Sec. 5.1, Eq. nur) then turns over at ξ/(ξ + 1) = 0.5975 of the initial entropy and at 0.5381 of the lifetime. These are Page's numbers. This holds only on [1]'s hypothesis that the generalized-entropy rule applies to a four-dimensional Schwarzschild hole.
2. **The reflected and Γ = 1 fluxes diverge separately.** Summed over the tower, the reflected entropy rate Ṡ^R_rad and the Γ = 1 rate Ṡ_rad each grow as (L + 1)² with the angular cut-off L. High-l modes are fully reflected at the frequencies that matter, and each one carries a full thermal entropy flux. So [1]'s α^R, normalised to the Γ = 1 flux, has no tower analogue. The same goes for the QES-gradient coefficient α^R − α^T − 1 used in `islands-in-the-stream-greybody.md`.
3. **The QES equations still close.** [1]'s two equations for the island endpoint (Sec. 4.1, Eqs. before cuy) involve Ṡ_rad and Ṡ^R_rad only through their difference. Per mode that difference is of order Γ, and N below of order Γ². Both are finite for the tower. The numerator of Eq. cuy is N = Ṡ_rad − Ṡ^R_rad + Ṡ_BH = 0.0425 |Ṡ_BH|, against 0.0955 |Ṡ_BH| for the s-wave scalar. The right-hand side of Eq. cuy is Θ = N/D = 0.0168, against 0.0304 for the s-wave scalar. Since 0 < Θ < 1, a solution exists. The existence condition, Eq. puy, holds mode by mode. I give a two-line proof below; [1] states it without one.

None of this meets the problem's bar. The island rule stays a hypothesis for this geometry. Result 1 shows only that, on that hypothesis, the grey-body version of the rule reproduces Page's curve once the right emitters are used. It derives no Page curve. The 0.456 of the Γ = 1 companion paper and the 0.4705 of the s-wave scalar were not the photon-and-graviton answer.

## Read in the source
- **Mode by mode.** [1, Sec. 2]: Hawking emission "is effectively a $1+1$ dimensional problem because each angular momentum mode can be treated separately and most of the emission energetically and entropically is in the $s$-wave mode". Then: "In this work, we will exploit this to work in the $s$-wave approximation."
- **ξ.** [1, Sec. 1, Eq. rry]: dS^T_rad/du = −ξ dS_BH/du. The transmitted occupation is N̄^T_ω = Γ(ω)/(e^{ω/T} − 1) (Eq. hrr, also Sec. 1). The transmitted entropy coefficient α^T (Sec. 2, Eq. fre) is the integral of (n + 1) ln(n + 1) − n ln n with n = Γ̃(x)/(eˣ − 1). α^R is the same with Γ̃ → 1 − Γ̃, and ξ = 2α^T/η.
- **QES equations.** [1, Sec. 4.1]: the pair of equations for λ_a and μ_a. The first has coefficient (Ṡ^R_rad − Ṡ^T_rad − Ṡ_rad). The second is −4π𝒩Tλ_aμ_a/s + Ṡ_BH + Ṡ_rad − Ṡ^R_rad = 0. Eq. cuy is Θ(λ_a − 1) = (Ṡ_rad − Ṡ^R_rad + Ṡ_BH)/(Ṡ_rad − Ṡ^R_rad + Ṡ^T_rad). Eq. puy is the existence condition Ṡ_rad − Ṡ^R_rad + Ṡ_BH > 0. On puy, [1] writes that "the combined integrand is manifestly positive for any $\Gamma(\omega)$" and gives no proof.
- **Page curve.** [1, Sec. 5.1, Eq. nur]: Z_Page = ξ/(ξ + 1) Z₀ (as read in `islands-in-the-stream-greybody.md`).
- **Page's values.** [2, introduction, before Eq. 2], as quoted in `target-curve-by-emitted-species.md`: 1.5003 for spin 1, 1.3481 for spin 2 and 1.4847 for photons with gravitons. The photon entropy rate is 0.0012684/M and the graviton rate 0.0001300/M.

## Computed here
**ξ = β for the tower (algebra).** Sum [1]'s per-mode fluxes over modes (s, l, m, helicity), each with its own Γ_{sl}(ω). The transmitted entropy rate is Ṡ^T = Σ (2l+1) ∫ s(Γ n₀) dω/2π, with s(n) = (1+n)ln(1+n) − n ln n and n₀ = 1/(e^{ω/T} − 1). The power is |Ṁ| = Σ (2l+1) ∫ ω Γ n₀ dω/2π. With S_BH = 4πM² and T = 1/(8πM) in units G = 1, dS_BH = dM/T. So ξ = Ṡ^T/(−Ṡ_BH) = T Ṡ^T/|Ṁ|. That is Page's β as defined in `target-curve-by-emitted-species.md`. For one mode it is [1]'s 2α^T/η. The Γ = 1 one-mode value is ξ = 2, from ∫₀^∞ s(n₀) dx = π²/3 = 2 ∫₀^∞ x n₀ dx.

**Per-mode proof of Eq. puy.** Fix ω and n = n₀(ω). Let g(Γ) = s(n) − s((1 − Γ)n) − Γ x n with x = ω/T, so the mode's contribution to Ṡ_rad − Ṡ^R_rad + Ṡ_BH is ∫ g dω/2π. Then g(0) = 0. With s′(m) = ln(1 + 1/m), g′(Γ) = n[ln(1 + 1/((1 − Γ)n)) − ln(1 + 1/n)], because x = ln(1 + 1/n). This is > 0 for 0 < Γ < 1. So g > 0 whenever Γ > 0, mode by mode. For small Γ, g ≈ ½ Γ² n²·(1/(n(1+n))) = Γ² n/(2(1 + n)) to leading order, so the tower sum converges as fast as Σ(2l+1)Γ_l². The denominator of Eq. cuy is ∫ [s(n) − s((1−Γ)n) + s(Γn)], which is positive and O(Γ ln(1/Γ)) per mode. It is also finite for the tower.

**Numbers.** I used the radial solver printed in `target-curve-by-emitted-species.md` (my script, reproduced there): Regge–Wheeler potential f[l(l+1)/r² + (1 − s²)/r³], units 2M = 1, so T = 1/(4π). It covers 340 frequencies from ω = 0.004 to 1.8, with l = 1 to 8 for s = 1 and l = 2 to 9 for s = 2. The frequency integrals are by the trapezium rule. Per helicity state, in units 2M = 1:

| | power P | Ṡ^T | ξ = Ṡ^T/(P/T) | N = Ṡ_rad − Ṡ^R + Ṡ_BH | D = Ṡ_rad − Ṡ^R + Ṡ^T | Θ = N/D |
|---|---|---|---|---|---|---|
| photon (l ≥ 1) | 6.7269 × 10⁻⁵ | 1.26828 × 10⁻³ | 1.50034 | 3.7291 × 10⁻⁵ | 2.15090 × 10⁻³ | 0.01734 |
| graviton (l ≥ 2) | 7.6732 × 10⁻⁶ | 1.29995 × 10⁻⁴ | 1.34816 | 2.7758 × 10⁻⁶ | 2.29195 × 10⁻⁴ | 0.01211 |
| both (two helicities each) | | | 1.48476 | N ÷ (−Ṡ_BH) = 0.04254 | | 0.01683 |

- Against Page: photon Ṡ^T × 2 helicities × 1/(2M) = 1.2683 × 10⁻³/M (printed 1.2684 × 10⁻³), graviton 1.3000 × 10⁻⁴/M (printed 1.300 × 10⁻⁴).
- Turn-over: q = ξ/(1 + ξ) = 0.59755; Page time 1 − q^{3/2} = 0.53809 of the lifetime, from [1]'s rule with S_BH ∝ M² and M³ ∝ 1 − t/t_evap.
- Convergence in l: the lowest wave carries 99.07% of the photon N and 99.50% of the graviton N. The l = 4 terms are 1.9 × 10⁻¹¹ and 7.8 × 10⁻¹¹, against 3.7 × 10⁻⁵ and 2.8 × 10⁻⁶.
- Divergence of Ṡ^R: for photons, Σ_{l ≤ L} Ṡ^R_l divided by the one-mode thermal flux on the same grid is 2.9775 for L = 1 and 7.9771, 14.9771, ..., 79.9771 for L = 2, ..., 8. From L = 2 on that is (L + 1)² − 1 − 0.0229. The shortfall 0.0229 is Σ(Ṡ_rad − Ṡ^R_rad) in the same units, and it is fixed by l ≤ 2.
- The s-wave scalar, for comparison: from [1]'s one-mode coefficients as recomputed in `islands-in-the-stream-greybody.md` (η = 0.16168, α^T = 0.15317, α^R = 0.91182), N/|Ṡ_BH| = (1 − α^R − η/2)/(η/2) = 0.0907 and Θ = (1 − α^R − η/2)/(1 − α^R + α^T) = 0.0304. The present grid, which lacks the s-wave's ω < 0.004 piece, gives 0.0955 and 0.0319. So the s-wave figure in point 3 of the Claim is known only to about 5%.

```check
import numpy as np
from math import pi
T = 1 / (4 * pi)                                   # units 2M = 1
P1, S1, N1, D1 = 6.7269e-05, 1.26828e-03, 3.7291e-05, 2.15090e-03   # photon, per helicity (script above)
P2, S2, N2, D2 = 7.6732e-06, 1.29995e-04, 2.7758e-06, 2.29195e-04   # graviton, per helicity
near(S1 / (P1 / T), 1.5003, rel=2e-4); near(S2 / (P2 / T), 1.3481, rel=2e-4)      # Page [2]: 1.5003, 1.3481
xi = (S1 + S2) / ((P1 + P2) / T); near(xi, 1.4847, rel=2e-4)                       # Page: 1.4847
near(2 * S1 / 2, 1.2684e-3, rel=2e-4); near(2 * S2 / 2, 1.300e-4, rel=2e-4)        # x 2 helicities / (2M) -> per M
q = xi / (1 + xi); near(q, 0.5975, rel=2e-4); near(1 - q**1.5, 0.5381, rel=2e-4)
near((N1 + N2) / ((P1 + P2) / T), 0.04254, rel=1e-3); near((N1 + N2) / (D1 + D2), 0.01683, rel=1e-3)
assert 0 < (N1 + N2) / (D1 + D2) < 1
# s-wave scalar from [1]'s one-mode coefficients (recomputed values)
eta, aT, aR = 0.16168, 0.15317, 0.91182
near(2 * aT / eta, 1.8947, rel=2e-4)
near((1 - aR - eta / 2) / (eta / 2), 0.0907, rel=2e-3); near((1 - aR - eta / 2) / (1 - aR + aT), 0.0304, rel=3e-3)
# one-mode Gamma = 1: xi = 2 (integrals over x by quadrature on a fine grid)
x = np.linspace(1e-6, 60, 600001); n0 = 1 / np.expm1(x)
s = lambda m: (1 + m) * np.log1p(m) - m * np.log(np.where(m > 0, m, 1))
tr = lambda y: float(np.sum((y[1:] + y[:-1]) * np.diff(x)) / 2)
near(tr(s(n0)), pi**2 / 3, rel=1e-4); near(tr(x * n0), pi**2 / 6, rel=1e-4)
# per-mode positivity of g(Gamma) = s(n) - s((1-Gamma) n) - Gamma x n, and its small-Gamma form
for xx in (0.05, 0.5, 2.0, 10.0):
    n = 1 / np.expm1(xx)
    for G in (1e-3, 0.1, 0.5, 0.9, 1.0):
        assert s(np.array(n)) - s(np.array((1 - G) * n)) - G * xx * n > 0
    G = 1e-3; g = s(np.array(n)) - s(np.array((1 - G) * n)) - G * xx * n
    near(float(g), G**2 * n / (2 * (1 + n)), rel=2e-3)
# reflected-flux growth: partial sums / one-mode flux = (L+1)^2 - 1 - 0.0229
near(2.97753, 3 - 0.0225, rel=2e-5)
for L, v in ((2, 7.97708), (4, 23.97708), (8, 79.97708)):
    near(v, (L + 1)**2 - 1 - 0.0229, rel=2e-5)
```

## What it assumes
- [1]'s hypothesis: the generalized-entropy (island) rule for a four-dimensional Schwarzschild hole with no bath. I assume it here too.
- That [1]'s formulas carry over mode by mode. Each (s, l, m, helicity) mode is treated as an independent copy of [1]'s one-dimensional mode, with its own Γ and the same horizon. [1] says the modes "can be treated separately" but works out only the s-wave. In particular, I sum Eq. noo2's three fluxes and the island-interior entropy over modes without rederiving them for l > 0. That is argued here, not derived in [1].
- That a divergent Ṡ_rad and Ṡ^R_rad may be cut off at the same L before subtracting. The finite combinations do not depend on L once L is past the few lowest waves. But a calculation that regulates the two differently (for example an island-interior entropy with a short-distance cut-off on the horizon) could leave a finite remainder. This is the main untested step.
- Adiabatic evaporation, free massless photons and gravitons only, and intervals long compared with the scrambling time ([1]'s conditions). A non-rotating, uncharged hole.
- The numbers come from my own solver as printed in `target-curve-by-emitted-species.md`. The check block takes them as inputs and does not rerun the ODE. They match six numbers printed by Page.

## What it leaves open
- A derivation of the island rule for this geometry. [1] assumes it, and so does this file.
- The angular modes' contribution to the island-interior entropy S̃(I) and its regularisation. Point 2 shows it diverges with L in the same way as Ṡ^R_rad. That only the difference enters is shown here from [1]'s equations, not from a four-dimensional entanglement calculation.
- Where the quantum extremal surface sits. With a grey-body factor [1] does not know the crossover function Θ. Θ = 0.0168 fixes only that a solution exists. Under the Γ = 1 interpolation Θ = λ/(λ + 1) it would mean λ_a = 0.0171, but [1] says that form does not carry over.
- Whether N. Talwar's 2024 Swansea thesis (found in a search result, not opened) extends [1] beyond the s-wave.

## Sources
1. T. J. Hollowood, S. P. Kumar, A. Legramandi & N. Talwar 2022, "Grey-body Factors, Irreversibility and Multiple Island Saddles", JHEP 03 (2022) 110, arXiv:2111.02248. Sec. 1 (Eqs. rry, hrr); Sec. 2 (the mode-by-mode and s-wave sentences, Eq. fre); Sec. 4.1 "Proving extremality" (the λ_a, μ_a equations, Eqs. cuy, puy, noo2); Sec. 5.1 (Eq. nur). **Opened** (arXiv TeX).
2. D. N. Page 2013, "Time Dependence of Hawking Radiation Entropy", JCAP 09 (2013) 028, arXiv:1301.4995, introduction. **Not opened this run**; values as quoted in `target-curve-by-emitted-species.md`, where it was opened.
3. N. Talwar, PhD thesis, Swansea University (2024), chapter "Islands, irreversibility, and greybody factors". **Not opened** (seen in a search result only).
