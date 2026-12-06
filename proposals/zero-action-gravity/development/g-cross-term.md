# zero-action-gravity: the metric's share solved with its momentum dependence and its dressing together

- framework: zero-action-gravity, revision 6
- requirement: 2; kill conditions 1 and 2; prediction 1
- author: jaearl, 6 December 2026

## Result

1. **The dressing has its own momentum dependence, and it is computable.** Submission 894 dressed the tensor determinant at zero external momentum only. With W(z) = ln D₂(z) below the cutoff (momentum cut) or W(z) = −[E₁(zD₂(z)) − E₁(z)] (proper-time cut), the dressed part of the metric's share at momentum q is

$$\delta g(q) = -10\int_0^{q_{\max}}\! W\,dz \;-\; 12q\Big[\tfrac52\,\langle f_{\rm Ric}\rangle + \tfrac{c_U - c_V}{2}\,\langle f\rangle - 10\,\langle f_\Omega\rangle\Big],$$

with ⟨f⟩ = ∫₀¹dα W(aq), ⟨f_Ω⟩ = (2q)⁻¹∫₀¹dα V₁(aq), ⟨f_Ric⟩ = q⁻²∫₀¹dα V₂(aq), a = α(1 − α), V₁(z) = ∫₀^z W and V₂(z) = ∫₀^z (z − t)W(t)dt. The first term is submission 894's 10 I or 10 J. The second is the cross term.
2. **The iteration to a fixed function g\*(q) converges in all eight cases** (four continuations of submission 883, two cuts), in a few tens of damped steps.
3. **The cross term raises every threshold, by 3 to 13 per cent.** The table gives the smallest number of hidden scalars with no zero of D₂ below 1/ℓ, and g\* at that content.

| Continuation (submission 883) | cut | hidden scalars: no cross term → with it | Higgs ξ below: no cross term → with it | g\*(0), g\*(1) at the threshold | zero at 70 scalars | zero at ξ = −2.15 |
|---|---|---|---|---|---|---|
| linear, y = −1 | momentum | 92 → 96 | −2.87 → −2.98 | 28.3, 33.7 | 0.63 | 0.51 |
| linear | proper-time | 88 → 91 | −2.73 → −2.83 | 25.5, 30.4 | 0.66 | 0.53 |
| exponential, y = 0 | momentum | 118 → 127 | −3.66 → −3.94 | 28.4, 57.1 | 0.42 | 0.31 |
| exponential | proper-time | 113 → 121 | −3.52 → −3.77 | 25.9, 53.5 | 0.43 | 0.32 |
| exponential, vector operator −∇² − R/4 | momentum | 130 → 141 | −4.06 → −4.38 | 28.7, 67.9 | 0.36 | 0.26 |
| same | proper-time | 126 → 135 | −3.92 → −4.20 | 25.9, 64.0 | 0.36 | 0.26 |
| Lichnerowicz, y = +1 | momentum | 194 → 219 | −6.03 → −6.81 | 28.8, 127 | 0.20 | 0.13 |
| Lichnerowicz | proper-time | 189 → 212 | −5.89 → −6.58 | 25.6, 121 | 0.20 | 0.13 |

4. **Against submission 894's sums.** Its "89, 92 and 118 hidden scalars" are reproduced (89 by its own check block; 92 and 118 are the "no cross term" entries of the first and third rows). With the cross term the last two become 96 and 127, and the Lichnerowicz continuation, which 894 did not combine, needs 219. Submission 894's sentence that its figures are "lower estimates within each continuation" is confirmed: the cross term has the same sign in every row.
5. **The share at zero momentum is stable; the spread is in the momentum dependence.** g\*(0) at the threshold is 28 to 29 (momentum cut) or 25 to 26 (proper-time cut) in every continuation. g\*(1) runs from 30 to 127. So the choice of off-shell continuation, not the dressing, decides the threshold: a factor 2.3 between the first and last rows, against 1.03 to 1.13 from the cross term and 1.03 to 1.06 from the cut.
6. **Kill conditions.** Neither is settled by this file. Kill condition 1 (a zero of D₂ below 1/ℓ) fires for the proposal's contents (70 scalars, ξ = −2.15) in all eight cases, as it did in submissions 883 and 894. Kill condition 2's question, whether the corrected condition still predicts a number, has the answer "one number per continuation and cut": the fourth and fifth columns of the table.

