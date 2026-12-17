# Group field theory's horizon count with its matter frame: the content is stated, the 2018 logarithm is reused, and the gap to the Euclidean value stays

- kind: literature
- status: speculative
- by: codinhood

## Claim
Oriti & Wang 2023 [1] is the first group field theory (GFT) horizon count that names its field content: quantum geometry coupled to four scalar fields used as a reference frame (one clock, three rods). It does not redo the count. It restates the 2018 result S = A_H/4 − (3/2) log(A_H/ℓ_P²) of Oriti, Pranzetti & Sindoni [2] for three equally structured layers, and calls the logarithm "consistent with result in LQG". The accepted partial `gft-condensate-count-logarithm.md` shows that [2]'s graph count with l = 3 layers gives −9/2, not −3/2; [1] inherits the printed value.

Computed here: with that content the Euclidean target barely moves. Each massless minimally coupled free scalar adds 2/90 to Sen's C_local [3, Eq. 1.2], so with one to four frame scalars counted the mixed-ensemble coefficient per ln A is 71/30 to 12/5 (2.367 to 2.400), against 106/45 = 2.356 for pure gravity. Per unit mass the GFT count gives −1 (as printed) or −4 (corrected), so the gap is 3.37 to 6.40 per ln A, whichever of the four scalars are counted. The matter frame does not close it; the count stays at the level of `gft-condensate-count-logarithm.md`.

## Read in the source
- **Content.** [1, Sec. 1]: "Localizing a point in four-dimensional spacetime needs four scalar fields, one as a clock while three as rods, so we will work with GFT states for quantum geometry coupled to four scalar fields." The GFT field becomes a map SU(2)⁴ × ℝ⁴ → ℂ.
- **Which scalars are free.** [1, Sec. 3.1] writes the scalar action with mass, non-minimal coupling α̃ and potential V, and takes α̃ = 0 ("minimally coupled"). For the clock φ₀ it concludes that "both potential and mass should vanish", with solution φ₀ = β₀t, β₀² ≪ 1 so that the backreaction is negligible. The radial rod φ₁ needs a potential, V′(φ₁) = β₁(2r − 3GM)/(r²√f(r)), with V ≃ 0 at large r and V ≃ β₁² ln φ₁ near the horizon (same section). The angular rods φ₂, φ₃ are left unsolved: "there is no need to find all scalar fields".
- **The entropy.** [1, Sec. 2.5]: "the scalar fields degrees of freedom do not affect the entanglement structure of the states", so the shell entropy is again a count of graphs. The horizon is imposed by maximal entropy at fixed total area, computed "straightforwardly if the combinatorial structures of the three layers are the same", with details referred to [2]. The result printed is S(A_H) ≃ A_H/(4ℓ_P) − (3/2) log(A_H/ℓ_P²) (the ℓ_P in the area term lacks its square as printed), followed by "The logarithm correction is consistent with result in LQG", citing Kaul & Majumdar, Livine & Terno, and Engle, Noui, Perez & Pranzetti.
- **The count it inherits.** [2, Sec. "Combinatorial Contribution: Graph Counting"]: 𝒩 = ((2n−2)!/(n!(n−1)!))^l (Eq. G), with "we will set $l=3$", and the Stirling line printed as 2nl log 2 − (l/2) log n.
- **The Euclidean side.** [3, Eq. 1.2]: C_local = (1/90)(2n_S − 26n_V + 7n_F − (233/2)n_{3/2} + 424), for massless fields "all minimally coupled to gravity without any other interactions"; "The last term 424 is the contribution from the graviton loop."

## Computed here
1. **The l = 3 logarithm (recomputed).** (2n−2)!/(n!(n−1)!) is the Catalan number C_{n−1}, whose logarithm is 2n log 2 − (3/2) log n + O(1). Three layers give −(9/2) log n, not −(3/2) log n; numerically the slope of log 𝒩 − 6n log 2 against log n is −4.50008 at n = 10⁴ and −4.5000008 at n = 10⁶ (check block). This repeats the accepted partial; it is here because [1] now relies on the same line.
2. **Euclidean target with the frame.** C_local = (424 + 2n_S)/90. Per ln A in Sen's mixed ensemble (fixed mass, angular momenta summed, coefficient C_local/2, as used in `gft-condensate-count-logarithm.md`):

   | scalars counted | C_local | per ln A (k = 0) | k = 1 | k = 3 |
   |---|---|---|---|---|
   | 0 (pure gravity) | 212/45 | 106/45 = 2.356 | 167/90 | 77/90 |
   | 1 (the clock only) | 71/15 | 71/30 = 2.367 | 28/15 | 13/15 |
   | 4 (all frame fields) | 24/5 | 12/5 = 2.400 | 19/10 | 9/10 |

   The columns k = 1, 3 are Sen's fixed-J₃ and rotationally invariant ensembles, (C_local − k)/2 per ln A (`sen-coefficient-by-size.md`).
