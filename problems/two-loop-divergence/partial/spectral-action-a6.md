# The spectral action's R³ coefficient on a Ricci-flat background: 1/3780 per Dirac fermion, times one free moment of the cutoff function

- kind: special-case
- status: speculative
- by: codinhood

## Claim
In Connes' spectral action the bosonic action is Tr χ(D²/Λ²), expanded as Σ f_n Λ^{4−n} a_n(D²) [1, Eqs. 2.14–2.15]. The survey cell for non-commutative geometry already records that curvature-cubed terms come with higher moments of the cutoff function and vanish if it is flat at the origin. It gives no number. I computed the one that matters for this problem: the a₆ coefficient of the squared Dirac operator on a Ricci-flat four-dimensional background, from the general formula [2, Eq. 4.29]. Modulo total derivatives,

a₆(D²) = (4π)⁻² (N/3780) ∫ d⁴x √g R_{ab}{}^{cd} R_{cd}{}^{ef} R_{ef}{}^{ab},

for N four-component fermions, with the Riemann tensor in the convention where spheres have positive curvature and [∇_a, ∇_b]V^c = R^c{}_{dab}V^d. The operator is the one in the Goroff–Sagnotti counterterm (`constraints/two-loop-divergence.md`). So the bare action contains

S ⊃ −χ′(0) · N/(3780 · 16π² Λ²) · ∫ √g R_{ab}{}^{cd} R_{cd}{}^{ef} R_{ef}{}^{ab},

since f₆ = −χ′(0) [1, Eq. 2.15]. In this approach the R³ coefficient is therefore "determined" at the classical level by one extra free number, χ′(0), and is zero for the cutoff functions Chamseddine and Connes prefer: "If we choose the function $\chi$ to be a cutoff function, i.e. $\chi(x)=1$ for $x$ near $0$, then $\chi^{(n)}(0)$ is zero $\forall\,n>0$ and this removes the non-renormalizable interactions" [1, Sec. 2]. Nothing here is a quantum calculation: it is the tree-level value at the scale Λ, not the ln μ² coefficient the problem's bar asks to compare with. It is the spectral-action counterpart of `partial/string-tree-level-r3.md`.

Three checks of the number. First, a published table agrees: McPeak's tabulation of the six-dimensional coefficient on Ricci-flat backgrounds [3, Table 2.1] gives, in units of 1/((4π)³ 7!) and modulo total derivatives, 17/9 A₁₆ − 28/9 A₁₇ for a scalar and −58/9 A₁₆ + 140/9 A₁₇ for a four-component spinor, with A₁₆ = I_A and A₁₇ = I_B below. Those coefficients do not depend on the dimension except through the trace of the identity, which is 4 in both cases, and with I_B = I_A/2 in four dimensions they give (17/9 − 14/9)/5040 = 1/15120 and (−58/9 + 70/9)/5040 = 1/3780. My numbers were computed before I found the table. Second and third: the same formula gives 1/15120 for a minimally coupled real scalar, and with the usual weights (½ per real scalar, −¼ of the four-component trace per Majorana fermion) a chiral multiplet of two real scalars and one Majorana fermion gives 2 · ½ · (1/15120) − ¼ · (1/3780) = 0. That is the known statement that supersymmetry forbids the on-shell R³ term (`survey/supergravity/two-loop-divergence.md`), recovered here from the heat-kernel coefficients alone.

## The calculation
Conventions. [2] defines the Riemann tensor with the opposite overall sign to the one used here and contracts the first and last indices for the Ricci tensor, so that "$R=2$ on the unit sphere $S^{2}$" [2, Sec. 2.1]: its R_{ijkl} is minus mine, its Ricci tensor and scalar agree with mine. Every explicit cubic Riemann term in [2, Eq. 4.29] therefore changes sign when rewritten; Ω_{ij}, the commutator of covariant derivatives on the bundle, does not. For spinors Ω_{ij} = ¼ R_{ijab} γ^a γ^b, and the squared Dirac operator is −(∇² + E) with E = −R/4. I checked the sign of Ω numerically against the Lichnerowicz formula: ½ γ^i γ^j Ω_{ij} = −R/4 on a random curvature tensor.

On a Ricci-flat background E, R and R_{ij} vanish, and so does Ω_{ij;j} (contracted Bianchi identity). The surviving terms of [2, Eq. 4.29] are

- from the 1/7! bracket: 9 R_{ijkl;n}R_{ijkl;n} + 12 R_{ijkl}R_{ijkl;nn} − (44/9) R_{ijkn}R_{ijlp}R_{knlp} − (80/9) R_{ijkn}R_{ilkp}R_{jlnp};
- from the 1/360 bracket: 8 Ω_{ij;k}Ω_{ij;k} + 12 Ω_{ij;kk}Ω_{ij} − 12 Ω_{ij}Ω_{jk}Ω_{ki} − 6 R_{ijkn}Ω_{ij}Ω_{kn}.

