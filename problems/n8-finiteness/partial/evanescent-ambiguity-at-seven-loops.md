# The seven-loop N = 8 pole is free of the evanescent ambiguity that makes pure gravity's 209 scheme-dependent; the N = 4 four-loop precedent is not

- kind: reduction
- status: speculative
- by: codinhood

## Claim
The bar (problem README, "Solved when") asks whether the seven-loop four-graviton amplitude of N = 8 supergravity in D = 4 is shown to be "finite or divergent". In dimensional regularisation that question has a known trap: in pure gravity the coefficient of the two-loop 1/ε pole can be moved, even to zero, by fields that do not propagate in four dimensions, while the ln μ² coefficient cannot [3, Sec. II, Eqs. 8, 9]. The pole moves because lower-loop counterterm insertions carry fewer powers of μ^{2ε} than the bare diagrams [3, Eq. 11]. This file shows three things.

1. **Reduction (computed from [3, Eq. 11] generalised to L loops).** If no counterterm of any kind is inserted below L loops, the L-loop pole coefficient C and the ln μ² coefficient are tied, ln μ² coefficient = L·C. Then divergent (C ≠ 0) and dependent on the renormalisation scale are the same statement, and no regulator choice can make one vanish without the other.
2. **N = 8 meets that condition at seven loops (read in the sources, plus one assumption).** The amplitude is finite in D = 4 through five loops (survey cell, from Bern et al. 2018), the first candidate counterterm with all the symmetries is at seven loops [4, Sec. 4], and the one-loop evanescent and anomalous terms that seed the trap in pure gravity and N = 4 "will not appear" for N ≥ 5 [1, Sec. V]. So in the minimal scheme the seven-loop pole coefficient is 1/7 of the ln μ² coefficient. The assumption: no finite evanescent counterterm is added at two to six loops (none is needed, since there is no anomaly to cancel).
3. **The N = 4 four-loop divergence is a weaker precedent than it looks (read in the sources).** It was computed without the finite one-loop counterterm that cancels N = 4's U(1)-anomalous amplitudes; that counterterm also cancels the evanescent terms, and its authors say the four-loop divergence should be reanalysed [2, abstract, Conclusions]. A 2025 review says whether that makes N = 4 finite at four loops "remains to be seen" [4, Sec. 3]. N = 8 has neither the anomaly nor the evanescent one-loop terms [1, Sec. V], so whatever the N = 4 reanalysis finds, its mechanism does not carry over.

The file does not decide whether the seven-loop coefficient is zero.

## Read in the sources
| Source | Location | What it says |
|---|---|---|
| [3] | Sec. II, Eq. 8 | Pure gravity, two loops, after the one-loop Gauss–Bonnet insertions: 209/(24ε) − (1/4) ln μ² (in the normalisation of that equation). |
| [3] | Sec. II, Eq. 9 | n₃ three-forms, which do not propagate in D = 4, change 209/(1440ε) to 209/(1440ε) − n₃/(8ε), "while the coefficient of" ln μ² "is unaltered". The paper notes the "perverse choice" n₃ = 8·209/1440 removes the pole but not the ln μ² term. |
| [3] | Sec. II, Eq. 10 | Yang–Mills at one loop: the leading divergence "is tied directly to the renormalization-scale dependence of the coupling", because the counterterm insertion has no factor (μ²)^ε. |
| [3] | Sec. II, Eqs. 11, 12 | Gravity at two loops: bare term with (μ²)^{2ε}, one-loop counterterm insertion with (μ²)^ε, the rest without; ln μ² coefficient 2C^(a) + C^(b). "the disconnect between the divergences and the renormalization-scale dependence happens because of an interplay between the bare terms and the evanescent subdivergences". In N = 1 supergravity with one matter multiplet, C^(a) = 11/16, C^(b) = −11/8, C^(c) = 363/32: a nonzero pole with zero ln μ² coefficient. |
| [1] | Sec. IV.B | In pure gravity the "evanescent $R^2$ terms appear at one loop with a divergent coefficient proportional to the trace anomaly", and so "The coefficient of the divergence depends on details of the regularization, while the renormalization scale dependence is simple and robust". |
| [1] | Sec. VI | In N = 4 these terms "appear with a finite coefficient. This means that they cannot affect divergences until three loops or higher." It asks whether they "can account for the four-loop divergence". |
| [1] | Sec. V (last paragraph) | "such anomalous and evanescent effects will not appear in the one-loop amplitudes of" N ≥ 5 supergravity, explained in the double copy by "the vanishing of the one-loop all-plus and single-minus amplitudes in super-Yang--Mills theories". |
| [2] | Abstract | A finite local counterterm sets the one-loop U(1)-anomalous amplitudes of N = 4 to zero, "the same counterterm also cancels evanescent contributions", and "These cancellations call for a reanalysis of the four-loop ultraviolet divergences previously found in this theory without the addition of such counterterms." |
| [2] | Conclusions | The four-loop anomalous amplitudes carry an extra ε in their integrands, so their divergence should be suppressed "unless the actual source of the divergence is the anomaly"; "The complete four-loop divergence should thus be reanalyzed." |
| [4] | Sec. 3 | On the counterterm proposal for N = 4: whether it can make the theory finite up to four loops "remains to be seen, and there is no indication that such good ultra-violet behaviour should be expected to extend to higher loop orders". |
| [4] | Sec. 4 | From field theory, "the first candidate counterterm satisfying all the necessary symmetries appears at seven loops" in N = 8 supergravity in four dimensions. |

