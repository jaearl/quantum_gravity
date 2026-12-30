# Loop quantum gravity's −½ ln A and −3/2 ln A are one count in two ensembles; both miss the Euclidean value by the same 167/90 ln A

- kind: literature
- status: speculative
- by: codinhood

## Claim
The problem statement says loop quantum gravity's published values differ from each other and from the Euclidean result. The first half has a published resolution that the survey cell and the first partial do not record: the two values count different sets of states. The U(1) count [2] keeps states whose spin projections sum to zero (one constraint), the SU(2) count [3] keeps singlets (three constraints), and each constraint costs ½ ln A. Sen spells this out and translates both into his ensembles [1, Sec. 4]. After his conversion to states per unit mass, loop quantum gravity gives no logarithm at fixed J₃ and −2 ln a for singlets, where the Euclidean method gives (C_local − 1) ln a and (C_local − 3) ln a. So the two loop values agree with each other, and each differs from the Euclidean result by the same amount, (C_local − 1) ln a: for pure gravity 167/45 ln a, that is 167/90 ln A_H. The gap is not the graviton loop's 212/45 alone; one unit of it comes from Sen's change of counting interval. A third published value exists: Mitra finds no logarithm at all in the SU(2) theory if the Chern–Simons level is held fixed [4].

Computed here (check block): in two exactly solvable models of the horizon count, the logarithmic coefficient is −½ with one constraint and −3/2 with three, and it does not depend on whether a puncture of spin j carries 2 or 2j + 1 states. That is the statement the sources make, reproduced with exact integers; it is not a count with the true area spectrum.

## Derived in the sources
| Count | States kept | Published log term | In Sen's ensembles, per unit mass [1, Eqs. 4.3–4.4] | Euclidean, same ensemble [1, Eqs. 3.12, 3.21, D = 4] |
|---|---|---|---|---|
| U(1) [2] | Σ m_i = 0 | −½ ln A = −ln a | S_mc = S_BH (no logarithm) | S_BH + (C_local − 1) ln a |
| SU(2), level → ∞ [3] | singlets | −3/2 ln A = −3 ln a | S_singlet = S_BH − 2 ln a | S_BH + (C_local − 3) ln a |
| SU(2), level fixed [4] | singlets | none | not discussed by [1] | — |

- **The two values.** [2] ends: "resolve the controversy (summarized in [ 17 ] ) about the coefficient of the logarithmic term fixing it to $-\frac{1}{2}$" (after its Eq. 39). [3] reports that its computations "confirm the values of the Immirzi parameter and the $-3/2$ coefficient of the logarithmic term given by the new proposal of" Engle, Noui and Perez.
- **Why they differ.** [1]: "The difference between this and the computation based on SU(2) Chern-Simons theory can be traced to the different projections used in the two computations under the global part of the SU(2) Chern-Simons gauge group". If that group is the rotation group, the SU(2) count has total angular momentum zero and the U(1) count has "$J_{3}=0$ but arbitrary $\sum_{i}J_{i}J_{i}$". [4] says the same from inside the approach: in the U(1) theory "the correction comes from a different source there, namely from the spin projection constraint".
- **The change of interval.** The loop counts are at a fixed number of punctures, which [1] takes proportional to the area; an interval of one puncture is a mass interval of order 1/M, so states per unit mass are more numerous by a factor of order a: "This gives an additional contribution of $\ln a$ to the entropy."
- **The comparison.** With that term, [1, Eq. 4.4] is S_mc = S_BH, "Note that there are no logarithmic corrections to $S_{\rm mc}$ in loop quantum gravity.", and [1, Eq. 4.3] is S_singlet = S_BH − 2 ln a. The two are consistent with each other, since going from fixed J₃ to singlets costs 2 ln a in [1]'s own formulas. Against [1, Eq. 4.5], S_singlet = S_BH + (C_local − 3) ln a with C_local = 212/45, [1] concludes that the loop result "does not agree with the prediction of the Euclidean gravity analysis".
- **Fixed level.** [4]: "For finite $k$ , the summation collapses to one or two terms and neither suppression factor appears, so that there is no logarithmic correction." It adds that the U(1) logarithm would remain at finite level.