Write I_A = R_{ijkn}R_{ijlp}R_{knlp} (this is R_{ab}{}^{cd}R_{cd}{}^{ef}R_{ef}{}^{ab}), I_B = R_{ijkn}R_{ilkp}R_{jlnp}, T = R_{ijkl;n}R_{ijkl;n} and X = R_{ijkl} □R_{ijkl}. Four facts are needed.

| Fact | Value | How obtained |
|---|---|---|
| I_B / I_A for a Weyl tensor in four dimensions | 1/2 | numerically, six random algebraic Weyl tensors, constant to rounding |
| tr(Ω_{ij}Ω_{kl}) | −½ R_{ijab}R_{klab} | numerically, all components |
| tr(Ω_{ij}Ω_{jk}Ω_{ki}) / I_A | 1/4 | numerically, same tensors |
| X / I_A on a Ricci-flat background | −3 | symbolically on the Schwarzschild metric: I_A = 96M³/r⁹, T = 720M²(r − 2M)/r⁹, X = ½□(R_{abcd}R^{abcd}) − T = −288M³/r⁹. In general: [3, Eq. 2.29] has the total derivatives A₅ + A₉ and −A₅ + A₁₆ + 4A₁₇ (A₅ = T, A₉ = X), so X = −I_A − 4I_B = −3I_A |

Modulo total derivatives T = −X. Then, per unit I_A and in my sign convention:

- scalar bracket, non-derivative: (4/5040)(44/9 + (80/9)(1/2)) = 1/135;
- scalar bracket, derivative: (4/5040)(−9 + 12) X = (4/5040)(3)(−3) = −1/140;
- Ω bracket, derivative: (1/360)(−½)(−8 + 12) X = (1/360)(−2)(−3) = 1/60;
- Ω bracket, non-derivative: (1/360)(−12 · ¼ − 6 · (−1) · (−½)) = (1/360)(−3 − 3) = −1/60.

Sum: 1/135 − 1/140 + 1/60 − 1/60 = 1/3780. For a scalar (trace 1, no Ω): (1/5040)(84/9 − 9) = 1/15120. The Dirac value is exactly four times the scalar one: the two Ω contributions cancel on-shell.

## Size against the two-loop counterterm (computed; one assumption)
For N four-component fermions and no other fields, the a₂ term gives the Einstein–Hilbert action with 1/(16πG) = N f₂Λ²/(48π²) (from [2, Eq. 4.27] with E = −R/4; [1, Eq. 2.26] has the same N/(48π²) m₀² f₂ ∫√g R with its own sign of R). Eliminating Λ, with κ² = 32πG:

|coefficient of ∫√g R³| = |χ′(0)| f₂ N² · κ²/(4π)⁴ · 1/22680.

The counterterm in `constraints/two-loop-divergence.md` is (209/1440)(κ/2)²/(4π)⁴ · (1/ε), that is 209/5760 in the same units. The ratio of the pure numbers is 1/22680 ÷ 209/5760 = 1.2 × 10⁻³, times χ′(0) f₂ N². I did not compare signs: the constraint's formula is Lorentzian with its source's sign of the Riemann tensor, mine is the Euclidean action. The assumption is that only the Dirac operator on N spinors contributes; in the full model the finite space, the Higgs and the gauge fields change a₂, and the inner fluctuations change a₆ off the pure-gravity sector.

```check
from fractions import Fraction as F
# facts (obtained numerically / symbolically; see the table)
rB, trO3, RtrO2, X = F(1, 2), F(1, 4), F(-1, 2), F(-3)
tr1 = 4
scal_nd = F(tr1, 5040) * (F(44, 9) + F(80, 9) * rB)          # explicit cubic terms, sign flipped for convention
scal_d = F(tr1, 5040) * (-9 + 12) * X                         # 9 T + 12 X with T = -X
om_d = F(1, 360) * F(-1, 2) * (-8 + 12) * X                   # tr(8 Om;k Om;k + 12 Om;kk Om) = -1/2 (8 T + 12 X)
om_nd = F(1, 360) * (-12 * trO3 - 6 * (-1) * RtrO2)
assert scal_nd == F(1, 135) and scal_d == F(-1, 140) and om_d == F(1, 60) and om_nd == F(-1, 60)
dirac = scal_nd + scal_d + om_d + om_nd
assert dirac == F(1, 3780)
scalar = F(1, 5040) * (F(44, 9) + F(80, 9) * rB + 3 * X)
assert scalar == F(1, 15120) and dirac == 4 * scalar
# chiral multiplet: two real scalars (weight 1/2 each), one Majorana fermion (weight -1/4 of the 4-component trace)
assert 2 * F(1, 2) * scalar - F(1, 4) * dirac == 0
# Schwarzschild numbers: X = (1/2) Box K - T with K = 48 M^2 / r^6, at M = 1, r = 3
M, r = 1.0, 3.0
boxK = 48 * M**2 * (30 / r**8 - 72 * M / r**9); T = 720 * M**2 * (r - 2 * M) / r**9; IA = 96 * M**3 / r**9
near((boxK / 2 - T) / IA, -3, rel=1e-12)
# Einstein-Hilbert normalisation from a_2: (4 pi)^-2 (1/6) tr(6E + R) with E = -R/4, tr 1 = 4
a2 = F(1, 16) * F(1, 6) * 4 * (6 * F(-1, 4) + 1)             # coefficient of R / pi^2
assert a2 == F(-1, 48)
# c3 = chi'(0) N /(3780 * 16 pi^2 Lambda^2), 1/Lambda^2 = kappa^2 N f2 / (96 pi^2), in units kappa^2/(4 pi)^4 = kappa^2/(256 pi^4)
c3 = F(1, 3780) * F(1, 16) * F(1, 96) * 256
assert c3 == F(1, 22680)
gs = F(209, 1440) / 4
assert gs == F(209, 5760)
near(float(c3 / gs), 1.2e-3, rel=0.02)
# published six-dimensional Ricci-flat table [3, Table 2.1], reduced with A17 = A16/2
assert F(17, 9) + F(-28, 9) * rB == 5040 * scalar and F(-58, 9) + F(140, 9) * rB == 5040 * dirac
# and term by term from my pieces, with X = -A16 - 4 A17
assert F(44, 9) - 3 == F(17, 9) and F(80, 9) - 12 == F(-28, 9)
assert 4 * F(17, 9) + 14 * 2 - 14 * 3 == F(-58, 9) and 4 * F(-28, 9) + 14 * 8 - 14 * 12 * F(1, 2) == F(140, 9)
```