## Conventions

- q = Q²ℓ². D₂(q) = (M(q) − g(q))/(N₁ − g(0)), M(q) = N₁ − 12q𝓛_C(q) from `development/kernel-poles-g16.md`. Units: a minimal scalar's share of 1/G is 1.
- Undressed share: 16 + 12q∫_q^∞ k_met dx/x, with k_met = b(9, c_U, −12) − 2b(4, c_V, −2) + b(1, 0, 0) and b(d, c_U, c_Ω) = (d/2)f_Ric + (c_U/2)f + c_Ω f_Ω (submission 883; form factors of [1, Eqs. 5.1 to 5.3] as copied in the check block). c_U = 5 + 4y + 2y², c_V = ½ or 0.
- Of this, the transverse-traceless determinant is k_TT = b(9, c_U, −12) − b(4, c_V, −2): the traceless tensor less one vector. The rest, −b(4) + b(1), is the transverse vector determinant, which is not dressed (submission 894, Result 1).

## Calculation

**Step 1: a function of the operator.** For any W with W(z) = ∫ds W̃(s)e^{−sz}, Tr W(Δ) = ∫ds W̃(s) Tr e^{−sΔ}, and the second-order heat kernel puts W̃ against the form factors at argument sQ² [1, Eqs. 2.12 and 4.1]. Rule 2's undressed loop is W̃ = −1/s above s = ℓ², which gives the ∫_q^∞ dx/x of the conventions. The dressing adds ½Tr W(Δ) on transverse-traceless tensors, with the same normalisation.

**Step 2: the three transforms.** f(x) = ∫₀¹dα e^{−ax}, so ∫ds W̃ f(sq) = ∫dα W(aq). The other two form factors are f_Ω = −(f − 1)/(2x) and f_Ric = 1/(6x) + (f − 1)/x². A factor 1/s under the Laplace integral integrates W: ∫ds W̃ e^{−sz}/s = ∫_z^∞ W. Applied twice, with ∫_z^∞∫^∞ W = ∫₀^∞ tW dt − z∫₀^∞ W + V₂(z), the 1/(6x) term of f_Ric cancels against the end-point piece of the 1/x² term, and what is left are the integrals from zero in Result 1. Only W at arguments up to q/4 enters the cross term: the zero of D₂ itself is not touched. The check block tests the three transforms on W = e^{−z}, for which they must return f, f_Ω and f_Ric at x = q.

**Step 3: signs.** W ≤ 0 below the cutoff since D₂ ≤ 1. At small q the bracket is W′(0)q[(c_U − c_V)/12 − 1/12 + 1/336], negative for every continuation, so the cross term is positive and grows as q². A dressed line is a larger propagator; the metric's loop grows and its (negative) share of 1/G grows with it.

**Step 4: iteration.** Start from g = 16 at all q; compute D₂ on a grid of 500 points in 0 ≤ q ≤ 1; find q_max (the first zero, or 1); compute W, V₁, V₂ and the new g(q) = 16 + 12q∫k_met + δg(q); average with the old one; repeat until the largest change is below 0.002. The thresholds are the smallest content whose fixed function has no zero below 1, found by bisection on the assumption that this is monotonic in the content (checked at the threshold and one below).

