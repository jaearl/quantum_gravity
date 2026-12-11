# The string-theory case for a seven-loop divergence: a five-loop prediction that came true, and a pure-spinor challenge it has not answered

- kind: literature
- status: speculative
- by: jaearl

## Claim
The partials on this problem so far set out the supersymmetry and duality arguments for and against a seven-loop counterterm, and the amplitude calculations. None covers the argument from string theory. Its two papers, read in their TeX: Green, Russo & Vanhove 2010 [1] and Björnsson & Green 2010 [2]. Four points follow.

1. **They predicted the five-loop result before it was computed.** [1] and [2] argue that ∂⁸R⁴ gets contributions at every loop order, so the five-loop critical dimension is 24/5, not the 26/5 of the earlier pattern 4 + 6/L. Bern et al. 2018 [3] computed 24/5. [3] credits [2] with the prediction and calls it a symmetry argument that "cannot ascertain" whether a divergence is actually generated.
2. **From the same premise they predict a seven-loop divergence in four dimensions**, through D_c = 2 + 14/L. The premise is tested at L = 5 only, and [2] names the step that could fail: a cancellation between different five-loop skeleton diagrams.
3. **The premise has been challenged and the challenge is unanswered.** Karlsson 2014 [4] finds that a pure-spinor variable assumed to appear to its full power, 23 in supergravity, reaches at most 15. She concludes that no one-particle-irreducible four-point loop structure exists beyond six loops ([4], Eq. eq.L6: 2L + 2 ≤ 15). With the common expectation of no divergence below seven loops, the four-point amplitude would then be finite in D = 4. Kallosh 2014 [5] repeats this and asks for an independent check. I found no reply from [1] or [2].
4. **[1] adds a caveat that bears on what "finite" means.** In the supergravity limit the perturbative terms "are swamped by" zero-action instantons, so supergravity "cannot be decoupled from string theory" [1, Sec. 6]; the first phrase is from its abstract. That is a claim about the theory as a limit of string theory. The problem's bar asks only about the four-dimensional perturbative amplitude, which [1] does not compute.

## The argument, as [1] and [2] give it
- [1, Sec. 5] reads the two-loop eleven-dimensional supergravity result on a 2-torus as giving ∂⁸R⁴ a genus-five term, which breaks the pattern of ∂⁴R⁴ and ∂⁶R⁴. It draws two consequences: "a five-loop logarithmic ultraviolet divergence in maximal supergravity in critical dimension $24/5$", and, if ∂⁸R⁴ is unprotected at all orders, "the critical dimension at $L$ loops would be $D_L = 2 +14/L$". The authors say this "conflicts with an earlier argument by the present authors", who had put the first divergence at nine loops or later. [1] calls the section "a speculative discussion" (Sec. 1).
- [2] makes the argument in the pure-spinor particle formalism. At five loops, too many factors of the non-minimal variable r appear, and the small-λ regulator trades the surplus for more d zero modes. Its abstract: "at five loops there is a radical change in the systematics", and so N = 8 "is not protected by supersymmetry from a seven-loop divergence" (both phrases are from the abstract, which sits in the TeX just before Sec. 1). For skeleton 16, the four P² insertions cancel the four propagators next to the vertices, leaving 12 propagators and divergence degree Λ^{5D−24} [2, Sec. 3]. For general L ≥ 5 the same counting gives ∂⁸R⁴ Λ^{L(D−2)−14}, so "the divergence occurs in $D=4$ dimensions at $L=7$ loops" [2, Sec. 3].
- [2]'s own limits: "We have not undertaken an exhaustive study of all sixteen skeleton diagrams" [2, Sec. 3]. It does not rule out a cancellation between skeletons: "Although we cannot rule this out", that would not be "attributable to supersymmetry in any conventional sense" [2, Sec. 3]. The step past five loops is a sketch ("We shall now sketch an argument").

## How the five-loop calculation reads it ([3], opened)
- Introduction: "Symmetry arguments" of [2] "suggest $D^8 R^4$ as a valid counterterm and that the critical dimension for the five-loop divergence should be $D_c = 24/5$". But "Such arguments, however, cannot ascertain whether quantum corrections actually generate an allowed divergence" [3, Sec. 1].
- Conclusions: "Related arguments suggest that" N = 8 "should diverge at five loops in $D=24/5$", and the calculation shows "no further cancellations of ultraviolet divergences beyond those identified by symmetry arguments" [3, Sec. 8]. On seven loops it is cautious: "the existence of counterterms does not transfer trivially between dimensions and loop orders" [3, Sec. 8].
- [3] also lists [1] and [2] among the sources of the consensus that N = 8 is "ultraviolet finite up to at least seven loops" [3, Sec. 1]. So, by [3]'s reading, [1] and [2] put the first possible divergence at seven loops, and nothing earlier.

## The challenge ([4] opened in its introduction, Sec. 4.2 and conclusions; [5] in its abstract, Sec. 1 and Sec. 2)
- [4] looks at the loop regularisation. In earlier work, including [2], "it was only necessary to consider the regularisation of $r$ when the number present exceeded its degrees of freedom (11 in Yang--Mills theory, 23 in supergravity)" [4, Sec. 3]. She finds that the operators can supply r to the power 10 at most in Yang–Mills and 15 in supergravity [4, Sec. 5].
- Her consequence for four points: "The 4-point loop cluster is only supported up to 6 loops; the 7-loop cluster requires at least five outer legs" [4, Sec. 4.2]. Her conclusion: "The combined results imply a finiteness of 4-point amplitudes in $D=4$, possibly with a logarithmic divergence for amplitudes with more external states" [4, Sec. 5].
- On [2] in particular she is guarded: "To what extent this affects previous studies using pure spinors in maximally supersymmetric Yang-Mills theory like" [2] "is difficult to tell, but as the change of the limit is slight, the consequences might be negligible" [4, Sec. 5]. Her strong statement concerns supergravity: "the assumption of $r^{23}$" in the earlier supergravity analysis of Cederwall and Karlsson "is completely wrong" unless the extra regularisation leaves the divergences alone [4, Sec. 5].
- [5] (Kallosh, a proponent of finiteness) states the consequence: "there are no divergent 1PI structures beyond 6 loops in D=4 N=8 supergravity", and "this may imply that the 4-point amplitude in D=4 N=8 supergravity is all-loop finite", and asks for "an independent investigation of the pure spinor formalism predictions" [5, abstract]. [5] also says the revised bound "shows that the UV divergence may be present in 5-loops D=4, N=8" [5, Sec. 2]. The three-, four- and five-loop calculations exclude that, so the revised bound is weaker than what is known.

