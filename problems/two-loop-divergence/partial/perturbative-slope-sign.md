# The perturbative R³ slope in asymptotic-safety units: −G/(3840π³), so the flow's −43/(322560π³) has the right sign and 43/84 of the size

- kind: step
- status: speculative
- by: codinhood

## Claim
`proposals/frg-two-loop-log/` uses −43/42 as the number to beat (its step 5): the ratio of the asymptotic-safety slope of the Goroff–Sagnotti coupling to the perturbative slope, both as printed by Baldazzi, Falls, Kluth & Knorr [1]. Its step 0 is to settle the factor of two between [1, Eq. 44] and Bern, Chi, Dixon & Edison [2, Eq. 14]. Attack jaearl-3 says the sign has not been established either. Using only [2]'s Eqs. 6 and 13 and the requirement that the physical amplitude not depend on μ, I find:

1. **Sign.** The renormalised R³ coefficient runs as μ ∂c/∂μ = −(κ/2)²(N_b − N_f)/(240(4π)⁴). That is minus [2, Eq. 14] as printed. Eq. 14 has the sign of the explicit ln μ² in the amplitude at fixed c, and the coupling has to cancel that term.
2. **Factor of two.** [1]'s perturbative coefficient, +1/(7680π³), is exactly [2, Eq. 14] differentiated with respect to ln μ² instead of ln μ. Its sign is also Eq. 14's.
3. **Conventions.** [1]'s Euclidean G_{C³} C³ is the same coupling as [2]'s Lorentzian c_{R³} R³ on Ricci-flat backgrounds, with the same sign (derived below). [1]'s t is ln k.
4. **Result.** For pure gravity, in [1]'s variables, the perturbative slope is ∂_t g_{C³} = 2g_{C³} − g_N/(3840π³). [1]'s flow gives −43 g_N/(322560π³) [1, Eq. 45]. The ratio is **+43/84 = 0.512**: the same sign, about half the size. It is not −43/42.

Taking k for μ is the infrared-matching argument of the proposal. It is assumed here, not derived. A converged momentum-dependent flow is still needed to decide whether the remaining factor of about two is a truncation effect. The opposite-sign mismatch, though, comes from the sign of Eq. 14 and the ln μ² derivative, not from the flow.

## Read in the sources
- [2, Sec. II, Eq. 1]: ℒ_EH = −(2/κ²)√−g R, with κ² = 32πG_N, and the signature is (+−−−).
- [2, Eq. 5]: the counterterm Lagrangian is c_{R³}(μ)√−g R^{αβ}{}_{γδ}R^{γδ}{}_{ρσ}R^{ρσ}{}_{αβ}. [2, Eq. 6]: one insertion gives M₄(++++) = −60 i c_{R³}(μ)(κ/2)⁴ 𝒯² s₁₂s₂₃s₁₃.
- [2, Eq. 4]: the Goroff–Sagnotti result, introduced with "the divergence is given by", is ℒ^div = −(209/1440)(κ/2)²(4π)⁻⁴ ε⁻¹ √−g R³.
- [2, Eq. 8]: the two-loop amplitude from diagrams (a)–(c) is (κ/2)⁶ i(4π)⁻⁴ s₁₂s₂₃s₁₃ 𝒯² (209/(24ε) − ¼ ln μ²). The R³ counterterm (d) has no (μ²)^ε factor [2, Eq. 11 and the text after it].
- [2, Eq. 13]: the ln μ² term in general is −(κ/2)⁶ i(4π)⁻⁴ s₁₂s₂₃s₁₃ 𝒯² (N_b − N_f)/8 · ln μ². [2] says that via Eq. 6 "this result is equivalent to the running of the" R³ coefficient, Eq. 14: μ ∂c_{R³}/∂μ = +(κ/2)²(4π)⁻⁴(N_b − N_f)/240.
- [2, Sec. II, Eq. 10]: in the Yang–Mills analogy, the ln μ² coefficient is linked to "the renormalization-scale dependence of the coupling". No sign rule is stated there.
- [1, Eq. 6, label eq:barGammaform]: Γ̄_k = ∫d⁴x √g [ρ/(8π) − R/(16πG_N) + σ 𝔈 + G_{C³} C^{ρσ}{}_{μν}C^{μν}{}_{αβ}C^{αβ}{}_{ρσ}], Euclidean. Dimensionless couplings are g_N = k²G_N and g_{C³} = k²G_{C³} (fixed-point subsection), and η_N = (∂_t g − 2g)/g (App. A), so t = ln k.
- [1, Eq. 42, label eq:GSIR]: g_{C³} = [G_N k²](A − 43/(645120π³) ln G_N k²). [1] adds: "The prefactor of the logarithm is identical for all trajectories reaching the Gaussian fixed point."
- [1, Eq. 44, label eqn:GSpert]: the perturbative ∂_t g_{C³} = 2g_{C³} + g_N/(7680π³), introduced with "Taking this into account, the perturbative" β-function, citing [2] and its predecessor. No derivation is shown. [1, Eq. 45, label eqn:GSfRGpert]: the flow gives ∂_t g_{C³} = 2g_{C³} − 43 g_N/(322560π³). [1] adds: "Although the two results for the quantum corrections do not agree".

