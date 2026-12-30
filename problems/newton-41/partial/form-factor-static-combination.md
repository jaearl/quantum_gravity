# The 1/r³ term from curvature-squared form factors: Glaviano's cancellation does not survive the standard spin-0 sector

- kind: step
- status: speculative
- by: codinhood

## Claim
For any effective action Γ = ∫√g [−R/(16πG) + R f_R(−□) R + R_μν f_Ric(−□) R^μν] (Euclidean, the convention of both [1] and [2]), the static potential between conserved point sources depends on the form factors only through f_R + f_Ric. With f_i ⊃ b_i ln q², the 1/r³ term is

V = −(G m₁m₂/r) [1 + 64π (b_R + b_Ric) G/r² + …].

This reproduces Satz, Codello & Mazzitelli's 43/(30π) [2] from their k = 0 coefficients. Applied to Glaviano's asymptotically safe form factors [1], whose leading logarithms are b_R = −7/(384π²) and b_Ric = −7/(192π²), it gives **−7/(2π) ≈ −1.11**, not 0. The cancellation that [1] reports for the "would-be leading $1/r^3$ term" comes from its spin-0 propagator and its weights in G₀₀₀₀. These differ from the standard ones: they give the wrong Stelle potential for constant form factors, and they let a pure Weyl² term change the spin-0 sector. Applied to [2]'s own coefficients, [1]'s formula gives 1/(3π) instead of 43/(30π).

## Read in the sources
- [1], Eq. TE: the action above, with f_k^(R) and f_k^(Ricc). Eq. coeffIRk0expIR (mixed scheme) gives the k = 0 infrared expansion f = Σ [a_n + b_n ln(23w/12π)] wⁿ, w = q²/m_p², with b₀^(R) = −7/(384π²) and b₀^(Ricc) = −7/(192π²). The text says "The leading behavior is logarithmic, as inherited from the EFT regime".
- [1], Eq. propTTSS: G_TT = 1/(q²/(16πG) + q⁴ f^(Ricc)) and G_SS = 1/(q²/(16πG) + (2(d−1)/(2−d) f^(R) + 1/(2−d) f^(Ricc)) q⁴). At d = 4 the G_SS bracket is −3f_R − f_Ric/2. Eq. IRcoeffeucprop gives a₁₁^TT = 7/(12π) and a₁₁^SS = −7/(6π). Eq. G0000 gives G₀₀₀₀ = (2/3) G_TT + (1/3) G_SS, and Eq. fourtrans gives V = −(m/4)∫ e^{−iq·r} G₀₀₀₀. The text after Eq. newpotIRexp says the 1/r³ term "vanishes due to cancellations among the logarithmic contributions in the IR expansion of $G_{0000}(q^2)$". The same paragraph as Eq. G0000 requires $c_{\mathrm{R}}< -c_{\mathrm{Ricc}}/6$ for the shifted form factors to have no extra poles.
- [2], Eq. 2.51: the same action, written as RF_{1,k}R + R_μν F_{2,k} R^μν, with the same sign of the Einstein–Hilbert term. Eq. 21 gives the k → 0 limit (1/32π²)[(1/60) R ln(−□/k₀²) R + (7/10) R_μν ln(−□/k₀²) R^μν]. The text calls these "the part of standard one-loop quantum gravity effective action that arises solely from graviton and ghosts vacuum polarization". Eq. h00nonloc: h^q₀₀ = −256π²G₀²[F₁ + F₂](−∇²)ρ, so the potential depends only on F₁ + F₂. Eq. dono gives φ = −(MG₀/r)[1 + 43G₀/(30πr²)].

## Computed here
1. **Full inversion.** I wrote the Euclidean quadratic action for h_μν on flat space: the Fierz–Pauli form of −√g R/(16πG), plus α R⁽¹⁾² + β R⁽¹⁾_μν R⁽¹⁾μν, plus a gauge-fixing term with parameter ξ. I inverted it as a 10 × 10 matrix at spatial momentum q and contracted the inverse with T_μν = δ⁰_μ δ⁰_ν. Relative to α = β = 0, the static kernel is, to 10 digits and independent of ξ,

   K(q²) = (4/3)/(1 + 16πG β q²) − (1/3)/(1 − 16πG (6α + 2β) q²).

   Since the inversion is algebraic at fixed q, this holds for momentum-dependent α = f_R(q²) and β = f_Ric(q²) as well. To first order in the form factors, K = 1 − 32πG (f_R + f_Ric) q².
