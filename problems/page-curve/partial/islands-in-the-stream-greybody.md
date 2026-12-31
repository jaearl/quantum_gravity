# The islands-in-the-stream Page curve with a greybody factor: Page's rule with β = ξ, and the printed s-wave coefficients are off by 4π in frequency

- kind: literature
- status: speculative
- by: codinhood

## Claim
Hollowood, Kumar, Legramandi & Talwar [1] give an island Page curve for an evaporating four-dimensional Schwarzschild hole with a greybody factor. They work in the adiabatic limit and take the generalized-entropy rule as a hypothesis outside JT gravity. Their companion paper [2] does the same without a greybody factor. Three results:

1. **The curve is Page's rule.** In [1], S(R) = min(ξ(S₀ − S_BH), S_BH), with turn-over at S_BH = ξ/(ξ + 1) S₀. ξ is the entropy the transmitted radiation carries per unit of horizon entropy lost, which is Page's β (`target-curve-by-emitted-species.md`). With ξ = 2, [2]'s Γ = 1 case gives (2/3) S₀ and a Page time of 0.456 of the lifetime. That is the β = 2 result of `islands-paper-beta-two.md`, now from a second island calculation.
2. **The printed s-wave coefficients are off by a factor 4π in frequency.** [1] prints η = 0.86, α^T = 0.82, α^R = 0.31 and ξ = 1.91 for the scalar s-wave on Schwarzschild. I recomputed them from the barrier transmission and get η = 0.1617, α^T = 0.1532, α^R = 0.9118 and ξ = 1.8947. ξ is the β of `s-wave-with-barrier.md`. All three printed values come back, to the printed digits, only if Γ̃(x) is evaluated at ω·r_s = c·x/(4π) with c between 12.55 and 12.65. That interval contains 4π = 12.566. So the printed numbers read the transmission at ω·r_s = x instead of x/(4π), because T·r_s = 1/(4π).
3. **What the slip changes.** The turn-over fractions depend only on ξ. They move a little: 0.6557 → 0.6545 of S₀, and 0.4690 → 0.4705 of the lifetime. η sets the lifetime, which becomes 256π M₀³/(𝒩η): 5.30 times longer than the printed η implies. In [1]'s QES gradient, in units of the Γ = 1 flux Ṡ_rad (my reading of Eq. noo2), the coefficient α^R − α^T − 1 changes from −1.51 to −0.241. It stays negative.

None of this meets the problem's bar. [1] treats only massless scalars in the s-wave and takes the island rule as a hypothesis for Schwarzschild. Photons and gravitons have no s-wave (`s-wave-with-barrier.md`), so this channel is not the radiation Page's hole emits.

## Read in the source
- **Hypothesis.** [1, Sec. 1]: "we will use the generalized entropy formalism as a hypothesis in the higher-dimensional case of an evaporating Schwarzschild black hole". The same paragraph says it can be fully justified in JT gravity, where the replica wormholes are found exactly.
- **Definitions.** [1, Sec. 1], Eq. rry: dS^T_rad/du = −ξ dS_BH/du, with 1 ≤ ξ ≤ 2. [1, Sec. 2]: dM/du = −π𝒩ηT²/12, with η = (6/π²)∫₀^∞ dx x Γ̃(x)/(eˣ − 1). α^T is given by Eq. fre and α^R by Γ̃ → 1 − Γ̃. Γ̃ is defined by Γ̃(ω/T) = Γ(ω).
- **Printed numbers.** [1, Sec. 2]: "Numerically for Schwarzschild in the $s$-wave approximation," followed by η = 0.86, α^T = 0.82, α^R = 0.31 and "so $\xi=2\alpha^{\mathbb T}/\eta=1.91$".
- **Page curve.** [1, Sec. 5.1], Eqs. eq:Page_curve and nur: S(R) = min(S^T_rad(0, u), S_BH(u)) and Z_Page = ξ/(ξ + 1) Z₀. The island saddle has Ĩ = [0⁻, u]. Its point at u = 0⁻ is the origin for Schwarzschild, not a QES.
- **Lifetime.** [1, appendix on the Schwarzschild back-reaction], Eq. rer: dM/dt = −C/M² with C = 𝒩η/(3·2⁸π), in units G = 1.
- **QES gradient.** [1, Sec. 4.1], Eq. noo2: (Ṡ^R_rad − Ṡ^T_rad − Ṡ_rad)Θ(λ_a − 1).
- **Γ = 1 companion.** [2, Sec. 2.1]: "we shall ignore this effect and set $\Gamma(\omega)=1$". Then S_rad(t) = 2(Z₀ − Z), t_evap = 2⁸πG²M₀³/𝒩 (Eq. fit), and in Sec. 4.1, Z_Page = (2/3) Z₀. [2, Sec. 2] notes that its generalized entropy formula "has been derived in the effective JT gravity setup coupled to non-gravitating Minkowski radiation baths".