## Computed here
**The size of the gap.** Subtracting the last two columns of the table gives (C_local − 1) ln a in both rows. For pure gravity that is 212/45 − 1 = 167/45 per ln a, or 167/90 = 1.86 per ln A_H. If the change of interval is not applied, the gap is C_local itself, 212/45 per ln a, and the loop values then equal the Euclidean ones with C_local set to zero: −1 and −3 are exactly the ensemble terms of [1, Eqs. 3.12, 3.21]. Which reading is right depends on whether the loop count is per unit puncture number or per unit mass; [1] argues for the second. For the content of an astrophysical hole in `sen-coefficient-by-size.md` (C_local = 199/45) the gap is 154/45 per ln a.

**Two solvable models.** (a) All punctures have spin ½: with n punctures the states with Σm = 0 number C(n, n/2) and the singlets number C(n, n/2) − C(n, n/2 − 1). (b) All spins allowed, with the area replaced by the equally spaced Σ 2j_i = k: the generating function of ordered puncture sequences, with z marking 2m, is (1 − xw + x²)/(1 − 2xw + 2x²) for 2j + 1 states per puncture and (1 − xw + x²)/(1 − 2xw + 3x²) for two states per puncture (m = ±j only, the labelling of [2]), where w = z + 1/z. The coefficient of z⁰ counts Σm = 0; the coefficient of z⁰ minus that of z² counts singlets. Writing the count as λ^k k^c, the exponent c estimated from k = 400 and 800 is:

| Model | Σm = 0 | singlets |
|---|---|---|
| spin ½ only (n = 400, 800) | −0.4995 | −1.4960 |
| all spins, two states per label | −0.4994 | not defined |
| all spins, 2j + 1 states | −0.4996 | −1.4959 |

The growth rates are λ = 2, 3 and 2 + √2. Going to k = 1600 moves the estimates to −0.4997, −0.4998 and −1.4979 (my script; not in the block, which stops at 800 to stay fast). The generating functions were checked against direct enumeration for k up to 10 (also outside the block).

```check
import math
def lnint(n):
    b = n.bit_length(); s = max(0, b - 60)
    return math.log(n >> s) + s * math.log(2)
def series(c2, kmax, want):
    # T_k = 2 w T_{k-1} - c2 T_{k-2} + [k=0] - w [k=1] + [k=2], w = z + 1/z; list index = power of z + kmax
    L = 2 * kmax + 1; o = kmax; Tm2 = Tm1 = None; out = {}
    for k in range(kmax + 1):
        T = [0] * L
        if k >= 1:
            a = Tm1
            T = [2 * ((a[i - 1] if i > 0 else 0) + (a[i + 1] if i < L - 1 else 0)) for i in range(L)]
        if k >= 2:
            T = [T[i] - c2 * Tm2[i] for i in range(L)]
        if k == 0: T[o] += 1
        if k == 1: T[o - 1] -= 1; T[o + 1] -= 1
        if k == 2: T[o] += 1
        if k in want: out[k] = (T[o], T[o + 2])
        Tm2, Tm1 = Tm1, T
    return out
dl = series(3, 800, {2, 4, 6, 400, 800}); ch = series(2, 800, {2, 4, 6, 400, 800})
# small cases, counted by hand: k = 2 gives 2 / 3 / 1; enumeration gives 14 / 26 / 6 at k = 4 and 106 / 252 / 44 at k = 6
assert (dl[2][0], ch[2][0], ch[2][0] - ch[2][1]) == (2, 3, 1)
assert (dl[4][0], ch[4][0], ch[4][0] - ch[4][1]) == (14, 26, 6)
assert (dl[6][0], ch[6][0], ch[6][0] - ch[6][1]) == (106, 252, 44)
def slope(N1, N2, lam, k):          # exponent c in N ~ lam^k k^c from k and 2k
    return ((lnint(N2) - 2 * k * math.log(lam)) - (lnint(N1) - k * math.log(lam))) / math.log(2)
near(slope(dl[400][0], dl[800][0], 3.0, 400), -0.4994, rel=1e-3)
near(slope(ch[400][0], ch[800][0], 2 + math.sqrt(2), 400), -0.4996, rel=1e-3)
near(slope(ch[400][0] - ch[400][1], ch[800][0] - ch[800][1], 2 + math.sqrt(2), 400), -1.4959, rel=1e-3)
# spin 1/2 only
u = lambda n: math.comb(n, n // 2); s = lambda n: math.comb(n, n // 2) - math.comb(n, n // 2 - 1)
near(slope(u(400), u(800), 2.0, 400), -0.4995, rel=1e-3); near(slope(s(400), s(800), 2.0, 400), -1.4960, rel=1e-3)
# within 1% of -1/2 and -3/2
for c, t in ((-0.4994, -0.5), (-0.4996, -0.5), (-1.4959, -1.5), (-0.4995, -0.5), (-1.4960, -1.5)):
    near(c, t, rel=0.01)
# growth rates: 2 x^d summed = 1 at x = 1/3; (d + 1) x^d summed = 1 at x = 1 - 1/sqrt(2)
near(2 * (1 / 3) / (1 - 1 / 3), 1, rel=1e-12); x = 1 - 1 / math.sqrt(2); near(1 / (1 - x)**2 - 1, 1, rel=1e-12); near(1 / x, 2 + math.sqrt(2), rel=1e-12)
# Sen's ensembles at D = 4: mc has N_C = 1, singlet N_R = 3; loop values after adding ln a
from fractions import Fraction as F
C = F(212, 45); lqg_mc = -1 + 1; lqg_singlet = -3 + 1
assert (C - 1) - lqg_mc == F(167, 45) and (C - 3) - lqg_singlet == F(167, 45)
assert lqg_mc - lqg_singlet == 2 and (C - 1) - (C - 3) == 2
near(float(F(167, 90)), 1.86, rel=0.005)
assert F(199, 45) - 1 == F(154, 45)
# log A versus log a: A is proportional to a^2
assert F(-1, 2) * 2 == -1 and F(-3, 2) * 2 == -3
```

