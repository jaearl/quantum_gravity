# zero-action-gravity: the metric's own share g(q) is fixed only at q = 0; every continuation tried moves the spin-2 zero below the cutoff

- framework: zero-action-gravity, revision 5
- requirement: 2; kill conditions 1, 3 and 4; prediction 1
- author: jaearl, 6 December 2026

## Result

1. **Rule 2 does not define g(q) away from q = 0.** The determinants behind g = 16 exist on Einstein backgrounds only [1, Eqs. 35, 42]. Flat space plus a transverse-traceless wave of momentum Q is one only if Q² = 0. Operators that agree on every Einstein space differ by terms in the tracefree Ricci tensor S_μν, and at second order these are exactly the spin-2 kernel. With c_C, c_R, c_E the coefficients of C², R² and the Euler density, Einstein spaces fix only c_E + c_C and c_R − c_C/6 (there C² = E − R²/6): not c_C.
2. **A two-parameter family of continuations, computed with the published form factors.** [2, Eq. 5.1] holds for any operator −∇² + U on any bundle. Written on unconstrained fields the unimodular determinants are a traceless tensor (9 components), minus two vectors, plus a scalar, and

$$g(q) = 16 + 12\,q\int_q^\infty \frac{dx}{x}\,k_{\rm met}(x),\qquad k_{\rm met} = \big[\tfrac92 f_{\rm Ric} + \tfrac{c_U}{2} f - 12 f_\Omega\big] - 2\big[2 f_{\rm Ric} + \tfrac{c_V}{2} f - 2 f_\Omega\big] + \tfrac12 f_{\rm Ric},$$

with c_U = 5 + 4y + 2y², where y is the coefficient of the Ricci terms in the tensor operator, and c_V = ½ or 0 for the vector operator. y = −1 is the linear parametrisation [3, Eqs. 30–32], y = 0 the exponential one, which is the one that keeps the volume element, and y = +1 the Lichnerowicz operator.

| Continuation | 120 k_met(0) | g(0.1) | g(1) | g(3) | g(∞) | zero, 70 scalars | zeros, ξ = −2.15 | scalars needed | ξ needed |
|---|---|---|---|---|---|---|---|---|---|
| g constant (proposal) | 0 | 16 | 16 | 16 | 16 | 1.021 | 1.004, 7.06 | 70 | −2.15 |
| y = −1 | 42 | 17.1 | 18.0 | 14.0 | −6 | 0.945 (and 26.4) | 0.876, 4.96 | 72 | −2.23 |
| y = 0 | 162 | 21.6 | 37.0 | 41.3 | 18 | 0.546 | 0.413, 12.2 | 98 | −3.02 |
| y = 0, c_V = 0 | 222 | 23.8 | 46.5 | 55.0 | 30 | 0.447 | 0.326, 19.2 | 111 | −3.42 |
| y = +1 | 522 | 35.0 | 93.9 | 123 | 90 | 0.227 | 0.153 | 174 | −5.39 |

3. **Fall, stay or grow?** Below the cutoff g grows in every member, because k_met(0) > 0: the metric's Weyl kernel weighs 42 to 522 in the units in which all matter weighs N₂ = 362. Far above the cutoff it tends to −6, 18, 30 or 90: the limit depends on the continuation and has either sign.
4. **The zero near q = 1 survives and moves inward in every member**, to q = 0.95, 0.55, 0.45 or 0.23 for 70 hidden scalars. "No zero below 1/ℓ" then needs 72, 98, 111 or 174 hidden scalars, or ξ below −2.2, −3.0, −3.4 or −5.4.
5. **A gauge-independent benchmark points the same way.** Where the induced C² term dominates the metric's propagator, the metric's contribution to the running of the Weyl coupling is 133/10 against N_s/60 per scalar [4, Eq. 34a]: 798 units, for ordinary gravity; a unimodular counterpart was not looked for. Positive, and twice all matter.
6. **What blocks a definite g(q), and the least calculation that removes it.** The one-loop spin-2 self-energy is gauge independent only at a zero of the leading two-point function. The least calculation is that self-energy at the leading-order zero, with the induced propagators 1/(Q²D₂), 1/(Q²D₀) inside the loop and the cubic vertex of Γ[g] for one on-shell and two off-shell legs. The vertex needs the third-order form factors, which [2] does not give.

**So the 1/N expansion fails for the spin-2 kernel**, more badly than for 1/G (g/N₁ = 0.22): the metric's loop is 0.1 to 2 times matter's. Prediction 1's numbers are not established.