2. **The spin-0 kernel.** I also checked directly that the conformal mode g = e^{2σ}δ gives −√g R/(16πG) → −6q²σ²/(16πG), R² → 36q⁴σ² and R_μν² → 12q⁴σ². The spin-0 kernel is therefore ∝ q²/(16πG) − (6α + 2β) q⁴. [1]'s G_SS has q²/(16πG) − (3α + β/2) q⁴ instead.
   - **Weyl² test.** The linearised Weyl tensor vanishes on a conformal mode, so a pure Weyl² term (α = −2γ/3, β = 2γ) must leave spin 0 unchanged. With 6α + 2β = 0 it does. In [1]'s bracket, 3α + β/2 = −γ, so it does not.
   - **Stelle test.** With constant α, β (Euclidean poles absent), K gives V = −(Gm₁m₂/r)[1 − (4/3)e^{−m₂r} + (1/3)e^{−m₀r}], with m₂⁻² = 16πGβ and m₀⁻² = −32πG(3α + β). These are the weights in `proposals/quadratic-gravity-fakeon/scorecard/inverse-square-short-range.md`. [1]'s Eqs. propTTSS and G0000 give −(2/3)e^{−m₂r} and −(1/3)e^{−m_s r}, with m_s⁻² = −16πG(3α + β/2).
3. **The logarithmic term.** For f_i ⊃ b_i ln q², the correction is −32πG(b_R + b_Ric) q² ln q². The Fourier transform ∫d³q/(2π)³ e^{iq·r} ln q² = −1/(2πr³) then gives the bracket term +64π(b_R + b_Ric) G/r². This is the same as [2]'s Eq. h00nonloc: φ_q(q) = −4πGM · (−32πG(F₁ + F₂)) = 128π²G²(F₁ + F₂)M.
   - [2]: b_R + b_Ric = (1/60 + 7/10)/(32π²) = 43/(1920π²), which gives **43/(30π)**, [2]'s Eq. dono. The 43 is 1 + 42, from the ratio 1/60 : 7/10 in [2]'s Eq. 21.
   - [1]: b_R + b_Ric = −7/(384π²) − 14/(384π²) = −7/(128π²), which gives **−7/(2π) = −1.114**. That is −105/43 = −2.44 times the one-loop vacuum-polarisation value, −0.85 times the full 41/(10π), and of the opposite sign.
4. **Why [1] gets zero.** In [1]'s conventions a₁₁^TT = −16π b_Ric = 7/(12π) and a₁₁^SS = 8π(6b_R + b_Ric) = −7/(6π), both reproduced from b₀. Then (2/3)a₁₁^TT + (1/3)a₁₁^SS = −8π b_Ric + 16π b_R vanishes exactly when b_R = b_Ric/2, which is [1]'s ratio. The standard combination is (4/3)a₁₁^TT − (1/3)·16π(6b_R + 2b_Ric) = −32π(b_R + b_Ric), and it vanishes only when b_R = −b_Ric. [1]'s formula applied to [2]'s coefficients gives 16π b_Ric − 32π b_R = 7/(20π) − 1/(60π) = **1/(3π)**, not [2]'s 43/(30π).
5. **The pole condition.** With the standard spin-0 kernel and constant shifts, the large-q² condition for no extra spin-0 pole becomes c_R < −c_Ric/3, against [1]'s −c_Ric/6. [1]'s example point (c_Ric, c_R) = (1, −0.5) satisfies both.
6. **A sign difference, recorded.** Under the identical action conventions of [1] Eq. TE and [2] Eq. 2.51, [1]'s leading logarithms have the opposite sign to [2]'s one-loop ones: −5/3 times [2]'s for Ricci, −35 times for R. That is despite [1]'s "inherited from the EFT regime". I did not trace the cause, because [1]'s Appendix A was not read.

