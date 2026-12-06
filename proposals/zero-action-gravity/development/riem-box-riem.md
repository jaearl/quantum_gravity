# zero-action-gravity: Riem∇²Riem = −3I₁ on every four-dimensional Ricci-flat background

- proposal: zero-action-gravity, revision 6
- task: 3774
- supports: `scorecard/two-loop-divergence.md`, partial (not moved); removes its "Back to not-addressed" condition

## Result

1. **The identity holds on Kerr and on Kasner, exactly.** Both sides are evaluated in exact rational arithmetic at two points of Kerr (a = M/2 and a = 9M/10) and at two times of a Kasner universe with three different exponents. The ratio is −3 in every case.
2. **It holds on every four-dimensional Ricci-flat background.** It is the product of two statements:
   - Ricci-flatness and the Bianchi identity give, in any dimension,

   $$R_{abcd}\nabla^2R^{abcd}=-I_1-4I_2 ,$$

   with I₁ = R^{ab}{}_{cd}R^{cd}{}_{ef}R^{ef}{}_{ab} and I₂ = R_{ijkn}R_{ilkp}R_{jlnp}, the invariants of `development/induced-r3.md`. Derived below.
   - For a tensor with the symmetries of a Weyl tensor in four dimensions, I₂ = I₁/2. This is algebraic: the block proves it as a polynomial identity in the ten components.
3. **It is not a consequence of Ricci-flatness and Bianchi alone.** In six dimensions the first statement still holds and the second fails: on a six-dimensional Kasner metric Riem∇²Riem = −441 against −3I₁ = −549 (same units). In five dimensions the two Kasner metrics tried still have I₂ = I₁/2.
4. So the assumption in `induced-r3.md`, Step 2 ("the identity is taken to hold on every Ricci-flat background; I checked one") is now derived for four dimensions, and b₆ = I₁/15120 per scalar needs no assumption about the background beyond R_{μν} = 0.

## Conventions

- Riemann sign: R^a{}_{bcd} = ∂_cΓ^a{}_{bd} − …, so R_{ijij} > 0 on a sphere, as in `induced-r3.md`. [∇_c, ∇_d]V^a = R^a{}_{bcd}V^b.
- Signature: the examples are Lorentzian (− + + +); `induced-r3.md` is Euclidean. The identity is between scalars built with the same number of metric contractions on both sides, and the algebraic step is a polynomial identity, so it does not depend on signature. (Under g → −g both sides change sign together.)
- ∇² = g^{ef}∇_e∇_f. Left side computed as ½∇²K − (∇_eR_{abcd})², K = R_{abcd}R^{abcd}.
- Kerr in Boyer–Lindquist coordinates with x = cos θ, M = 1. Kasner: ds² = −dt² + Σ t^{2p_i}dx_i², Σp_i = Σp_i² = 1, written with t = s^q so that every component is a rational function.

## Calculation

**Step 1: the differential identity.** With R_{μν} = 0 the contracted Bianchi identity gives ∇^eR_{abde} = 0. The Bianchi identity on (c, d, e) gives

$$\nabla^2R_{abcd}=-\nabla^e\nabla_cR_{abde}-\nabla^e\nabla_dR_{abec}.$$

Commuting the derivatives, the term ∇_c∇^eR_{abde} vanishes and the commutator leaves

$$\nabla^e\nabla_cR_{abde}=-R^f{}_{aec}R_{fbd}{}^e-R^f{}_{bec}R_{afd}{}^e-R^f{}_{dec}R_{abf}{}^e .$$

Contract with R^{abcd}. The two terms of ∇²R_{abcd} give the same scalar, X, so the left side is −2X. In X:
- the third term: R_{ab}{}^{fe} is antisymmetric in (f, e), and the antisymmetric part of R_{fdec} in (f, e) is ½R_{fedc} by the cyclic identity. It gives +½I₁.
- the first two terms are equal. Rewriting R_{faec} = R_{afce} and R_{fbde} = −R_{bfde}, each is +I₂.

So X = ½I₁ + 2I₂ and R_{abcd}∇²R^{abcd} = −I₁ − 4I₂. No dimension enters.