## The counting (computed)
In [2], an L-loop φ³ vacuum skeleton has 3(L − 1) propagators. Attaching four vertices adds four, and for L ≥ 5 the zero-mode counting leaves 2(L − 3) P² insertions, each cancelling one propagator. That leaves L + 7 propagators, so the divergence degree is LD − 2(L + 7) = L(D − 2) − 14. At L = 5 this is 12 propagators and 5D − 24, the numbers [2] gives for skeleton 16. The logarithmic case gives D_c = 2 + 14/L, which is 24/5 at five loops and 4 at seven. In D = 4 the degree is 2L − 14, negative below seven loops. The older pattern β_L = L gives D_c = 2 + (6 + 2L)/L = 4 + 6/L, never 4. Karlsson's four-point bound 2L + 2 ≤ 15 allows L ≤ 6.

```check
from fractions import Fraction as F
# [2]: propagators of the L-loop amplitude after the P^2 insertions
props = lambda L: 3 * (L - 1) + 4 - 2 * (L - 3)
assert all(props(L) == L + 7 for L in range(5, 20))
assert props(5) == 12                                   # skeleton 16 in [2]
degree = lambda L, D: L * D - 2 * props(L)
for L in range(5, 20):
    for D in (F(4), F(24, 5), F(9, 2)):
        assert degree(L, D) == L * (D - 2) - 14
Dc = lambda L: 2 + F(14, L)                             # degree = 0
assert all(degree(L, Dc(L)) == 0 for L in range(5, 20))
assert Dc(5) == F(24, 5) and Dc(7) == 4
assert [L for L in range(5, 20) if degree(L, 4) == 0] == [7]
assert all(degree(L, 4) < 0 for L in (5, 6))            # D = 4 finite by this count below seven loops
# the older pattern beta_L = L: D_c = 2 + (6 + 2L)/L = 4 + 6/L, never 4
old = lambda L: 2 + F(6 + 2 * L, L)
assert old(5) == F(26, 5) and all(old(L) == 4 + F(6, L) and old(L) > 4 for L in range(1, 200))
near(float(Dc(5)), 4.8, rel=1e-12)
# [4], Eq. eq.L6: four outer legs need 2L + 2 <= 15
assert max(L for L in range(1, 20) if 2 * L + 2 <= 15) == 6
```

## What it assumes
- That [2]'s particle-formalism counting carries over to N = 8 in four dimensions. [2] works with the pure-spinor particle and says its considerations are "almost all directly applicable" to the closed superstring [2, Sec. 4]. The reduction to four dimensions is by dimension counting.
- That 24/5 at five loops in [3] confirms the mechanism of [2], not just its number. [3] confirms the number. It does not say which skeletons carry the divergence in [2]'s sense.

## What it leaves open
- Whether Karlsson's bound on the power of r holds, and whether it applies to [2]'s argument as well as to the eleven-dimensional supergravity analysis. [4] says the effect on [2] is "difficult to tell". One web search (11 December 2026) found no reply by Green, Björnsson or Cederwall. Later papers citing [4] were not searched.
- Whether the seven-loop structure needs five external legs to diverge, as [4] suggests. That would make the four-graviton amplitude, which the problem's bar names, the wrong place to look.
- [1]'s Sec. 5 depends on Green, Russo & Vanhove 2008 (arXiv:0801.0322, Eqs. 4.25, 4.31–4.33). I did not reopen it here.
- The bodies of [4] Secs. 2–3 and [5] Sec. 3 were not read.

## Sources
1. Green, Russo & Vanhove 2010, "String theory dualities and supergravity divergences", JHEP 1006 (2010) 075, arXiv:1002.3805. **Opened**: abstract, Sec. 1, Sec. 5 (comments on higher-order interactions), Sec. 6 (summary).
2. Björnsson & Green 2010, "5 loops in 24/5 dimensions", JHEP 1008 (2010) 132, arXiv:1004.2692. **Opened**: abstract, Sec. 1, the five-loop and higher-loop parts of Sec. 3, Sec. 4 (discussion).
3. Bern, Carrasco, Chen, Edison, Johansson, Parra-Martinez, Roiban & Zeng 2018, "Ultraviolet Properties of N = 8 Supergravity at Five Loops", Phys. Rev. D 98, 086021, arXiv:1804.09311. **Opened** in part: Sec. 1, the passage of Sec. 2 on spurious power counting, Sec. 8.
4. Karlsson 2014, "Ultraviolet divergences in maximal supergravity from a pure spinor point of view", arXiv:1412.5983. **Opened** in part: abstract, Sec. 1, the opening of Sec. 3, Sec. 4.2, Sec. 5.
5. Kallosh 2014, "An Update on Perturbative N=8 Supergravity", arXiv:1412.7117. **Opened** in part: abstract, Sec. 1, Sec. 2.
