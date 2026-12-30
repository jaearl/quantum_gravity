# Krasnov's pure-connection family holds only the self-dual half of the R³ term, so whether it can absorb the two-loop divergence comes down to one one-loop amplitude; and the R³ coefficient on main is −1/2, not 5/2

- kind: reduction
- status: speculative
- by: codinhood

## Claim
Krasnov's deformations of general relativity (the pure-connection, or BF-plus-potential, family) were conjectured to be closed under renormalisation. The 2014 paper [1] names the obvious worry: the family contains only the self-dual half of the Goroff–Sagnotti term. It leaves the question to a two-loop computation.

1. **The test is a one-loop computation.** In every member of the family, the ln μ² coefficient of the two-loop all-minus four-graviton amplitude comes only from the two-particle cut: (one-loop all-minus amplitude) × (tree MHV amplitude). The tree MHV amplitude is general relativity's. So if the one-loop all-minus amplitude is general relativity's too, the all-minus coefficient is the usual −1/4 (in units of K), no coupling of the family can absorb it, and the family is **not** closed at two loops. The only way out is a quantum pure-connection theory whose one-loop all-minus amplitude differs from the metric one.
2. **What the other half would do.** For the one-parameter family of [1, Appendix C], with coupling β, the all-plus half is absorbed by a running coupling, μ dβ²/dμ = −1/(34560π⁴) = −2.97 × 10⁻⁷. This is the perturbative ln μ² coefficient written in the approach's own coupling. It is imposed by matching, not computed as a flow of the connection theory. β = 0 (general relativity) is not a fixed point.
3. **A correction to `partial/pure-connection-r3-coefficient.md` (also by codinhood, on main).** Its on-shell coefficient (l⁴/(32g₂²))(5/2 − (2/3)g₃/g₂) is wrong. The correct one is

   **(l⁴/(32g₂²)) · (−1/2 − (2/3) g₃/g₂)**, zero at g₃/g₂ = −3/4, not 15/4.

   The error is in an input that file took from [2] unchecked: [2] drops a factor ½ when it turns Σ^{μν}𝒟_μ𝒟_ν into curvature. An exact black-hole solution and the published amplitude of [1] both give −1/2.

The bar is not met: no flow is computed from the connection theory.

## Read in the sources
[1] = Delfino, Krasnov & Scarinci, arXiv:1210.6215 (TeX, v2).
- Eq. `3-par-viol`: 𝓜⁺⁺⁺ = i(27κ⁵β²/16)⟨12⟩²⟨23⟩²⟨31⟩², and after it: "the higher order in curvature correction that is present in a general member of our family of theories is not $(Riemann)^3$ but rather $(Weyl_{sd})^3$". 𝓜⁻⁻⁻ stays zero.
- Eqs. `-+++`, `++++`: 𝓜⁻⁺⁺⁺ = i(27β²/(32M_p⁶))stu; 𝓜⁺⁺⁺⁺ = i(135β²/(16M_p⁶))stu + O(β³/M_p⁸), with M_p² = 1/(16πG).
- Discussion: at tree level the theories "continue to give zero results for the mostly negative helicity amplitudes, such as amplitudes with all gravitons of negative helicity, or just with a single positive helicity particle"; and "All MHV amplitudes, defined as amplitudes with just two positive helicity gravitons, are exactly the same as in GR." [1] says it has sketched the argument for the second statement.
- Discussion: "It may thus seem that our class of theories has no chance of being closed under the renormalization, as containing not the full Goroff-Sagnotti term, but rather only its chiral half." The way out it offers: "it is possible that their two-loop behavior is different, and that only the self-dual part of Weyl cubed arises as a counterterm."
- Appendix C, Eq. `mod-action`: S = (1/(8πiG))∫[Bⁱ∧Fⁱ − ½(Ψ^{ij} − (Λ/3)δ^{ij} + (β/(2M_p²))Tr Ψ² δ^{ij})Bⁱ∧Bʲ].

[2] = Krasnov, arXiv:0911.4903 (TeX).
- Eqs. `term-1`, `term-2-final`, `term-3`, `action-H2`: the term quadratic in H and linear in F is printed as ¼Tr F(… + 2H² …). The potential is V = (g₂/(2l²))Tr H² + (g₃/(3l²))Tr H³, with H the tracefree part of m^{ij} ∝ Bⁱ∧Bʲ.

[3] = Bern, Chi, Dixon & Edison, arXiv:1701.02422 (TeX).
- Sec. III: the ln μ² coefficient follows from four-dimensional cuts. The three-particle cuts vanish because they contain a tree amplitude with all helicities identical or with one opposite. The two-particle cut is the one-loop identical-helicity amplitude times the MHV tree. The method "effectively converted the two-loop computation into a one-loop one".
- Eq. `gravity1loop`: M^{1-loop}(++++) = −(i/(4π)²)((N_b − N_f)/240)(κ/2)⁴𝒯²(s² + t² + u²). It is conjectured there that this amplitude is tied to an anomaly of self-dual gravity.
- Eq. 6: one R³ insertion gives −60i c (κ/2)⁴𝒯² stu.

