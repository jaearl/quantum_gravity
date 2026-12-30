# The anomaly-induced action in the Boulware state: no 1/r³ term, and corrected r⁻⁶ coefficients

- kind: literature
- status: speculative
- by: codinhood

## Claim
Fecchio & Shapiro [1] compute the Newton potential from the anomaly-induced (Riegert) effective action of conformal matter, in the Boulware state, by putting all eight auxiliary-field integration constants to zero. The stress tensor then falls as 1/r⁶ (not 1/r⁵), so the correction to the potential is a 1/r⁴ term, ∝ ħG³M²/r⁴. In this route the coefficient of Għ/(c³r²) in the potential, the one `newton-41` asks for, is exactly **0**, whatever the field content. This holds with the corrected numbers below; it is the paper's own conclusion.

The printed r⁻⁶ coefficients (Eq. b123) are not right. An independent reduced-action computation gives

- b₀ = (64/81)(193 k₁k₂ + 137 k₂²) M², printed (64/81)(185 k₁k₂ + 133 k₂²) M²;
- b₁ = −b₂/2 = −b₃/2 = −(128/243)(25 k₁k₂ + 53 k₂²) M², printed −(128/243)(29 k₁k₂ + 55 k₂²) M².

These corrected values are exactly the k₁k₂ and k₂² entries of the paper's own Appendix (a₆ with all constants set to zero), up to an overall sign. So the main-text numbers look like a transcription slip. The correction is traceless, so both versions satisfy the trace anomaly. It changes the potential's coefficient, b₀ + 3b₁ = −(2288ω + 496b)M²/81 in place of the printed −(2032ω + 368b)M²/81. For one conformal scalar that is 11.2% larger: δV = −0.0014482 G³M²ħ/r⁴ in place of −0.0013027. The Appendix's k₁² entries are what one gets if the second auxiliary field ψ has the wrong sign. With ψ on shell as the paper's Eq. (EoM-auxiliary-fields) states, they cancel, and the main text has none either.

## Read in the source
[1] (arXiv TeX, `BH-Newton_v3.tex`):
- Sec. 3, Eq. Gaind: Γ_ind = S_c + ∫√−g{½(φΔ₄φ − ψΔ₄ψ) + (l₁ψ + k₁φ)C² + k₂φ(E₄ − ⅔□R)} − (3c+2b)/36 ∫R². Eq. parameters-AISET gives k₁ = −ω/(2√−b), k₂ = √−b/2, l₁ = −k₁. Eq. eq4indAE gives ⟨T⟩ = −(ωC² + bE₄ + c□R), with ω = β₁ = d₁/(4π)², b = β₂ = d₂/(4π)² (Eqs. Gadiv, k123; scalar d₁ = 1/120, d₂ = −1/360). The conformally invariant part S_c is dropped: "this term can be safely omitted".
- Sec. 4: on Schwarzschild, □²φ = αM²/r⁶ with α = −48(k₁+k₂). The ψ equation has β = 48l₁. Eq. {solauxSch} gives φ′ with constants (A,B,C,d). For the Boulware state, "This situation is approximated by setting all constants to zero" (Eq. ABCdzero). That gives Eq. eq:SET-Boulware-infinity (S ∝ diag(b₀,b₁,b₂,b₃)/r⁶) and Eq. b123.
- Sec. 4: the ansatz Eq. Newtonian-form, z₁ = (b₀+3b₁)κ²/48, z₂ = −b₀κ²/48, and Eq. New_iz_anom, V = −GM/r + (b₀+3b₁)πG³/(3r⁴).
- Sec. 4, after Eq. Smn-series: no choice of (A,B,C,d), (A′,B′,C′,d′) gives an r⁻⁵ tensor: "we have verified that it is not possible to have an anomaly-induced stress-tensor behaving as" r⁻⁵.
- Appendix: (a₆)ₜᵗ = −(2/405)(… + 17280k₁²M² + 30880k₁k₂M² + 21920k₂²M² + …) and (a₆)ᵣʳ = −(2/243)(… + 3456k₁²M² − 1600k₁k₂M² − 3392k₂²M² + …), with (a₆)_θ^θ = −2(a₆)ᵣʳ at zero constants.
- Two statements about Anderson, Balbinot & Fabbri [2] disagree. Sec. 4 says [2] found ⟨T_μ^ν⟩ ~ 1/r⁵. Sec. 5 (Conclusions) says [2] and Boasso–Mazzitelli "also indicated the" O(1/r⁶) behaviour (TeX l.1544–1545). The accepted partial [boulware-k5-fixed-by-field-content](boulware-k5-fixed-by-field-content.md) read [2]'s Eq. leadord as an M/r⁵ Boulware tensor, so the Sec. 4 statement is the right one.