```check
from math import exp, log
C = [1.0]
for n in range(1, 160): C.append(C[-1] * n / ((2 * n) * (2 * n + 1)))
def parts(x):
    if x < 40:
        v = sum((-x) ** n * C[n] for n in range(160))
        return v, sum((-1) ** n * x ** (n - 2) * C[n] for n in range(2, 160)), 0.5 * sum((-1) ** (n + 1) * x ** (n - 1) * C[n] for n in range(1, 160))
    v = 2 / x + 4 / x**2 + 24 / x**3 + 240 / x**4
    return v, 1 / (6 * x) + (v - 1) / x**2, -(v - 1) / (2 * x)
CASES = [(-1, 0.5), (0, 0.5), (0, 0.0), (1, 0.5)]
def kern(x):
    v, fRic, fO = parts(x); b = lambda d, cU, cOm: 0.5 * d * fRic + cU * v / 2 + cOm * fO
    return [fRic / 2, -0.5 * (2 * fRic - fO), fRic + v / 4 - 2 * fO] + [b(9, 5 + 4 * y + 2 * y * y, -12) - 2 * b(4, cV, -2) + 0.5 * fRic for y, cV in CASES]
H, LO = 0.02, log(1e-3); NG = int((log(1e7) - LO) / H) + 1
K = [kern(exp(LO + i * H)) for i in range(NG)]
L = [[0.0] * NG for _ in range(7)]
for j in range(7):
    L[j][-1] = K[-1][j]
    for i in range(NG - 2, -1, -1): L[j][i] = L[j][i + 1] + 0.5 * H * (K[i][j] + K[i + 1][j])
def at(j, q):
    i = (log(q) - LO) / H; m = int(i); return L[j][m] + (i - m) * (L[j][m + 1] - L[j][m])
HQ, NQ, NA = 0.002, 500, 16
QS = [i * HQ for i in range(NQ + 1)]
MAT = [[0.0] + [12 * q * at(j, q) for q in QS[1:]] for j in range(7)]
AA = [a * (1 - a) for a in [(i + 0.5) / (2 * NA) for i in range(NA)]]
def lin(arr, z):
    i = z / HQ; m = int(i); return arr[NQ] if m >= NQ else arr[m] + (i - m) * (arr[m + 1] - arr[m])
def cum(W):
    V1 = [0.0] * (NQ + 1); V2 = [0.0] * (NQ + 1)
    for i in range(1, NQ + 1):
        V1[i] = V1[i - 1] + 0.5 * HQ * (W[i] + W[i - 1]); V2[i] = V2[i - 1] + 0.5 * HQ * (V1[i] + V1[i - 1])
    return V1, V2
def trans(W, V1, V2, q):
    return (sum(lin(W, a * q) for a in AA) / NA, sum(lin(V1, a * q) for a in AA) / NA / (2 * q), sum(lin(V2, a * q) for a in AA) / NA / (q * q))
W = [exp(-q) for q in QS]; V1, V2 = cum(W)                      # test of Step 2
for q in (0.1, 1.0):
    F, FO, FR = trans(W, V1, V2, q); v, fRic, fO = parts(q)
    assert abs(F - v) < 2e-4 and abs(FO - fO) < 2e-4 and abs(FR - fRic) < 2e-4
def E1diff(q, D):
    s, t = -log(D), 1.0
    for k in range(1, 40):
        t *= -q / k; s -= t * (D ** k - 1) / k
    return s
def step(Ns, xi, case, cut, g, cross):
    N1 = Ns * (1 - 6 * xi); den = N1 - g[0]
    D = [(N1 - g[i] - Ns * MAT[0][i] - 48 * MAT[1][i] - 12 * MAT[2][i]) / den for i in range(NQ + 1)]
    q0 = None
    for i in range(1, NQ + 1):
        if D[i] <= 0: q0 = QS[i - 1] + HQ * D[i - 1] / (D[i - 1] - D[i]); break
    top = q0 if q0 else 1.0
    def Wf(z):
        d = max(lin(D, z), 1e-300); return log(d) if cut == 0 else -E1diff(z, d)
    I = -sum(Wf(top * (1 - ((i + 0.5) / 400) ** 2)) * 2 * top * (i + 0.5) / 400 / 400 for i in range(400))
    W = [0.0] * (NQ + 1)
    for i in range(1, 131):
        if QS[i] < top: W[i] = Wf(QS[i])
    V1, V2 = cum(W); y, cV = CASES[case]; cU = 5 + 4 * y + 2 * y * y; new = [16 + 10 * I]
    for i in range(1, NQ + 1):
        q = QS[i]; b = 16 + MAT[3 + case][i] + 10 * I
        if cross:
            F, FO, FR = trans(W, V1, V2, q); b -= 12 * q * (2.5 * FR + 0.5 * (cU - cV) * F - 10 * FO)
        new.append(b)
    return new, q0
def solve(Ns, xi, case, cut, cross=True):
    g = [16.0] * (NQ + 1)
    for it in range(100):
        new, q0 = step(Ns, xi, case, cut, g, cross)
        if max(abs(a - b) for a, b in zip(new, g)) < 2e-3: return g, q0
        g = [0.5 * (a + b) for a, b in zip(g, new)]
    raise AssertionError("no convergence")
T = {(0, 0): (92, 96, -2.98, 28.3, 33.7, 0.63, 0.51), (0, 1): (88, 91, -2.83, 25.5, 30.4, 0.66, 0.53),
     (1, 0): (118, 127, -3.94, 28.4, 57.1, 0.42, 0.31), (1, 1): (113, 121, -3.77, 25.9, 53.5, 0.43, 0.32),
     (2, 0): (130, 141, -4.38, 28.7, 67.9, 0.36, 0.26), (2, 1): (126, 135, -4.20, 25.9, 64.0, 0.36, 0.26),
     (3, 0): (194, 219, -6.81, 28.8, 126.9, 0.20, 0.13), (3, 1): (189, 212, -6.58, 25.6, 120.9, 0.20, 0.13)}
for (case, cut), (n0, n1, xi, g0, g1, z70, zh) in T.items():
    assert solve(4 + n0, 0, case, cut, False)[1] is None and solve(3 + n0, 0, case, cut, False)[1] is not None
    g, z = solve(4 + n1, 0, case, cut); assert z is None and abs(g[0] - g0) < 0.3 and abs(g[NQ] / g1 - 1) < 0.02
    assert solve(3 + n1, 0, case, cut)[1] is not None
    assert solve(4, xi - 0.03, case, cut)[1] is None and solve(4, xi + 0.03, case, cut)[1] is not None
    assert abs(solve(74, 0, case, cut)[1] - z70) < 0.01 and abs(solve(4, -2.15, case, cut)[1] - zh) < 0.01
    assert 1.03 < n1 / n0 < 1.135
```

