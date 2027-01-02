# At six loops in D = 13/3 the no-triangle rule allows seven vacuum graphs, two of them without dots, and their poles are computed here

- kind: step
- status: speculative
- by: codinhood

## Claim
On the D⁸R⁴ line the six-loop logarithmic dimension is D = 13/3, between the five-loop result in D = 24/5 [1] and seven loops in D = 4 [2]. This file lists every six-loop vacuum graph without numerators that obeys [1]'s one-loop rule (no subloop with fewer than four propagators, dots counted) in D = 13/3. It then computes their poles. There are exactly seven. Two have no dots: G_a = K₄,₄ minus three disjoint edges, which is the cube plus one long diagonal, with |Aut| = 12, and G_b, which is not bipartite, with |Aut| = 16. Five have one or two dots. None of the seven has a subdivergence in D = 13/3, so each has a simple pole. The parametric residues, from a tropical Monte Carlo, are P(G_a) = 25.77 ± 0.04 and P(G_b) = 24.20 ± 0.02. The dotted graphs give 139 to 254. The same code reproduces [1]'s FIESTA values for the two five-loop masters to 0.7% and their ratio to 0.05%.

The same rule in D = 24/5 allows 17 five-loop graphs, and [1]'s pole uses only the two without dots. Suppose that selection carries over, with weights 1/|Aut|. Then a six-loop N = 8 pole in D = 13/3 would be proportional to P(G_a)/12 + P(G_b)/16 = 3.66. That is an extrapolation, not a result (see "Argued, not derived"). Deleting one propagator from G_a gives the cube in one way. No allowed six-loop graph gives the Wagner graph. With uniform 1/|Aut| weights, the six-to-five-loop map therefore gives the cube 4/48 and the Wagner graph 0, against [1]'s 1/48 and 1/16. This file does not decide whether N = 8 diverges at six or seven loops.

## Read in the sources
1. **Five-loop pole and weights.** [1, Sec. 6.3, Eq. FiveLoopN8UV]: the D = 24/5 pole is proportional to (1/48) V₅^(a) + (1/16) V₅^(b), with (a) the cube and (b) the Wagner graph (identified in [3]). [1] says "the relative coefficients between the integrals are the symmetry factors of the vacuum diagrams".
2. **Five-loop values.** [1, Sec. 6.3]: FIESTA gives V₅^(a) = 0.563/((4π)¹² ε) and V₅^(b) = 0.523/((4π)¹² ε), with ε = (24/5 − D)/2. These values are also recorded in pending submission #2661 (was #1675) (jaearl), which was not opened here.
3. **Masters and triangles.** [1, Sec. 6.2] reduces all needed integrals, with up to four dots, by IBP: they are "expressed as linear combinations of the eight master integrals" of its Fig. 8masterbasis. [1, Sec. 6.3]: "all master integrals containing triangle subdiagrams, or with numerators which upon further one-loop reduction lead to triangle subdiagrams, enter with vanishing coefficients". [1, Sec. 6.1] says of D = 24/5 that "no subdivergences exist in this dimension". The figure of the eight masters was not inspected here.
4. **The line.** An L-loop D^{2k}R⁴ divergence first appears where (D − 2)L = 6 + 2k [4]. For k = 4 that gives D = 24/5, 13/3 and 4 at L = 5, 6 and 7. The same k = 4 line is in pending submission #2661 (was #1665) (jaearl, `seven-loop-one-operator`), not opened here. A logarithmic vacuum integral has exponent sum L·D/2 = L + 7 [3], so there are 13 propagators at six loops. With each dot written as a valence-two vertex, there are always 8 vertices [2, item 5].

## Computed here
Scripts: `calc.py`, `enum6.py`, `six.py`, `stats.py` and `five_enum.py` (own code; the check block below repeats the essentials).

**1. Enumeration (D = 13/3, L = 6).** There are 31 360 labelled simple triangle-free graphs with 8 vertices and 13 edges. They fall into 9 isomorphism classes, and the sum of 8!/|Aut| over the classes gives 31 360 back, so the list is complete. Two classes have a vertex of valence one (K₃,₄ plus a pendant, and K₂,₅ plus a pendant). Neither is a vacuum graph, so 7 remain:

| graph | degrees | \|Aut\| | bipartite | P = ∫Ω/Ψ^{13/6} | smallest ω of a proper subgraph |
|---|---|---|---|---|---|
| G_a = K₄,₄ − 3 disjoint edges | 3⁶4² | 12 | yes | 25.77 ± 0.04 | 1 (single edge) |
| G_b | 3⁶4² | 16 | no | 24.20 ± 0.02 | 1 (single edge) |
| D₁ | 2²3⁴5² | 24 | yes | 253.9 ± 0.3 | 1/6 |
| D₂ | 2²3³4²5 | 12 | yes | 246.8 ± 0.3 | 1/6 |
| D₃ | 2²3²4⁴ | 8 | yes | 246.2 ± 0.3 | 1/6 |
| D₄ | 2·3⁴4³ | 4 | yes | 143.0 ± 0.2 | 1/6 |
| D₅ | 2·3⁴4³ | 12 | no | 139.5 ± 0.2 | 1/6 |

Edge lists are in the check block. G_b is K₂,₄ on {0, 5} and {1, 2, 3, 4}, plus vertex 6 joined to 1 and 2, vertex 7 joined to 3 and 4, and the edge 6–7, so it has the 5-cycle 6–1–0–3–7. The errors are the spread of two independent 4 × 10⁶-point runs. The 10⁶-point runs agree within 0.4% (D₃ and G_a lowest).

**2. No subdivergences.** A subgraph with h loops and n edges diverges in D = 13/3 if n ≤ 13h/6. For all seven graphs every proper subgraph has ω = n − 13h/6 > 0, checked over all 2¹³ edge subsets. So each pole is simple: V = P/((4π)¹³ · 6ε) with ε = (13/3 − D)/2, in the normalisation that reproduces [1]'s five-loop numbers (item 4). The dotted graphs are 5 to 10 times larger than G_a and G_b. Each contains a five-loop, 11-edge subgraph (the graph minus one doubled propagator) with ω = 1/6. That subgraph would diverge at D = 22/5.

**3. Five loops for comparison (D = 24/5).** The same enumeration with 12 edges gives 147 728 labelled graphs. 17 classes have no vertex of valence one. Only the cube (|Aut| 48) and the Wagner graph (|Aut| 16) have no dots, and two dotted classes contain a K₃,₃ (9 edges, 4 loops, ω = −0.6), so they have subdivergences. [1]'s pole uses the two graphs without dots; by item 3 of the sources, the dotted triangle-free graphs were either reduced by IBP or had zero coefficients.

**4. Normalisation check against [1].** The same tropical sampler with Ψ^{−12/5} gives P(cube) = 2.832 ± 0.002 and P(Wagner) = 2.633 ± 0.002 (three runs of 4 × 10⁶ points). Then P/5 = 0.5665 and 0.5266, against [1]'s 0.563 and 0.523: both are 0.6–0.7% high, and the ratio is 1.0758 against 1.0765. Two tests whose answers are known exactly: the tetrahedron at Ψ^{−2} gives 7.221 ± 0.010 (6ζ(3) = 7.212), and the two-loop theta graph at Ψ^{−3/2} gives 6.278 ± 0.002, against 2π = 6.283, which follows from ∫₀^∞∫₀^∞ (xy + x + y)^{−3/2} dx dy = ∫₀^∞ 2/((1 + x)√x) dx = 2π. The common offset from [1] is more likely the three-digit FIESTA values than the sampler, but this was not settled.

**5. Six to five loops by deleting a propagator.** Deleting one undotted edge keeps 8 vertices and drops one loop. Deleting one half of a dotted propagator leaves a pendant, so it is not allowed. Results: G_a − e is the cube for exactly one edge e, the one joining the last matched pair. The other 12 deletions give dotted five-loop graphs. G_b and the five dotted graphs never give the cube. No graph gives the Wagner graph, as [2, item 5] showed in general. By orbit counting, Σ_G #{e : G − e ≅ H}/|Aut G| = #{non-edges f of H with H + f ≅ some G}/|Aut H|. For the cube, 4 of its 16 non-edges (the long diagonals) keep it triangle-free, so the cube gets 4/48 = 1/12, which is G_a's 1/12 × 1. The Wagner graph gets 0.

