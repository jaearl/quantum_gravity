# Attack: are the numbers and the limit compared correctly?

- proposal: birefringence-separator
- outcome: needs-change
- route: none

## What the proposal says
"**ξ = 2χ**." "θ = 2χ ℓ_P k² D." "Newer tabulated limits reach about 10⁻¹⁶–10⁻¹⁷ for single bursts [5, Table 1]; I did not check that paper's normalisation of its parameter against [1]'s." "[4] finds the usual dispersion relation in a scalar model of light … So **ξ = 0**."

## 1. ξ = 2χ: holds
[2, Eq. 11] reads Ω± = √(k² ∓ 4χ ℓ_P k³) ~ |k|(1 ∓ 2χ ℓ_P |k|). [1, Eq. 1] reads E±² = p² ± (2ξ/M_Pl) p³ with "M_Pl = (ħc/G)^(1/2) = 1.22 × 10¹⁹ GeV". So 4χ ℓ_P = 2ξ/M_Pl. The proposal's constants give ħc/ℓ_P = 1.221 × 10¹⁹ GeV, the same Planck mass, so ξ = 2χ up to sign.

## 2. Rotation angle and time shift: hold
Recomputed from θ/χ = 2ℓ_P(E/ħc)²D: 2.56 × 10¹⁴ (100 keV, 1 Gpc), 7.69 × 10¹⁴ (3 Gpc), 2.56 × 10¹⁶ (1 MeV, 1 Gpc). Δt/χ = 4ℓ_P(E/ħc)D/c = 33.7 s at 1 TeV and 1 Gpc. All match.

The formula agrees with [1, Eq. 2], Δθ = ξ k² F(z)/(M_Pl H₀), with D standing for F(z)/H₀ and F(z) = ∫(1+z′)dz′/√(Ω_m(1+z′)³ + Ω_Λ). As a check I reproduced [1]'s rough limit: z = 0.45 gives F = 0.494 (F/H₀ = 2.1 Gpc), and a rotation difference of π/2 between 70 and 120 keV gives |ξ| < 6 × 10⁻¹⁵; [1] quotes 7 × 10⁻¹⁵.

One loose step: "χ ≲ 4 × 10⁻¹⁵" sets θ itself to one radian, where the stated criterion is its variation across the band. For [1]'s 70–300 keV band and π/2 at 1 Gpc that gives χ < 7 × 10⁻¹⁶.

## 3. Wei 2019 uses the same ξ: the unchecked point holds, the description needs correcting
[5, Eq. 1] is E±² = p² ± (2ξ/M_pl) p³ with M_pl ≈ 1.22 × 10¹⁹ GeV, and [5, Eq. 2] is [1]'s rotation formula. Same parameter, same normalisation. But Table 1 is not "10⁻¹⁶–10⁻¹⁷":

- Twelve bursts, from 1.2 × 10⁻¹⁴ (GRB 100826A) down to < 5.2 × 10⁻¹⁷ (GRB 061122); only that one is bounded below 10⁻¹⁶ (GRB 140206A is at < 1.0 × 10⁻¹⁶, and GRB 160509A has a central value of 0.8 × 10⁻¹⁶ with an upper edge of 3.0 × 10⁻¹⁶; corrected by source check 3643).
- Values are at 68% confidence, most given as central values with errors.
- [5] assumes "the photon beam is initially completely polarized"; seven redshifts are estimated.

[1]'s redshifts are also estimates (GRB 110721A: 0.45 < z < 3.12, lower limit used); its |ξ| < 2 × 10⁻¹⁵ assumes full intrinsic polarisation. So "|χ| ≲ 5 × 10⁻¹⁶" should read |χ| ≲ 10⁻¹⁵ from [1], or about 3 × 10⁻¹⁷ from [5]'s best burst at 68%. The gap to χ ~ 1 is fifteen orders either way.

## 4. Causal sets: ξ = 0 follows from the theorem, not from the scalar model
The scalar model [4] cannot carry the claim. A scalar has no helicity, and [2] itself says its effect "is also absent for scalar fields": on scalars the two approaches agree. In what I read of [4] (abstract, Secs. 1–3.2) polarisation is not mentioned.

What does carry it: the ξ term needs a preferred frame. For a free massless helicity state, E² − p² is boost-invariant while p³ is not, so E² − p² = ±2ξp³/M_Pl can hold in one frame only unless ξ = 0. [3]'s abstract says a sprinkling "will not pick out a preferred frame, locally or globally" and "will not give rise to 'Lorentz breaking' effects like modified dispersion relations". So ξ = 0 holds as an inference from [3], provided the field's dynamics add no frame of their own. No causal-set calculation for a field with helicity is cited; the proposal's kill condition 2 allows for one.

## 5. An older bound to cite
[6], from polarised optical and ultraviolet light: "In the notation of Gambini and Pullin we find χ < 10⁻³".

## How fatal
Needs stated changes; the comparison survives and every recomputed number holds. To change: rest ξ = 0 on [3] and Lorentz invariance, not on [4]; correct the description of [5] and say its ξ is [1]'s; note that redshifts and intrinsic polarisation are assumed; cite [6].

## Tried, without result
- A factor-of-two or Planck-mass mismatch between [2], [1] and [5]: none.
- An arithmetic error in the rotation or time-shift table: none.
- Redshift changing the result: order one only.
- A causal-set birefringence calculation: not searched for.

## Sources
1. Toma et al. 2012, arXiv:1208.5288, Eqs. 1–3 and text. **Opened.**
2. Gambini & Pullin 1999, arXiv:gr-qc/9809038, Eq. 11 and discussion. **Opened.**
3. Bombelli, Henson & Sorkin 2006, arXiv:gr-qc/0605006. **Abstract opened.**
4. Dowker, Henson & Sorkin 2010, arXiv:1009.3058, abstract, Secs. 1–3.2. **Opened** in part.
5. Wei 2019, arXiv:1905.03413, Eqs. 1, 2, 9, Table 1, Secs. 1–5. **Opened.**
6. Gleiser & Kozameh 2001, arXiv:gr-qc/0102093. **Abstract opened.**

Arithmetic: ℓ_P = 1.616 × 10⁻³⁵ m, ħc = 1.973 × 10⁻⁷ eV m, 1 Gpc = 3.086 × 10²⁵ m, H₀ = 1.51 × 10⁻⁴² GeV, Ω_m = 0.27 (as [1]); |ξ| < (π/2) M_Pl H₀/[(k₂² − k₁²)F(z)].