**Step 2: the algebraic identity.** A Weyl tensor in four Euclidean dimensions is two symmetric trace-free 3 × 3 matrices E and B: C_{0i0j} = E_{ij}, C_{0ijk} = ε_{jkl}B_{il}, C_{ijkl} = ε_{ijm}ε_{kln}E_{mn}. The block builds it from ten symbols, checks the symmetries, the cyclic identity and the vanishing trace, expands I₁ and I₂ as cubic polynomials and finds I₁ − 2I₂ = 0 identically. A polynomial identity holds for complex components too, so it holds in Lorentzian signature. (The usual reason, **from memory, not opened**: the six-dimensional Euler density vanishes identically below six dimensions, and on a Ricci-flat background it is proportional to I₁ − 2I₂. That would cover five dimensions as well, as the examples do.)

**Step 3: both sides on examples.** The block carries the metric as a truncated Taylor series to fourth order about the point (exact fractions), and forms the inverse metric, the connection, the Riemann tensor to second order, ∇Riem and ∇²K at the point. Units M = 1 for Kerr.

| Background | Point | Riem∇²Riem | I₁ | ratio | I₂/I₁ |
|---|---|---|---|---|---|
| Schwarzschild | r = 3 | −32/2187 | 32/6561 | −3 | 1/2 |
| Kerr, a = 1/2 | r = 3, cos θ = 1/3 | −0.0126674 | 0.0042225 | −3 | 1/2 |
| Kerr, a = 9/10 | r = 5/2, cos θ = −3/5 | +0.0207261 | −0.0069087 | −3 | 1/2 |
| Kasner (−2/7, 3/7, 6/7) | s = 2 and 3/2 | −729/2021194429628416 at s = 2 | 243/2021194429628416 | −3 | 1/2 |
| Kasner, 5D (−2/5, 1/5, 2/5, 4/5) | s = 2 | −9/2621440000 | 3/2621440000 | −3 | 1/2 |
| Kasner, 6D (−1/2, 1/4, 1/4, 1/4, 3/4) | s = 2 | −441/2³⁰ | 183/2³⁰ | −2.41 | 0.352 |

The Schwarzschild row is `induced-r3.md`'s: −288M³/r⁹ and 96M³/r⁹ at r = 3M. On Kerr I₁ changes sign between the two points, so the check is not one of magnitude only. Ricci-flatness of every metric is checked in the block (every component of the Ricci tensor is exactly zero at the point).