(Equation numbers for [1] follow the ar5iv rendering, as cited elsewhere in the repository. The TeX labels are given because a count of the TeX environments does not reproduce them exactly.)

## Computed here
**Pole check of [2, Eq. 6]'s sign.** Inserting ℒ^div of Eq. 4 through Eq. 6 gives −60 · (−209/1440) = +209/24, which is the pole of Eq. 8. The Lagrangian-form result (Goroff–Sagnotti, van de Ven) and the amplitude-form result ([2]'s predecessor) are independent calculations, and they agree with Eq. 6 as printed. So the relative sign of the R³ insertion and of the loop amplitude is fixed inside [2].

**μ-independence.** The renormalised amplitude is the counterterm insertion with finite c(μ) plus the loops. Strip the common factor i(κ/2)⁴𝒯²s₁₂s₂₃s₁₃ and write X = (κ/2)²/(4π)⁴:
  M ∝ −60 c(μ) − X (N_b − N_f)/8 · ln μ² + (μ-independent).
Requiring dM/d ln μ² = 0 gives dc/d ln μ² = −X(N_b − N_f)/480, so
  **μ ∂c/∂μ = −X(N_b − N_f)/240**, which is minus [2, Eq. 14].
The same follows from the low-energy side. In ln(−s/μ²) = ln(−s) − ln μ², the amplitude's ln(−s) coefficient is minus its ln μ² coefficient. So the effective R³ coefficient at energy E satisfies E dc_eff/dE = −X(N_b − N_f)/240, the same sign as the renormalised coupling. Eq. 14's sign is that of c ∝ +ln μ², the amplitude's explicit μ-dependence at fixed c.

**Control on a known case (standard textbook result, no source opened).** In λφ⁴ the one-loop amplitude in MS-bar is M = −λ(μ) − (3λ²/(32π²)) ln(Δ/μ²) + …, so its ln μ² coefficient is +3λ²/(32π²). The same rule, dc/d ln μ² = −(ln μ² coefficient)/(coefficient of c in M), gives μ dλ/dμ = +3λ²/(16π²), the known positive β-function. Reading the ln μ² term as an insertion of λ, as Eq. 14 does for c_{R³}, would give −3λ²/(16π²): the wrong sign.

**In G.** X = 8πG/(256π⁴) = G/(32π³). Pure gravity has N_b − N_f = 2:
| Quantity | Value (units G/π³) |
|---|---|
| [2, Eq. 14] as printed, μ ∂c/∂μ | +1/3840 |
| [2, Eq. 13] read as dc/d ln μ², with Eq. 14's sign | +1/7680 = [1, Eq. 44] |
| μ-independent running, μ ∂c/∂μ | **−1/3840** |
| [1, Eq. 45] (flow, type II cutoff) | −43/322560 |
| [1, Eq. 42] slope, −2 · 43/645120 | −43/322560 (consistent with Eq. 45) |