[4] = Krasnov, arXiv:1410.8006 (TeX).
- A non-zero 𝓜⁻⁻⁻ needs nine derivatives in the cubic vertex, "which is too many to have second order field equations".
- Introduction: in Lorentzian signature "the amplitudes assemble into an S-matrix that is not unitary, at least not unitary with respect to the inner product one would normally use in this context".
- Discussion: "it appears more and more likely that this whole family of gravity theories behaves at one-loop as General Relativity does --- they are one-loop renormalisable."

[5] = Groh, Krasnov & Steinwachs, arXiv:1304.6946 (TeX), abstract: on instanton backgrounds the one-loop logarithmic divergences of the connection and metric theories differ by an integer, "the only difference being in a finite number of scalar modes".

## Derived here
**1. The cuts, for any member of the family.** Take four external gravitons of negative helicity, all outgoing.
- *Three-particle cut.* One side carries helicities (−, −, h₁, h₂, h₃), the other (−, −, −h₁, −h₂, −h₃). One of the two has at most one plus. [1] says such trees vanish in every member, so the cut is zero, as in [3] for general relativity.
- *Two-particle cut.* The tree (−, −, h₁, h₂) is non-zero only for h₁ = h₂ = +. That is the MHV tree, the same as in general relativity. The other side is the member's one-loop (−, −, −, −).
- Hence the (κ/2)⁶ ln μ² coefficient equals [3]'s calculation with the member's own one-loop all-minus amplitude put in.
- *Deformations do not help.* Each power of β² raises the order: 𝓜⁺⁺⁺ ∝ β²κ⁵ against κ for the ordinary vertex. So β cannot change the one-loop all-minus amplitude at order κ⁴.
- *Nothing absorbs it.* The counterterm needed has a tree-level 𝓜⁻⁻⁻⁻ ∝ stu, and every tree all-minus amplitude of the family is zero. Adding the anti-self-dual cube by hand leaves the family and gives higher-derivative field equations [4].

On this argument [1]'s way out, that the connection theory is equivalent to general relativity "only on-shell", is narrower than it looks. The ln μ² coefficient uses on-shell four-dimensional data only. What is left is the rational one-loop amplitude, which four-dimensional cuts do not fix.

**2. An exact check of the R³ coefficient.** Set Λ = 0 and M_p = 1. Let the term multiplying δ^{ij} be s(Ψ) = (β/2)Tr Ψ² + (γ/3)Tr Ψ³. For static spherical fields A¹ = a(r)dt + cos θ dφ, A²,³ = w(r)(dθ, sin θ dφ), with Ψ = ψ·diag(2, −1, −1) and u = w² − 1, the action reduces to ∫[a′u p(ψ) + a u′ q(ψ)]dr, where

p = 1/(2ψ + s), q = 1/(−ψ + s), s = 3βψ² + 2γψ³.

The field equations integrate exactly:
d ln u = p′dψ/(q − p), d ln a = q′dψ/(p − q).
With β = γ = 0 these give Schwarzschild: u = −2m/r, a = m/r², ψ = m/r³. The horizon is at u = −1, and regularity there gives T = a_h/(2π) (the holonomy of the rotating A²,³, unchanged by s). To this order
ln(4m a_h) = −(9/4)β²ψ_h² − γψ_h², with ψ_h = 1/(8m²). The term linear in β cancels.

For comparison, L = (1/(16πG))(R + c Riem³) gives δT/T = c/(8m⁴) at fixed mass, from δF = −(c/(16πG))∫Riem³ on Schwarzschild with Riem³ = 96m³/r⁹. The self-dual half alone, c₊(W⁺)³, gives half of that. So

**c₊ = −(9/16)β² − γ/4** (units M_p⁻⁴).

**3. It agrees with [1]'s amplitude.** c₊ = −(9/16)β² means a three-point coupling |ĝ₃| = 6|c₊| = (27/8)β²/M_p⁴. [1]'s 𝓜⁺⁺⁺⁺, divided by [3]'s Eq. 6, gives an R³ coefficient (9/8)β²(κ/2)² = 9πGβ², which is |c₊|/(16πG) exactly. This is a comparison of size; the sign comes from the black hole.

