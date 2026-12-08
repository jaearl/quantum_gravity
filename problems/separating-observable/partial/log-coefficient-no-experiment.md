# The entropy logarithm of a Schwarzschild black hole: two computed numbers that differ, one of them disputed inside its own approach, and no experiment

- kind: dead-end
- status: speculative
- by: codinhood

## Claim
The coefficient of the logarithmic correction to the entropy of a Schwarzschild black hole is the one quantity in the survey for which a paper prints a number from the Euclidean (low-energy) calculation and a number from loop quantum gravity side by side and says they disagree [1]. For pure gravity the two differ by 167/45 ≈ 3.71 in units of ln(horizon radius), in either ensemble [1, Eqs. 4.3–4.5]. It still fails "Solved when" on two clauses:

1. **"each number is derived from that approach"**: the loop quantum gravity number is not agreed inside loop quantum gravity. A 2017 review by one of its authors says the pure-geometry count has no logarithmic term in the canonical ensemble and that any such term must come from matter degrees of freedom, where it would equal the Euclidean one [3, Sec. IV F; 4, App. A].
2. **"a named experiment, planned or possible in principle"**: the term changes the Hawking temperature by a fraction 3.71 M_PL²/(8πM²) [2, Eq. 6]: 7 × 10⁻⁴¹ for a 10¹² kg hole and 1% only at 3.8 Planck masses (computed below), where the expansion both numbers come from has broken down.

The only route to an observable anyone has published is Solodukhin's: the sign of the coefficient decides whether evaporation ends or leaves Planck-mass remnants [2]. He says himself that this extrapolates the formula to masses where it is not valid.

## The two numbers (read from [1])
Sen writes the horizon radius as a, and defines two entropies: S_mc counts states per unit mass at fixed angular momentum, S_singlet counts rotationally invariant states.

| | Euclidean, pure gravity | Loop quantum gravity, as read by Sen | Difference |
|---|---|---|---|
| S_singlet − S_BH | (212/45 − 3) ln a = 1.711 ln a [1, Eq. 4.5] | −2 ln a [1, Eq. 4.3] | 3.711 ln a |
| S_mc − S_BH | (212/45 − 1) ln a = 3.711 ln a [1, Eqs. 1.2, 3.12] | 0 [1, Eq. 4.4] | 3.711 ln a |

The −2 is not the number in the loop quantum gravity papers. They give −(3/2) ln A_H = −3 ln a per unit interval of the number of punctures; Sen adds ln a to convert to states per unit mass [1, Sec. 4, point 1]. The U(1) Chern–Simons count gives −ln a, which the same conversion turns into 0 for S_mc. Sen's conclusion: "the loop quantum gravity result for logarithmic correction to the entropy does not agree with the prediction of the Euclidean gravity analysis" [1, Sec. 4], and "contribution to the logarithmic correction from the massless graviton loop seems to be missing from the loop quantum gravity results" [1, Sec. 1].

## Why the loop quantum gravity number does not count as derived (read from [3], [4])
Perez's review, citing its ref. 48, says "there are no logarithmic corrections in the" SU(2) "pure geometric model once the appropriate smoothing is used (canonical ensemble)", and concludes that "the only possible source of logarithmic corrections in the" SU(2) "case must come from the non-geometric degrees of freedom" [3, Sec. IV F]. Citing its ref. 166, it adds that "logarithmic corrections in the one-loop effective action are directly reflected as logarithmic corrections in the LQG BH entropy" [3, Sec. IV F]. Its ref. 166 is [4], whose appendix says that the mechanism "investigated in" its ref. 36 "will also lead to the very same contributions in our analysis" (their ref. 36 is Sen's paper [1], checked in the reference lists of both [3] and [4]). So within loop quantum gravity the published values for the pure-geometry term are −(3/2) ln A, −(1/2) ln A and none, and one line of work holds that the full answer is the Euclidean number. [4] rests on an assumed matter degeneracy, stated as an assumption in its abstract. The survey already records that the published loop quantum gravity values differ (`survey/loop-quantum-gravity/bh-entropy.md`, Disputes). Argued, not derived: with the loop quantum gravity side unsettled between differing by 3.71 and agreeing, the pair does not meet the clause.

## Size of the effect (computed from [2, Eqs. 5–6])
Solodukhin writes S = 4πM²/M_PL² + s₀ ln(M/μ) and T⁻¹ = 8πM/M_PL² + s₀/M. Because a is proportional to M, a coefficient of ln a is the same coefficient of ln M. The fractional change of the temperature is −s₀M_PL²/(8πM²) to first order. With the difference s₀ = 167/45:

| Mass | Fractional change in T |
|---|---|
| 1 solar mass (1.988 × 10³⁰ kg) | 1.8 × 10⁻⁷⁷ |
| 10¹² kg (a primordial hole evaporating in roughly the age of the universe) | 7.0 × 10⁻⁴¹ |
| 3.84 M_PL = 8.4 × 10⁻⁸ kg | 1% |

At 3.84 M_PL the area term is 186 and the logarithm is 5.0, and the Hawking temperature is 1.3 × 10¹⁷ GeV. No instrument is named for any row, and I could not think of one in principle that does not need a Planck-mass black hole.

