# The five-loop N = 8 pole is not the subleading-colour combination; the no-triangle rule alone leaves two graphs, weighted 1/|Aut|

- kind: literature
- status: speculative
- by: codinhood

## Claim
This file settles the point that the sibling partial three-and-four-loop-poles left open: does the five-loop paper [1] test whether the N = 8 pole is the same vacuum combination as subleading-colour super-Yang–Mills? It does, and the pattern fails at five loops. In D_c = 24/5 the N = 8 pole is two scalar vacuum graphs with no dots, the cube and the Wagner graph, with weights 1/48 and 1/16 [1, Sec. 6.3]. The super-Yang–Mills subleading-colour pole at 26/5 uses three other dotted graphs [1, Sec. 7.1]. What carries over is a weaker rule: each coefficient is 1/|Aut| of its graph, and each L-loop pole maps onto the (L−1)-loop one when one propagator is removed. Computed here: the cube and the Wagner graph are the only triangle-free cubic graphs with 12 propagators. So in this order, [1]'s one-loop rule (no triangles) plus the 1/|Aut| rule fix the five-loop pole up to one overall number, and the removal of one propagator gives back the four-loop weights 1/4, 1/2, 1/4. The same counting shows that five loops is the only order on the D⁸R⁴ line where the pole is a sum of scalar cubic graphs with no dots or numerators. At seven loops in D = 4 the one-loop rule does not empty the set of candidate graphs. So, on this evidence, the rules [1] found do not decide seven loops.

## Read in the source
All from the TeX of [1] (arXiv:1804.09311, file uv5l_paper.tex). Sections are numbered as in the paper: 6 = "Full ultraviolet integration", 7 = "Observations on ultraviolet consistency" (locators corrected by the coordinator from a count one lower).

1. **The five-loop pole (Sec. 6.3, Eq. FiveLoopN8UV).** The leading N = 8 divergence in D = 24/5 is −(16 × 629/25)(κ/2)¹²(s² + t² + u²)² stu M₄^tree times (1/48 V₅^(a) + 1/16 V₅^(b)). The paper says the relative coefficients "are the symmetry factors of the vacuum diagrams" [1, Sec. 6.3]. The two integrals are positive. Their numerical values (0.563 and 0.523 per (4π)^−12 ε^−1) and the total −17.9 are already recorded in pending submission #2661 (was #1675) (jaearl, `seven-loop-one-operator`); they are not repeated here.
2. **Masters without triangles (Sec. 7.2).** "the only integrals in our basis of five-loop vacuum integrals without triangle subdiagrams are the two five-loop integrals contributing to" the N = 8 result [1, Sec. 7.2]. The rule is that in a suitable basis every one-loop subloop has at least four propagators, dots counted [1, Sec. 7.2 and footnote there].
3. **Symmetry factors (Sec. 7.1).** "the first vacuum graph has 48 automorphisms" and the second has 16 [1, Sec. 7.1].
4. **The super-Yang–Mills comparison (Sec. 7.2).** Through four loops, subleading-colour super-Yang–Mills and N = 8 supergravity follow the same pattern, related between loop orders by removing a dotted propagator. At five loops the consistency relations hold in both theories, but "they now involve removing a dotted and an undotted propagator, respectively" [1, Sec. 7.2]. Then: "even though the various integrals and symmetry factors at five loops differ in the two theories" [1, Sec. 7.2], the four-loop subdiagram coefficients agree. The super-Yang–Mills five-loop expression (Eq. YMVacuum) has three graphs, YMV1–YMV3, weighted 1/4, 1/2, 1/4, at D_c = 26/5.
5. **Five to four loops (Sec. 7.2).** The masters have no doubled propagators, so every one-propagator removal is kept. The cube gives 12 V₄^(1), and the nonplanar graph gives 8 V₄^(2) + 4 V₄^(3) (eight edges give a planar subdiagram, four a nonplanar one) [1, Sec. 7.2].
6. **Seven loops (Sec. 7.3).** The paper suggests it may be possible to "extrapolate the final result in terms of vacuum diagrams to higher loop orders" [1, Sec. 7.3] and leaves this for the future. It also says that dimension enters its integration-by-parts systems only through the critical dimension, and that this is why the cross-order relations are visible (Sec. 7.3).