## How the numerical facts were obtained
Two short scripts of mine, not project code. The first builds Euclidean gamma matrices, draws random tensors with the algebraic symmetries of a Riemann tensor, projects out the Ricci part, and evaluates I_A, I_B, the traces of ΩΩ and ΩΩΩ, and the Lichnerowicz identity; the three ratios are constant over six draws to machine precision. The second computes the Schwarzschild curvature symbolically, checks that the Ricci tensor vanishes, and evaluates I_A, T and □(R_{abcd}R^{abcd}). The check block above repeats only the rational arithmetic and the Schwarzschild numbers; the tensor algebra is not in it, so a reviewer who wants to recompute I_B/I_A = 1/2 or the Ω traces has to redo that step.

## What it assumes
- [2, Eq. 4.29] as printed (it refers to Gilkey for the derivation). I did not rederive a₆.
- A background that is Ricci-flat, smooth and without boundary, so that total derivatives drop.
- X/I_A = −3 is checked symbolically on one metric (Schwarzschild); for a general Ricci-flat metric it rests on the two total-derivative identities printed in [3, Eq. 2.29], which I did not rederive.
- The comparison with [3] assumes its operator normalisation and trace conventions are those of [2]; the scalar row reproduces my scalar value term by term (44/9 − 3 = 17/9, 80/9 − 12 = −28/9), which is what I take as confirming that.
- The asymptotic expansion of the spectral action is used as an action. The survey cell's Disputes section records that the full spectral action behaves differently at high momenta.

## What it leaves open
- The quantum question. The bar asks how the R³ coefficient is fixed after quantisation and how it compares with the perturbative ln μ² coefficient. Nothing shows χ′(0) stays put under renormalisation; the cell says the same.
- The coefficient in the full almost-commutative model, where the trace over the finite space weights a₂ and a₆ differently once the Higgs and Majorana terms are included.
- The sign of the term relative to the Goroff–Sagnotti counterterm.
- Already in the repository (added on filing, from review 1824): the Ricci-flat coefficient itself, 1/15120 for a scalar and 4/15120 = 1/3780 for a Dirac fermion, is `qg.seeley_dewitt.a3_ricci_flat`, derived from the same Eq. 4.29 in `proposals/zero-action-gravity/development/induced-r3.md`. This file re-derives it independently; what is new here is its reading in the spectral action (f₆, the vanishing for a flat cutoff, the size against the counterterm) and the comparison with the published six-dimensional table. The check block could call the shared function.
- A published four-dimensional statement of 1/3780. One web search found the six-dimensional table in [3] and no four-dimensional one; the reduction to four dimensions is mine. [3] takes its scalar and spinor rows from Bastianelli, Frolov and Tseytlin (JHEP 02 (2000) 013), which I did not open.

## Sources
1. Chamseddine & Connes 1996, "The Spectral Action Principle", arXiv:hep-th/9606001. **Opened** (ar5iv): Eqs. 2.14–2.15 and the paragraph after them, Eqs. 2.24–2.26 and the paragraph between them.
2. Vassilevich 2003, "Heat kernel expansion: user's manual", arXiv:hep-th/0306138. **Opened** (ar5iv): the conventions paragraph with Eq. 2.6, Eqs. 4.26–4.29 and the paragraph before them.
3. McPeak 2020, "Holography, Supergravity, and the Weak Gravity Conjecture" (PhD thesis, University of Michigan), arXiv:2109.15070. **Opened** (ar5iv): Sec. 2.2.1 only (Eqs. 2.26–2.29 and Table 2.1) and Appendix A.2, Eqs. A.4–A.5. Found by the web search, after the calculation.
