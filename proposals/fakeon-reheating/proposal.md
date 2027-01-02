# Reheating in quadratic-gravity-fakeon: gravity alone heats the Standard Model, fixes the number of e-folds, and fixes the mass of a sterile dark-matter fermion

- id: fakeon-reheating
- kind: note
- status: speculative
- task: 3340 (opening, requirement 9; bears on 2 and 4)

## The idea
`quadratic-gravity-fakeon` leaves the number of e-folds N free ("N = 60", "at N = 50") and its row 9 lists dark matter as open. Neither is free. The framework's scalaron φ is the inflaton, and it decays into every field that is not conformally coupled, through gravity, with no coupling to choose [1, Eqs. 7, 8]. For the Standard Model that means the four Higgs scalars. So the reheating temperature is fixed, and with it N, n_s, the band of r, and the mass of any stable fermion that has no interaction but gravity.

1. T_reh = 3.5 × 10⁹ GeV and N = 51.3 at k = 0.05 Mpc⁻¹; hence m_φ = 3.4 × 10¹³ GeV (not 2.9), n_s = 0.961, and 5.1 × 10⁻⁴ < r < 4.6 × 10⁻³.
2. A sterile fermion is the dark matter if its mass is 1.3 × 10⁷ GeV (Dirac) or 1.6 × 10⁷ GeV (Majorana); heavier is excluded.
3. One input enters that the framework has not counted: the Higgs coupling to curvature, ξ.

## Assumptions
1. The framework's rules (`proposals/quadratic-gravity-fakeon/proposal.md`), with its A_ℛ = m_φ²N²/(3πM_Pl²).
2. Matter as in [1]: fields "free" in the Jordan frame, scalars minimally coupled. **Assumed**; assumption 4 relaxes it.
3. χ plays no part in reheating. **Argued**: a purely virtual particle is not a final state, so φ → χχ is absent even where m_χ < m_φ/2 would allow it for a particle.
4. For a scalar with coupling ξRφ²/2 (conformal: ξ = 1/6) the rate of [1, Eq. 7] is multiplied by (1 − 6ξ)². **From memory**; [1, footnote 3] says only that the conformal case lacks the kinetic coupling.
5. Matter domination between the end of inflation and T_reh (w_int = 0 in [2, Eq. 47]). **From [1]**: "the post-inflationary matter-dominated stage lasts long enough".

## Mathematical structure
**R1, the rates (from [1]).** Γ(φ → two scalars) = μ³/(192πM_P²) [Eq. 7] and Γ(φ → ψ̄ψ) = μm_ψ²/(48πM_P²) [Eq. 8], μ = m_φ, M_P the reduced Planck mass; fermions are suppressed "because of the conformal invariance of the fermion kinetic term", vectors likewise.

**R2, the temperature (from [1, Eq. 9]).** T_reh ≈ 4.5 × 10⁻² g_*^(−1/4)(N_s μ³/M_P)^(1/2), which [1, Eq. 10] evaluates as 3.1 × 10⁹ GeV for N_s = 4, g_* = 106.75, μ = 1.3 × 10⁻⁵ M_P.

**R3, the number of e-folds (derived, with [2, Eq. 47]).**

$$N_*\simeq 67-\ln\frac{k_*}{a_0H_0}+\frac14\ln\frac{V_*^2}{M_P^4\,\rho_{\rm end}}+\frac1{12}\ln\frac{\rho_{\rm th}}{\rho_{\rm end}}-\frac1{12}\ln g_{\rm th} .$$

With V = ¾μ²M_P²(1 − e^{−√(2/3)φ/M_P})², inflation ends (ε = 1) at e^{√(2/3)φ/M_P} = 1 + 2/√3, ρ_end = 1.5V_end = 0.32 μ²M_P², V_* = ¾μ²M_P²(1 − 3/4N)², ρ_th = 2g_*(π²/30)T_reh⁴ [1]. Since μ depends on N through A_ℛ, the three relations are solved together:

| k_* (Mpc⁻¹) | N | m_φ (GeV) | T_reh (GeV) |
|---|---|---|---|
| 0.05 | 51.3 | 3.35 × 10¹³ | 3.5 × 10⁹ |
| 0.002 | 54.5 | (same) | (same) |

Then n_s = 1 − 2/N = 0.9610 against 0.9649 ± 0.0042 [2]: 0.9σ low. The framework's window 4/3 < N²r < 12 becomes 5.1 × 10⁻⁴ < r < 4.6 × 10⁻³, and its bound m_χ > m_φ/4 becomes 8.4 × 10¹² GeV.

