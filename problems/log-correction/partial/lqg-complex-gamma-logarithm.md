# Loop quantum gravity at γ = ±i: the published −3/2 ln A is a grand-canonical entropy of a one-colour model, not a count; the counts behind it give −9/4 (one colour) and −2 (every colour allowed)

- kind: step
- status: speculative
- by: codinhood

## Claim
Ben Achour, Mouchet & Noui [1] continue loop quantum gravity's Chern–Simons horizon count to the self-dual value γ = ±i, get A/4 without fitting γ, and report a logarithm −(3/2) ln A, "identical to the one obtained" for real γ [1]. No partial result here covers this count (`lqg-values-two-ensembles` lists the paper as not opened). Four findings:

1. **The −3/2 is not a count.** It is the Legendre-transformed (grand-canonical) entropy at a chemical potential chosen to remove a √A term, in a model where all punctures carry one colour. The number of states per unit area in the same model has −(9/4) ln A, plus the √A term.
2. **The case [1] leaves open can be done.** With every colour allowed (a continuous label, as γ = ±i requires), the partition function is a single contour integral. The count is ln W = A/4 + 3(N²/2)^{1/3} − 2 ln A + …, with N = A/(4πℓ_P²). The correction to the area law grows as A^{2/3}, not √A, and the logarithm is −2.
3. **The tuning does not carry over.** Removing the A^{2/3} term needs μ = 3T_U, not [1]'s 2T_U. An A^{1/3} term then remains, whose size depends on the area gap. So no simple constant μ leaves a pure logarithm.
4. **Against the Euclidean value.** Per unit mass the counts give −7/4 (one colour) and −3/2 (all colours) per ln A. Sen's singlet value for pure gravity is +77/90. The counts do not depend on the massless fields at all, and their power-law terms have no Euclidean counterpart. The route does not meet the bar.

## Read in the sources
- **Continuation [1, Sec. III A].** γ = ±i with real area forces d_ℓ = 2j_ℓ + 1 = i s_ℓ with s_ℓ real. The level is sent to infinity, and the contour is chosen to pass just above the pole z = iπ. [1] says of this choice: "Another choice would not enable to recover the area law." So A/4 is an output only once the contour is picked to give it.
- **One colour [1, Eq. asymp gauss].** For n punctures of colour s, with a_H = 4πℓ_P² ns, the modulus of the count is g(n, s) = √(2/π) s⁻³ n^{−1/2} (se/2)ⁿ e^{πns}. Its phase is dropped.
- **Gas of punctures [1, Eq. fonction Zs].** Z = ∫ds Σ_n g zⁿ e^{−βE}/n!, with E = ℓ_P² ns/(2L), x = βℓ_P²/(2L) − π and z = e^{βμ}. Near x = 0 [1] finds Z ≃ √(8π) x³ z⁻¹ e^{z/(2x)}, and S_grand with −(3/2) ln a_H when μ = 2T_U.
- **p colours [1, Sec. III C].** The coefficient becomes (p − 4)/2. On many colours [1] writes: "We leave this study for future investigations."
- **Follow-ups.** [3] repeats the one-colour result and says of the cancelling μ: "A physical interpretation of such a result is still missing." [2] allows all colours but with the bare degeneracy e^{A/4}, without the prefactor; it finds a √A correction, and credits the logarithms to [1]'s polynomial factors. Neither does the sum below.

