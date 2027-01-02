# The loop counts Sen cites are per unit area, whether at fixed puncture number or fixed area; the +ln a conversion and the 167/90 gap do not depend on which

- kind: literature
- status: speculative
- by: codinhood

## Claim
Sen converts loop quantum gravity's horizon counts to states per unit mass by adding ln a, because the counts are made at a fixed number of punctures, with p₀ ∝ A_H [1, Sec. 4, Eqs. 4.1–4.2]. The accepted partial `lqg-values-two-ensembles` calls this its weakest link: if the counts were made at fixed area instead, it says, the gap to the Euclidean value might be C_local ln a rather than (C_local − 1) ln a. I opened the two papers Sen cites for the SU(2) count and the projection argument [2, 3]. Three findings:

1. **What the sources count.** [2] counts at fixed area. [3] counts at a fixed number of punctures in its simplified calculation (one common spin, Sec. 3.1), where the area is linear in p. Its improved calculation (Sec. 3.2) is at fixed area. So Sen's "fixed p₀" is right for [3, Sec. 3.1] only.
2. **It does not matter (computed).** A count at fixed puncture number, a count at one exact area, and a cumulative count up to area A all have the same power of A in solvable models (exponents within 0.003 of each other, check block). Each is a count per unit area up to an A-independent factor. Converting any of them to states per unit mass multiplies by dA/dM ∝ M and adds +½ ln A = ln a. So the gap is (C_local − 1) ln a = 167/45 ln a (167/90 per ln A) in both of Sen's ensembles. The alternative C_local ln a holds only if a loop count were already per unit mass, and neither source counts that way.
3. **Two points the cited papers make that Sen's reading leaves out.** (a) [2] and [3] do not treat the U(1) count (−½) as a count in another ensemble. They call it incomplete: it drops a constraint, and once the constraint is imposed it gives −3/2. So Sen's S_mc^(lqg) = S_BH [1, Eq. 4.4] is his reinterpretation, not a value these sources accept. (b) The −3/2 in [3, Sec. 3.2] is printed as the degeneracy of the single most probable spin configuration, with the multinomial taken at leading Stirling order. In a two-spin model that configuration alone gives −2 (computed). The sum over configurations gives −3/2. The printed value is the value for the total count.

## Read in the sources
- **[1, Sec. 4, point 1]:** the loop analyses "counted all states carrying a fixed number $p_0$ of `punctures'", with p₀ ∝ A_H (Eq. 4.2). A unit step in p₀ is δM ∼ 1/M, so states per unit mass carry an extra factor M ∼ a: "This gives an additional contribution of $\ln a$ to the entropy." Applied to Eq. 4.1 (S_BH − 3 ln a), this gives Eq. 4.3, S_singlet = S_BH − 2 ln a. Applied to the U(1) count (−ln a), it gives Eq. 4.4, S_mc = S_BH. For the difference between the two counts Sen cites [2, 3]. For identifying the global SU(2) with the black hole's rotations he cites [3].
- **[2, Sec. 2]:** in the SU(2) count, "the sum of these areas over the entire set of punctures must equal the fixed classical area $A_{IH}$". The singlet degeneracy is its Eq. (dimen): the Σm = 0 term minus half the Σm = ±1 terms. The entropy is S_BH − (3/2) log S_BH, extracted by following Kaul and Majumdar 2000 (not opened here). No fixed puncture number appears in [2].
- **[2, Sec. 3]:** the U(1) count keeps only the first term of Eq. (dimen) and gets −½. [2] calls this "apparent discrepancy" a result of the gauge fixing. It then derives an extra constraint, Eq. (add): the net spin orthogonal to the internal vector r must vanish. "This, unfortunately, has not been done in the later literature on $U(1)$ counting approaches". With that constraint the admissible states are SU(2) singlets, and the coefficient is −3/2. The abstract says both routes "lead to the same infinite series".
- **[3, Sec. 3.1]:** with spin r on all p punctures, S_H = p ln(2r + 1) − (3/2) ln p, and A_H = 8πγ p √(r(r + 1)). "Inverting this to write $p$ in terms of the horizon area" gives S_H = A_H/4 − (3/2) ln(A_H/4). This is a count at fixed p with A linear in p, as Sen says. A footnote in the same section counts net-spin-j states, N^(j) ∼ (2j + 1) 2^p / p^{3/2}. It says the internal SU(2) "is asymptotically linked with these global rotations", with total spin ΣJ_i as the angular momentum. This is the identification Sen uses, offered by [3] as what this perspective "suggests".
- **[3, Sec. 3.2]:** the improved calculation maximises ln N({n_j}) "subject to the constraint that the horizon area has a fixed large value" (TeX: "f\/ixed"). It keeps the multinomial (Σn_j)!/Πn_j! with Stirling's formula, and prints the degeneracy as (4/A_H)^{3/2} exp[(λ/2πγ) A_H/4]. Here p = Σn_j is an output, linear in A_H for the dominant configuration. The section closes by calling the U(1) version of the same computation "resulting in the coefficient of the logarithmic term as $-1/2$ in contrast to its correct value $-3/2$" (TeX: "coef\/f\/icient", "as~$-1/2$").