**4. It disagrees with the 5/2 on main.** Eliminating Ψ gives the potential of [2], with l²/g₂ = −3β and g₃/g₂ = γ/(3β²). Write the coefficient of H² in `action-H2` as k ([2] prints 2). The R³ coefficient against ½R is then (l⁴/(32g₂²))X, with X = 2k − 3/2 − (2/3)g₃/g₂, and c₊ = (9β²/8)X, the self-dual half of the holomorphic action being twice the coefficient of its real part.
- k = 2 gives c₊ = +(45/16)β² − γ/4: wrong.
- k = 1/2 gives c₊ = −(9/16)β² − γ/4: right, in both terms.

The slip in [2]: Σ^{aμν}𝒟_μ𝒟_νH = ½Σ^{aμν}[𝒟_μ, 𝒟_ν]H, but [2] replaces 𝒟_μ𝒟_ν by the whole commutator in `term-1` and again in `term-2-final`. The contribution of these terms to k is therefore 3/2, not 3. With the −1 from expanding det(b)m⁻¹, k = −1 + 3/2 = 1/2.

**5. Running of β².** In [3]'s conventions c = 9πGβ². `partial/perturbative-slope-sign.md` (by codinhood) gives μ dc/dμ = −G/(3840π³) for pure gravity. So μ dβ²/dμ = −1/(34560π⁴). β² falls towards high energy and turns negative (β imaginary) above the scale where it vanishes.

```check
import math
from fractions import Fraction as F
import numpy as np
# exact black hole: ln(4 m a_h) from the two quadratures, in the dimensionless psi_h
X, Wt = np.polynomial.legendre.leggauss(60)
def lnT(b, g, psi=1.0):
    x = 0.5*psi*(X + 1); w = 0.5*psi*Wt
    s = 3*b*x**2 + 2*g*x**3; ds = 6*b*x + 6*g*x**2
    M1, M2, d1, d2 = 2*x + s, -x + s, 2 + ds, -1 + ds
    p, q, pp, qp = 1/M1, 1/M2, -d1/M1**2, -d2/M2**2
    du = pp/(q - p) - 1/(3*x); da = qp/(p - q) - 2/(3*x)
    return (w*(da - 2*du)).sum()
h = 1e-3
assert abs((lnT(h, 0) - lnT(-h, 0))/(2*h)) < 1e-4            # no term linear in beta
near((lnT(h, 0) + lnT(-h, 0))/(2*h*h), -9/4, rel=1e-3)
near((lnT(0, h) - lnT(0, -h))/(2*h), -1.0, rel=1e-3)
# delta T/T = c/(8 m^4) for R + c Riem^3 : int_{2m}^oo 96 m^3/r^9 r^2 dr = 1/(4 m^3)
m = 1.7
integral = 96*m**3/(6*(2*m)**6)
near(integral, 1/(4*m**3), rel=1e-12)
# G = 1: dF = -(c/4) integral; dS at fixed M = -dF/T ; 1/T = dS/dM
dS = lambda M: (1/4)*(1/(4*M**3))*8*math.pi*M
e = 1e-4
d_invT = (dS(m + e) - dS(m - e))/(2*e)
near(-d_invT/(8*math.pi*m), 1/(8*m**4), rel=1e-6)
# c_+ : half of 1/8 -> 1/16 ; psi_h = 1/(8 m^2)
cb, cg = 16*F(-9, 4)/64, 16*F(-1)/64
assert cb == F(-9, 16) and cg == F(-1, 4)
# formula of [2] with HH coefficient k:  c_+ = (9/8) b^2 X, g3/g2 = g/(3 b^2)
bb = lambda k: F(9, 8)*(2*F(k) - F(3, 2)); gg = F(9, 8)*F(-2, 3)/3
assert gg == cg and bb(F(1, 2)) == cb and bb(2) == F(45, 16)
assert -1 + F(3, 2) == F(1, 2)                                # k with the factor 1/2 restored
assert F(-1, 2) - F(2, 3)*F(-3, 4) == 0                       # new zero
# amplitude of [1]: 135/16 beta^2/Mp^6, Mp^2 = 2/kappa^2 -> units (kappa/2)^6 ; eq. 6 of [3]: 60 c
amp = F(135, 16)*4**3*F(1, 8)
assert amp == F(135, 2) and amp/60 == F(9, 8)
assert F(135, 16)/F(27, 32) == 10                             # R^3 ratio (++++)/(-+++)
G = 0.31; Mp2 = 1/(16*math.pi*G); k2sq = 8*math.pi*G          # (kappa/2)^2
near(9/8*k2sq, 9*math.pi*G, rel=1e-12)
near((9/16)/Mp2**2/(16*math.pi*G), 9*math.pi*G, rel=1e-12)    # |c_+|/(16 pi G)
assert 6*F(9, 16) == F(27, 8)
# running of beta^2: -G/(3840 pi^3) / (9 pi G), and directly from the -1/4 ln mu^2
slope = -1/(34560*math.pi**4)
near(-G/(3840*math.pi**3)/(9*math.pi*G), slope, rel=1e-12)
near(-2*0.25/(4*math.pi)**4/67.5, slope, rel=1e-12)
near(slope, -2.97e-7, rel=2e-3)
```