```check
import numpy as np
from fractions import Fraction as Fr
from math import pi, exp
# --- item 1: full 10x10 inversion of the flat-space Hessian, static source, 16 pi G = 1
idx = [(m, n) for m in range(4) for n in range(m, 4)]
def H(v):
    h = np.zeros((4, 4))
    for (m, n), x in zip(idx, v):
        h[m, n] = h[n, m] = x
    return h
def Q(h, k, al, be, xi):
    k2 = k @ k; tr = np.trace(h); kh = h @ k; khk = k @ h @ k
    eh = 0.25 * (k2 * np.sum(h * h) - k2 * tr**2 + 2 * khk * tr - 2 * kh @ kh)
    R = khk - k2 * tr
    Ric = 0.5 * (-np.outer(k, kh) - np.outer(kh, k) + k2 * h + np.outer(k, k) * tr)
    g = kh - 0.5 * k * tr
    return eh + al * R**2 + be * np.sum(Ric * Ric) + g @ g / xi
def W(q2, al, be, xi):
    k = np.array([0.0, np.sqrt(q2), 0.0, 0.0]); E = np.eye(10)
    M = np.array([[0.5 * (Q(H(E[i] + E[j]), k, al, be, xi) - Q(H(E[i]), k, al, be, xi) - Q(H(E[j]), k, al, be, xi)) for j in range(10)] for i in range(10)])
    J = np.array([H(E[i])[0, 0] for i in range(10)])
    return J @ np.linalg.solve(M, J)
def std(q2, al, be):
    return (4/3) / (1 + be * q2) - (1/3) / (1 - (6 * al + 2 * be) * q2)
def glav(q2, al, be):
    return (2/3) / (1 + be * q2) + (1/3) / (1 - (3 * al + be / 2) * q2)
for al, be in [(0.013, 0.0), (0.0, 0.021), (-0.01, 0.03)]:
    for q2 in [0.3, 1.7]:
        for xi in [1.0, 0.37]:
            r = W(q2, al, be, xi) / W(q2, 0, 0, xi)
            near(r, std(q2, al, be), rel=1e-9)
            assert abs(r - glav(q2, al, be)) > 1e-3
# first order: K = 1 - (al + be) * 2 q2   (i.e. 32 pi G (f_R + f_Ric) q2)
q2, eps = 0.5, 1e-7
near((std(q2, eps, 0) - 1) / eps, -2 * q2, rel=1e-5)
near((std(q2, 0, eps) - 1) / eps, -2 * q2, rel=1e-5)
# --- item 2: Weyl^2 (al = -2g/3, be = 2g) leaves spin 0 alone in the standard kernel, not in [1]'s
g = 0.02
assert abs(6 * (-2 * g / 3) + 2 * (2 * g)) < 1e-15
near(3 * (-2 * g / 3) + (2 * g) / 2, -g, rel=1e-12)
r = W(0.9, -2 * g / 3, 2 * g, 1.0) / W(0.9, 0, 0, 1.0)
near(r, (4/3) / (1 + 2 * g * 0.9) - 1/3, rel=1e-9)
# Stelle weights: residues of std at the two poles, in units where the Newton term is 1/q2
al, be = -0.03, 0.01                       # m2^-2 = be, m0^-2 = -(6 al + 2 be) > 0
m2s, m0s = 1 / be, -1 / (6 * al + 2 * be)
near(std(1.3, al, be), 1 - (4/3) * 1.3 / (1.3 + m2s) + (1/3) * 1.3 / (1.3 + m0s), rel=1e-12)
# --- item 3: log coefficients, bracket = 64 pi (b_R + b_Ric)
bR2, bRic2 = Fr(1, 60) / 32, Fr(7, 10) / 32          # [2], units 1/pi^2
assert bR2 + bRic2 == Fr(43, 1920)
assert 64 * (bR2 + bRic2) == Fr(43, 30)              # bracket in units 1/pi
bR1, bRic1 = Fr(-7, 384), Fr(-7, 192)                # [1], units 1/pi^2
assert 64 * (bR1 + bRic1) == Fr(-7, 2)
near(-7 / (2 * pi), -1.114, rel=1e-3)
assert Fr(-7, 2) / Fr(43, 30) == Fr(-105, 43)
near((-7 / (2 * pi)) / (41 / (10 * pi)), -0.854, rel=1e-3)
# Fourier transform used: int d^3q/(2pi)^3 e^{iqr} ln q^2 = -1/(2 pi r^3); check by the regulated form
# ln q^2 = -d/ds q^{-2s} at s=0, FT of q^{-2s} = Gamma(3/2-s)/(4^s pi^{3/2} Gamma(s) r^{3-2s}) -> s/(... ) near 0
from math import gamma
s = 1e-6
ft = gamma(1.5 - s) / (4**s * pi**1.5 * gamma(s))   # r = 1
near(-ft / s, -1 / (2 * pi), rel=1e-4)
# --- item 4: [1]'s a11 reproduced from b0, and the two combinations
a11TT = -16 * bRic1          # units 1/pi
a11SS = 8 * (6 * bR1 + bRic1)
assert a11TT == Fr(7, 12) and a11SS == Fr(-7, 6)
assert Fr(2, 3) * a11TT + Fr(1, 3) * a11SS == 0
assert bR1 == bRic1 / 2
assert Fr(4, 3) * a11TT - Fr(1, 3) * 16 * (6 * bR1 + 2 * bRic1) == -32 * (bR1 + bRic1)
assert 16 * bRic2 - 32 * bR2 == Fr(1, 3)               # [1]'s formula on [2]'s input
# --- item 6: sign/size relative to [2]
assert bRic1 / bRic2 == Fr(-5, 3) and bR1 / bR2 == -35
```