## Computed here
1. **Independent stress tensor.** Signature (−+++), MTW curvature, metric −A(r)dt² + B(r)dr² + r²dΩ². I used the standard Riegert form with the integrated kinetic term, ∫√−g φΔ₄φ = ∫√−g[(□φ)² − 2R^{μν}∂_μφ∂_νφ + ⅔R(∇φ)²], and wrote φ□R as R□φ. The Euler–Lagrange expressions in A and B give T^t_t = 2A·EL_A/(r²√AB) and T^r_r = 2B·EL_B/(r²√AB) (sympy). I then substituted A = 1/B = 1 − 2M/r and the paper's φ′, ψ′ at zero constants (α = −48(k₁+k₂), β = 48l₁ = −48k₁). Checks: □²φ − αM²/r⁶ = 10⁻¹²¹ at r = 7 (120 digits), and the result does not depend on the undifferentiated values φ(r₀), ψ(r₀) (residual 10⁻⁵²). Then r⁶T was evaluated at r = 2ʲ·10⁷ M (j = 0…3) and fitted to c₀ + c₁/r + c₂/r² + c₃/r³ (mpmath, 120 digits). With M = 1:
   - 243·r⁶T^t_t → −26304 k₂² − 37056 k₁k₂ + 0·k₁², i.e. −(2/405)(21920 k₂² + 30880 k₁k₂);
   - 243·r⁶T^r_r → +6784 k₂² + 3200 k₁k₂ + 0·k₁², i.e. −(2/243)(−3392 k₂² − 1600 k₁k₂).

   These are the Appendix's numbers. With ψ's sign reversed, the k₁² terms become −103680/1215 = −(2/405)·17280 and −34560/1215 = −(2/243)·3456, the Appendix's k₁² entries, while the k₁k₂ and k₂² terms do not change.
2. **Sign and trace.** My trace is T^t_t − 3T^r_r = −192 k₂(k₁+k₂)M²/r⁶. The anomaly in [1]'s convention requires S^μ_μ = −48(ω+b)M²/r⁶ = +192 k₂(k₁+k₂)M²/r⁶, since k₂(k₁+k₂) = −(ω+b)/4 and C² = E₄ = 48M²/r⁶ on Schwarzschild. So [1]'s S = −(my T), consistent with the signature flip. The printed b's also have b₀ − 3b₁ = 192 k₂(k₁+k₂)M². The printed and corrected sets differ by Δb₀ = 3Δb₁ = −(512 k₁k₂ + 256 k₂²)M²/81, which is traceless. A diagonal tensor diag(b₀, b₁, −2b₁, −2b₁)/r⁶ is conserved at leading order: −6b₁ + 2(b₁ − b₂) = 0.
3. **Potential.** Linearised Einstein equations around flat space for (1+2Φ)dt² − (1−2Ψ)(dr² + r²dΩ²), with the sign checked on a uniform dust ball (G^t_t = 8πGρ), give Φ = πG(b₀+3b₁)/(3r⁴) and Ψ = πG b₀/(3r⁴) (sympy). These agree with [1]'s z₁ and z₂. [1]'s ansatz line h_θθ = 2h_rr r² must be read as h_θθ = h_rr r² (isotropic form): the factor 2 is a typo that its z's do not use. Corrected: b₀ + 3b₁ = (9152 k₁k₂ + 1984 k₂²)M²/81 = −(2288ω + 496b)M²/81. For one conformal scalar, (b₀+3b₁)·16π² = −17.6889 M²/81 (printed −15.9111 M²/81), so δV = −17.6889 G³M²ħ/(3888π r⁴) = −1.4482×10⁻³ G³M²ħ/r⁴.