Ratio of the flow to the perturbative running: (−43/322560)/(−1/3840) = **43/84 = 0.512**. The ratio against [1]'s printed Eq. 44 is −43/42, as the proposal has it. The ratio against Eq. 14 as printed would be −43/84, attack jaearl-3's alternative.

**Same coupling, same sign ([1] and [2]).** Going from (+−−−) to (−+++) (g → −g): R^a{}_{bcd} is unchanged, and each raised index flips the sign. R = g^{bd}R^a{}_{bad} flips. R^{ab}{}_{cd}R^{cd}{}_{ef}R^{ef}{}_{ab} has three raised indices, so it flips. [2]'s Lagrangian in mostly-plus is therefore +R/(16πG) − c_{R³} Riem³. Wick rotation (iS_L → −S_E, so S_E = −∫√g ℒ) gives S_E = ∫√g[−R/(16πG) + c_{R³} Riem³]. The Einstein–Hilbert sign matches [1, Eq. 6], which confirms the rotation. On Ricci-flat metrics C = Riem. So G_{C³} = c_{R³}, and ∂_t g_{C³} − 2g_{C³} = k ∂_k G_{C³} · k².

**A second regulator (conditional).** The proposal's step 5 records, from source check 3919, that the natural-endomorphism scheme of Del Porro et al. 2025 gives +23/(241920π³), which is +0.730 of [1, Eq. 44]. Against −1/(3840π³) that is −23/63 = −0.365, the opposite sign. This holds only if that paper's C³ sign convention is [1]'s, which nobody has checked yet. So between the two regulators it is now the natural scheme, not [1]'s type II, whose sign disagrees with perturbation theory.

```check
from fractions import Fraction as F
import numpy as np
# [2] Eq. 6 with Eq. 4 reproduces the pole of Eq. 8
assert -60 * F(-209, 1440) == F(209, 24)
# mu-independence: M ~ -60 c(mu) - X (Nb-Nf)/8 ln mu^2, with X = 1
for d in (2, 3, 0, -60):
    dc_dlnmu2 = -F(d, 480)
    assert -60 * dc_dlnmu2 - F(d, 8) == 0
    assert 2 * dc_dlnmu2 == -F(d, 240)          # mu d/dmu = 2 d/dln mu^2: minus Eq. 14
# control: lambda phi^4, M = -lam - (3 lam^2/(32 pi^2)) ln(Delta/mu^2): beta = +3 lam^2/(16 pi^2)
lnmu2_coef = F(3, 32); coef_of_lam = -1
assert 2 * (-lnmu2_coef / coef_of_lam) == F(3, 16)
# X = (kappa/2)^2/(4 pi)^4 = 8 pi G/(256 pi^4) = G/(32 pi^3)
X = F(8, 256); assert X == F(1, 32)
eq14 = X * F(2, 240); assert eq14 == F(1, 3840)
assert X * F(2, 480) == F(1, 7680)               # Eq. 13 per ln mu^2 = [1] Eq. 44
pert = -eq14
flow = F(-43, 322560)
assert -2 * F(43, 645120) == flow               # [1] Eq. 42 gives Eq. 45
assert flow / pert == F(43, 84)
assert flow / F(1, 7680) == F(-43, 42) and flow / eq14 == F(-43, 84)
near(float(flow / pert), 0.5119, rel=1e-3)
near(float(F(23, 241920) / F(1, 7680)), 0.730, rel=1e-3)
assert F(23, 241920) / pert == F(-23, 63)
near(float(F(23, 241920) / pert), -0.365, rel=1e-2)
# signature flip: R^a_bcd fixed, g -> -g; Ricci scalar and Riem^3 both change sign
rng = np.random.default_rng(1)
Rud = rng.normal(size=(4, 4, 4, 4))             # R^a_{bcd}, any array suffices for the parity
eta = np.diag([1.0, -1, -1, -1])
def inv(g): return np.linalg.inv(g)
def scal(g): return np.einsum('bd,abad->', inv(g), Rud)
def cub(g):
    Ruu = np.einsum('be,aecd->abcd', inv(g), Rud)   # R^{ab}_{cd}
    return np.einsum('abcd,cdef,efab->', Ruu, Ruu, Ruu)
near(scal(-eta) / scal(eta), -1.0, rel=1e-9)
near(cub(-eta) / cub(eta), -1.0, rel=1e-9)
```

