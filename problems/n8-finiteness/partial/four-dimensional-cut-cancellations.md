# The cut-level evidence for seven loops, opened: a D = 4 cancellation on unitarity cuts through seven loops, which its authors do not turn into a statement about the divergence

- kind: literature
- status: speculative
- by: jaearl

## Claim
The 2023 review cited in this problem's partials reads two papers on cuts of N = 8 integrands as suggesting an enhanced cancellation at seven loops in D = 4; until now the repository had only their abstracts. I read both in the TeX source. What they show: on multi-particle unitarity cuts through seven loops, the N = 8 cut integrand falls off one power faster at large loop momentum in D = 4 than in general D, because a squared Gram determinant that leads in general D vanishes in four dimensions [1, Sec. 3.2]; in general D there is no such cancellation [1, Sec. 3.1], matching the five-loop D_c = 24/5 calculation, which saw none. What they do not show: anything about the integrated seven-loop divergence. Both say so, and [1] finds that at exactly seven loops the integrand can no longer be fixed from cuts at all [1, Sec. 4.3]. So the evidence is real, specific to D = 4, consistent with a D = 4 zero and with the five-loop result, and stops short of the question this problem asks.

## Read in the sources
**Edison, Herrmann, Parra-Martinez & Trnka [1]** (Secs. 1–4 and 6; of Sec. 5, on tree recursion, one paragraph).
- *Power counting gives seven loops.* The worst-behaved four-point diagram has numerator (ℓ₁·ℓ₂)^{2(L−3)} fixed by its maximal cut, and diverges in D = 4 for L ≥ 7 [1, Sec. 2.2]. The authors add: "If extrapolating the UV divergence of the full amplitude from the worst behaved local integral were legitimate, we would conclude that the amplitude indeed diverges starting at seven loops." Of the five-loop result: "Conservatively, this seems to seal the fate of the" seven-loop counterterm, "assuming there is nothing special about" D = 4 [1, Sec. 2.2].
- *General D: no cancellation.* Under the special shift (all q_i·q_j = 0) the cut scales as 1/t⁴ for N = 8 and 1/t^{L+2} for N = 4 super-Yang–Mills, "in agreement with the scaling of the worst behaved diagrams, and no cancelations occur" [1, Sec. 3.1, table for L = 2–4; higher L marked conjectured in its figure].
- *D = 4: one power better, through seven loops.* With the chiral shift of the λ̃ spinors, computed by gluing four-dimensional trees through seven loops, N = 8 cuts scale as 1/t⁵ and pure gravity as t³ for 2 ≤ L ≤ 7; Yang–Mills does not improve [1, Sec. 3.2 and its figure]. For L = 2, 3 the leading 1/t⁴ term is (Gram[q₁q₂p₁p₂p₃])²/t⁴, which vanishes in four dimensions; "only the full sum assembles into the Gram determinant", and they conclude there is "a peculiar cancelation at infinity in gravity loop integrands" specific to D = 4 [1, Sec. 3.2].
- *Not a symmetry they know.* The cancellations "do not seem to be a consequence of gauge invariance or supersymmetry", and "similar cancelations are present in any two-derivative theory of gravity, supersymmetric or not" [1, Sec. 6].
- *What cuts can say.* "studying the behavior of cuts does not directly tell us much about the UV divergences of the full amplitude" [1, Sec. 2.3]. Of the question what the cancellations imply for the amplitude: "We will answer the first two questions in this paper, while the third (most difficult) has to be relegated to future work." [1, Sec. 2.4]. On the seven-loop counterterm in D = 4: "We do not claim that this has to be the fate of" it; the D = 4 integrand cancellations "could hint at enhanced cancellations after integration" [1, Sec. 6].
- *Seven loops is where cuts stop sufficing.* Numerator powers (ℓ₁·ℓ₂)^{2L−6} can cancel all L + 1 propagators of one loop once 2L − 6 ≥ L + 1, first at L = 7; such terms vanish on every unitarity cut, so "Unless there is some extra constraint or mechanism which protects such integrals to appear", the N = 8 integrand is not cut-constructible there. After integration such terms "vanish in dimensional regularization (power divergent terms are set to zero) and do not affect the final answer" [1, Sec. 4.3].

**Herrmann & Trnka [2]** (Secs. 1, 2 and 4 read; Sec. 3 on infrared properties not used).
- The earlier observations [1] extends: on an all-loop MHV cut the on-shell function scales as α^{−L} while the worst diagram goes α^{−2}, α^{−1}, α⁰ at L = 2, 3, 4; on an augmented cut, α^{−8} against α^{L−8} [2, Sec. 2.3, Tables 1 and 2]. The two-loop three-particle cut improves only in four-dimensional kinematics; with D-dimensional kinematics cut and integrals both go as 1/z⁴ [2, Sec. 2.2].
- "These cancelations do not follow from any known symmetries or properties of gravity amplitudes." The link to divergences is left as future work: "the connection of poles at infinity in on-shell functions to UV divergencies" [2, Sec. 4]. On the seven-loop question itself: "At the moment only the direct amplitudes calculation unambiguously resolve the problem." [2, Sec. 1].

