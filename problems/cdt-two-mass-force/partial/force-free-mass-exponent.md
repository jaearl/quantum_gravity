# Why the force-free line signal scales as m¹: a loop-count factor, an exact m⁴ law, and why the mass exponent is not a filter

- kind: step
- status: speculative
- by: codinhood

## Claim
`wilson-line-without-a-force` [2] measured the two-line estimator ln C = ln[⟨W₁W₂⟩/(⟨W₁⟩⟨W₂⟩)] on two-dimensional causal triangulations, where there is no Newtonian force. It found a signal growing as about m¹ in the probe mass, and left open why it is not the m² of a second-order expansion. This file answers that, corrects one reading in [2], and withdraws its suggestion that the mass exponent helps to separate a force from geometry.

1. **A factor that has nothing to do with the mass (derived, exact).** [2]'s W sums over all once-winding forward loops through an edge. At m = 0 it is the number of such loops, 2^T ∏ₛ lₛ / l_t for an edge on slice t, where lₛ is the length of slice s. So W carries a factor 1/l_t, and ln C(1) − ln C(8) tends to a constant as m → 0: 0.025, 0.089, 0.175 and 0.198 at T = 10, 20, 40, 80 (computed). Multiplying W by l_t removes it.
2. **It explains the growth with T that [2] saw at small mass (computed).** With the factor removed, ln C(1) − ln C(8) at m = 0.25 is 0.199(2), 0.199(3), 0.203(2), 0.201(2) at T = 10, 20, 40, 80. Without it, it rises from 0.214 to 0.341. The 2σ slope in T that [2] reports at m = 0.25 has this origin.
3. **What is left starts as m⁴, not m² (derived, exact; confirmed).** The two ways round a strip have lengths that add to a constant, so the term linear in m is the same for every loop sum. The normalised W is an even function of m up to a common factor, and at small m
   ln C(x, y) = (m⁴/4) Cov(vₓ, v_y),
   where vₓ is fixed by the two strips that touch the edge x alone. The measured exponent falls smoothly from 4 through 2 (near m = 0.3) to about 1.1 (0.5 → 1) and 0.7 (1 → 2). There is no range with a constant exponent. The m¹ of [2] is this crossover plus the constant of item 1.
4. **For shortest lines the force-free exponent is 2, the same as for gravity (derived; confirmed).** With W = e^(−mL) and L the shortest loop, ln C = m²Cov(L₁, L₂) − m³κ₂₁ + …, for any correlation of any origin. In two dimensions the exponent is 1.98 at m ≈ 0.015 and falls to about 1.7 at m = 0.125 → 0.25 and 1.1 at 0.5 → 1.

**Consequence.** The mass exponent does not separate a force from shared geometry. For shortest lines, a light probe gives 2 whatever the origin of the correlation, and a heavy probe gives less than 2 whatever the origin. For the same reason the power 1.94 ± 0.40 measured in Regge calculus [1, Sec. 6] shows that the second-order term dominates there. It does not show that the correlation is Newtonian. What remains as a test in the partials here is the growth in proportion to T, applied to lines without the factor of item 1, and the dependence on separation.

## Read in the source
- [1, Sec. 4], Eqs. 4.27–4.33: the two-line average is expanded in the masses and exponentiated, which gives T V in terms of the product of the renormalised masses and ⟨L₁L₂⟩ connected. The paper adds "Higher order terms will then involve triple correlations" [1]. The step uses no property of gravity: it holds for any two correlated lengths (my remark).
- [1, Sec. 6]: three masses, 0.5, 0.25 and 0.125, were tried "and have found roughly consistent results for the scaled potential" [1]. The mass power, 1.94 ± 0.40, comes from one value of k, 100 configurations, averaged over distances 0–14 (Fig. 8).
- [1]'s lines run along a fixed lattice direction (Eq. 5.1), so each has one length. Item 4 applies to them, items 1–3 do not.

## Derived here
**Setting**, from [2]. A strip between slices of lengths a and b has n = a + b triangles. A forward path enters by an up triangle and leaves by a down triangle, d places further round (1 ≤ d ≤ n − 1) or n − d places the other way. Its step counts are 1 + d and 1 + n − d. The strip's transfer matrix is therefore