```check
from fractions import Fraction as F
import sympy as sp
DEG = 4
def J(c=0, var=None, nv=2):
    j = {(0,) * nv: F(c)}
    if var is not None: j[tuple(1 if i == var else 0 for i in range(nv))] = F(1)
    return j
def add(p, q, s=1):
    r = dict(p)
    for k, v in q.items(): r[k] = r.get(k, 0) + s * v
    return r
def mul(p, q):
    r = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            k = tuple(a + b for a, b in zip(k1, k2))
            if sum(k) <= DEG and v1 != 0 and v2 != 0: r[k] = r.get(k, 0) + v1 * v2
    return r
def scal(p, c): return {k: c * v for k, v in p.items()}
def rec(p):                                                   # 1/p as a series
    z = tuple(0 for _ in next(iter(p))); c = p[z]; d = scal(add(p, {z: c}, -1), F(-1) / c)
    out = {z: F(1)}; term = {z: F(1)}
    for _ in range(DEG): term = mul(term, d); out = add(out, term)
    return scal(out, F(1) / c)
def pw(s, k):
    out = {tuple(0 for _ in next(iter(s))): F(1)}; b = s if k >= 0 else rec(s)
    for _ in range(abs(k)): out = mul(out, b)
    return out
def dj(p, i): return {k[:i] + (k[i] - 1,) + k[i + 1:]: v * k[i] for k, v in p.items() if k[i] > 0}
def c0(p): return sum(v for k, v in p.items() if sum(k) == 0) if p else F(0)
def minv(g, nv):
    n = len(g); A = [[dict(g[i][j]) for j in range(n)] + [J(1 if i == j else 0, nv=nv) for j in range(n)] for i in range(n)]
    for i in range(n):
        piv = rec(A[i][i]); A[i] = [mul(piv, e) for e in A[i]]
        for k in range(n):
            if k != i and any(v != 0 for v in A[k][i].values()):
                fct = A[k][i]; A[k] = [add(e, mul(fct, A[i][m]), -1) for m, e in enumerate(A[k])]
    return [row[n:] for row in A]
def upn(T, pos, gn, N):
    out = {}
    for idx, v in T.items():
        for u in N:
            if gn[u][idx[pos]] != 0:
                k = idx[:pos] + (u,) + idx[pos + 1:]; out[k] = out.get(k, 0) + gn[u][idx[pos]] * v
    return out
def sides(g, active, nv):
    # exact (Riem box Riem, I1, I2) at the expansion point; asserts Ricci = 0 there
    n = len(g); N = range(n)
    d = lambda p, c: dj(p, active[c]) if active[c] is not None and p else {}
    gi = minv(g, nv)
    dg = [[[d(g[a][b], c) for c in N] for b in N] for a in N]
    Gl = [[[scal(add(add(dg[a][b][c], dg[a][c][b]), dg[b][c][a], -1), F(1, 2)) for c in N] for b in N] for a in N]
    Gam = [[[{} for c in N] for b in N] for a in N]
    for a in N:
        for b in N:
            for c in N:
                for e in N:
                    if gi[a][e] and Gl[e][b][c]: Gam[a][b][c] = add(Gam[a][b][c], mul(gi[a][e], Gl[e][b][c]))
    Rd = {}
    for a in N:
        for b in N:
            for c in N:
                for e in range(c + 1, n):
                    acc = add(d(Gam[a][b][e], c), d(Gam[a][b][c], e), -1)
                    for f in N:
                        acc = add(add(acc, mul(Gam[a][c][f], Gam[f][b][e])), mul(Gam[a][e][f], Gam[f][b][c]), -1)
                    for f in N:
                        if g[f][a]:
                            low = mul(g[f][a], acc)
                            Rd[f, b, c, e] = add(Rd.get((f, b, c, e), {}), low); Rd[f, b, e, c] = add(Rd.get((f, b, e, c), {}), low, -1)
    gn = [[c0(gi[a][b]) for b in N] for a in N]; Gn = [[[c0(Gam[a][b][c]) for c in N] for b in N] for a in N]
    Rn = {k: c0(v) for k, v in Rd.items() if c0(v) != 0}
    assert all(sum(gn[a][c] * Rn.get((a, b, c, e), 0) for a in N for c in N) == 0 for b in N for e in N)       # Ricci-flat
    Ru = Rd                                                    # K as a series: raise four indices with the series of g^{-1}
    for pos in range(4):
        out = {}
        for idx, v in Ru.items():
            for u in N:
                if any(x != 0 for x in gi[u][idx[pos]].values()):
                    k = idx[:pos] + (u,) + idx[pos + 1:]; out[k] = add(out.get(k, {}), mul(gi[u][idx[pos]], v))
        Ru = out
    K = {}
    for k, v in Ru.items():
        if k in Rd: K = add(K, mul(v, Rd[k]))
    boxK = sum(gn[a][b] * (c0(d(d(K, a), b)) - sum(Gn[c][a][b] * c0(d(K, c)) for c in N)) for a in N for b in N)
    D = {}
    for e in N:
        for (a, b, c, f) in [(a, b, c, f) for a in N for b in N for c in N for f in N]:
            v = c0(d(Rd.get((a, b, c, f), {}), e)) - sum(Gn[h][e][a] * Rn.get((h, b, c, f), 0) + Gn[h][e][b] * Rn.get((a, h, c, f), 0) + Gn[h][e][c] * Rn.get((a, b, h, f), 0) + Gn[h][e][f] * Rn.get((a, b, c, h), 0) for h in N)
            if v != 0: D[e, a, b, c, f] = v
    Du = D
    for pos in range(5): Du = upn(Du, pos, gn, N)
    grad2 = sum(v * D.get(k, 0) for k, v in Du.items())
    Rm = upn(upn(Rn, 0, gn, N), 1, gn, N)                      # R^{ab}_{cd}
    I1 = sum(v * Rm.get((c, e, p, q), 0) * Rm.get((p, q, a, b), 0) for (a, b, c, e), v in Rm.items() for p in N for q in N)
    Ra = upn(upn(Rn, 0, gn, N), 2, gn, N); Rb = upn(upn(Rn, 1, gn, N), 3, gn, N)       # R^i_j^k_n and R_i^l_k^p
    I2 = sum(v * Rb.get((i, l, k, p), 0) * Ra.get((j, l, m, p), 0) for (i, j, k, m), v in Ra.items() for l in N for p in N)
    return boxK / 2 - grad2, I1, I2
def diag(*e): return [[e[i] if i == j else {} for j in range(len(e))] for i in range(len(e))]
def kerr(r0, x0, a, M=1):
    r, x, one = J(r0, 0), J(x0, 1), J(1); r2 = mul(r, r); omx = add(one, mul(x, x), -1)
    rho2 = add(r2, scal(mul(x, x), a * a)); Dl = add(add(r2, scal(r, -2 * M)), J(a * a)); ir = rec(rho2)
    g = diag(scal(add(one, scal(mul(r, ir), -2 * M)), -1), mul(rho2, rec(Dl)), mul(rho2, rec(omx)),
             mul(add(add(r2, J(a * a)), scal(mul(mul(r, omx), ir), 2 * M * a * a)), omx))
    g[0][3] = g[3][0] = scal(mul(mul(r, omx), ir), -2 * M * a)
    return sides(g, [None, 0, 1, None], 2)
def kasner(q, p, s0):                                         # t = s^q
    s = J(s0, 0, 1); assert sum(p) == 1 and sum(v * v for v in p) == 1
    return sides(diag(scal(pw(s, 2 * q - 2), -q * q), *[pw(s, int(2 * q * v)) for v in p]), [0] + [None] * len(p), 1)
L, I1, I2 = kerr(3, F(1, 3), 0)                               # Schwarzschild
assert (L, I1, I2) == (F(-288, 3 ** 9), F(96, 3 ** 9), F(48, 3 ** 9)) and L == F(-32, 2187)
L, I1, I2 = kerr(3, F(1, 3), F(1, 2))
assert L == -3 * I1 and I1 == 2 * I2 and abs(float(L) + 0.0126674) < 1e-7 and abs(float(I1) - 0.0042225) < 1e-7
L, I1, I2 = kerr(F(5, 2), F(-3, 5), F(9, 10))
assert L == -3 * I1 and I1 == 2 * I2 and abs(float(L) - 0.0207261) < 1e-7 and abs(float(I1) + 0.0069087) < 1e-7
for s0 in (2, F(3, 2)):
    L, I1, I2 = kasner(7, (F(-2, 7), F(3, 7), F(6, 7)), s0)
    assert L == -3 * I1 and I1 == 2 * I2 and I1 != 0
    if s0 == 2: assert (L, I1) == (F(-729, 2021194429628416), F(243, 2021194429628416))
L, I1, I2 = kasner(5, (F(-2, 5), F(1, 5), F(2, 5), F(4, 5)), 2)
assert L == -I1 - 4 * I2 and I1 == 2 * I2 and (L, I1) == (F(-9, 2621440000), F(3, 2621440000))
L, I1, I2 = kasner(5, (F(-2, 5), F(1, 5), F(2, 5), F(4, 5)), F(3, 2)); assert L == -3 * I1 and I1 == 2 * I2
L, I1, I2 = kasner(4, (F(-1, 2), F(1, 4), F(1, 4), F(1, 4), F(3, 4)), 2)                      # six dimensions
assert L == -I1 - 4 * I2 and (L, I1, I2) == (F(-441, 2 ** 30), F(183, 2 ** 30), F(129, 2 ** 31))
assert L != -3 * I1 and -3 * 183 == -549 and abs(441 / 183 - 2.41) < 0.005 and abs(129 / 366 - 0.352) < 0.001
# Step 2: I1 = 2 I2 for a general four-dimensional Weyl tensor, as a polynomial identity
e = sp.symbols('e1:6'); b = sp.symbols('b1:6'); R3 = range(3); N = range(4)
E = [[e[0], e[1], e[2]], [e[1], e[3], e[4]], [e[2], e[4], -e[0] - e[3]]]; B = [[b[0], b[1], b[2]], [b[1], b[3], b[4]], [b[2], b[4], -b[0] - b[3]]]
eps = lambda i, j, k: (i - j) * (j - k) * (k - i) // 2
C = {}
for i in R3:
    for j in R3:
        C[0, i + 1, 0, j + 1] = C[i + 1, 0, j + 1, 0] = E[i][j]; C[0, i + 1, j + 1, 0] = C[i + 1, 0, 0, j + 1] = -E[i][j]
        for k in R3:
            v = sum(eps(j, k, l) * B[i][l] for l in R3)
            C[0, i + 1, j + 1, k + 1] = C[j + 1, k + 1, 0, i + 1] = v; C[i + 1, 0, j + 1, k + 1] = C[j + 1, k + 1, i + 1, 0] = -v
            for l in R3:
                C[i + 1, j + 1, k + 1, l + 1] = sum(eps(i, j, m) * eps(k, l, n) * E[m][n] for m in R3 for n in R3)
c = lambda *k: C.get(k, 0)
assert all(sp.expand(sum(c(a, p, a, q) for a in N)) == 0 for p in N for q in N)                               # trace-free
assert all(sp.expand(c(a, p, m, q) + c(a, m, q, p) + c(a, q, p, m)) == 0 for a in N for p in N for m in N for q in N)
assert all(sp.expand(c(a, p, m, q) - c(m, q, a, p)) == 0 and sp.expand(c(a, p, m, q) + c(p, a, m, q)) == 0 for a in N for p in N for m in N for q in N)
nz = [(k, v) for k, v in C.items() if v != 0]
P1 = sp.expand(sum(v * c(m, n, p, q) * c(p, q, a, bb) for (a, bb, m, n), v in nz for p in N for q in N))
P2 = sp.expand(sum(v * c(i, l, k, p) * c(j, l, n, p) for (i, j, k, n), v in nz for l in N for p in N))
assert P1 != 0 and sp.expand(P1 - 2 * P2) == 0
```