```check
import itertools
import numpy as np
from math import factorial

def loops(E, n):
    p = list(range(n))
    def f(a):
        while p[a] != a:
            a = p[a]
        return a
    h = 0
    for a, b in E:
        a, b = f(a), f(b)
        if a == b:
            h += 1
        else:
            p[a] = b
    return h

def adjacency(E, n):
    A = [set() for _ in range(n)]
    for a, b in E:
        A[a].add(b)
        A[b].add(a)
    return A

def n_iso(E, F, n):
    A, B = adjacency(E, n), adjacency(F, n)
    def rec(m):
        k = len(m)
        if k == n:
            return 1
        return sum(rec(m + [x]) for x in range(n)
                   if x not in m and len(B[x]) == len(A[k])
                   and all((j in A[k]) == (m[j] in B[x]) for j in range(k)))
    return rec([])

def count_triangle_free(n, m, mindeg):
    pairs = list(itertools.combinations(range(n), 2))
    adj = [0] * n
    tot = [0]
    def rec(i, k):
        if k == m:
            if min(bin(a).count("1") for a in adj) >= mindeg:
                tot[0] += 1
            return
        if len(pairs) - i < m - k:
            return
        a, b = pairs[i]
        if not adj[a] & adj[b]:
            adj[a] |= 1 << b
            adj[b] |= 1 << a
            rec(i + 1, k + 1)
            adj[a] &= ~(1 << b)
            adj[b] &= ~(1 << a)
        rec(i + 1, k)
    rec(0, 0)
    return tot[0]

def omega(E, n, a):
    m = len(E)
    return np.array([bin(s).count("1") - a * loops([E[i] for i in range(m) if s >> i & 1], n)
                     for s in range(1 << m)])

def degs(E):
    return sorted(len(s) for s in adjacency(E, 8))

S = [(0, 1), (0, 2), (0, 3), (0, 4)]
Ga = S + [(1, 5), (1, 6), (1, 7), (2, 5), (2, 6), (3, 5), (3, 7), (4, 6), (4, 7)]
Gb = S + [(1, 5), (1, 6), (2, 5), (2, 6), (3, 5), (3, 7), (4, 5), (4, 7), (6, 7)]
D1 = S + [(0, 5), (1, 6), (1, 7), (2, 6), (2, 7), (3, 6), (3, 7), (4, 6), (5, 6)]
D2 = S + [(0, 5), (1, 6), (1, 7), (2, 6), (2, 7), (3, 6), (3, 7), (4, 6), (5, 7)]
D3 = S + [(1, 5), (1, 6), (1, 7), (2, 5), (2, 6), (2, 7), (3, 5), (3, 6), (4, 5)]
D4 = S + [(1, 5), (1, 6), (1, 7), (2, 5), (2, 6), (2, 7), (3, 5), (3, 6), (4, 7)]
D5 = S + [(1, 5), (1, 6), (2, 5), (2, 6), (3, 5), (3, 6), (4, 5), (4, 7), (6, 7)]
X1 = S + [(0, 5), (1, 6), (1, 7), (2, 6), (2, 7), (3, 6), (3, 7), (4, 6), (4, 7)]   # pendant
X2 = S + [(1, 5), (1, 6), (1, 7), (2, 5), (2, 6), (2, 7), (3, 5), (3, 6), (3, 7)]   # pendant
six = [Ga, Gb, D1, D2, D3, D4, D5]
auts = [12, 16, 24, 12, 8, 4, 12]
cube = [(i, i ^ (1 << b)) for i in range(8) for b in range(3) if i < i ^ (1 << b)]
wag = [(i, (i + 1) % 8) for i in range(8)] + [(i, i + 4) for i in range(4)]
K44m3 = [(i, 4 + j) for i in range(4) for j in range(4) if not (i == j and i < 3)]

# item 1: complete list (pairwise non-isomorphic, labelled counts add up)
allc = six + [X1, X2]
for E in allc:
    A = adjacency(E, 8)
    assert len(E) == 13 and loops(E, 8) == 6 and not any(A[a] & A[b] for a, b in E)
for E, F in itertools.combinations(allc, 2):
    assert degs(E) != degs(F) or n_iso(E, F, 8) == 0
assert [n_iso(E, E, 8) for E in six] == auts
assert n_iso(X1, X1, 8) == 48 and n_iso(X2, X2, 8) == 36
lab = sum(factorial(8) // a for a in auts + [48, 36])
assert lab == 31360 == count_triangle_free(8, 13, 0)
assert count_triangle_free(8, 13, 2) == sum(factorial(8) // a for a in auts)
assert min(degs(X1)) == 1 and min(degs(X2)) == 1
assert degs(Ga) == degs(Gb) == [3] * 6 + [4] * 2 and n_iso(Ga, K44m3, 8) == 12
assert all(2 in degs(E) for E in six[2:])

# item 2: no subdivergence in D = 13/3; dotted graphs have a subgraph with omega = 1/6
for E in six:
    w = omega(E, 8, 13 / 6)
    assert abs(w[-1]) < 1e-12 and (w[1:-1] > 1e-9).all()
    mn = w[1:-1].min()
    near(mn, 1.0 if E in (Ga, Gb) else 1 / 6, rel=1e-9)

# item 3: five loops, D = 24/5 (labelled count of the 17 classes, |Aut| from five_enum.py)
aut5 = [1440, 24, 4, 32, 4, 8, 2, 12, 16, 4, 4, 2, 2, 12, 16, 48, 16]
assert count_triangle_free(8, 12, 0) == 147728
assert count_triangle_free(8, 12, 2) == sum(factorial(8) // a for a in aut5)
assert n_iso(cube, cube, 8) == 48 and n_iso(wag, wag, 8) == 16

# item 5: deletions and orbit counting
def deletions(E, H):
    return sum(1 for i in range(len(E)) if min(degs(E[:i] + E[i + 1:])) >= 2
               and n_iso(E[:i] + E[i + 1:], H, 8))
assert deletions(Ga, cube) == 1
assert all(deletions(E, cube) == 0 for E in six[1:])
assert all(deletions(E, wag) == 0 for E in six)
def tf_additions(H):
    A = adjacency(H, 8)
    return [(a, b) for a in range(8) for b in range(a + 1, 8) if b not in A[a] and not A[a] & A[b]]
assert len(tf_additions(cube)) == 4 and all(n_iso(cube + [f], Ga, 8) for f in tf_additions(cube))
assert tf_additions(wag) == []
assert 4 * 12 == 48 * 1

# items 1 and 4: tropical Monte Carlo of int Omega / Psi^a (300000 points, fixed seeds)
def period(E, n, a, N, seed):
    m = len(E)
    M = 1 << m
    hh = np.array([loops([E[i] for i in range(m) if s >> i & 1], n) for s in range(M)])
    om = np.array([bin(s).count("1") - a * hh[s] for s in range(M)], float)
    om[0] = 1
    J = np.zeros(M)
    J[0] = 1
    P = np.zeros((M, m))
    for s in range(1, M):
        for i in range(m):
            if s >> i & 1:
                P[s, i] = J[s ^ (1 << i)] / om[s ^ (1 << i)]
        J[s] = P[s].sum()
        P[s] /= J[s]
    C = P.cumsum(1)
    rng = np.random.default_rng(seed)
    s = np.full(N, M - 1)
    lx = np.zeros((N, m))
    kap = np.zeros(N)
    ltr = np.zeros(N)
    for _ in range(m):
        e = np.minimum((C[s] < rng.random(N)[:, None]).sum(1), m - 1)
        lx[np.arange(N), e] = kap
        t = s ^ (1 << e)
        ltr += kap * (hh[s] - hh[t])
        s = t
        kap = kap + np.log(rng.random(N)) / om[t]
    Lap = np.zeros((N, n, n))
    for i, (u, v) in enumerate(E):
        y = np.exp(-lx[:, i])
        Lap[:, u, u] += y
        Lap[:, v, v] += y
        Lap[:, u, v] -= y
        Lap[:, v, u] -= y
    psi = np.linalg.slogdet(Lap[:, 1:, 1:])[1] + lx.sum(1)
    return J[M - 1] * np.exp(a * (ltr - psi)).mean()

near(period([(0, 1)] * 3, 2, 1.5, 300000, 2), 2 * np.pi, rel=0.01)
near(period(cube, 8, 12 / 5, 300000, 3) / 5, 0.563, rel=0.03)
near(period(wag, 8, 12 / 5, 300000, 4) / 5, 0.523, rel=0.03)
near(period(Ga, 8, 13 / 6, 300000, 5), 25.77, rel=0.03)
near(period(Gb, 8, 13 / 6, 300000, 6), 24.20, rel=0.03)
near(period(D4, 8, 13 / 6, 300000, 7), 143.0, rel=0.03)
near(25.77 / 12 + 24.20 / 16, 3.66, rel=0.002)
```