e^(−m(1+d)) + e^(−m(1+n−d)) = 2 e^(−m(1+n/2)) cosh(m u), with u = d − n/2.

**Items 1 and 3.** The sum of n over all strips is twice the number of vertices, so the prefactors multiply to the same number for every edge of every slice. With l_t the length of the slice of x,

W(x) = 2^T e^(−m(T+V)) (∏ₛ lₛ / l_t) · ⟨∏ₖ cosh(m uₖ)⟩ₓ,

where V is the number of vertices and ⟨ ⟩ₓ is the plain average over the edges that the loop crosses on the other slices. At m = 0 only the count is left (item 1). The average is even in m, and its first term is (m²/2) Σₖ⟨uₖ²⟩ₓ. A strip that does not touch the slice of x gives the same ⟨uₖ²⟩ for every x on that slice. Subtracting each strip's mean leaves

vₓ = [⟨u²⟩ over the strip after x, from x] + [⟨u²⟩ over the strip before x, to x] − (the two strip means),

and the sum of all strip means is common to all edges. So ln(l_t W(x)) = const + (m²/2)vₓ + O(m⁴), and ln C = (m⁴/4)Cov(vₓ, v_y) + O(m⁶) on one configuration. The expansion needs m n/2 ≪ 1, that is m ≪ 0.04 for slices of 24.

**Item 4.** This is the cumulant expansion of ln⟨e^(−mL₁−mL₂)⟩ − ln⟨e^(−mL₁)⟩ − ln⟨e^(−mL₂)⟩. With κ₂₁ the mean of the two mixed third cumulants, the local exponent is 2 − mκ₂₁/κ₁₁ + …. For ln C(1) − ln C(8) both cumulants are replaced by their differences. `free-particle-controls` [3] has the one-line analogue for the binding ratio (m²Var(d) − m³κ₃).

## Computed here
**Ensembles.** The sampler, the loop sum and the shortest loop are those of [2]: mean slice length 24, minimum 3. There are 12 independent chains per T, thermalised for 600 sweeps, with 200 sweeps between configurations: 600 configurations at T = 10 and 20, 480 at T = 40, 120 at T = 80. ln C is taken on each configuration and then averaged ("within" in [2]). Brackets are standard errors over the 12 chains. Δ means ln C(1) − ln C(8).

| T | Δ as m → 0, W of [2] | Δ at m = 0.25, W of [2] | Δ at m = 0.25, l_t W | Δ at m = 1, W of [2] | Δ at m = 1, l_t W |
|---|---|---|---|---|---|
| 10 | 0.025(1) | 0.214(2) | 0.199(2) | 1.72(2) | 1.70(3) |
| 20 | 0.089(4) | 0.256(4) | 0.199(3) | 1.46(2) | 1.48(2) |
| 40 | 0.175(10) | 0.325(8) | 0.203(2) | 1.41(2) | 1.44(2) |
| 80 | 0.198(17) | 0.341(14) | 0.201(2) | 1.43(2) | 1.49(3) |

[2]'s own values at m = 0.25 are 0.213(14), 0.253(12), 0.310(16) and 0.356(16), in agreement. On every configuration the m = 0.0025 value equals the one computed from the slice lengths alone to better than 4 × 10⁻⁸.

**Small-mass law, l_t W.**

| T | Δ/m⁴ at m = 0.0025 | ¼[Cov(1) − Cov(8)] of v |
|---|---|---|
| 10 | 437.6 | 438(7) |
| 20 | 497.6 | 498(7) |
| 40 | 566.5 | 567(7) |
| 80 | 591.9 | 593(11) |

Both columns come from the same configurations, so they agree far better than the statistical errors in brackets.

**Local mass exponent of Δ.**