## What it changes

- **`scorecard/two-loop-divergence.md`**, "Back to not-addressed: the identity Riem∇²Riem = −3I₁, checked on Schwarzschild only, failing on other Ricci-flat backgrounds." It does not fail. The condition can be removed; the verdict stays **partial**, for the cell's other reasons.
- **`development/induced-r3.md`**, Step 2: the sentence beginning "**Assumption:**" can become "derived for every four-dimensional Ricci-flat background (`development/riem-box-riem.md`)". Its numbers do not change.
- **No requirement row and no other verdict moves.**

## What was tried and not done

- Recomputed by another route: the Schwarzschild row, the first Kerr row and a Kasner metric with exponents (−1/3, 2/3, 2/3) (−1/82944 against I₁ = 1/248832 at s = 2) were also computed with sympy from the symbolic metric (my script, not in the block; 181 s for Kerr). The fractions agree exactly with the series method.
- Known case reproduced first: Schwarzschild, against `induced-r3.md`.
- Not computed: a pp-wave (every curvature invariant vanishes there, so both sides are zero and the check would be empty); Ricci-flat metrics that are not of Petrov type D or I beyond Kasner; backgrounds with R_{μν} ≠ 0, where the identity has extra terms; anything about the coefficient 1/15120 itself.
- The five-dimensional statement rests on two points of one metric and on the remembered Euler-density argument.
- The identity in Step 1 was derived by hand; the six-dimensional row is its independent check, since there −I₁ − 4I₂ and −3I₁ differ.

## Sources

- `proposals/zero-action-gravity/development/induced-r3.md`; `proposals/zero-action-gravity/scorecard/two-loop-divergence.md`. No paper opened: the derivation uses the Bianchi and cyclic identities only.