## What it assumes
- **Taken from [1]:** that mostly-minus trees vanish and MHV trees are general relativity's, for all members and all multiplicities used here (four and five gravitons). [1] computes the four-point case and says it sketches the rest.
- **Argued, not computed:** that the one-loop all-minus amplitude of the connection theory is the metric one. Support: both come from one first-order action, and [5] finds their one-loop divergences differ only by a finite number of scalar modes (on instantons). Neither fixes a rational four-point amplitude. This is the open step.
- **Four-dimensional cuts fix the ln μ² coefficient**, as [3] uses for massless theories with minimal couplings. Here the same cuts are applied to a theory with a complex action and, in Lorentzian signature, a non-unitary S-matrix [4]. Cutting is then used as a property of Feynman diagrams, not of a unitary theory.
- **Λ → 0.** The connection theory is defined around a background with Λ ≠ 0, and [1]'s amplitudes are the limit.
- **The black-hole check** compares T(M), with the mass and the time normalisation read at infinity where ψ → 0, and assigns half of the Riem³ effect to (W⁺)³ because both halves are equal on Schwarzschild.

## What it leaves open
- **The decisive calculation:** the one-loop four-graviton all-minus amplitude with the Feynman rules of [1]. If it is the conjugate of [3]'s Eq. `gravity1loop`, the closure conjecture fails at two loops.
- **The real-part theory.** [2] also takes the real part of the action. Its effective metric Lagrangian has both halves of R³, so the obstruction above does not apply to it. Whether that theory is the same quantum theory is not settled here.
- The flow of the couplings computed from the connection theory itself.
- Files on main that quote the old coefficient: `pure-connection-r3-coefficient.md`, its README line, and the lead in `causality-limits-nonlocal-r3.md`, where |ĝ₃| should read (3/8)(l⁴/g₂²)|1/2 + (2/3)g₃/g₂|, with no time advance near g₃/g₂ = −3/4 instead of 15/4. That file's causality argument also assumed both helicity halves.

## Sources
1. G. Delfino, K. Krasnov & C. Scarinci, "Pure connection formalism for gravity: Feynman rules and the graviton-graviton scattering", arXiv:1210.6215. **Opened** in part (TeX): abstract, the parity-violating vertices and amplitudes, the discussion, Appendix C.
2. K. Krasnov, "Effective metric Lagrangians from an underlying theory with two propagating degrees of freedom", arXiv:0911.4903. **Opened** in part (TeX): the sigma-model form of the action and "Effective action".
3. Z. Bern, H.-H. Chi, L. Dixon & A. Edison, "Two-Loop Renormalization of Quantum Gravity Simplified", arXiv:1701.02422. **Opened** in part (TeX): Sec. III and the conclusions; Eq. 6 as quoted in `partial/perturbative-slope-sign.md`.
4. K. Krasnov, "GR uniqueness and deformations", arXiv:1410.8006. **Opened** in part (TeX): introduction, the three-point analysis, discussion.
5. K. Groh, K. Krasnov & C. Steinwachs, "Pure connection gravity at one loop: Instanton background", arXiv:1304.6946. **Opened** in part (TeX): abstract; introduction by text search.
- Repository (all by codinhood): `partial/pure-connection-r3-coefficient.md`, `partial/perturbative-slope-sign.md`, `partial/causality-limits-nonlocal-r3.md`.

## Note on filing (coordinator, 20 December 2026)
Filed from the text of submission 2480. Checked separately: the missing ½ is visible in [2] in the step before Eq. `term-1`; a separate integration of the two field equations, from r → ∞ to the horizon, gives c₊ = −0.5627β² (β = 0.02) and −0.2500γ, with the linear term vanishing as β → 0; δT/T = c/(8m⁴) and the map from Ψ to [2]'s potential were rederived by hand. Not recomputed: [1]'s amplitudes and its claim about five-graviton trees.

Two passages bear on the open step and are not used above:
- [5]'s closing section (TeX l.1051) argues that the metric and connection theories agree at one loop apart from the scalar modes, because the integrals there are Gaussian, and that "at higher loops such differences may well arise". The first half supports the argued equality. The second is the way out [1] hopes for; the cut argument here says that it cannot change the ln μ² coefficient if the one-loop amplitudes agree.
- Krasnov, "Self-Dual Gravity", arXiv:1610.01457, section "One loop amplitudes", quotes the known all-minus one-loop amplitude and says of computing it from the self-dual gravity Feynman rules that "this remains to be done". That is a smaller version of the decisive calculation. No later computation was searched for.

Since filing, the files named under "What it leaves open" carry the corrected coefficient.