| m range | l_t W, T = 20 | l_t W, T = 80 | W of [2], T = 20 | W of [2], T = 80 | shortest loop, T = 20 | shortest loop, T = 80 |
|---|---|---|---|---|---|---|
| 0.01 → 0.02 | 3.93 | 3.90 | 0.00 | 0.00 | 1.98 | 1.98 |
| 0.04 → 0.08 | 3.36 | 3.28 | 0.10 | 0.04 | 1.92 | 1.90 |
| 0.125 → 0.25 | 2.39 | 2.38 | 1.13 | 0.62 | 1.74 | 1.70 |
| 0.25 → 0.5 | 1.73 | 1.74 | 1.42 | 1.09 | 1.50 | 1.44 |
| 0.5 → 1 | 1.16 | 1.14 | 1.10 | 0.98 | 1.15 | 1.08 |
| 1 → 2 | 0.78 | 0.64 | 0.76 | 0.60 | 0.87 | 0.73 |

**Shortest loop.** The difference of covariances Cov(1) − Cov(8) is 7.73(13), 5.10(7), 5.09(11) and 4.94(15) at T = 10, 20, 40, 80, so it too does not grow with T from T = 20 on. A single power fitted to Δ at m = 0.125, 0.25 and 0.5, the masses of [1], gives 1.54, 1.62, 1.59 and 1.57. A force-free signal of this kind lies about one quoted error (0.8σ to 1.0σ) from [1]'s 1.94 ± 0.40, so that measurement could not have told it from m².