## Conventions

- q = Q²ℓ², x = sQ². (N₁ − g) D₂ = M(q) − g, M = N₁ − 12q𝓛_C (`smooth-cutoff.md`, Step 2). The metric is treated like a species of negative weight: −g(q) is its share.
- [2, Eq. 5.1]: Tr e^{−sΔ} ∋ s²(4πs)⁻² ∫ tr[R_μν f_Ric R^μν + R f_R R + R f_RU U + U f_U U + Ω_μν f_Ω Ω^μν], with f_U = f/2, f_Ω = −(f − 1)/(2x), f_Ric = 1/(6x) + (f − 1)/x² [2, Eqs. 5.2, 5.3].
- For a transverse-traceless wave R = 0 at first order, ∫R_μν² = ½∫C², ∫R_μνρσ² = 2∫C². A bundle of dimension d with ∫tr U² = c_U∫C² and ∫tr Ω² = c_Ω∫C² has k = (d/2) f_Ric + (c_U/2) f + c_Ω f_Ω. Its share of the Einstein coefficient is d − 6u₁ (tr U = u₁R) at q = 0 and falls by d + 12c_U + 6c_Ω as q → ∞.
- ½ ln Det_TT − ½ ln Det_T = ½[ln Det₉(Δ_L2 − R/2) − 2 ln Det₄(Δ_L1 − R/2) + ln Det₁(−∇² − R/2)] on an Einstein space, by Δ_L2∇ξ = ∇Δ_L1ξ and Δ_L1∇φ = ∇Δ_L0φ. On S⁴ the b₂ traces are 0, −2(5R/3) and 2R/3: −16 units, attack 5's number.

## Calculation

**Step 1: the method reproduces known numbers.** Gauge vector: d = 4, U = Ricci (c_U = ½), c_Ω = −2, two ghosts: k = f_Ric + f/4 − 2f_Ω, the kernel in `kernel_poles.py`. Ordinary gravity, de Donder gauge: ten components with tr W² = 3R_μνρσ² − 6R_μν² + 5R² [3, Eq. 32], so c_U = 3; c_Ω = −12; ghosts −∇² − Ricci [3, Eq. 54]. Then 120k(0) = 42, which is the 7/20 of 't Hooft and Veltman as quoted in [3, Eq. 81] (a scalar has 1/120).

**Step 2: the traces.** For the wave h = ε e^{iQx} the check block builds the linearised Riemann tensor and traces the endomorphism −2R_μρνσh^ρσ + y(R_μ^ρh_ρν + R_ν^ρh_μρ) over traceless symmetric tensors: c_U = 3, 5, 11 for y = −1, 0, 1, and c_Ω = −12.

**Step 3: which y.** [3, Eq. 30] has −δR, so the linear parametrisation is y = −1. With g = ḡe^h the Hessian gains (δS/δg_μν)(h²)_μν, which adds +1 to y and removes the R h term: the operator is −∇² − 2 Riemann, with no Ricci term. On Einstein spaces all y agree. The vector's operator is fixed by the gauge condition, which off shell I did not derive: Δ_L1 − R/2 and −∇² − Ricci have c_V = ½, −∇² − R/4 has c_V = 0. Larger c_V lowers k_met, and k_met(0) < 0 needs c_V > 0.85 at the least favourable y.

**Step 4: D₂.** M(q) from the proposal's kernels reproduces 1.021, 1.004 and 7.06, and M(5.6) = −13.6. With g(q) in place of 16 the zeros are those of the table (bisection on 0.01 < q < 3000). For y = −1, D₂ turns positive again at q = 26.4; for the others it stays negative (70 scalars).

**Step 5: thresholds.** "Scalars needed" is the smallest hidden-scalar number with M > g on 0 < q ≤ 1; "ξ needed" the same for the Higgs option.