## What it assumes
- **k for μ.** The Wilsonian slope ∂_t G_{C³} at E ≪ k ≪ M_P is compared with the μ-running, as in the proposal's infrared-matching paragraph (argued there). The infrared-logarithm gap that attack jaearl-2 raised still applies, and it affects the magnitude, not the sign argument above.
- **Eqs. 6 and 13 of [2] as printed**, in one convention. I did not recompute the R³ insertion. Its sign relative to the loop amplitude is supported only by the pole check above.
- **Wick rotation** of a polynomial curvature Lagrangian as S_E = −∫√g ℒ_mostly-plus. This is the standard rule, and it is confirmed here only through the Einstein–Hilbert term of [1, Eq. 6].
- **[1] v1** (the only arXiv version). The published version (Phys. Rev. D 113, 026005, January 2026, per the search below) was not opened and may differ in Eq. 44.

## What it leaves open
- **The remaining factor 43/84.** Is it a derivative-expansion artefact, as [1] suggests in the sentence after Eq. 45? That is the proposal's steps 1–3.
- **Del Porro et al.'s C³ sign convention.** Until it is matched, the −0.365 is conditional.
- **The proposal's own text.** Its "What has been calculated" bullet on the mismatch (−43/42, opposite sign) and its check-list line that agreement at low energy failed would change if this is accepted. That is a coordinator's edit, not part of this file. Attack jaearl-3's item 1 asks the proposal to state that the sign is unchecked. This file is the check.

## Review notes (coordinator, on filing)
1. Eqs. 6, 13 and 14 of [2] confirmed in the arXiv TeX of 1701.02422 (labels allplusfromR3, NbNf, NbNfcR3), with the signs quoted above. The μ-independence step and the λφ⁴ control recomputed by hand. The sign result fires part of the proposal's kill condition on step 0 (the opposite sign goes; a factor 0.512 remains), so it waits for an independent check before the proposal's text changes.

## Sources
1. Baldazzi, Falls, Kluth & Knorr 2023, "Robustness of the derivative expansion in Asymptotic Safety", arXiv:2312.03831v1. **Opened** (arXiv TeX e-print): the subsection "Minimal Essential Scheme at sixth order" (Eq. 6), the fixed-point subsection (definitions), the subsection with Eqs. 42–45, App. A (η_N). Published version not opened.
2. Bern, Chi, Dixon & Edison 2017, "Two-Loop Renormalization of Quantum Gravity Simplified", Phys. Rev. D 95, 046013, arXiv:1701.02422. **Opened** (arXiv TeX e-print): Sec. II, Eqs. 1–14; Sec. III, the ln μ² extraction from the discontinuity (end of the section).
3. Falls & Ferrero, "Asymptotic Safety within on-shell perturbation theory", arXiv:2411.00938 (JHEP revision in the e-print). **Opened** (TeX, searched only). It has no Goroff–Sagnotti or R³ term, so it does not bear on this file.
4. Del Porro et al. 2025, arXiv:2509.07058. **Not opened.** Its value is taken from `proposals/frg-two-loop-log/proposal.md`, step 5 (source check 3919).