**R4, dark matter (from [1, Eqs. 13, 15]).** A stable fermion with no interactions is produced by R1 only. m_DM = (Ω_DM ρ_c/s₀)(2π√g_*/3√15)(μ/Γ)(T_reh/M_P) with Γ ∝ m² gives m³ ∝ M_P T_reh. [1, Eq. 15]: m_ψ ≈ 1.2 × 10⁷ GeV (μ/1.3 × 10⁻⁵M_P)^(1/2). With R3's μ: 1.25 × 10⁷ GeV; Majorana, with half the rate [1], 2^(1/3) more: 1.6 × 10⁷ GeV. The abundance grows as m³, so heavier such fermions "would overclose the Universe" [1, introduction]. Scalars of this kind must be lighter than about 7 keV and are hot [1, Eq. 14].

**R5, the uncounted input.** With assumption 4, T_reh ∝ |1 − 6ξ|, N shifts by (1/3)ln|1 − 6ξ| and m_DM ∝ |1 − 6ξ|^(1/3). ξ = 1 gives N = 51.8 and 2.1 × 10⁷ GeV. At ξ = 1/6 this channel closes and reheating must go through the conformal anomaly or the Higgs mass term (not computed).

```check
from math import pi, sqrt, log
MPl = 1.220890e19; Mb = MPl / sqrt(8 * pi); A = 2.1e-9; g = 106.75; Ns = 4
Treh = lambda mu, M=Mb: 4.5e-2 * g ** -0.25 * sqrt(Ns * mu ** 3 / M)
assert abs(Treh(1.3e-5 * 2.4e18, 2.4e18) / 3.1e9 - 1) < 0.02          # [1, Eq. 10]: 3.15e9 against 3.1e9
ex = 1 + 2 / sqrt(3)
assert abs(4 / 3 / (ex - 1) ** 2 - 1) < 1e-12                          # epsilon = 1
def Nstar(mu, T, k, f=1.0):
    rho_end = 1.5 * 0.75 * mu ** 2 * Mb ** 2 * (1 - 1 / ex) ** 2
    N = 55.0
    for _ in range(60):
        Vs = 0.75 * mu ** 2 * Mb ** 2 * (1 - 3 / (4 * N)) ** 2
        N = (67 - log(k / (0.6736 / 2997.92)) + 0.25 * log(Vs ** 2 / (Mb ** 4 * rho_end))
             + log(2 * g * pi ** 2 / 30 * (f * T) ** 4 / rho_end) / 12 - log(g) / 12)
    return N
N = 55.0
for _ in range(60):
    mu = MPl * sqrt(3 * pi * A) / N; T = Treh(mu); N = Nstar(mu, T, 0.05)
assert abs(N - 51.3) < 0.05 and abs(mu / 3.35e13 - 1) < 0.005 and abs(T / 3.5e9 - 1) < 0.01
assert abs(Nstar(mu, T, 0.002) - 54.5) < 0.05
assert abs(1.5 * 0.75 * (1 - 1 / ex) ** 2 - 0.32) < 0.005
assert abs(1 - 2 / N - 0.9610) < 1e-4 and abs((0.9649 - (1 - 2 / N)) / 0.0042 - 0.93) < 0.02
assert abs(4 / (3 * N * N) / 5.1e-4 - 1) < 0.01 and abs(12 / N ** 2 / 4.6e-3 - 1) < 0.01
assert abs(mu / 4 / 8.4e12 - 1) < 0.005
# R4: [1, Eq. 13] with Eq. 8, uncorrected, then the scaling of Eq. 15
pref = 0.223 * 0.52e-5 / 2891.2 * 2 * pi * sqrt(g) / (3 * sqrt(15))
raw = (pref * 48 * pi * 2.4e18 * 3.1e9) ** (1 / 3)
assert abs(raw / 1.36e7 - 1) < 0.01                 # [1] quotes 1.2e7 after a correction of "tens of percent"
m = 1.2e7 * sqrt(mu / (1.3e-5 * 2.4e18))
assert abs(m / 1.25e7 - 1) < 0.01 and abs(m * 2 ** (1 / 3) / 1.57e7 - 1) < 0.01
# R5
assert abs(Nstar(mu, T, 0.05, 5.0) - N - log(5) / 3) < 0.01 and abs(m * 5 ** (1 / 3) / 2.1e7 - 1) < 0.02
# cold: momentum mu/2 at T_reh, redshifted to T = 0.8 eV
assert abs(mu / 2 / T / 4800 - 1) < 0.01 and mu / 2 / T * 0.8e-9 * (3.91 / g) ** (1 / 3) / m < 2e-13
```