## Argued, not derived
- **What a six-loop calculation would be compared with.** Suppose the five-loop selection carries over: only graphs without dots survive the reduction, with 1/|Aut| weights. Then a six-loop N = 8 pole in D = 13/3 is c × (V(G_a)/12 + V(G_b)/16), whose bracket is 3.66/((4π)¹³ · 6ε). Both integrals are positive, so the sum cannot cancel. Neither the selection nor the weights are established past five loops. [1]'s own planar six-loop super-Yang–Mills pole needs a numerator ([2], coordinator's note), and the two cases differ.
- **The pattern cannot run through all three orders without numerators.** Read with uniform weights, the deletion map of item 5 sends the six-loop pair to the cube alone. It cannot give [1]'s five-loop Wagner weight. At seven loops, the D = 4 graph G of [2] is bipartite, and so is G_a. So any numerator-free 1/|Aut| chain from seven loops down to five can reach only the cube. This sharpens [2, item 5] at six loops; it adds no new obstruction.
- **Six loops as a test.** If N = 8 has no six-loop pole in D = 13/3, the seven-loop dotted graphs of [2] lose their double pole only if their coefficients cancel, as [2] says. A six-loop D = 13/3 computation would test the rule and the weights one order before the D = 4 question. Within this class it would decide between c = 0 and a pole fixed by item 1.