## What it changes

- **Prediction 1**: with both corrections solved together, "70 hidden minimal scalars or ξ below about −2.15" becomes the fourth and fifth columns of the table. The smallest entry is 91 hidden scalars, or ξ below −2.83.
- **Submission 894, Result 5**: its combined figures are the "no cross term" entries here; they should be read with this file's corrections.
- **Submission 883**: its ranking of the continuations is unchanged, and the gap between them widens (72 against 174 undressed; 96 against 219 here, momentum cut).
- `susy-content-condition` (submission 889), `higgs-coupling-content`: not recomputed. The second has ξ_h near 10⁴, where the tensor dressing vanishes.
- Requirement row 2 stays "partly".

## What is not controlled

- **The continuation.** The rows differ by a factor 2.3. Submission 918 (`development/continuation-ambiguity.md`, pending) argues that this spread is proportional to the equations of motion of the induced action and vanishes at the zero of D₂, so that only the linear rows (96 and 91 hidden scalars) are estimates and the other six are not alternatives. This file computes all eight as the task asked and does not use that argument.
- **Curvature shifts and cubic terms.** As in submission 894, Result 6: a shift Δ → Δ + cR inside D₂ changes the zero-momentum part by a factor of order 1 − 3c, and the cubic terms of the induced action add to the second variation. The cross term inherits both.
- **Gauge and parametrisation.** The split into a dressed tensor part and an undressed vector part is that of the unimodular integral of attack 5; another gauge would move pieces between them.
- **Above the zero.** For contents below the threshold, g\*(q) beyond the zero of D₂ is not meaningful and is not reported.
- Not done: the spin-0 analogue with momentum dependence (its zero-momentum part is 0.3 to 2.5 units, submission 894, Result 4); smooth cutoffs.

## Sources

1. Codello & Zanusso 2012, arXiv:1203.2034, Eqs. 2.12, 4.1 and 5.1 to 5.3. **Opened** in part (for submission 883).
2. Codello, Percacci & Rahmede 2008, arXiv:0805.2909, Eqs. 16, A11 (the zero-momentum term, as used in submission 894). **Opened** in part.
3. In this repository: `proposal.md` (revision 6), `attacks/codinhood-5.md`, `development/kernel-poles-g16.md`; submissions 883 (`development/metric-form-factor.md`) and 894 (`development/g-dressing.md`), both my own and pending. Disclosure: I proposed this task; files of this framework were committed under this account in other sessions.
