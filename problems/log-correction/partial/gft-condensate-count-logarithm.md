# Group field theory's condensate horizon count: its logarithm is +ln A in one paper and −3/2 ln A in the next, and the second should read −9/2 ln A

- kind: step
- status: speculative
- by: codinhood

## Claim
Group field theory (GFT) has two published horizon entropies from one construction. Both are counts at a fixed number of vertices n, and they are not in the repository. Oriti, Pranzetti & Sindoni [1] (arXiv 2015) count 2^{2n}(2n + 1) horizon graphs and get S ≈ 2λA + ln(A/a), a logarithm with coefficient +1. Their 2018 paper [2] counts the graphs again, finds powers of Catalan numbers, and prints S ≈ A/4ℓ_P² − (3/2) ln(A/ℓ_P²). It says the −3/2 matches loop quantum gravity.

Three points are computed here:
1. **Stirling slip.** [2]'s own count, N = C_{n−1}^l (Eq. G), has ln N = 2nl ln 2 − (3l/2) ln n + O(1), not − (l/2) ln n as printed. With [2]'s choice l = 3 the logarithm is −9/2 ln A, not −3/2. The printed −3/2 is what the corrected formula gives for l = 1.
2. **The maximum is not a maximum.** Both papers fix the area term by extremising S(n, a) at fixed area A = 2an. The stationary point they use is a minimum along the fixed-area line. With their own Δ(a) = c₀e^{2λan}, linear in a, f''(a) > 0. With Δ ≥ 1, which [2] expects, the entropy at fixed area grows without bound as a → 0. If Δ is a fixed function of a alone, the stationary entropy is 2√(l ln 2 κA) + O(ln A), not an area law. The area law needs the single-vertex degeneracy to grow as e^{λA} with the total area. [1] and [2] both obtain that by solving for Δ.
3. **Against the Euclidean value.** Neither count imposes an angular-momentum constraint, so the natural comparison is Sen's mixed ensemble, 212/45 ln a = 106/45 ln A for pure gravity. Per unit mass (Sen's conversion, + ½ ln A), GFT gives +3/2 [1], −1 ([2] as printed) or −4 ([2] corrected) per ln A. None is 106/45 = 2.36. Neither paper names the field content or the ensemble.

## Read in the source
- **[1], Eq. nu.** The number of horizon graphs with n + 1 black and n + 1 white vertices is Σ_{m=0}^{2n} (2n + 1)!/(m!(2n − m)!) = 2^{2n}(2n + 1). The vertices are treated as indistinguishable. Times the single-vertex degeneracy Δ(a), the Boltzmann entropy is Eq. SB: S(n, a) = 2n log 2 + log(2n + 1) + log Δ(a).
- **[1], extremisation.** Σ(n, a, λ) = S(n, a) + λ(A_H − 2an), varied in a, n and λ, gives "$a=\log(2)/\lambda, \Delta= c_0 \exp{(\lambda \AIH)},$" and Eq. entropy, S(A_H, λ) ~ 2λA_H + log(A_H/a). Setting λ = 1/8ℓ_P² gives A/4. [1] does not fix Δ(a) from a count: "we use one of the equations to determine $\Delta(a)$".
- **[1], on the logarithm.** Its coefficient "depends directly on the form of the refinement operators". For mixtures over n, "the numerical coefficient of the log  term  changes due to its  combinatorial origin".
- **[2], Sec. "Combinatorial Contribution: Graph Counting".** Refinement moves insert melons on links of colours 2 and 4. The generating function obeys G(u) = 1/(1 + uG(u)), which is "the generating function for the Catalan numbers". Eq. G is N = ((2n − 2)!/(n!(n − 1)!))^l, with l = 3 layers refined independently. "by means of the Stirling formula": ln N = 2nl log 2 − (l/2) log n.
- **[2], Sec. "Full Entropy: from Macro to Micro".** The same Σ as [1] gives Eq. a, a = l log 2/λ, and Eq. Delta, Δ = c₀ exp(2λan) = c₀ exp(λA_IH). The entropy is S ≈ 2λA_IH − (l/2) log(A_IH/ℓ_P²). λ ≈ 1/8ℓ_P² follows from β_U = 8πℓ ∂S/∂A_IH ≈ 16πℓλ. The final Eq. entropy is A_IH/4ℓ_P² − (3/2) log(A_IH/ℓ_P²), and "it matches the result of previous calculations in LQG". A footnote says the count is at fixed n: "If the number of vertices were not fixed, an additional contribution should be added". [2] expects Δ(0) ~ 1 and Δ(a) growing for a > 0. With c₀ = 1 it writes Δ(a) ~ 1 + λa.