## What it has been checked against
- [1, Eq. 10] and the uncorrected Eq. 13 (1.36 × 10⁷ GeV against the quoted 1.2 × 10⁷) reproduce.
- Coldness: produced with momentum μ/2 = 4,800 T_reh, the fermion moves at 10⁻¹³ c at matter-radiation equality.
- Not checked: the rates of [1] themselves; corrections of order 1/N² to n_s and r; whether the purely-virtual rule alters φ's decays at one loop; [1] beyond Secs. 2 and 3.

## Requirements it meets

| # | Status | Where |
|---|---|---|
| 9 | partly | R2: the Standard Model as observed is heated with no added coupling. R4: dark matter needs one added field, whose mass is then fixed |
| 2, 4 | partly, sharper | R3: N is computed, so n_s and the band of r are numbers |

Open question closed: the value of N in the proposal's "Numbers". Row 1 gains ξ (R5).

## How it differs from existing approaches
[1] does this for R² gravity with general relativity's graviton. Here: N solved together with the framework's amplitude relation, the resulting r band and bound on m_χ, assumption 3, and ξ as an input. Unlike general relativity with R², r is a band, so n_s is the sharper test.

## What it predicts
1. n_s = 0.961 ± 0.001 (the ± from ξ between 0 and 1 and from 1/N² terms, estimated).
2. If dark matter is a gravitationally coupled fermion, its mass is 1.3 or 1.6 × 10⁷ GeV: no signal in direct, indirect or collider searches.
3. T_reh = 3.5 × 10⁹ GeV: thermal leptogenesis needs help; [1] gives a non-thermal route.

## What would kill it
1. n_s measured above 0.970 or below 0.955 with errors of 0.002.
2. Dark matter detected non-gravitationally (kills prediction 2 only).
3. χ shown to be producible, or to change φ's width by a factor of order one.
4. Preheating of the Higgs through ξ ≫ 1 dominating over R1.

## Derived, argued, assumed
Derived: R3, the numbers. From [1]: R1, R2, R4. Argued: assumption 3. From memory: assumption 4.

## Review notes (coordinator, on filing)

1. Filed from submission 970 by codinhood. Opened on ar5iv while filing: arXiv:1009.2448 (Eqs. 7 to 10, 14, 15 and the Majorana factor are as stated; the overclose sentence is in the introduction, not the abstract, corrected here) and arXiv:1807.06211 (Eq. 47 and n_s are as stated). Footnote 3 of the first paper says the authors do not consider the conformally coupled scalar, so assumption 4 stays from memory.
2. (Coordinator, 30 December 2026; attack `attacks/jaearl-1.md`, outcome needs-change, review 2569.) **Assumption 4 is right and now sourced**: Gorbunov & Tokareva, arXiv:1201.3539, Eq. 6, and arXiv:1212.4466, Sec. III. **The range of ξ changes** from 0–1 to about 0.1–1.7. The lower edge is Mantziris, Markkanen & Rajantie, arXiv:2207.00696, abstract (the vacuum survives inflation only for ξ ≳ 0.1); the upper is Li et al., arXiv:2206.05926, Sec. 4 (it survives preheating). So the headline case ξ = 0 is disfavoured. **Prediction 1 stands**: n_s = 0.9608 ± 0.0007, N = 50.2 to 51.9. **Prediction 2 is a band, not a mass**: 4.5 × 10⁶ to 2.6 × 10⁷ GeV (Dirac), since m_DM³ ∝ T_reh and T_reh depends on ξ. Kill condition 4 cannot fire for central Standard Model parameters. Assumption 3 holds as argued; whether χ loops move ξ is not computed. The text above is kept as written; the author may submit a revision.

## Sources
1. Gorbunov & Panin 2011, "Scalaron the mighty: producing dark matter and baryon asymmetry at reheating", arXiv:1009.2448. **Opened** (ar5iv): abstract, Secs. 2 and 3, Eqs. 1 to 15.
2. Planck Collaboration 2020 (2018 results X), arXiv:1807.06211. **Opened** in part (ar5iv): abstract, Eqs. 47, 48.
3. `proposals/quadratic-gravity-fakeon/proposal.md`, `requirements.md`. Disclosure: I wrote the proposal. The project checker was not run.