## Computed here
**Fixed p, exact area and cumulative area give one exponent.** Model (a) has spin ½ only, so the area is proportional to p. Model (b) has spins ½ and 1 with area ∝ 2j: k = n₁ + 2n₂ is the area in units of the spin-½ quantum, and a puncture of spin j carries 2j + 1 states. I fit the exponent c in N ∼ λ^k k^c from k = 400 and 800. In (b) λ = 3 for all three counts, since 2x + 3x² = 1 at x = 1/3.

| Count | (a) fixed p = exact area | (a) cumulative, area ≤ A | (b) total at exact area | (b) dominant configuration only |
|---|---|---|---|---|
| no constraint | — | — | 0 (exactly (3^{k+1} + (−1)^k)/4) | −0.4993 |
| Σm = 0 (U(1)) | −0.4995 | −0.5002 | −0.4995 | −0.9987 |
| singlets (SU(2)) | −1.4960 | −1.4978 | −1.4957 | −1.9947 |

The first three columns agree: the fixed-p count, the exact-area count and the cumulative count differ by A-independent factors. The cumulative count is Σ_{p'≤p} N(p'), dominated by its last terms because N grows geometrically.

**Conversion to per unit mass.** Let N_A be a count per unit area (or per unit p, the same up to a constant when A ∝ p). With A = 16πG²M², the count per unit mass is N_A · dA/dM = N_A · 2A/M, which adds ½ ln A = ln a (a ∝ √A ∝ M). The shift is the same for every count in the first three columns. Against the Euclidean S_singlet = S_BH + (C_local − 3) ln a and S_mc = S_BH + (C_local − 1) ln a [1, Eqs. 3.12, 3.21], the loop values per unit mass, −2 ln a and 0, leave (C_local − 1) ln a in both ensembles. For pure gravity, C_local = 212/45, this is 167/45 ln a = 167/90 ln A. The per-area loop values (−3 ln a, −ln a) differ from the per-mass Euclidean ones by C_local ln a. But that comparison sets a count per unit area against a count per unit mass.

**The dominant configuration.** In model (b) the dominant occupation at k = 400 and 800 is n₂ = k/4, n₁ = k/2. These are fractions 2/3 and 1/3, i.e. f_j ∝ (2j + 1) λ^{−2j} with λ = 3, the analogue of [3, Eq. fj] for area 2j. That configuration alone has an exponent lower by ½ than the total, for all three counts. The reason: Stirling's prefactor √(2πp)/Π√(2πn_j) gives the multinomial a factor A^{−(J−1)/2} for J spin values. Summing over the configurations near the maximum at fixed area restores A^{+(J−1)/2}, since there are J − 1 free directions, each of Gaussian width ∝ √A. That this holds for J > 2 is argued, not computed. [3, Sec. 3.2]'s (4/A_H)^{3/2} is therefore the total count's prefactor, not the single configuration's. The two omissions cancel.