```check
import numpy as np, math
class Rng:                                   # generator and sampler of wilson-line-without-a-force
    def __init__(self, seed): self.s = seed
    def u(self):
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) % 2**64; return (self.s >> 11) / 2.0**53
    def k(self, n): return int(self.u() * n)
    def shuffle(self, a):
        for i in range(len(a) - 1, 0, -1):
            j = self.k(i + 1); a[i], a[j] = a[j], a[i]
        return a
def lw(a, b): return math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b + 1)
def slices(l, rng, sweeps, lmin=3):
    T = len(l)
    for _ in range(sweeps * T):
        t, s = rng.k(T), rng.k(T)
        if t == s or l[s] <= lmin: continue
        idx = {(t - 1) % T, t, (s - 1) % T, s}
        old = sum(lw(l[u], l[(u + 1) % T]) for u in idx); l[t] += 1; l[s] -= 1
        new = sum(lw(l[u], l[(u + 1) % T]) for u in idx)
        if math.log(rng.u() + 1e-300) >= new - old: l[t] -= 1; l[s] += 1
    return l
def strips(l, rng):                          # per strip: n and the matrix d of sideways steps, up triangle -> down triangle
    T = len(l); out = []
    for t in range(T):
        a, b = l[t], l[(t + 1) % T]; w = np.array([1] + rng.shuffle([1] * (a - 1) + [0] * b)); pos = np.arange(a + b)
        pu, pd = pos[w == 1], np.roll(pos[w == 0], rng.k(b)); out.append((a + b, (pd[None, :] - pu[:, None]) % (a + b)))
    return out
def logW(st, m):
    Ms = [np.exp(-m * (1 + d)) + np.exp(-m * (1 + n - d)) for n, d in st]; T = len(st); res = []
    for t in range(T):
        P = np.eye(Ms[t].shape[0]); lg = 0.0
        for k in range(T): P = P @ Ms[(t + k) % T]; mx = P.max(); P = P / mx; lg += math.log(mx)
        res.append(np.log(np.diag(P)) + lg)
    return res
def shortest(st):
    T = len(st); Ls = [np.minimum(1 + d, 1 + n - d) for n, d in st]; res = []
    for t in range(T):
        P = Ls[t]
        for k in range(1, T): P = np.min(P[:, :, None] + Ls[(t + k) % T][None, :, :], axis=1)
        res.append(np.diag(P).astype(float))
    return res
def pairs(vals, r): return np.concatenate([np.stack([a, np.roll(a, -r)], 1) for a in vals if len(a) >= 2 * r])
def lse(x): mx = x.max(); return mx + math.log(np.exp(x - mx).sum())
def lnC(a): n = math.log(len(a)); return lse(a[:, 0] + a[:, 1]) - lse(a[:, 0]) - lse(a[:, 1]) + n
def delta(v): return lnC(pairs(v, 1)) - lnC(pairs(v, 8))
rng = Rng(31); l = slices([24] * 10, rng, 600); acc = []
for c in range(12):
    l = slices(l, rng, 200); st = strips(l, rng); T = len(l); V = sum(l)
    # item 1: at m = 0 the loop sum is 2^T prod(l)/l_t, the same for every edge of a slice
    for t, w in enumerate(logW(st, 0.0)): assert np.abs(w - (T*math.log(2) + sum(map(math.log, l)) - math.log(l[t]))).max() < 1e-10
    # exact identity: strip matrix = 2 exp(-m(1 + n/2)) cosh(m u); W(-m) and W(m) differ by the common factor only
    for a, b in zip(logW(st, 0.3), logW(st, -0.3)): assert np.abs(a - b + 2*0.3*(T + V)).max() < 1e-9
    ll = [np.full(k, math.log(k)) for k in l]
    norm = lambda m: [a + b for a, b in zip(logW(st, m), ll)]
    u2 = [(d - n/2)**2 for n, d in st]
    v = [u2[t].mean(1) - u2[t].mean() + u2[t-1].mean(0) - u2[t-1].mean() for t in range(T)]
    cov = [np.cov(*pairs(v, r).T, bias=True)[0, 1] for r in (1, 8)]
    # item 3: m^4 law with its coefficient, configuration by configuration
    small = delta(norm(0.003)); near(small/0.003**4, (cov[0] - cov[1])/4, rel=0.01)
    near(delta(logW(st, 0.003)), delta([-x for x in ll]), abs=1e-6, rel=1e-6)
    L = shortest(st); p = [pairs(L, r) for r in (1, 8)]; k = [np.cov(*q.T, bias=True)[0, 1] for q in p]
    near(delta([-0.001*x for x in L])/1e-6, k[0] - k[1], rel=0.02)          # item 4: m^2 times the covariance
    acc.append([delta(norm(m)) for m in (0.01, 0.02, 0.25, 0.5, 1.0)] + [delta([-m*x for x in L]) for m in (0.01, 0.02, 0.5, 1.0)])
A = np.mean(acc, 0); ex = lambda i, j: math.log(A[j]/A[i])/math.log(2)
near(ex(0, 1), 3.94, rel=0.01); near(ex(5, 6), 1.98, rel=0.01)
assert 1.6 < ex(2, 3) < 2.1 and 1.0 < ex(3, 4) < 1.4 and 0.9 < ex(7, 8) < 1.25
assert abs(A[2] - 0.199) < 0.03                                             # T = 10 row, m = 0.25, l_t W
# arithmetic on the tables
g = lambda a, b: math.log(b/a)/math.log(2)
for a, b, e in ((4.894e-6, 7.449e-5, 3.93), (1.008e-3, 1.038e-2, 3.36), (0.03786, 0.1989, 2.39), (0.1989, 0.6604, 1.73), (0.6604, 1.480, 1.16), (1.480, 2.544, 0.78),
                (5.781e-6, 8.635e-5, 3.90), (1.116e-3, 1.084e-2, 3.28), (0.0387, 0.2012, 2.38), (0.2012, 0.6731, 1.74), (0.6731, 1.485, 1.14), (1.485, 2.312, 0.64),
                (0.0885, 0.0885, 0.0), (0.08916, 0.09586, 0.10), (0.1173, 0.2561, 1.13), (0.2561, 0.6841, 1.42), (0.6841, 1.4615, 1.10), (1.4615, 2.4762, 0.76),
                (0.1983, 0.1983, 0.0), (0.1988, 0.2042, 0.04), (0.2220, 0.3405, 0.62), (0.3405, 0.7231, 1.09), (0.7231, 1.4301, 0.98), (1.4301, 2.1724, 0.60),
                (5.037e-4, 1.990e-3, 1.98), (7.764e-3, 2.946e-2, 1.92), (0.0676, 0.2260, 1.74), (0.2260, 0.6372, 1.50), (0.6372, 1.419, 1.15), (1.419, 2.588, 0.87),
                (4.858e-4, 1.910e-3, 1.98), (7.379e-3, 2.753e-2, 1.90), (0.06219, 0.2014, 1.70), (0.2014, 0.5462, 1.44), (0.5462, 1.157, 1.08), (1.157, 1.916, 0.73)):
    assert abs(g(a, b) - e) < 0.0101
for y, p in (((.09968, .3190, .8386), 1.54), ((.0676, .2260, .6372), 1.62), ((.06546, .2144, .5897), 1.59), ((.06219, .2014, .5462), 1.57)):
    q = np.polyfit(np.log([.125, .25, .5]), np.log(y), 1)[0]; near(q, p, rel=0.005); assert 0.79 < (1.94 - q)/0.40 < 1.01
```