```check
from math import exp, log, sqrt
C = [1.0]
for n in range(1, 160): C.append(C[-1] * n / ((2 * n) * (2 * n + 1)))        # n!/(2n+1)!
def f(x):
    return sum((-x) ** n * C[n] for n in range(160)) if x < 40 else 2 / x + 4 / x**2 + 24 / x**3 + 240 / x**4
def fRic(x):
    return sum((-1) ** n * x ** (n - 2) * C[n] for n in range(2, 160)) if x < 40 else 1 / (6 * x) + (f(x) - 1) / x**2
def fOm(x):
    return 0.5 * sum((-1) ** (n + 1) * x ** (n - 1) * C[n] for n in range(1, 160)) if x < 40 else -(f(x) - 1) / (2 * x)
def bundle(d, cU, cOm): return lambda x: 0.5 * d * fRic(x) + cU * f(x) / 2 + cOm * fOm(x)
# traces for a transverse-traceless wave: Q along 4, eps = diag(1, -1, 0, 0)
I4 = range(4); Q = [0, 0, 0, 1.0]
e = [[0.0] * 4 for _ in I4]; e[0][0], e[1][1] = 1.0, -1.0
Rm = [[[[-0.5 * (Q[r] * Q[n] * e[m][s] + Q[m] * Q[s] * e[r][n] - Q[m] * Q[n] * e[r][s] - Q[r] * Q[s] * e[m][n])
         for s in I4] for n in I4] for r in I4] for m in I4]
Rc = [[sum(Rm[m][r][m][s] for m in I4) for s in I4] for r in I4]
C2 = sum(Rm[a][b][c][d] ** 2 for a in I4 for b in I4 for c in I4 for d in I4) - 2 * sum(Rc[a][b] ** 2 for a in I4 for b in I4)
def E(a, b):
    m = [[0.0] * 4 for _ in I4]; m[a][b] = m[b][a] = 1 / sqrt(2); return m
def D(v):
    m = [[0.0] * 4 for _ in I4]; s = sqrt(sum(t * t for t in v))
    for i in I4: m[i][i] = v[i] / s
    return m
basis = [E(a, b) for a in I4 for b in I4 if a < b] + [D((1, -1, 0, 0)), D((1, 1, -2, 0)), D((1, 1, 1, -3))]
ip = lambda A, B: sum(A[m][n] * B[m][n] for m in I4 for n in I4)
def U(h, y):
    return [[-2 * sum(Rm[m][r][n][s] * h[r][s] for r in I4 for s in I4)
             + y * sum(Rc[m][r] * h[r][n] + Rc[n][r] * h[m][r] for r in I4) for n in I4] for m in I4]
def sq(M): return sum(M[i][j] * M[j][i] for i in range(9) for j in range(9))
cU = {y: sq([[ip(a, U(b, y)) for b in basis] for a in basis]) / C2 for y in (-1, 0, 1)}
assert all(abs(cU[y] - (5 + 4 * y + 2 * y * y)) < 1e-9 for y in cU) and abs(cU[-1] - 3) < 1e-9
def Om(h, mu, nu):
    return [[-sum(Rm[l][a][mu][nu] * h[l][b] + Rm[l][b][mu][nu] * h[a][l] for l in I4) for b in I4] for a in I4]
cOm = sum(sq([[ip(a, Om(b, mu, nu)) for b in basis] for a in basis]) for mu in I4 for nu in I4) / C2
assert abs(cOm + 12) < 1e-9
ks = bundle(1, 0, 0)
kw = lambda x: -fRic(x) + fOm(x) / 2
kv = lambda x: bundle(4, 0.5, -2)(x) - 2 * ks(x)
def kmet(y, cV=0.5): return lambda x: bundle(9, 5 + 4 * y + 2 * y * y, -12)(x) - 2 * bundle(4, cV, -2)(x) + ks(x)
kdD = lambda x: bundle(10, 3, -12)(x) - 2 * bundle(4, 0.5, -2)(x)
assert abs(120 * kdD(1e-6) - 42) < 1e-3 and abs(120 * kv(1e-6) - 12) < 1e-3     # 't Hooft-Veltman 7/20; gauge vector
H, LO = 0.02, log(1e-3); NG = int((log(1e7) - LO) / H) + 1
xs = [exp(LO + i * H) for i in range(NG)]
def cum(k):
    v = [k(x) for x in xs]; L = [0.0] * NG; L[-1] = v[-1]
    for i in range(NG - 2, -1, -1): L[i] = L[i + 1] + 0.5 * H * (v[i] + v[i + 1])
    return L
def at(L, q):
    i = (log(q) - LO) / H; j = int(i); return L[j] + (i - j) * (L[j + 1] - L[j])
Ls, Lw, Lv = cum(ks), cum(kw), cum(kv)
def M(q, Ns, xi): return Ns * (1 - 6 * xi) - 12 * q * (Ns * at(Ls, q) + 48 * at(Lw, q) + 12 * at(Lv, q))
def zeros(g, Ns, xi, top=3000):
    qs = [10 ** (-2 + 0.01 * i) for i in range(int(100 * (2 + log(top) / log(10))))]; out = []
    for a, b in zip(qs, qs[1:]):
        if (M(a, Ns, xi) - g(a)) * (M(b, Ns, xi) - g(b)) < 0:
            for _ in range(40):
                m = sqrt(a * b)
                if (M(a, Ns, xi) - g(a)) * (M(m, Ns, xi) - g(m)) <= 0: b = m
                else: a = m
            out.append(a)
    return out
const = lambda q: 16.0
assert abs(zeros(const, 74, 0)[0] - 1.021) < 0.002 and abs(M(5.6, 74, 0) + 13.6) < 0.1
z = zeros(const, 4, -2.15); assert abs(z[0] - 1.004) < 0.002 and abs(z[1] - 7.06) < 0.02
rows = {(-1, 0.5): (42, 18.0, -6, 0.945, 0.876, 72), (0, 0.5): (162, 37.0, 18, 0.546, 0.413, 98),
        (0, 0.0): (222, 46.5, 30, 0.447, 0.326, 111), (1, 0.5): (522, 93.9, 90, 0.227, 0.153, 174)}
grid = [10 ** (-2 + 0.02 * i) for i in range(101)]
for (y, cV), (k0, g1, ginf, z70, zxi, need) in rows.items():
    k = kmet(y, cV); Lm = cum(k); g = lambda q: 16 + 12 * q * at(Lm, q)
    assert abs(120 * k(1e-6) - k0) < 0.01 and abs(g(1) - g1) < 0.06 and abs(g(3000) - ginf) < 0.1
    assert abs(16 + 9 + 12 * (5 + 4 * y + 2 * y * y) - 72 - 2 * (4 + 12 * cV - 12) + 1 - ginf) < 1e-9   # tail rule
    assert abs(zeros(g, 74, 0)[0] - z70) < 0.003 and abs(zeros(g, 4, -2.15)[0] - zxi) < 0.003
    ok = lambda n: min(M(q, 4 + n, 0) - g(q) for q in grid) > 0
    assert ok(need) and not ok(need - 1)
assert abs(133 / 10 * 60 - 798) < 1e-9
```