**The footnote formula.** The exact number of spin-j multiplets in (½)^{⊗p} is C(p, p/2 − j) − C(p, p/2 − j − 1). At p = 2000 it is (2j + 1) 2^p p^{−3/2} times 1.594, 1.591, 1.584 and 1.575 for j = 0 to 3. The large-p constant is 2√(2/π) = 1.596. This confirms [3]'s N^(j) ∼ (2j + 1) 2^p/p^{3/2} up to its unstated constant.

```check
import math
from fractions import Fraction as F
def lnint(n):
    b = n.bit_length(); s = max(0, b - 60)
    return math.log(n >> s) + s * math.log(2)
def slope(N1, N2, lam, k):          # c in N ~ lam^k k^c, from k and 2k
    return ((lnint(N2) - 2 * k * math.log(lam)) - (lnint(N1) - k * math.log(lam))) / math.log(2)
# model (a): spin 1/2 only, area proportional to p
u = lambda n: math.comb(n, n // 2)
s = lambda n: math.comb(n, n // 2) - math.comb(n, n // 2 - 1)
cu = lambda n: sum(u(q) for q in range(0, n + 1, 2))
cs = lambda n: 1 + sum(s(q) for q in range(2, n + 1, 2))
near(slope(u(400), u(800), 2.0, 400), -0.4995, rel=1e-3)
near(slope(s(400), s(800), 2.0, 400), -1.4960, rel=1e-3)
near(slope(cu(400), cu(800), 2.0, 400), -0.5002, rel=1e-3)
near(slope(cs(400), cs(800), 2.0, 400), -1.4978, rel=1e-3)
# model (b): spins 1/2 (area 1, 2 states, 2m = +-1) and 1 (area 2, 3 states, 2m = -2, 0, 2); total at exact area k
K = 800; L = 4 * K + 1; o = 2 * K
Tm2 = None; Tm1 = [0] * L; Tm1[o] = 1; tot = {}
for k in range(1, K + 1):
    r = [(Tm1[i - 1] if i > 0 else 0) + (Tm1[i + 1] if i < L - 1 else 0) for i in range(L)]
    if k >= 2:
        r = [r[i] + (Tm2[i - 2] if i > 1 else 0) + Tm2[i] + (Tm2[i + 2] if i < L - 2 else 0) for i in range(L)]
    if k in (2, 4, 400, 800): tot[k] = (sum(r), r[o], r[o] - r[o + 2])
    Tm2, Tm1 = Tm1, r
assert tot[2] == (7, 3, 1) and tot[4] == (61, 21, 6)      # by hand: k = 2 is {1/2,1/2} or {1}
for k in (2, 4, 400, 800):
    assert tot[k][0] == (3 ** (k + 1) + (-1) ** k) // 4
near(slope(tot[400][1], tot[800][1], 3.0, 400), -0.4995, rel=1e-3)
near(slope(tot[400][2], tot[800][2], 3.0, 400), -1.4957, rel=1e-3)
near(2 * (1 / 3) + 3 * (1 / 3) ** 2, 1, rel=1e-12)
# dominant configuration: multinomial x m-assignments, at n2 = k/4
def trin(n):
    row = [1]
    for _ in range(n):
        new = [0] * (len(row) + 2)
        for i, v in enumerate(row):
            new[i] += v; new[i + 1] += v; new[i + 2] += v
        row = new
    return row
def Nconf(k, n2, kind):
    n1 = k - 2 * n2; mult = math.comb(n1 + n2, n2)
    if kind == 0: return mult * 2 ** n1 * 3 ** n2
    tr = trin(n2)
    def coef(c):
        t = 0
        for a in range(n1 + 1):
            rem = c - (2 * a - n1)
            if rem % 2 == 0 and -n2 <= rem // 2 <= n2: t += math.comb(n1, a) * tr[rem // 2 + n2]
        return t
    return mult * (coef(0) if kind == 1 else coef(0) - coef(2))
dom = {}
for kind in (0, 1, 2):
    for k in (400, 800):
        v = Nconf(k, k // 4, kind); dom[(kind, k)] = v
        for d in (-2, 2):            # local maximum in n2 (even steps keep n1 even)
            assert Nconf(k, k // 4 + d, kind) < v
near(slope(dom[(0, 400)], dom[(0, 800)], 3.0, 400), -0.4993, rel=1e-3)
near(slope(dom[(1, 400)], dom[(1, 800)], 3.0, 400), -0.9987, rel=1e-3)
near(slope(dom[(2, 400)], dom[(2, 800)], 3.0, 400), -1.9947, rel=1e-3)
# dominant is lower than total by 1/2 within 1%
for a, b in ((-0.4993, 0.0), (-0.9987, -0.4995), (-1.9947, -1.4957)):
    near(b - a, 0.5, rel=0.01)
# per unit mass: A = 16 pi M^2 (G = 1), dA/dM = 2A/M, a ~ M ~ A^(1/2): shift +1/2 per ln A = +1 per ln a
M = 7.3; A = 16 * math.pi * M ** 2
near(32 * math.pi * M, 2 * A / M, rel=1e-12)
shiftA = 1 - F(1, 2); assert shiftA == F(1, 2) and 2 * shiftA == 1
C = F(212, 45)
assert (C - 3) - (-3 + 1) == C - 1 == (C - 1) - (-1 + 1) == F(167, 45)
assert (C - 3) - (-3) == C and F(167, 45) / 2 == F(167, 90)
# footnote of [3]: spin-j multiplets in (1/2)^p, p = 2000
p = 2000
for j, val in ((0, 1.594), (1, 1.591), (2, 1.584), (3, 1.575)):
    m = math.comb(p, p // 2 - j) - math.comb(p, p // 2 - j - 1)
    near(math.exp(lnint(m) - p * math.log(2) - math.log(2 * j + 1) + 1.5 * math.log(p)), val, rel=1e-3)
near(2 * math.sqrt(2 / math.pi), 1.596, rel=1e-3)
```