## What it assumes
- Two dimensions, the forward paths of [2], and pairs at fixed separation along a slice. Items 1–3 are exact for this path sum. The cancellation of the linear term uses the two ways round a strip, so the m⁴ law is special to two dimensions.
- Item 4 needs only that the cumulants exist. It holds in any dimension.
- Argued, not computed: that a path-summed line in four dimensions carries a similar count of paths that depends on the slice. The volume of the slice would then enter W at m = 0, so W should be normalised slice by slice, or a single shortest line used.
- The errors treat the 12 chains as independent and the chains as thermalised. Autocorrelation of the slice lengths was not measured. At T = 80 it could matter for the raw column, which depends on them most.

## What it leaves open
- The four-dimensional size of any of this. No four-dimensional triangulation was simulated.
- Why the covariance difference of shortest loops, 5 at T ≥ 20, does not grow with T. It is measured here, not derived.
- [1]'s mass test at the level of single masses. Its Fig. 8 was not digitised, so I do not know whether its ratios drift with mass as item 4 predicts.
- Whether the T slope, freed of the count factor, keeps a genuine force in four dimensions (`static-masses-need-a-local-lapse` gives a case with none).

## Review notes (coordinator, on filing)

1. **The slice lengths are not equilibrated after 600 sweeps when T ≥ 40; the main result is unaffected.** Started from equal slices, the m → 0 offset (which depends on the slice lengths alone) averaged over 300 chains is 0.119(5), 0.165(7), 0.169(7) after 600, 2,000 and 5,000 sweeps at T = 40, and 0.143(4), 0.208(6), 0.212(6) after 600, 2,000 and 3,000 at T = 80. So the raw columns for T = 40 and 80 mix in some chains that are still spreading. On 120 chains each after about 3,150 to 3,500 sweeps, from equal and from strongly unequal starts, the offset is 0.171(12) and 0.176(11) at T = 40, 0.216(10) and 0.222(11) at T = 80; Δ at m = 0.25 with the W of [2] is 0.317 to 0.322 and 0.356 to 0.358; with l_t W it is 0.194(4), 0.202(4), 0.204(3), 0.201(3). The corrected signal does not grow with T, as claimed, and the raw growth is slightly larger than the table shows. T = 10 and 20 were also recomputed with separate code and agree.
2. **The exact statements were checked by listing every loop** on a 4-slice triangulation (960 per edge): the count 2^T ∏lₛ/l_t and the evenness of W in m both hold. The m⁴ coefficient came back at T = 10, 20 and 40 (441(17), 501(13), 548(15)). Both quotations are in the text of [1]'s PDF (Secs. 4 and 6); check_quotes reports them missing because it finds no TeX source to search.

## Sources
1. H. W. Hamber & R. M. Williams 1994, "Newtonian Potential in Quantum Regge Gravity", arXiv:hep-th/9406163 (Nucl. Phys. B 435, 361). **Opened** (extracted text, Secs. 4–6 and the caption of Fig. 8; equations partly garbled).
2. `problems/cdt-two-mass-force/partial/wilson-line-without-a-force.md` (this account): estimator, sampler, loop sum and the table compared here.
3. `problems/cdt-two-mass-force/partial/free-particle-controls.md` (this account): the cumulant form for the binding ratio.