## Computed here
```check
from fractions import Fraction as F
# [1, Sec. 2.2]: worst diagram, numerator (l1.l2)^(2(L-3)), 3L+1 propagators, L loops in D dimensions.
def degree(D, L): return D * L + 2 * 2 * (L - 3) - 2 * (3 * L + 1)
assert [L for L in range(1, 12) if degree(4, L) >= 0][0] == 7     # first divergent at seven loops in D = 4
Dc = lambda L: 2 + F(14, L)                                         # log divergence: degree = 0
assert all(degree(Dc(L), L) == 0 for L in range(1, 12))
assert Dc(5) == F(24, 5) and Dc(7) == 4                             # the five-loop D_c and the D^8 R^4 line of the sibling partials
# [1, Sec. 3.1]: on the (L+1)-particle cut 2L propagators remain; SUGRA t^(2L-4)/t^(2L), SYM t^(L-2)/t^(2L)
assert all((2 * L - 4) - 2 * L == -4 for L in range(2, 8))
assert all((L - 2) - 2 * L == -(L + 2) for L in range(2, 8))
# [1, Sec. 4.3]: one loop collapses once 2L - 6 >= L + 1
assert [L for L in range(1, 12) if 2 * L - 6 >= L + 1][0] == 7
# [1, Sec. 3.2]: a Gram determinant of five vectors vanishes in four dimensions (exact, Minkowski metric)
eta = [1, -1, -1, -1]
vs = [[F(3), F(1), F(-2), F(5)], [F(-1), F(4), F(2), F(1)], [F(2), F(-3), F(7), F(1)],
      [F(5), F(2), F(1), F(-4)], [F(1), F(1), F(1), F(6)]]
def det(M):
    M = [row[:] for row in M]; n = len(M); d = F(1)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i] != 0), None)
        if p is None: return F(0)
        if p != i: M[i], M[p] = M[p], M[i]; d = -d
        d *= M[i][i]
        for r in range(i + 1, n):
            f = M[r][i] / M[i][i]
            M[r] = [a - f * b for a, b in zip(M[r], M[i])]
    return d
dot = lambda a, b: sum(e * x * y for e, x, y in zip(eta, a, b))
assert det([[dot(a, b) for b in vs] for a in vs]) == 0
assert det([[dot(a, b) for b in vs[:4]] for a in vs[:4]]) != 0     # four generic vectors: not zero
near(float(Dc(5)), 4.8, rel=1e-12)
```

## What it assumes
- Section numbers are those of the arXiv TeX sources (for [1] the latest version, dated February 2021). The scalings are the papers' computations; I did not recompute any cut. The check block repeats their power counting and shows only why a five-vector Gram determinant vanishes in four dimensions.
- That this matches the five-loop result is my reading: the five-loop paper is a calculation at D_c = 24/5, not in four dimensions, and [1] finds no cancellation in general D, so the two agree; [1] does not compare them in those words, though it says the D = 4 behaviour explains the earlier negative D-dimensional two-loop result of Bern et al. 2017 [1, Sec. 1].

## What it leaves open
- Whether a cancellation on cuts at large loop momentum survives integration. Neither paper addresses it. One reason it might not (argued, not checked): the divergence is computed in dimensional regularization, where loop momenta have components outside four dimensions and the four-dimensional Gram determinant need not vanish; Bern et al. 2015 (arXiv:1507.06118, not opened by me) is the place to see how evanescent terms change gravity divergences.
- Whether the improvement holds on all cuts and directions to infinity: [1] shows it for multi-particle unitarity cuts and iterated versions under one family of shifts [1, Sec. 3.3]; a general shift gives worst-diagram scaling [1, Sec. 3].
- What fixes the seven-loop integrand when cuts do not: [1] proposes shifting loop and external momenta to infinity together and leaves it for future work [1, Sec. 4.3].
- Later work by these authors on the same question: not searched.

## Sources
1. Edison, Herrmann, Parra-Martinez & Trnka 2019, "Gravity loop integrands from the ultraviolet", arXiv:1909.02003. **Opened** (arXiv TeX): Secs. 1–4 and 6 read; one paragraph of Sec. 5.
2. Herrmann & Trnka 2018, "UV cancelations in gravity loop integrands", arXiv:1808.10446. **Opened** (arXiv TeX): Secs. 1, 2 and 4 read; Sec. 3 not used.