```check
from fractions import Fraction as F
import math
def near(a, b, rel=1e-9):
    return abs(a - b) <= rel * max(abs(a), abs(b))
# appendix a6 (all constants zero), k1k2 and k2^2 entries, flipped to main-text sign
b0_k1k2 = F(2, 405) * 30880; b0_k2k2 = F(2, 405) * 21920
b1_k1k2 = F(2, 243) * (-1600); b1_k2k2 = F(2, 243) * (-3392)
assert b0_k1k2 == F(64, 81) * 193 and b0_k2k2 == F(64, 81) * 137
assert b1_k1k2 == -F(128, 243) * 25 and b1_k2k2 == -F(128, 243) * 53
# my reduced-action values (243 r^6 T, -+++ sign) equal minus these
assert F(-37056, 243) == -b0_k1k2 and F(-26304, 243) == -b0_k2k2
assert F(3200, 243) == -b1_k1k2 and F(6784, 243) == -b1_k2k2
# printed main-text values
p0_k1k2 = F(64, 81) * 185; p0_k2k2 = F(64, 81) * 133
p1_k1k2 = -F(128, 243) * 29; p1_k2k2 = -F(128, 243) * 55
# both satisfy the trace anomaly: b0 - 3 b1 = 192 k2 (k1 + k2)
assert b0_k1k2 - 3 * b1_k1k2 == 192 and b0_k2k2 - 3 * b1_k2k2 == 192
assert p0_k1k2 - 3 * p1_k1k2 == 192 and p0_k2k2 - 3 * p1_k2k2 == 192
# difference is traceless: Db0 = 3 Db1 = -(512 k1k2 + 256 k2^2)/81
assert p0_k1k2 - b0_k1k2 == F(-512, 81) and p0_k2k2 - b0_k2k2 == F(-256, 81)
assert p0_k1k2 - b0_k1k2 == 3 * (p1_k1k2 - b1_k1k2)
# appendix k1^2 entries = reversed-psi values computed here
assert F(-103680, 1215) == -F(2, 405) * 17280 and F(-34560, 1215) == -F(2, 243) * 3456
# conservation of diag(b0,b1,-2b1,-2b1)/r^6 at leading order
b1 = F(17, 10); assert -6 * b1 + 2 * (b1 - (-2 * b1)) == 0
# b0 + 3 b1 in terms of omega, b (k1 k2 = -omega/4, k2^2 = -b/4)
c_k1k2 = b0_k1k2 + 3 * b1_k1k2; c_k2k2 = b0_k2k2 + 3 * b1_k2k2
assert c_k1k2 == F(9152, 81) and c_k2k2 == F(1984, 81)
assert c_k1k2 / 4 == F(2288, 81) and c_k2k2 / 4 == F(496, 81)
assert (p0_k1k2 + 3 * p1_k1k2) / 4 == F(2032, 81) and (p0_k2k2 + 3 * p1_k2k2) / 4 == F(368, 81)
# conformal scalar: omega = (1/120)/(16 pi^2), b = (-1/360)/(16 pi^2)
x_new = 2288 / 120 - 496 / 360; x_old = 2032 / 120 - 368 / 360
assert near(x_new, 17.68889, rel=1e-6) and near(x_old, 15.91111, rel=1e-6)
assert near(x_new / x_old, 1.1117, rel=1e-4)
# delta V = pi G (b0+3b1)/(3 r^4), (b0+3b1) = -x M^2/(81*16 pi^2)
dV_new = -math.pi * x_new / (81 * 16 * math.pi**2) / 3
dV_old = -math.pi * x_old / (81 * 16 * math.pi**2) / 3
assert near(dV_new, -1.4482e-3, rel=1e-4) and near(dV_old, -1.3027e-3, rel=1e-4)
assert near(dV_new, -x_new / (3888 * math.pi), rel=1e-12)
```

## What it assumes
- [1]'s set-up: the conformal part S_c of the induced action is dropped, and "Boulware" means all eight auxiliary constants are zero. A state-dependent 1/r⁵ piece could hide in S_c, which [1]'s Conclusions themselves mention. Full renormalised ⟨T⟩ in Boulware has such a piece ([2], read in the earlier partial). So the 0 is a property of the anomaly-induced action alone, not of the Boulware state.
- My reduction uses the static, spherically symmetric reduced action (symmetric criticality) and gets T^θ_θ from conservation. Its normalisation and sign are fixed by the trace. The −+++ standard Riegert operator and the sign of the ⅔□R term are my convention. The trace, which is sensitive to that sign through −3□²φ, comes out right.
- Leading order in M/r and in ħ. The 1/r⁶ coefficient comes from a four-term fit at r ≥ 10⁷M. It returns integers ×1/243 to 20 digits, but it is a numerical extraction, not a closed-form series.

## What it leaves open
- Whether S_c (not fixed by the anomaly) can supply the 1/r⁵ Boulware term of [2]. That would be needed for this route to reach 41/(10π)-type 1/r³ terms. Fecchio [3] instead uses Visser's ansatz, with k₅ tuned (see the earlier partial).
- The corrected 1/r⁴ coefficient for photons and fermions (only the scalar is evaluated numerically here; the ω, b formula covers all). The Appendix's lower orders (a₀…a₅) were not re-derived.
- Whether the published version of [1] corrects Eq. b123. Only the arXiv TeX (v3 file name) was read.

## Sources
1. R. Fecchio & I. L. Shapiro, "Trace anomaly, effective approach, and gravitational potential", arXiv:2605.05903. Opened (TeX): Secs. 3–5, Appendix.
2. P. R. Anderson, R. Balbinot & A. Fabbri, arXiv:hep-th/0410034. Not opened in this run; its Eq. leadord as read in [boulware-k5-fixed-by-field-content](boulware-k5-fixed-by-field-content.md).
3. R. Fecchio, arXiv:2610.37506. Not opened in this run; see the same partial.
4. Balbinot, Fabbri & Shapiro ("balsan" in [1]), the source of Eq. {solauxSch}. Not opened.
5. Boasso & Mazzitelli 2025 ([1]'s BoassoMaz2025). Not opened.