## What it changes

- **Kill condition 1** ("the metric's Weyl kernel at q = 1, once computed, requiring more hidden species than condition 6 allows"): not computed in a gauge-independent way, so it does not fire. Every continuation and the benchmark of Result 5 push towards it. Its wording should name the calculation of Result 6.
- **Kill condition 3**: fires within each continuation (a zero at q = 0.23 to 0.95 for content meeting the present condition). Not to be scored on these (Result 1).
- **Kill condition 4** and `smooth-cutoff.md`: its closing "obligation (a) becomes a condition on the metric's own loop" stands. The metric's share does not die away like matter's: in three of four members it stays positive at large q. `smooth-cutoff.md`'s convention "g = 16 is kept as a constant" is the q = 0 value only.
- **Requirement row 2** stays "partly". Its evidence column should read: no real pole below 1/ℓ at leading order in 1/N with the metric's share frozen at its q = 0 value; the metric's own kernel is of the same order as matter's and not computed on shell.
- **Prediction 1**: "70 hidden scalars, or ξ below −2.15" is the frozen-g number. With the metric's kernel it is 72 to 174, or −2.2 to −5.4.

## What was tried and not done

- Not done: the on-shell self-energy of Result 6; the gauge sector off shell; non-minimal operators; the spin-0 kernel g₀(q) for D₀; smooth proper-time weights (sharp cut only).
- Searched: the repository for a metric form factor (none). No literature search for unimodular graviton form factors beyond [1] and [3].

## Sources

1. Percacci 2017, arXiv:1712.09903, Eqs. 35, 42 and the sentence before Eq. 42. **Opened** in part.
2. Codello & Zanusso 2012, arXiv:1203.2034, Eqs. 2.1, 2.2, 4.1, 5.1–5.3. **Opened** in part.
3. Codello, Percacci & Rahmede 2008, arXiv:0805.2909, Eqs. 30–32, 53, 54, 81. **Opened** in part.
4. Salvio & Strumia 2014, "Agravity", arXiv:1403.4226, Eq. 34a. **Opened** in part (that equation and the sentence before it).
5. In this repository: `proposal.md` (revision 5), `attacks/codinhood-5.md`, `development/smooth-cutoff.md`, `kernel_poles.py`. Disclosure: files of this framework were committed under this account in other sessions.