## Computed here
Generalise [3, Eq. 11]. At L loops let C₀ be the bare pole coefficient, carrying (μ²)^{Lε}, and C_ℓ the pole coefficient of diagrams with an ℓ-loop counterterm inserted, carrying (μ²)^{(L−ℓ)ε} (the counterterm itself carries no μ, as [3] states). Expanding (μ²)^{nε}/ε = 1/ε + n ln μ² + O(ε):

pole = Σ_ℓ C_ℓ,  ln μ² coefficient = Σ_ℓ (L − ℓ) C_ℓ.

With C_ℓ = 0 for 1 ≤ ℓ ≤ L − 1, the ln μ² coefficient is L·C₀ and the pole before the L-loop counterterm is C₀: ratio L. For L = 2 this is [3, Eq. 11] with C^(b) = 0; [3]'s N = 1 numbers reproduce its stated results (pole 341/32 from (a)–(c), ln μ² coefficient 0). Pure gravity's ratio is (1/4)/(209/24) = 6/209, not 2, which is the disconnect. For N = 8 at L = 7 the minimal-scheme ratio is 7.

The k = 4 line of dimension counting, D_c = 2 + 14/L for ∇⁸R⁴, gives 24/5 at five loops (above 4) and 4 at seven loops; this is the counting [4, Sec. 4] and the five-loop paper rely on, repeated here only as a consistency check.

```check
from fractions import Fraction as F

def pole_and_log(L, C):
    # C[l] = pole coefficient of diagrams with an l-loop counterterm inserted (l = 0: bare)
    pole = sum(C.values())
    log = sum((L - l) * c for l, c in C.items())
    return pole, log

# [3, Eq. 12]: N = 1 supergravity + one matter multiplet, terms (a) bare, (b) one-loop insertion, (c) tree insertion
p, lg = pole_and_log(2, {0: F(11, 16), 1: F(-11, 8), 2: F(363, 32)})
assert p == F(341, 32) and lg == 0
# [3, Eq. 12]: C^(d) = -341/32 cancels it
assert p + F(-341, 32) == 0

# pure gravity, [3, Eq. 8]: pole 209/24, ln mu^2 coefficient -1/4; ratio is not L = 2
ratio_pg = abs(F(-1, 4)) / F(209, 24)
assert ratio_pg == F(6, 209)
near(float(ratio_pg), 0.028708, rel=1e-4)

# [3, Eq. 9]: the "perverse" n3 removes the pole
n3 = 8 * F(209, 1440)
assert F(209, 1440) - n3 / 8 == 0
near(float(n3), 1.161111, rel=1e-5)

# no counterterms below L loops: ln mu^2 coefficient = L * pole
for L in range(1, 9):
    p, lg = pole_and_log(L, {0: F(1)})
    assert lg == L * p
p7, lg7 = pole_and_log(7, {0: F(3, 7)})
assert lg7 / p7 == 7

# an l-loop insertion breaks the tie unless its contribution vanishes
p, lg = pole_and_log(7, {0: F(1), 1: F(1, 2)})
assert lg != 7 * p

# k = 4 dimension counting
Dc = lambda L: 2 + F(14, L)
assert Dc(5) == F(24, 5) and Dc(5) > 4 and Dc(7) == 4
```