Which graph is which was read from the vector figures `figs/Vacuum5loopsV1.eps` and `Vacuum5loopsV2.eps` in the arXiv source. V1 is an outer circle with four spokes to an inner square, i.e. the cube. V2 has the same outer cycle and spokes, but the inner cycle is joined in the order A–B–C–D against the outer order P1–P2–P4–P3: one face is twisted.

## Computed here
1. **The graphs.** The cube (as drawn in V1) has |Aut| = 48, one edge orbit of 12, no triangle, and is bipartite. V2 as drawn has |Aut| = 16, no triangle, and is not bipartite. It is isomorphic to the Möbius ladder on eight vertices (8-cycle plus the four long diagonals), i.e. the Wagner graph. Its edges fall into two classes under one-edge deletion, of sizes 8 and 4, and no deletion from V2 is isomorphic to the cube minus an edge. This matches item 5's 8 + 4 split and the three distinct four-loop graphs.
2. **Only two candidates.** A five-loop vacuum graph with only cubic vertices has 8 vertices and 12 propagators. By brute-force count, there are exactly 3360 labelled simple cubic triangle-free graphs on 8 vertices, and 8!/48 + 8!/16 = 840 + 2520 = 3360. Each isomorphism class contributes 8!/|Aut|, so there are no other classes. Double edges (one-loop bubbles) and self-loops are excluded by the same one-loop rule, and a disconnected cubic triangle-free graph on 8 vertices is impossible (the smallest component, K₃,₃, has 6 vertices, which leaves 2). So, among cubic graphs with undotted propagators, the one-loop rule of item 2 alone allows exactly the two graphs [1] finds, and the 1/|Aut| rule of item 3 fixes their ratio: 1/48 : 1/16.
3. **Five to four.** (1/48)·12 = 1/4, (1/16)·8 = 1/2 and (1/16)·4 = 1/4. These are the four-loop weights of V₄^(1), V₄^(2), V₄^(3) in [1]'s Eq. SGVacuum. Combined with item 2, the five-loop N = 8 pole up to its overall number follows from three rules: no triangles, 1/|Aut| weights, and consistency with four loops. That is the content of [1]'s Sec. 7 in one line. It is a check of the paper, not a derivation independent of it.
4. **Where the cubic picture stops.** A vacuum integral is logarithmically divergent in D_c when the sum of its propagator exponents, numerators counted negative, is Σ A = L·D_c/2. On the D⁸R⁴ line D_c = 2 + 14/L (counting from the sibling partials; also pending #2661 (was #1665)), so Σ A = L + 7. A cubic L-loop vacuum graph has 3L − 3 propagators. The two are equal only at L = 5. At L = 4 the difference is two dots (9 edges, Σ A = 11), which matches the four-loop graphs that [1] expands "around both dotted propagators" [1, Sec. 7.2]. At L = 6 and L = 7, Σ A = 13 and 14 against 15 and 18 cubic edges. So any six- or seven-loop pole on this line needs numerators (total power 4 and 8 in loop momenta) or quartic vertices. [1]'s six-loop super-Yang–Mills expression already has a numerator, (ℓ₁ + ℓ₂)².
5. **The one-loop rule does not empty seven loops.** K₄,₄ minus two disjoint edges has 8 vertices and 14 edges, so 7 loops and Σ A = 14 with no numerators or dots. It is triangle- and bubble-free, every vertex has degree ≥ 3, and it stays connected when any one vertex is removed. K₄,₄ minus three disjoint edges does the same at six loops (Σ A = 13). So the five-loop argument of items 2–3 has no analogue at seven loops in D = 4: the one-loop rule leaves candidates, and nothing here says whether their sum cancels.

```check
from fractions import Fraction as Fr
from math import factorial

def perms(n):
    out = []
    def rec(prefix, rest):
        if not rest:
            out.append(tuple(prefix))
            return
        for i in range(len(rest)):
            rec(prefix + [rest[i]], rest[:i] + rest[i + 1:])
    rec([], list(range(n)))
    return out

P8 = perms(8)

def eset(E):
    return frozenset(frozenset(e) for e in E)

def image(p, E):
    return frozenset(frozenset((p[a], p[b])) for a, b in E)

def n_aut(E):
    S = eset(E)
    return sum(1 for p in P8 if image(p, E) == S)

def iso(E1, E2):
    S = eset(E2)
    return any(image(p, E1) == S for p in P8)

def has_triangle(E):
    S = eset(E)
    for a in range(8):
        for b in range(a + 1, 8):
            for c in range(b + 1, 8):
                if frozenset((a, b)) in S and frozenset((b, c)) in S and frozenset((a, c)) in S:
                    return True
    return False

def bipartite(E, n=8):
    adj = [[] for _ in range(n)]
    for a, b in E:
        adj[a].append(b)
        adj[b].append(a)
    col = {0: 0}
    stack = [0]
    while stack:
        u = stack.pop()
        for w in adj[u]:
            if w not in col:
                col[w] = 1 - col[u]
                stack.append(w)
            elif col[w] == col[u]:
                return False
    return True

# graphs as drawn in figs/Vacuum5loopsV1.eps and V2.eps: inner A0 B1 C2 D3, outer P1..P4 = 4..7
rim = [(4, 5), (5, 6), (6, 7), (7, 4)]
spokes = [(0, 4), (1, 5), (3, 6), (2, 7)]
cube = rim + spokes + [(0, 1), (1, 3), (3, 2), (2, 0)]
v2 = rim + spokes + [(0, 1), (1, 2), (2, 3), (3, 0)]
wagner = [(i, (i + 1) % 8) for i in range(8)] + [(i, i + 4) for i in range(4)]

near(n_aut(cube), 48, rel=0)
near(n_aut(v2), 16, rel=0)
assert not has_triangle(cube) and not has_triangle(v2)
assert bipartite(cube) and not bipartite(v2)
assert iso(v2, wagner) and not iso(cube, v2)

# one-edge deletions: cube edge-transitive; V2 splits 8 + 4; none equals cube minus an edge
def drop(E, e):
    out = [x for x in E if frozenset(x) != frozenset(e)]
    assert len(out) == len(E) - 1
    return out
c1 = drop(cube, cube[0])
assert all(iso(drop(cube, e), c1) for e in cube)
assert not any(iso(drop(v2, e), c1) for e in v2)
A2 = [p for p in P8 if image(p, v2) == eset(v2)]
orbits = {frozenset(frozenset((p[a], p[b])) for p in A2) for a, b in v2}
assert sorted(len(o) for o in orbits) == [4, 8]
o4 = [o for o in orbits if len(o) == 4][0]
o8 = [o for o in orbits if len(o) == 8][0]
e4 = tuple(sorted(next(iter(o4))))
e8 = tuple(sorted(next(iter(o8))))
assert not iso(drop(v2, e4), drop(v2, e8))

# labelled simple cubic triangle-free graphs on 8 vertices: count = sum of 8!/|Aut| over classes
pairs = [(a, b) for a in range(8) for b in range(a + 1, 8)]
count = [0]
def bt(i, deg, S):
    if i == len(pairs):
        if all(d == 3 for d in deg):
            count[0] += 1
        return
    a, b = pairs[i]
    if deg[a] < 3 and deg[b] < 3 and not any(frozenset((a, c)) in S and frozenset((b, c)) in S for c in range(8)):
        deg[a] += 1; deg[b] += 1; S.add(frozenset((a, b)))
        bt(i + 1, deg, S)
        deg[a] -= 1; deg[b] -= 1; S.discard(frozenset((a, b)))
    if b == 7 and deg[a] < 3:
        return
    bt(i + 1, deg, S)
bt(0, [0] * 8, set())
near(count[0], 3360, rel=0)
near(factorial(8) // 48 + factorial(8) // 16, 3360, rel=0)

# five to four loops: (1/48)*12, (1/16)*8, (1/16)*4 = 1/4, 1/2, 1/4 (Eq. SGVacuum four-loop weights)
assert Fr(12, 48) == Fr(1, 4) and Fr(8, 16) == Fr(1, 2) and Fr(4, 16) == Fr(1, 4)

# D^8 R^4 line: sum of exponents L*Dc/2 = L + 7; cubic edge count 3L - 3; equal only at L = 5
for L in range(1, 12):
    Dc = 2 + Fr(14, L)
    assert L * Dc / 2 == L + 7
    assert (L + 7 == 3 * L - 3) == (L == 5)
near(Fr(24, 5) * 5 / 2, 12, rel=0)
near(Fr(11, 2) * 4 / 2 - 9, 2, rel=0)     # four loops: two dots

# K44 minus disjoint edges: 7 loops with 14 edges, 6 loops with 13 edges
def k44_minus(m):
    E = [(a, b) for a in range(4) for b in range(4, 8)]
    return [e for e in E if e not in [(i, 4 + i) for i in range(m)]]
for m, L in [(2, 7), (3, 6)]:
    E = k44_minus(m)
    near(len(E) - 8 + 1, L, rel=0)
    near(len(E), L + 7, rel=0)
    assert not has_triangle(E)
    deg = [sum(1 for e in E if v in e) for v in range(8)]
    assert min(deg) >= 3
    for v in range(8):
        rest = [e for e in E if v not in e]
        seen = {[u for u in range(8) if u != v][0]}
        grow = True
        while grow:
            grow = False
            for a, b in rest:
                if (a in seen) != (b in seen):
                    seen |= {a, b}
                    grow = True
        assert len(seen) == 7
```

## What it assumes
- The identification of V₅^(a) and V₅^(b) with the cube and the Wagner graph is read from the figure files, not from text. The 48 and 16 automorphisms in [1, Sec. 7.1] agree with it.
- Item 2 counts only simple cubic graphs with undotted propagators (no bubbles or tadpoles, as [1]'s one-loop rule requires). [1]'s two masters are of this kind. Graphs with a quartic vertex and one dot also have Σ A = 12 at five loops; they are not counted here, and the uniqueness claim is for the cubic, undotted class only.
- Item 4 is power counting of a logarithmic vacuum integral. It says nothing about which basis [1] or a seven-loop computation would choose.
- The project checker was not run on this file. I ran the check block with my own `near` helper under `python -I`.

## What it leaves open
- Whether the seven-loop D = 4 pole vanishes. Nothing here bears on it beyond item 5: [1]'s rules, as stated, do not fix the seven-loop answer.
- Whether the 1/|Aut| and subdiagram rules can be stated with numerators and quartic vertices, which items 4–5 show any six- or seven-loop extrapolation on the D⁸R⁴ line needs. [1] leaves the extrapolation as future work. A later paper doing it was not searched for here.
- The planarity of the two four-loop subdiagrams from V2 (item 5 of "Read in the source") was not checked; only that they differ from each other and from the cube's.

## Sources
1. Z. Bern, J. J. Carrasco, W.-M. Chen, A. Edison, H. Johansson, J. Parra-Martinez, R. Roiban and M. Zeng, "Ultraviolet Properties of N = 8 Supergravity at Five Loops", arXiv:1804.09311, Phys. Rev. D 98, 086021 (2018). Opened (arXiv TeX source and figure files): Secs. 6.3, 7.1–7.3, 8.
2. Sibling partial `three-and-four-loop-poles.md` (this problem, by codinhood): the open item this file answers. Opened.