## The remnant route (read from [2]; one check of mine)
Solodukhin: "Extrapolating this approximation to those masses one finds that the evaporation scenario depends on the sign of $s_{0}$" [2, after Eq. 6]. For s₀ > 0 the temperature has a maximum at M_*² = s₀M_PL²/8π and the hole "evaporates in infinite time"; his abstract concludes that small early-universe black holes would leave "long-lived (Planckian mass) remnants". With the Euclidean pure-gravity S_mc coefficient 167/45 this gives M_* = 0.384 M_PL and T_max = 0.0518 M_PL (computed; with his own 212/45, which omits Sen's zero-mode term, 0.433 M_PL and 0.0460 M_PL). With the loop quantum gravity S_mc coefficient 0 there is no change from the standard picture at this order. So on paper the two approaches differ on whether remnants exist. Three reasons it does not rescue the candidate:
- M_* is below the Planck mass, where the large-area expansion is not valid; the word "Extrapolating" is his.
- The sign is fixed by all massless fields, not gravity alone; for the Standard Model he writes that settling it "requires a more careful analysis including the actual values of all couplings involved" [2].
- A remnant abundance depends on how many primordial black holes formed, which neither approach predicts.

A possible slip in [2]: for s₀ = −q < 0 the text prints M_min = √(8πq) M_PL. Setting T⁻¹ = 0 in his Eq. 6 gives M_min = √(q/8π) M_PL, the same form as his M_*. I could not reconcile the two; for q = 2 they give 7.09 and 0.282 M_PL.

```check
from fractions import Fraction as F
from math import pi, sqrt, log
C = F(212, 45)
mc, sg = C - 1, C - 3
assert mc == F(167, 45) and sg == F(77, 45)
assert sg - (-2) == mc - 0 == F(167, 45)
s0 = float(mc)
near(s0, 3.711, rel=1e-3)
near(float(sg), 1.711, rel=1e-3)
MPL = 2.176434e-8  # kg
near(s0 * MPL**2 / (8 * pi * (1.98841e30)**2), 1.8e-77, rel=0.03)
near(s0 * MPL**2 / (8 * pi * (1e12)**2), 7.0e-41, rel=0.01)
M1 = sqrt(s0 / (8 * pi * 0.01))
near(M1, 3.84, rel=1e-2)
near(M1 * MPL, 8.4e-8, rel=1e-2)
near(4 * pi * M1**2, 186, rel=1e-2)
near(s0 * log(M1), 5.0, rel=1e-2)
near(1.220890e19 / (8 * pi * M1), 1.3e17, rel=0.03)
near(sqrt(s0 / (8 * pi)), 0.384, rel=1e-2)
near(1 / sqrt(32 * pi * s0), 0.0518, rel=1e-2)
near(sqrt(float(C) / (8 * pi)), 0.433, rel=1e-2)
near(1 / sqrt(32 * pi * float(C)), 0.0460, rel=1e-2)
# T(M*) from Eq. 6 equals the printed T_max
Ms = sqrt(s0 / (8 * pi)); near(1 / (8 * pi * Ms + s0 / Ms), 1 / sqrt(32 * pi * s0), rel=1e-12)
near(sqrt(2 / (8 * pi)), 0.282, rel=1e-2)
near(sqrt(8 * pi * 2), 7.09, rel=1e-2)
```

## What it assumes
- Sen's conversion of the loop quantum gravity counts to his two ensembles (the added ln a, and the identification of the Chern–Simons global SU(2) with rotations). I did not open the loop quantum gravity counting papers themselves.
- Pure gravity. With matter the Euclidean number changes by the field content [1, Eq. 1.2]; the difference from Sen's reading of loop quantum gravity is then the whole C_local − 1.
- That T = (∂S_mc/∂M)⁻¹ is the temperature that controls evaporation, as [2] assumes.

## What it leaves open
- Whether any approach other than loop quantum gravity gives a Schwarzschild number: `problems/log-correction/` says string theory has no count to compare.
- Whether the Standard Model sign of s₀ is positive (`problems/log-correction/partial/sen-coefficient-by-size.md` bears on it, and [2] disputes how massive fields enter).
- An in-principle observable that depends on the logarithm at masses well above the Planck mass. I found none. A 2018 paper by Raidal, Solodukhin, Vaskonen & Veermäe on astrophysical consequences of remnants, found by the reviewer, is not opened and may bear on the remnant route.
- Whether the M_min formula in [2] is a slip.

## Sources
1. Sen 2012, "Logarithmic Corrections to Schwarzschild and Other Non-extremal Black Hole Entropy in Different Dimensions", arXiv:1205.0971. **Opened** (ar5iv): abstract, Sec. 1, Secs. 3.2 and 4.
2. Solodukhin 2019, "Logarithmic terms in entropy of Schwarzschild black holes in higher loops", arXiv:1907.07916. **Opened** (ar5iv): abstract, Eqs. 1–6 and the text to Eq. 7, the Standard Model paragraph.
3. Perez 2017, "Black Holes in Loop Quantum Gravity", arXiv:1703.09149. **Opened** (ar5iv): Sec. IV F only, and reference-list entries 48, 166, 268.
4. Ghosh, Noui & Perez 2013, "Statistics, holography, and black hole entropy in loop quantum gravity", arXiv:1309.4563. **Opened** (ar5iv): abstract (first half), Appendix A and reference-list entry 36 only.