## What it assumes
- The static potential is read from the tree-level exchange between conserved sources, computed with the k = 0 effective action. This is the same set-up as [1] Eq. fourtrans and [2] Eq. h00nonloc. Vertex, box and triangle contributions, which make up the rest of 41/(10π), are not included on either side.
- Riemann² is absent, as in [1] and [2]. At quadratic order on flat space it could be traded for R² and R_μν² anyway.
- [1]'s infrared expansion is used only at leading order: the ln w terms of f at order w⁰. The shifts c_R and c_Ric multiply q⁴ without a logarithm, so they give contact terms and terms at order 1/r⁵, and they do not change the 1/r³ coefficient. [1] says the same of a₁₁ in Eq. IRcoeffshift.

## What it leaves open
- Whether [1]'s Hessian (its a, b, c functions) has a slip, or whether its G_SS means something other than the gauge-invariant spin-0 propagator. Appendix B, which derives it, was not read. Either way, Eq. G0000 combined with Eq. propTTSS does not reproduce the full inversion.
- The sign of [1]'s b₀ relative to one-loop effective field theory (item 6). If the asymptotically safe flow's k → 0 logarithms equalled [2]'s, the propagator-level 1/r³ coefficient would be the vacuum-polarisation 43/(30π), not 0 and not −7/(2π).
- [1]'s higher coefficients (a₂₀, a₂₁ in Eq. newpotIRexp) and its small-r constant V₀ use the same G₀₀₀₀. I have not recomputed them.

## Sources
1. E. M. Glaviano 2026, "The Graviton Propagator in Asymptotically Safe Gravity with Non-Local Form Factors", arXiv:2606.13098 (TeX e-print). **Opened**: Secs. II, III (Eqs. TE, coeffIRk0expIR, propTTSS, IRcoeffeucprop, IRcoeffshift), Sec. VII (Eqs. fourtrans, G0000, newpotIRexp). Appendices not read. A preprint. Reading note: `sources/notes/2606.13098.md`.
2. A. Satz, A. Codello & F. D. Mazzitelli 2010, "Low energy Quantum Gravity from the Effective Average Action", arXiv:1006.3808 (TeX e-print, revised.tex). **Opened**: Eqs. 2.51, 20.2, 21, h00nonloc, defFp and the potential at k = 0 (Eq. dono). Reading note: `sources/notes/1006.3808.md`.
3. `proposals/quadratic-gravity-fakeon/scorecard/inverse-square-short-range.md` (this repository), for the Stelle weights −4/3 and +1/3. **Opened** (one line).