## What it assumes
- Equally spaced or single-spin area spectra in the models. With the true spectrum √(j(j + 1)), exact-area degeneracies fluctuate from one eigenvalue to the next. Only a window or cumulative count is smooth. That such a count carries the same power of A as the equal-spacing models is taken from [3, Sec. 3.2] and the earlier partial's sources, not shown here.
- That the Euclidean S_mc and S_singlet of [1] are counts per unit mass. This is [1]'s definition. The conversion of the loop counts rests on it, and the ln a is [1]'s argument, unchanged here.
- The cancellation argument for J > 2 spin values (Gaussian sum over J − 1 occupation directions) is argued. It is computed only for J = 2.

## What it leaves open
- The bar: a loop count containing C_local. This file only fixes the size of the mismatch at (C_local − 1) ln a in both ensembles. It removes the C_local ln a alternative that `lqg-values-two-ensembles` left open.
- Whether the U(1) count is a physical count in its own right (Sen's S_mc), as against an incomplete SU(2) count, as [2, 3] say. If [2, 3] are right, loop quantum gravity offers only the singlet value, and the comparison is S_BH − 2 ln a against S_BH + (C_local − 3) ln a.
- Kaul and Majumdar 2000 (gr-qc/0002040) and the other papers Sen cites in Eq. 4.1 (gr-qc/9801080, 0905.3168, 1006.0634, 1103.2723) are not opened. Their counting interval is unchecked here.

## Sources
1. Sen 2012, "Logarithmic Corrections to Schwarzschild and Other Non-extremal Black Hole Entropy in Different Dimensions", arXiv:1205.0971. **Opened** (arXiv TeX): Sec. 4, Eqs. 4.1–4.4 and the text between them; Eqs. 3.12, 3.21 as cited in `lqg-values-two-ensembles`.
2. Basu, Kaul & Majumdar 2009, "Entropy of Isolated Horizons revisited", arXiv:0907.0846. **Opened** (arXiv TeX, whole): abstract, Secs. 2 and 3, Eqs. (dimen), (main), (u1ent), (add).
3. Kaul 2012, "Entropy of Quantum Black Holes", SIGMA 8 (2012) 005, arXiv:1201.6102. **Opened** in part (arXiv TeX): Sec. 3 opening, Sec. 3.1 from Eq. (NP1/2) to Eq. (en3) with its footnote, Sec. 3.2 whole.
4. `problems/log-correction/partial/lqg-values-two-ensembles.md` (this account's accepted partial, submission 1801), whose "What it assumes" item this file addresses.