3. **Which row applies (argued).** [3]'s formula requires free fields. Only the clock is free and massless in [1]. The radial rod has a potential that is negligible at large r but not near the horizon, so it is outside Eq. 1.2's domain; the angular rods are unspecified. The table brackets every choice: the target lies in [71/30, 12/5] if the clock counts, and adding or dropping a scalar moves it by 1/90 = 0.011 per ln A.
4. **Gap.** A GFT count at fixed graph size n, with A ∝ n, gains +½ ln A under Sen's conversion to states per unit mass (`gft-condensate-count-logarithm.md`, `lqg-values-two-ensembles.md`). So [1]'s printed −3/2 becomes −1, and the corrected −9/2 becomes −4. Against the k = 0 target the gap is 3.37 to 3.40 (printed) or 6.37 to 6.40 (corrected) per ln A. The sign is opposite in every row and every ensemble of the table.
5. **The LQG agreement (argued).** The agreement [1] reports is between its printed −3/2 and loop quantum gravity's −3/2. With the corrected count it fails (−9/2). It is also not like for like: LQG's −3/2 is the SU(2)-singlet count with three constraints, and −½ with one (`lqg-values-two-ensembles.md`), while the GFT count imposes no rotation constraint (`gft-condensate-count-logarithm.md`).

```check
from fractions import Fraction as F
import math
C = lambda nS: F(1, 90) * (2 * nS + 424)      # Sen Eq. 1.2, gravity plus nS free massless scalars
assert C(0) == F(212, 45) and C(1) == F(71, 15) and C(4) == F(24, 5)
assert C(0) / 2 == F(106, 45) and C(1) / 2 == F(71, 30) and C(4) / 2 == F(12, 5)
assert (C(0) - 1) / 2 == F(167, 90) and (C(1) - 1) / 2 == F(28, 15) and (C(4) - 1) / 2 == F(19, 10)
assert (C(0) - 3) / 2 == F(77, 90) and (C(1) - 3) / 2 == F(13, 15) and (C(4) - 3) / 2 == F(9, 10)
assert C(1) / 2 - C(0) / 2 == F(1, 90)        # one scalar moves the target by 1/90 per ln A
near(float(C(0) / 2), 2.356, rel=1e-3); near(float(C(1) / 2), 2.367, rel=1e-3); near(float(C(4) / 2), 2.400, rel=1e-3)
# 1801.01479 Eq. G with l = 3: N = Catalan(n-1)^3; slope of log N - 6 n log 2 against log n
def lnN(n, l=3):
    return l * (math.lgamma(2 * n - 1) - math.lgamma(n + 1) - math.lgamma(n))
for n in (10**4, 10**6):
    slope = (lnN(2 * n) - 6 * (2 * n) * math.log(2) - lnN(n) + 6 * n * math.log(2)) / math.log(2)
    near(slope, -4.5, rel=1e-4)
# per unit mass: + 1/2 ln A; gaps to the k = 0 target
printed, corrected = F(-3, 2) + F(1, 2), F(-9, 2) + F(1, 2)
assert printed == -1 and corrected == -4
near(float(C(1) / 2 - printed), 3.367, rel=1e-3); near(float(C(4) / 2 - printed), 3.40, rel=1e-3)
near(float(C(1) / 2 - corrected), 6.367, rel=1e-3); near(float(C(4) / 2 - corrected), 6.40, rel=1e-3)
for nS in range(5):
    for k in (0, 1, 3):
        assert (C(nS) - k) / 2 > 0 > printed    # opposite sign in every row and ensemble
```

## What it assumes
- A_H ∝ n for the GFT shell (area additive in the number of quanta), as in [2] and the accepted partial; [1] states it only through [2].
- Sen's conversion from a fixed-size count to states per unit mass (+½ ln A), and the choice of the mixed ensemble, are readings carried over from `gft-condensate-count-logarithm.md`, not statements of [1].
- The frame scalars are test fields (β² ≪ 1 in [1]); Sen's free-field coefficient does not depend on the field's normalisation.
- Sen's values are taken from [3] Eq. 1.2, reopened for this file; the per-ensemble shifts k = 0, 1, 3 are from `sen-coefficient-by-size.md` (not reopened here).

## What it leaves open
- A GFT count that is not a restatement: one with the corrected −9/2, a horizon condition other than maximal entropy (the accepted partial found the stationary point is a minimum along fixed area), or a count that includes the scalar data on the vertices.
- Whether the interacting rod and the unspecified angular rods should count in the Euclidean target at all; the table shows it matters at the 0.01 level only.
- arXiv:1808.10469, returned by the web search for this file, was not opened.

## Sources
1. D. Oriti & Y.-L. Wang, "Spherically-symmetric geometries in a matter reference frame as quantum gravity condensate microstates", arXiv:2305.18902 (v2 TeX, GFT-BH_V2.tex). **Opened**: Sec. 1 (field content), Sec. 2.5 (gluing of shells and the entropy), Sec. 3.1 (Klein–Gordon equations), and the bibliography entries for the LQG citations.
2. D. Oriti, D. Pranzetti & L. Sindoni, "Black Holes as Quantum Gravity Condensates", arXiv:1801.01479. **Opened** (TeX, ih-long-final-1.tex): Sec. "Combinatorial Contribution: Graph Counting", Eq. G and the Stirling line after it.
3. A. Sen, "Logarithmic Corrections to Schwarzschild and Other Non-extremal Black Hole Entropy in Different Dimensions", arXiv:1205.0971. **Opened** (TeX, main.tex): Eq. 1.2 (label eclocfinint) and the sentences after it.
4. R. K. Kaul & P. Majumdar; E. R. Livine & D. R. Terno; J. Engle, K. Noui, A. Perez & D. Pranzetti: the LQG papers [1] cites. **Not opened**; their values are those recorded in `lqg-values-two-ensembles.md`.