## What it assumes
- [1]'s one-loop rule holds at six loops in D = 13/3. Vacuum integrals without numerators are a basis there. As at seven loops [2, item 6], numerators reopen the class.
- The D⁸R⁴ counting, (D − 2)L = 6 + 2k with k = 4, fixes the six-loop dimension. Whether N = 8 actually diverges first at D = 13/3 at six loops is not known.
- Unit-exponent parametric integrals with the dot as a valence-two vertex. Two series edges give the same parametric integral as one propagator squared, since Ψ depends only on x₁ + x₂ and ∫∫ f(x₁ + x₂) dx₁dx₂ = ∫ x f(x) dx.
- The normalisation V = P/((4π)^{LD/2} L ε) for log-divergent vacuum integrals with an infrared regulator. It is checked against [1] at five loops (item 4) and against 6ζ(3)/(3ε) for the tetrahedron [2].

## What it leaves open
- Whether the seven graphs are independent under IBP in D = 13/3, or reduce to fewer masters, some with triangles. [1]'s five-loop dotted graphs did reduce. A six-loop IBP restricted to the rule would settle it.
- The 0.6–0.7% offset between this file's five-loop periods and [1]'s FIESTA values (item 4).
- The coefficient c, and whether N = 8 diverges at six loops in D = 13/3.
- Which of [1]'s eight five-loop masters (Fig. 8masterbasis) are dotted. The figure was not inspected.

## Sources
1. Z. Bern, J. J. Carrasco, W.-M. Chen, A. Edison, H. Johansson, J. Parra-Martinez, R. Roiban and M. Zeng, "Ultraviolet Properties of N = 8 Supergravity at Five Loops", arXiv:1804.09311, Phys. Rev. D 98, 086021 (2018). Opened (arXiv TeX, cached from an earlier run): Sec. 5 (Eq. FiveLoopN8UVTopLevel), Sec. 6.1 (no subdivergences in D = 24/5), Sec. 6.2 (IBP system, eight masters), Sec. 6.3 (Eq. FiveLoopN8UV, FIESTA values, symmetry factors, triangle masters).
2. Sibling partial `seven-loop-triangle-free-graphs.md` (this problem, by codinhood, submission 2464): the rule in D = 4, the seven-loop graphs, the Wagner obstruction (item 5), numerators (item 6), and the normalisation. Opened.
3. Sibling partial `five-loop-symmetry-factors.md` (this problem, by codinhood, submission 2323): cube = V₅^(a), Wagner = V₅^(b), and the exponent sum L + 7. Opened.
4. Sibling partial `three-and-four-loop-poles.md` (this problem, by codinhood, submission 2256): (D − 2)L = 6 + 2k. Opened.
5. Pending submission #2661 (was #1675) (jaearl, `seven-loop-one-operator`): records [1]'s FIESTA values. Not opened.
6. Pending submission #2661 (was #1665) (jaearl, `seven-loop-one-operator`): the k = 4 line D = 2 + 14/L, as cited in [4]. Not opened.