## What it assumes
- [1]'s identification of the global SU(2) of the horizon Chern–Simons theory with the rotation group of the hole, which [1] takes from a loop-quantum-gravity source it cites ("If we identify the global part of the SU(2) group as the rotational isometry of the black hole"). Without it the two loop counts still differ by the number of constraints, but they are not Sen's two ensembles.
- [1]'s change of interval (+ln a). It is one sentence of argument in [1]; I found no loop-quantum-gravity paper that accepts or disputes it.
- [1] describes the loop counts as made at a fixed number of punctures (its Eq. 4.2, p₀ ∝ A_H, from the SU(2) Chern–Simons literature), while [2] and [3] count at fixed area. This is the weakest link in the 167/45: it decides between a gap of (C_local − 1) ln a and C_local ln a (moved here from the author's notes on filing, as review 1822 asked).
- The models in the check block have an equally spaced spectrum or a single spin. The true spectrum, √(j(j + 1)), changes the growth rate and the Immirzi parameter; [2] and [3] are the sources for the statement that it does not change the exponents.

## What it leaves open
- The bar: a loop count that contains the term C_local, or a proof that it cannot. Nothing here supplies it. What this file changes is the size and the meaning of the mismatch: the two loop values are not in conflict, and the number to explain is C_local − 1 (or C_local), the same in both ensembles.
- Whether the fixed-level count of [4] is the physical one. With it, and with [1]'s change of interval, the loop singlet entropy would be S_BH + ln a, and the gap to the Euclidean value would be (C_local − 4) ln a = 32/45 ln a for pure gravity (my arithmetic; neither source makes this comparison).
- A reply to [1] from the loop side. One web search found none; the survey cell's reviewer also found none.

## Sources
1. Sen 2012, "Logarithmic Corrections to Schwarzschild and Other Non-extremal Black Hole Entropy in Different Dimensions", arXiv:1205.0971. **Opened** (ar5iv): Sec. 3 around Eqs. 3.9–3.21, Sec. 4 whole.
2. Meissner 2004, "Black hole entropy in Loop Quantum Gravity", arXiv:gr-qc/0407052. **Opened** (ar5iv): Eqs. 5–11 and the text around them, Eq. 39 and the sentence after it.
3. Agulló, Barbero, Borja, Díaz-Polo & Villaseñor 2009, "The combinatorics of the SU(2) black hole entropy in loop quantum gravity", arXiv:0906.4529. **Opened** in part (ar5iv): abstract, first paragraph, the asymptotic formulas for the two counts, the closing paragraph.
4. Mitra 2011, "Area law for black hole entropy in the SU(2) quantum geometry approach", arXiv:1107.4605. **Opened** in part (ar5iv): abstract and the last four paragraphs.