## Computed here
**1. The counts.** [1]'s Eq. nu holds exactly: each term is (2n + 1)·C(2n, m) (checked for n = 1 to 29). [2]'s Eq. G is a Catalan number to the power l: (2n − 2)!/(n!(n − 1)!) = C_{n−1}, giving 1, 1, 2, 5, 14, 42, 132, 429 for n = 1 to 8. Stirling gives C_k ~ 4^k/(√π k^{3/2}), so

ln C_{n−1} = 2n ln 2 − (3/2) ln n − ln(4√π) + O(1/n).

The local exponent [ln C_{2n−1} − 4n ln 2 − (ln C_{n−1} − 2n ln 2)]/ln 2 is −1.50027 at n = 10³ and −1.500003 at n = 10⁵. So ln N = 2nl ln 2 − (3l/2) ln n + O(1). [2] prints − (l/2) ln n, so its log coefficient is too small by a factor of 3. At the stationary point a = l ln 2/λ is fixed, so n = A/(2a) ∝ A and ln n = ln A + const. For l = 3 the logarithm is −9/2 ln A. For l = 1 it is −3/2 ln A, the printed value. The other parts of [2]'s result do not depend on the slip: 2nl ln 2 → 2λA and λ = 1/8ℓ_P² → A/4.

**2. The extremum.** Put the constraint n = A/(2a) into S. Write ln Δ(a) = κa, which is [2]'s Eq. Delta with κ = 2λn held fixed while a varies, as in [2]'s Eq. con3. Then

f(a) = l ln 2 · A/a + κa + c ln(A/2a) + const,

where c = +1 for [1] (with l = 1) and c = −3l/2 for [2] corrected. Then f'(a) = 0 gives a* ≈ √(l ln 2 · A/κ) for large A. With κ = 2λn* = λA/a*, this is a* = l ln 2/λ, [2]'s Eq. a. So the papers' point is this stationary point. f''(a*) = 2 l ln 2 · A/a*³ + c/a*² > 0 at large A: it is a minimum of the entropy along the fixed-area line, not a maximum. More generally, if Δ(a) ≥ 1, as [2] expects, then f(a) ≥ l ln 2 · A/a + c ln(A/2a) → ∞ as a → 0. The fixed-area entropy then has no finite maximum: it is dominated by ever finer graphs. If κ is a constant, that is, Δ depends on a alone, then f(a*) = 2√(l ln 2 · κA) + (c/2) ln A + const. That grows as √A, not as A. The area law appears only for κ = λ²A/(l ln 2), a single-vertex degeneracy that grows with the total horizon area. In [1] and [2], half the area term (λA from ln Δ) is this solved-for Δ. The other half (2nl ln 2) is the graph count. Example (block): l = 3, A = 10⁴, κ = 1: a* = 142.0, f'' = +1.43 × 10⁻² > 0, and f(a*) − 2√(3 ln 2 κA) = −16.0. That is the logarithmic term plus a constant.

**3. Comparison.** Sen's mixed ensemble has fixed mass, with all angular momenta summed. It gives C_local ln a with C_local = 212/45 for pure gravity, where a ∝ √A (`horizon-cft-cardy-prefactor.md` item 3, from Sen 2012 Eqs. 1.2 and 1.4). That is 106/45 = 2.356 per ln A. A count at fixed vertex number, like the loop counts at fixed puncture number, gains + ln a = + ½ ln A under Sen's conversion to states per unit mass (`lqg-values-two-ensembles.md`). Per ln A:

| GFT count | fixed n | per unit mass | gap to 106/45 (per unit mass) |
|---|---|---|---|
| [1], Eq. nu | +1 | +3/2 | 77/90 = 0.86 |
| [2] as printed (l = 3) | −3/2 | −1 | 151/45 = 3.36 |
| [2] corrected (l = 3) | −9/2 | −4 | 286/45 = 6.36 |
| [2] corrected (l = 1) | −3/2 | −1 | 151/45 = 3.36 |

Without the conversion, each gap is ½ larger. No row meets the Euclidean value. [2] reports the l = 3 value as −3/2 and pairs it with loop quantum gravity's −3/2. But the corrected l = 3 value is −9/2. And the loop −3/2 is a singlet count with three rotation constraints (`lqg-values-two-ensembles.md`), while the GFT logarithm comes from graph combinatorics with no rotation constraint. So the printed agreement is numerical, and with the corrected count it no longer holds.

```check
import math
from fractions import Fraction as F
lg = math.lgamma
L2 = math.log(2)
# [1] Eq. nu: sum_{m=0}^{2n} (2n+1)!/(m!(2n-m)!) = 2^{2n}(2n+1)
for n in range(1, 30):
    s = sum(math.factorial(2*n+1)//(math.factorial(m)*math.factorial(2*n-m)) for m in range(2*n+1))
    assert s == 4**n*(2*n+1)
# [2] Eq. G single layer is the Catalan number C_{n-1}
cat = [math.factorial(2*n-2)//(math.factorial(n)*math.factorial(n-1)) for n in range(1, 9)]
assert cat == [1, 1, 2, 5, 14, 42, 132, 429]
def lnC(n):  # ln((2n-2)!/(n!(n-1)!))
    return lg(2*n-1) - lg(n+1) - lg(n)
def slope(n):  # local exponent of the subleading power of n
    return ((lnC(2*n) - 4*n*L2) - (lnC(n) - 2*n*L2))/math.log(2)
assert near(slope(10**3), -1.5, rel=1e-3)
assert near(slope(10**5), -1.5, rel=1e-5)
assert abs(slope(10**5) - (-0.5)) > 0.9   # not [2]'s printed -1/2 per layer
# constant: ln C_{n-1} = 2n ln2 - 1.5 ln n - ln(4 sqrt(pi)) + O(1/n)
n = 10**6
assert near(lnC(n) - 2*n*L2 + 1.5*math.log(n), -math.log(4*math.sqrt(math.pi)), rel=1e-5)
# log coefficients per ln A at fixed n (n proportional to A at the stationary point)
l = 3
printed, corrected = F(-l, 2), F(-3*l, 2)
assert corrected == F(-9, 2) and F(-3*1, 2) == F(-3, 2)
# extremum along the fixed-area line, ln Delta = kappa*a
def f(a, A, kap, c, l):
    return l*L2*A/a + kap*a + c*math.log(A/(2*a))
A, kap, c = 1e4, 1.0, -4.5
astar = math.sqrt(l*L2*A/kap)
# refine stationary point: f'(a) = -l ln2 A/a^2 + kap - c/a = 0
for _ in range(50):
    g = -l*L2*A/astar**2 + kap - c/astar
    gp = 2*l*L2*A/astar**3 + c/astar**2
    astar -= g/gp
assert near(astar, 142.0, rel=1e-3)
fpp = 2*l*L2*A/astar**3 + c/astar**2
assert fpp > 0 and near(fpp, 1.43e-2, rel=0.01)    # a minimum, not a maximum
h = 1e-3
assert f(astar - h, A, kap, c, l) > f(astar, A, kap, c, l) < f(astar + h, A, kap, c, l)
assert f(1e-3, A, kap, c, l) > 1e6                 # unbounded as a -> 0
assert near(f(astar, A, kap, c, l) - 2*math.sqrt(l*L2*kap*A), -16.0, rel=0.01)
# fixed kappa: sqrt(A) growth, not area law
def fstar(A):
    a = math.sqrt(l*L2*A/kap)
    for _ in range(50):
        a -= (-l*L2*A/a**2 + kap - c/a)/(2*l*L2*A/a**3 + c/a**2)
    return f(a, A, kap, c, l)
ratio = (fstar(4e6) - fstar(1e6))/(fstar(1e6) - fstar(2.5e5))
assert near(ratio, 2.0, rel=0.02)                  # doubling per x4 in A: sqrt growth
# paper's kappa = lambda^2 A/(l ln2) reproduces a* = l ln2/lambda
lam = 1/8
kp = lam**2*A/(l*L2)
assert near(math.sqrt(l*L2*A/kp), l*L2/lam, rel=1e-12)
# comparison with Sen's mixed ensemble, per ln A
eu = F(212, 45)/2
assert eu == F(106, 45) and near(float(eu), 2.356, rel=1e-3)
half = F(1, 2)
rows = {'PRL': F(1), 'PRD printed': printed, 'PRD corrected': corrected}
gaps = {k: eu - (v + half) for k, v in rows.items()}
assert gaps['PRL'] == F(77, 90) and gaps['PRD printed'] == F(151, 45) and gaps['PRD corrected'] == F(286, 45)
assert all(g != 0 for g in gaps.values())
```

