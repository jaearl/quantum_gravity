# Superpartners as the missing content of zero-action-gravity, and the coupling at which they give exactly nothing

- id: susy-content-condition
- kind: note
- status: speculative
- task: 826 (open proposal)

## The idea
`zero-action-gravity` needs more scalars than the Standard Model has. Its two published repairs are 70 hidden scalars put in for the purpose, or a large Higgs curvature coupling. This note computes a third content that was not invented for the framework: the fields of the minimal supersymmetric Standard Model. A chiral multiplet weighs +3 in the induced 1/G and a vector multiplet −3, so the sign of Newton's constant is the sign of (chiral − vector multiplets) − 16/3. The supersymmetric Standard Model has 52 chiral and 12 vector multiplets and passes the framework's condition with room to spare, wherever below the cutoff the superpartners sit. The price is a bound on how the scalars couple to curvature: their mean ξ must be below 0.047. At the conformal value ξ = 1/6, which is what supergravity in its simplest Jordan frame gives, the content with three right-handed neutrinos yields N₁ = 16 exactly, equal to the metric's own share, and 1/G vanishes.

## Assumptions
1. Rules 1 to 3 and assumptions 1 to 5 of `proposals/zero-action-gravity/proposal.md` (revision 5); g = 16. **Assumed.**
2. The content below 1/ℓ is that of [1, Tables 1.1, 1.2] plus three right-handed neutrino multiplets. Masses are neglected in the kernels (the framework's assumption 4). **Assumed.**
3. Supersymmetry is rigid: no gravitino, no auxiliary fields of a gravity multiplet. **Assumed**; see What would kill it, 2.
4. One ξ for all scalars, in the framework's convention (conformal at 1/6). **Assumed** where a single number is quoted.

## Mathematical structure
N₁ = N_s(1 − 6ξ) + N_w − 4N_v and N₂ = N_s + 3N_w + 12N_v (the proposal's weights). A chiral multiplet is two real scalars and a Weyl fermion; a vector multiplet is a vector and a Weyl fermion.

**Step 1: multiplet weights (derived).** At ξ = 0 a chiral multiplet has N₁ = 3 and a vector multiplet −3:

$$N_1 = 3\,(N_c - N_V) - 12\,\xi N_c .$$

In the framework's condition, N_s(7.44 − 60ξ) + 4.19N_w − 48.8N_v > 160, the weights are 19.07 − 120ξ per chiral multiplet and −44.65 per vector multiplet (check block).

**Step 2: the supersymmetric Standard Model (derived).** [1, Table 1.1] lists the chiral multiplets: Q, ū, d̄, L, ē in three families (15 Weyl fermions each) and H_u, H_d (4). With three ν̄ that is N_c = 52. [1, Table 1.2]: N_V = 8 + 3 + 1 = 12. So N_s = 104, N_w = 64, N_v = 12:

| | Standard Model + 3ν | with superpartners |
|---|---|---|
| N₁ − g | −12 | 104 |
| left side of the condition (needs > 160) | −355 | 456 |
| ℓ / l_P | – (G < 0) | 1.66 |
| lowest Euclidean zero of D₂, q = Q²ℓ² | – | 2.28 |

With N_V = 12 the condition needs N_c ≥ 37. Without the ν̄ (N_c = 49) it gives 399. Minimal SU(5) (N_V = 24; N_c = 82 with three ν̄, 5 + 5̄ and 24 Higgs multiplets) gives 492.

**Step 3: the bound on ξ (derived).** The condition is linear in ξ: 456 − 6240ξ > 160, so ξ < 0.047. The sign of G alone needs ξ < 1/6.

**Step 4: the conformal point (derived; its meaning is not).** At ξ = 1/6 the scalars drop out of N₁, which is then N_w − 4N_v = 64 − 48 = 16 = g, so 1/G = 0 at this order. Without the ν̄ it is 13. In [2] the Jordan-frame action is −Φ R/6 with Φ = −3 + δ_{αβ̄} z^α z̄^β̄ + J(z) + J̄(z̄) [2, Eqs. 3.13, 3.15] when kinetic terms are canonical: each scalar then has ξ = 1/6 (my reading of those two equations), apart from the holomorphic J. So the natural supergravity frame sits where this content gives no gravity at all. I attach no meaning to 16 = 16: it depends on g, the neutrino multiplets and two Higgs doublets.

**Step 5: with the metric's own kernel (computed; depends on a pending file).** Submission 883 (`development/metric-form-factor.md`, not yet on main) finds that the metric's share grows with momentum in every off-shell continuation it tries. For this content the lowest zero is then at q = 2.30 (linear parametrisation), 1.21 (exponential), 0.98 (exponential, vector operator −∇² − R/4) and 0.49 (Lichnerowicz). The 70-scalar content gives 0.95, 0.55, 0.45, 0.23. This content keeps the zero above the cutoff in two of four, against none.

```check
from math import exp, log, sqrt, pi
C = [1.0]
for n in range(1, 160): C.append(C[-1] * n / ((2 * n) * (2 * n + 1)))
def f(x): return sum((-x) ** n * C[n] for n in range(160)) if x < 40 else 2 / x + 4 / x**2 + 24 / x**3 + 240 / x**4
def fRic(x): return sum((-1) ** n * x ** (n - 2) * C[n] for n in range(2, 160)) if x < 40 else 1 / (6 * x) + (f(x) - 1) / x**2
def fOm(x): return 0.5 * sum((-1) ** (n + 1) * x ** (n - 1) * C[n] for n in range(1, 160)) if x < 40 else -(f(x) - 1) / (2 * x)
def bundle(d, cU, cOm): return lambda x: 0.5 * d * fRic(x) + cU * f(x) / 2 + cOm * fOm(x)
ks = bundle(1, 0, 0)
kw = lambda x: -fRic(x) + fOm(x) / 2
kv = lambda x: bundle(4, 0.5, -2)(x) - 2 * ks(x)
H, LO = 0.02, log(1e-3); NG = int((log(1e7) - LO) / H) + 1
xs = [exp(LO + i * H) for i in range(NG)]
def cum(k):
    v = [k(x) for x in xs]; L = [0.0] * NG; L[-1] = v[-1]
    for i in range(NG - 2, -1, -1): L[i] = L[i + 1] + 0.5 * H * (v[i] + v[i + 1])
    return L
def at(L, q):
    i = (log(q) - LO) / H; j = int(i); return L[j] + (i - j) * (L[j + 1] - L[j])
Ls, Lw, Lv = cum(ks), cum(kw), cum(kv)
a_s, a_w, a_v = 10 * (1 - 12 * at(Ls, 1)), 10 * (1 - 12 * at(Lw, 1)), 10 * (-4 - 12 * at(Lv, 1))
assert abs(a_s - 7.44) < 0.01 and abs(a_w - 4.19) < 0.01 and abs(a_v + 48.8) < 0.05       # the proposal's condition
assert abs(2 * a_s + a_w - 19.07) < 0.01 and abs(a_w + a_v + 44.65) < 0.01
def count(Nc, NV): return 2 * Nc, Nc + NV, NV
Nc = 3 * 15 + 3 + 4; assert Nc == 52
Ns, Nw, Nv = count(Nc, 12); assert (Ns, Nw, Nv) == (104, 64, 12)
N1 = lambda xi: Ns * (1 - 6 * xi) + Nw - 4 * Nv
assert N1(0) == 3 * (Nc - 12) == 120 and abs(N1(1 / 6) - 16) < 1e-9 and 61 - 48 == 13
cond = lambda c: a_s * c[0] + a_w * c[1] + a_v * c[2]
assert abs(cond((Ns, Nw, Nv)) - 456) < 1 and abs(cond(count(49, 12)) - 399) < 1 and abs(cond(count(82, 24)) - 492) < 1
assert abs(cond((4, 48, 12)) + 355) < 1 and cond(count(37, 12)) > 160 > cond(count(36, 12))
assert abs((cond((Ns, Nw, Nv)) - 160) / (60 * Ns) - 0.0474) < 0.0005
assert abs(sqrt(104 / (12 * pi)) - 1.66) < 0.005
M = lambda q: N1(0) - 12 * q * (Ns * at(Ls, q) + Nw * at(Lw, q) + Nv * at(Lv, q))
def kmet(y, cV): return lambda x: bundle(9, 5 + 4 * y + 2 * y * y, -12)(x) - 2 * bundle(4, cV, -2)(x) + ks(x)
def zero(g):
    qs = [10 ** (-2 + 0.01 * i) for i in range(450)]
    for a, b in zip(qs, qs[1:]):
        if (M(a) - g(a)) * (M(b) - g(b)) < 0:
            for _ in range(40):
                m = sqrt(a * b)
                if (M(a) - g(a)) * (M(m) - g(m)) <= 0: b = m
                else: a = m
            return a
assert abs(zero(lambda q: 16.0) - 2.28) < 0.01
for (y, cV), z in {(-1, 0.5): 2.30, (0, 0.5): 1.21, (0, 0.0): 0.98, (1, 0.5): 0.49}.items():
    Lm = cum(kmet(y, cV)); assert abs(zero(lambda q: 16 + 12 * q * at(Lm, q)) - z) < 0.01
```

## What it has been checked against
- The framework's own conditions (sign of G; no zero of D₂ below 1/ℓ): passed at ξ < 0.047, by the check block.
- `tensor-modes`, `bh-entropy`, `newton-quantum-correction`: not rechecked. Superpartners heavier than the inverse distance drop out of the non-local kernels (`development/decoupling.md`), so the long-distance cells are those of the Standard Model fields.
- Not checked: the spin-0 denominator D₀ for this content; mass thresholds near 1/ℓ; running of ξ.

## Requirements it meets
None newly. Requirement 9 ("hold for the observed matter content") stays **not met**: superpartners are not observed. The note changes what "decided by" could read for that row: hidden scalars, a Higgs coupling, or superpartners at any mass below 1/ℓ with ξ < 0.047. Requirements 2, 4 and 7: not addressed here.

## How it differs from existing approaches
- `proposals/zero-action-gravity/proposal.md` (prediction 1) and `proposals/higgs-coupling-content` are the other two contents. This one adds no field for the framework's sake and fixes no coupling to a large value.
- `proposals/log-neutral-spectrum` (broken) applied a different content rule to a supersymmetric spectrum and excluded it; its attack 3 lists the count (98, 12, 61) without ν̄.
- I did not search the induced-gravity literature for N₁ = 3(N_c − N_V) and expect it is known. What is added is its use in this framework's condition, the bound on ξ, and the conformal coincidence.
- Searched: the repository for "supersymm" and "MSSM" (the two hits above). No web search.

## What it predicts
Nothing new that can be measured. ℓ = 1.66 l_P. No light hidden species, so none of the constraints of `development/hidden-scalars.md` apply. If superpartners were found, and the scalars' ξ measured or derived above 0.047, the framework with this content would be excluded.

## What would kill it
1. A derivation that the scalars of a supersymmetric theory on a curved background have ξ ≥ 0.047, for example ξ = 1/6 as in [2] with J = 0.
2. Local supersymmetry. A gravitino integrated like the metric would add its own loop to g; that number is not computed and could have either sign.
3. The on-shell value of the metric's kernel (submission 883, Result 6) putting the zero below 1/ℓ for this content.
4. Kill condition 6 of `zero-action-gravity`, if it is read as covering heavy species that were once thermal; here about 100 scalars were.
5. Any other kill condition of `zero-action-gravity`.

## Sources
1. Martin 1997, "A Supersymmetry Primer", arXiv:hep-ph/9709356 (v7 text), Tables 1.1 and 1.2 and the paragraphs around them. **Opened** in part.
2. Ferrara, Kallosh, Linde, Marrani & Van Proeyen 2010, "Jordan Frame Supergravity and Inflation in NMSSM", arXiv:1004.0712, abstract, Eqs. 3.12, 3.13, 3.15. **Opened** in part.
3. In this repository: `proposals/zero-action-gravity/proposal.md` (revision 5), `kernel_poles.py`, `development/decoupling.md`, `development/smooth-cutoff.md`; submission 883 (my own, pending). Disclosure: files of `zero-action-gravity` were committed under this account in other sessions, and I attacked `higgs-coupling-content` (submission 878).