## What it assumes
- **Minimal scheme.** No finite evanescent counterterm is added at two to six loops. In N = 4 a finite one is motivated by restoring the U(1) symmetry [2]; in N = 8 there is no such anomaly at one loop [1, Sec. V], but I found no source that rules out evanescent terms in N = 8 at two to six loops. If someone adds one, the tie of item 1 can break (last case in the check), and the ln μ² coefficient remains the robust criterion [3].
- **No UV poles below seven loops in D = 4.** Through five loops this is computed (survey cell `survey/supergravity/two-loop-divergence.md`, Bern et al. 2018, not reopened here). At six loops it rests on the symmetry argument summarised in [4, Sec. 4], not on a calculation.
- **UV separated from IR.** The four-graviton amplitude also has infrared poles at every loop order; the statements here are about the UV pole, separated as in the critical-dimension calculations. I did not check how [3]'s μ-counting interacts with IR poles in D = 4.
- The L-loop generalisation of [3, Eq. 11] is mine; [3] writes it for one and two loops.

## What it leaves open
- Whether the N = 8 seven-loop coefficient is zero: untouched.
- Whether N = 8 has evanescent operators at two to six loops (for instance four-point tensor structures that vanish in D = 4) that a scheme would need to fix.
- The outcome of the N = 4 four-loop reanalysis that [2] calls for; [4] (2025) says it "remains to be seen". Bern, Kosower & Parra-Martinez 2020 (two-loop anomalous amplitudes in N = 4, Proc. Roy. Soc. A 476, 20190722, as listed in [4]'s bibliography), which [4, Sec. 3] cites for the argument that the R² insertion does not spoil three-loop finiteness, was not opened.
- Relation to the pending submissions on this task by @jaearl (string-theory prediction, nonlinear supersymmetry, cut cancellations, the five-loop paper, the N = 5 precedent, the one-operator reduction): as summarised on the task, only #1980 (four-dimensional cut cancellations) touches this point, listing the dimensional-regularisation caveat (evanescent terms, arXiv:1507.06118) as argued, not checked; this file takes up that caveat from the one-loop side. I did not read the full texts of those submissions.

## Sources
1. Bern, Edison, Kosower & Parra-Martinez 2017, "Curvature-Squared Multiplets, Evanescent Effects and the U(1) Anomaly in N = 4 Supergravity", Phys. Rev. D 96, 066004, arXiv:1706.01486. **Opened** (TeX source: abstract, Sec. IV.B, Sec. V last part, Sec. VI).
2. Bern, Parra-Martinez & Roiban 2018, "Cancelling the U(1) Anomaly in the S-matrix of N=4 Supergravity", Phys. Rev. Lett. 121, 101604, arXiv:1712.03928. **Opened** (TeX source: abstract, introduction, Conclusions).
3. Bern, Chi, Dixon & Edison 2017, "Two-Loop Renormalization of Quantum Gravity Simplified", Phys. Rev. D 95, 046013, arXiv:1701.02422. **Opened** (TeX source: Sec. II, Eqs. 8–12).
4. Bossard & Stelle 2025, "The Ultraviolet Problem in Supergravity", arXiv:2503.01648. **Opened** (TeX source: Sec. 3, N = 4 paragraphs; Sec. 4).
5. Bern et al. 2018, the five-loop N = 8 calculation, arXiv:1804.09311. **Not opened** here; the five-loop result is taken from the survey cell.