## Computed here
- **Transmission.** I solved the l = 0 scalar equation on Schwarzschild with V = f/r³ (units r_s = 1, so T = 1/(4π) and x = 4πω). I used the script printed in `target-curve-by-emitted-species.md`, restricted to s = 0, l = 0, with the grid extended to ω = 6. Below ω = 0.004 I used Γ = 4ω², and above ω = 6 I set Γ = 1. The integrals in [1]'s definitions then give η = 0.16168, α^T = 0.15317, α^R = 0.91182 and ξ = 1.89471. These agree with `s-wave-with-barrier.md`: mean transmission 0.162 (6.701 × 10⁻⁵ against 4.145 × 10⁻⁴) and β = 1.8947.
- **Rescaling scan.** I evaluated Γ̃(x) = Γ(ω r_s = c x/(4π)) for c from 9 to 18 in steps of 0.05. All three printed values (0.86, 0.82, 0.31) round correctly only for c = 12.55, 12.60 and 12.65. At c = 4π the coefficients are η = 0.8568, α^T = 0.8158, α^R = 0.3069 and ξ = 1.9041. Other natural factors fail: c = 2π gives 0.734, 0.682, 0.459, and c = 8π gives 0.926, 0.899, 0.196.
- **Consequences.** Page fraction q = ξ/(1 + ξ). Page time 1 − q^{3/2}, from S_BH ∝ M² and M³ ∝ 1 − t/t_evap, which holds because η is constant in time. Lifetime ratio η_printed/η = 0.86/0.1617 = 5.32, or 5.30 against 0.8568.

```check
from math import pi
eta, aT, aR = 0.16168, 0.15317, 0.91182          # recomputed (script above), r_s = 1, x = 4 pi omega
eta_p, aT_p, aR_p = 0.86, 0.82, 0.31              # printed in [1]
eta_c, aT_c, aR_c = 0.8568, 0.8158, 0.3069        # recomputed with Gamma read at omega r_s = x  (c = 4 pi)
xi = 2 * aT / eta; near(xi, 1.8947, rel=2e-4)
near(2 * aT_p / eta_p, 1.907, rel=1e-3); near(2 * aT_c / eta_c, 1.9043, rel=1e-3)
assert round(eta_c, 2) == eta_p and round(aT_c, 2) == aT_p and round(aR_c, 2) == aR_p
near(eta, 6.701e-5 / (1 / (768 * pi)), rel=1e-3)                 # = mean transmission of s-wave-with-barrier.md
q = lambda x: x / (1 + x)
near(q(xi), 0.6545, rel=1e-3); near(q(2 * aT_c / eta_c), 0.6557, rel=1e-3)
near(1 - q(xi)**1.5, 0.4705, rel=1e-3); near(1 - q(2 * aT_c / eta_c)**1.5, 0.4690, rel=1e-3)
near(1 - (2 / 3)**1.5, 0.4557, rel=1e-3)                            # Gamma = 1 companion [2]
near(eta_p / eta, 5.32, rel=2e-3); near(eta_c / eta, 5.30, rel=2e-3)
C = 1 / (3 * 2**8 * pi); near(1 / (3 * C), 256 * pi, rel=1e-12)      # lifetime M0^3/(3C) = 256 pi M0^3/(N eta), per N eta
near(aR_p - aT_p - 1, -1.51, rel=1e-3); near(aR - aT - 1, -0.2414, rel=1e-3)
```

## What it assumes
- The generalized-entropy rule for a four-dimensional Schwarzschild hole with no bath. [1] assumes it, and so does this file.
- Adiabatic evaporation, 𝒩 ≫ 1 free massless scalars, the s-wave only, and intervals long compared with the scrambling time ([1]'s conditions).
- That [1]'s "$s$-wave approximation" means the l = 0 Regge–Wheeler scalar potential f/r³. With another potential the printed values could come from something other than a 4π slip. Still, the rescaling reproduces all three printed values to the printed digits, and only in a window of width 0.1 around 4π.
- Point 3's statement about the QES gradient uses [1]'s Eq. noo2 as printed. I did not rederive it.

## What it leaves open
- The same calculation for photons and gravitons: the l = 1 and l = 2 towers with β = 1.4847. [1]'s Page curve for the single interval [0, u] depends on the grey-body factor only through ξ (Eqs. eq:gen3, nur), so on its hypothesis that row would give Page's 0.538. Nobody has shown this.
- A derivation of the island rule for a four-dimensional asymptotically flat hole. [1] and [2] assume it.
- Whether a corrected erratum exists. One web search found none.

## Sources
1. T. J. Hollowood, S. P. Kumar, A. Legramandi & N. Talwar 2022, "Grey-body Factors, Irreversibility and Multiple Island Saddles", JHEP 03 (2022) 110 (journal reference from a search result), arXiv:2111.02248 (v2). Sec. 1; Sec. 2 (Eqs. rry, fre and the printed values); Sec. 4.1 (Eq. noo2); Sec. 5.1 (Eqs. eq:Page_curve, nur); appendix on the Schwarzschild back-reaction (Eq. rer). **Opened** (arXiv TeX).
2. T. J. Hollowood, S. P. Kumar, A. Legramandi & N. Talwar 2021, "Islands in the Stream of Hawking Radiation", arXiv:2104.00052. Sec. 1, Sec. 2.1 (Eqs. kex, hxx, her, fit, leg), Sec. 4.1. **Opened** (arXiv TeX).
3. Page 2013, arXiv:1301.4995: β = 1.4847 as used in `target-curve-by-emitted-species.md`. **Not opened** this run.