## What it assumes
- [2]'s Eq. G, l = 3 and n ∝ A, as printed. The slip is in the step from Eq. G to its Stirling form: Eq. G as printed gives −3/2 ln n per layer, never −½.
- That the stationary point should be a maximum: both papers call the step a maximisation ([2] "Necessary conditions for the maximisation", [1] "maximum entropy principle").
- The comparison uses Sen's mixed ensemble because neither GFT count imposes a rotation constraint, and Sen's conversion from fixed n to states per unit mass, as applied to the loop counts in `lqg-values-two-ensembles.md`. Both are readings, not statements of [1] or [2]. Sen 2012 was not reopened for this file; the values are the accepted ones in `horizon-cft-cardy-prefactor.md` and `lqg-values-two-ensembles.md`.

## What it leaves open
- The single-vertex degeneracy Δ(a) from the isolated-horizon condition and the GFT dynamics, which [2] calls "currently out of our reach". Until it is computed, neither the area coefficient nor the logarithm is a count.
- Why [1] (binomial, 2^{2n}(2n + 1)) and [2] (Catalan^l) count the same construction differently. That is, which refinement moves and which graph identifications are right.
- The contribution from a spread in n, which [2]'s footnote says should be added, and the field content, which neither paper states. A GFT condensate with matter could move the comparison.
- Later GFT work (for example Oriti & Wang 2023, arXiv:2305.18902, found by the web search, not opened) may have revisited the count.

## Sources
1. D. Oriti, D. Pranzetti & L. Sindoni, "Horizon Entropy from Quantum Gravity Condensates", arXiv:1510.06991 (2015, TeX file named PRL.tex). **Opened** (arXiv TeX, PRL.tex): Eqs. nu, SB and entropy, and the "Remarks" paragraph.
2. D. Oriti, D. Pranzetti & L. Sindoni, "Black Holes as Quantum Gravity Condensates", arXiv:1801.01479 (2018; journal reference not checked). **Opened** (arXiv TeX, ih-long-final-1.tex): Sec. "Combinatorial Contribution: Graph Counting" (Eq. G and the Stirling line) and Sec. "Full Entropy: from Macro to Micro" (Eqs. ent-funct, con1–con3, a, Delta, entropy, and the fixed-n footnote).
3. A. Sen, "Logarithmic Corrections to Schwarzschild and Other Non-extremal Black Hole Entropy in Different Dimensions", arXiv:1205.0971. **Not reopened**: its values are used as recorded in `horizon-cft-cardy-prefactor.md` and `lqg-values-two-ensembles.md`.
4. D. Oriti & Y.-L. Wang, arXiv:2305.18902. **Not opened** (seen in the web search results only).