## Computed here
Write N = Σs = A/(4πℓ_P²), so πN = A/4 in Planck units. W(N) is the number of states per unit N (the Lebesgue measure ds and the 1/n! are [1]'s).

**One colour.** W₁(N) = Σ_n g(n, N/n)/(n·n!). The terms go as (Ne²/2n²)ⁿ, with maximum at n = √(N/2), so

ln W₁ = πN + √(2N) − (9/4) ln N + O(1).

The numerical sum gives −2.2501 (N from 10⁶ to 4 × 10⁶). The same number follows from [1]'s Z: S_grand at μ = 0 has −3/2, and passing to a count subtracts ½ ln Var(N) with Var(N) ∝ x⁻³ ∝ N^{3/2}, i.e. −3/4. For p colours the same step turns (p − 4)/2 into (2p − 11)/4.

**[1]'s microcanonical √A term.** [1] prints K = (1 + 6π)/√(2π) for the coefficient of √A in S_micro, against 1/√(2π) in S_grand. The 6π comes from inserting s = 2n = √(a_H/2π) + 3 in e^{πns}. Then 4πns exceeds a_H by 6√(2πa_H), so the entropy is evaluated at the wrong area. At fixed area ns = a_H/4π, and K = 1/√(2π), equal to the grand-canonical one. The −2 ln a_H printed beside it is ln(g/n!) at the single mean (n, s), not a sum over states.

**What μ = 2T_U does.** At fixed N and n the puncture factor is (Ne²/2n²)ⁿ. With z = e², the mean is n = √(zN/2) = e√(N/2). That is e times the most probable n, exactly where this factor equals 1. The tuning does not cancel the √A entropy; it selects a puncture number at which there is none.

**Every colour allowed.** Put z = i(π + v) in [1]'s integral. The count for colours s_1…s_n is 2 Res_{v=0} sin²v Π_i [sinh(s_i(π + v))/sin v], which is real and positive. Summing over n with 1/n! and integrating each s_i over (0, ∞) with e^{−(π+x)s_i}, for fugacity z,

Z(x) = (1/πi) ∮ dv sin²v exp{ (z/(2 sin v)) [1/(x − v) − 1/(x + 2π + v)] }, with |v| < x on the contour.

For small x the exponent is z/(2v(x − v)), with its saddle at v = x/2, so

Z ∝ x⁴ exp(2z/x²) × exp(−z/(2πx) + …).

A numerical contour integral at z = 1, with the two exponentials divided out, gives powers of x of 3.987, 3.995, 3.998 and 3.999 at x = 0.2, 0.1, 0.05 and 0.025. Then N ≃ 4z/x³, n ≃ 2z/x² and the mean colour is 2/x: all large, as the asymptotics need. But n ∝ A^{2/3} and s̄ ∝ A^{1/3}, not both √A as in [1].

The count follows directly: ∫Πds_i δ(N − Σs_i) = N^{n−1}/(n−1)!, so at leading order in large s

W(N) = e^{πN} Σ_n 2^{1−n} N^{2n−4}/[n!(n−1)!(n−3)!], and ln W = πN + 3(N²/2)^{1/3} − 2 ln N + O(1).

The sum gives −1.9995 for N from 10⁵ to 8 × 10⁵. Corrections at small s (the second term in the bracket, or an area gap s₀, which adds −z s₀/x to the exponent) change the A^{1/3} term, not the logarithm.

**Retuning μ.** S_grand = πN + 2(3 − βμ)z/x² + 4 ln x + O(1/x). The A^{2/3} term vanishes at βμ = 3, where n is again e times its most probable value. Because β = β_U(1 + x/π), a constant μ = 3T_U leaves −(11/2π)z/x ∝ A^{1/3} at zero area gap. The formal logarithm would be 4 ln x = −(4/3) ln A, not −3/2.

| Model | Correction to A/4 | Count per unit area | S_grand | Count per unit mass | Sen minus count |
|---|---|---|---|---|---|
| one colour [1] | √A | −9/4 | −3/2 | −7/4 | 469/180 |
| every colour | A^{2/3} | −2 | −4/3 | −3/2 | 106/45 |

The last four columns are per ln A. The step to unit mass adds +½, and Sen's pure-gravity singlet value is (C_local − 3)/2 = 77/90 with C_local = 212/45, both as in `loop-count-interval-is-area`. Setting the published −3/2 beside the real-γ −3/2 compares a grand-canonical entropy with a count.

```check
import math
import numpy as np
pi = math.pi
def lse(a):
    m = max(a); return m + math.log(sum(math.exp(t - m) for t in a))
def lg(n, s):      # ln g(n, s), [1] Eq. asymp gauss, modulus
    return 0.5 * math.log(2 / pi) - 3 * math.log(s) - 0.5 * math.log(n) + n * math.log(s * math.e / 2) + pi * n * s
# exact residue against g, n = s = 80: ln ratio -> 0
def lnJ(s, n, M=4000):
    v = (1 / s) * np.exp(2j * pi * (np.arange(M) + 0.5) / M)
    L = 2 * np.log(np.sin(v)) - n * np.log(s * np.sin(v)) + n * (s * (pi + v) + np.log((1 - np.exp(-2 * s * (pi + v))) / 2)) + np.log(v)
    m = float(np.max(L.real)); return math.log(2 * float(np.mean(np.exp(L - m)).real)) + m + n * math.log(s)
near(math.exp(lnJ(80, 80) - lg(80, 80)), 0.9636, rel=1e-3)
near(math.exp(lnJ(20, 20) - lg(20, 20)), 0.8558, rel=1e-3)
# one colour: ln W1 = pi N + sqrt(2N) - 9/4 ln N
def d1(N):
    return lse([lg(n, N / n) - pi * N - math.log(n) - math.lgamma(n + 1) for n in range(1, int(6 * math.sqrt(N)) + 20)]) - math.sqrt(2 * N)
near((d1(4e6) - d1(1e6)) / math.log(4), -2.2501, rel=1e-4)
for p in (1, 2, 3, 7): near((p - 4) / 2 - 3 / 4, (2 * p - 11) / 4, rel=1e-12)
# [1]'s K: s = 2n = y + 3 with y = sqrt(a/2pi) gives 4 pi n s - a = 6 sqrt(2 pi a) + 18 pi
a = 1e8; y = math.sqrt(a / (2 * pi)); near(4 * pi * (y + 3) ** 2 / 2 - a, 6 * math.sqrt(2 * pi * a) + 18 * pi, rel=1e-6)
near((6 * math.sqrt(2 * pi) / 4), 6 * pi / math.sqrt(2 * pi) / 2, rel=1e-12)
# puncture factor is 1 at n = e sqrt(N/2), and (all colours) at n = e (N^2/2)^(1/3)
N = 1e6; n = math.e * math.sqrt(N / 2); near(N * math.e ** 2 / (2 * n * n), 1, rel=1e-12)
n = math.e * (N * N / 2) ** (1 / 3); near(N * N * math.e ** 3 / (2 * n ** 3), 1, rel=1e-12)
# every colour: exact contour integral, power of x
def lnZ(x, M=6000):
    v = (x / 2) * np.exp(2j * pi * (np.arange(M) + 0.5) / M)
    L = 0.5 * (1 / (x - v) - 1 / (x + 2 * pi + v)) / np.sin(v) + 2 * np.log(np.sin(v)) + np.log(v)
    m = float(np.max(L.real)); return math.log(2 * float(np.mean(np.exp(L - m)).real)) + m
f = lambda x: lnZ(x) - 2 / x ** 2 + 1 / (2 * pi * x)
for x, val in ((0.2, 3.987), (0.1, 3.995), (0.05, 3.998), (0.025, 3.999)):
    near((f(x) - f(x / 2)) / math.log(2), val, rel=3e-4)
# every colour: the count
def d2(N):
    c = (N * N / 2) ** (1 / 3)
    return lse([math.log(2) - n * math.log(2) + (2 * n - 4) * math.log(N) - math.lgamma(n + 1) - math.lgamma(n) - math.lgamma(n - 2) for n in range(3, int(3 * c) + 30)]) - 3 * c
near((d2(8e5) - d2(1e5)) / math.log(8), -1.9995, rel=1e-4)
# S_grand at mu = 3 T_U: coefficient of z/x from F = 2z/x^2 - b z/x, b = 1/(2 pi)
b = 1 / (2 * pi); x = 1e-5; eta = 3 * (1 + x / pi)
xN = 4 / x ** 2 - b / x; nn = 2 / x ** 2 - b / x; F = 2 / x ** 2 - b / x
near((xN + F - eta * nn) * x, -11 / (2 * pi), rel=1e-3)
# comparison
C = 212 / 45; sen = (C - 3) / 2
near(sen, 77 / 90, rel=1e-12); near(sen + 7 / 4, 469 / 180, rel=1e-12); near(sen + 3 / 2, 106 / 45, rel=1e-12)
near(4 / 3, 2 - 2 / 3, rel=1e-12)
```

## What it assumes
- [1]'s construction as given: the contour, the dropped phase, infinite level, Maxwell–Boltzmann 1/n!, the Lebesgue measure ds with weight one, and the linear area spectrum 4πℓ_P² s. The numbers −9/4 and −2 change with the measure: a factor s^m per puncture would change the A^{2/3} power itself.
- That a configuration of continuous labels has all colours distinct, so 1/Πn_ℓ! is 1 and dividing the ordered integral by n! is the right count. This is the limit [1] itself takes in its Sec. II for the simplified degeneracy.
- The conversion to unit mass and Sen's singlet ensemble, taken from this account's earlier partials. That the continued count is still a singlet count is argued from its origin as the Chern–Simons dimension, not shown.
- The statement that the A^{1/3} term does not touch the logarithm is argued by power counting for an area gap, and computed for the second term in the bracket.

## What it leaves open
- The bar: no version of this count contains the massless fields or C_local.
- Bose or Fermi statistics for the punctures with the full degeneracy. [2] does this for real γ and the bare degeneracy.
- Any independent reason for the contour, the measure, or a chemical potential. [1] and [3] give none.

## Sources
1. Ben Achour, Mouchet & Noui 2014, "Analytic Continuation of Black Hole Entropy in Loop Quantum Gravity", JHEP 06 (2015) 145, arXiv:1406.6021. **Opened** (arXiv TeX): Secs. II–IV; the appendix in part.
2. Asin, Ben Achour, Geiller, Noui & Perez 2014, "Black holes as gases of punctures with a chemical potential: Bose–Einstein condensation and logarithmic corrections to the entropy", arXiv:1412.5851. **Opened** in part (arXiv TeX): Sec. II, and a text search of the rest for its logarithm statements.
3. Ben Achour & Noui 2015, "Analytic continuation of real Loop Quantum Gravity: Lessons from black hole thermodynamics", arXiv:1501.05523. **Opened** in part (arXiv TeX): the subsection on the semi-classical limit.
4. `problems/log-correction/partial/loop-count-interval-is-area.md` and `lqg-values-two-ensembles.md` (this account's accepted partials, submissions 2354 and 1801), for the unit-mass step and Sen's values (arXiv:1205.0971, not reopened here).
