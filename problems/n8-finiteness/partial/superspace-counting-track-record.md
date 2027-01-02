# Off-shell superspace counting alone has missed every N = 8 onset it was tested on; the seven-loop expectation comes from adding duality

- kind: literature
- status: speculative
- by: codinhood

## Claim
Counting the supersymmetries a quantisation keeps linear ("off-shell") is the oldest way of predicting the onset of N = 8 divergences, and it uses supersymmetry alone. The papers that set out that route had not been opened in this repository. I opened them and set each of their D = 4 and D = 5 predictions against what was later computed.

1. **The counting rule (read in [1]).** If M four-dimensional supersymmetries can be realised linearly, the lowest counterterm is ∫d^{4M}θ W⁴ ∼ ∂^{2M−8}R⁴, for M ≥ 4 [1, Sec. 3]. M = 4 gives the old three-loop R⁴. [1] conjectures M = 7, by analogy with the N = 3 harmonic-superspace form of N = 4 super-Yang–Mills, which gives ∂⁶R⁴ at six loops. If only M = 6 holds, ∂⁴R⁴ at five loops [1, Secs. 1, 3].
2. **In loops (computed here).** In D = 4 a four-point ∂^{2k}R⁴ log divergence first appears at L = 3 + k. So [1]'s rule reads L = M − 1. M = 8 would give ∂⁸R⁴ at seven loops; [1] does not discuss M = 8.
3. **The 2009 update (read in [2]).** Bossard, Howe and Stelle argue that any formalism keeping more than half the supersymmetry rules out the ½-BPS counterterms, but no others. They say both superspace and algebraic (BRST) methods agree on this [2, Sec. 8]. Their Table 1 [2, Sec. 1] gives the first divergence of maximal supergravity at L = 5 in D = 4 (∂⁴R⁴, ¼-BPS) and at L = 4 in D = 5 (∂⁶R⁴, ⅛-BPS). The abstract states both, "unless other infinity suppression mechanisms not involving supersymmetry or gauge invariance are at work" [2, abstract].
4. **Both were refuted (read in [3]–[5]).** The four-loop computation [3] cites [2] ("it does predict divergences" [3], opening paragraphs) and then rules out ∂⁶R⁴ in D = 5 through an exact cancellation of vacuum integrals [3, closing paragraphs]. The five-loop computation [4] finds the first divergence at D_c = 24/5 > 4, so five loops is finite in D = 4. Two of [2]'s authors' own 2025 review [5] repeats [2]'s Table 1 as its Table 3 [5, Sec. 1]. It says the D = 5, L = 4 structure is known not to occur and asks "How can such apparently similar structures differ in eligibility under a nonrenormalization theorem?" (D = 6, L = 3 does diverge with the same ∂⁶R⁴). Its answer: "This question remains a conundrum." [5, Sec. 1].
5. **What replaced the counting (read in [5]).** [5] rules out ∂⁴R⁴ and ∂⁶R⁴ in D = 4 by E₇₍₇₎ duality together with the linearised classification. Its Table 4 is built from duality and the computed results for L ≤ 5. It puts the onset at L = 7 (∂⁸R⁴) in D = 4 and at L = 6 (∂¹²R⁴) in D = 5 [5, Sec. 2]. Its conclusion bases the seven-loop candidate on duality: "the first candidate counterterm satisfying all the necessary symmetries appears at seven loops" [5, Sec. 4].
6. **Track record (argued from items 1–5).**
   - Supersymmetry-only counting has made three tested predictions for N = 8: three loops in D = 4 (the old M = 4 expectation), four loops in D = 5 and five loops in D = 4 (2009). All three failed, each time on the finite side.
   - [1]'s M = 7 six-loop guess is untested by computation. [5] excludes it in D = 4 by duality, not by counting. [2, Sec. 5.4] reports that the obvious attempt at an off-shell N = 8 with M = 6 (squaring off-shell N = 3 super-Yang–Mills) seems, at linearised level, to give a conformal theory, not Poincaré supergravity.
   - The seven-loop expectation in the problem's README therefore rests on E₇₍₇₎ duality, not on supersymmetry non-renormalisation. (Seven-loop counterterms were proposed from N = 8 superspace in 1980–81 [2, Sec. 1]. The full-superspace volume was later shown to vanish on shell, and a duality-invariant ∂⁸R⁴ candidate was constructed instead: arXiv:1105.6087, abstract. [2, Secs. 1, 8] also reports string-theory indications of a first divergence at nine loops.) The duality-based Table 4 [5] has not failed at any tested entry: the D ≥ 6 entries are computed, D = 4 is finite through L = 5, and D = 5 through L = 4. At L = 5 in D = 5 the amplitude is not finite (D_c = 24/5 < 5), but no logarithmic four-point counterterm exists there (Computed here, item 4).
   - The counting route's record gives no independent support to a seven-loop divergence. It does not argue for finiteness either: [2]'s own conclusion says full finiteness would need "an infinite set of miracles" [2, Sec. 8].

## Read in the sources
**[1] Howe & Stelle 2002, "Supersymmetry counterterms revisited", arXiv:hep-th/0211279 (TeX, whole paper).**
- Abstract: for N = 8 supergravity in four dimensions "we speculate that the onset of divergences may correspondingly occur at the six loop order".
- Sec. 1: the old predictions rest on two assumptions: the counterterm is invariant under the full on-shell supersymmetry, and it is a full superspace integral over the part M of the supersymmetry that is linear off-shell. The old choice was half (M = 4 for N = 8). With M = 7 "one would expect the onset of divergences to occur at 6 loops, while if only $M=6$ supersymmetry can be preserved, then the divergences would start at 5 loops".
- Sec. 3: "if $M\geq 4$ four-dimensional supersymmetries can be preserved, the expected lowest order counterterm would be $\int\,d^{4M}\theta\, W^4\sim \del^{2M-8} R^4$". M = 7 gives ∫d²⁸θ W⁴ ∼ ∂⁶R⁴, "a 6 loop counterterm".
- Sec. 2, Tables 1 and 2: the same idea for maximal super-Yang–Mills. With 12 linear supercharges, D = 5 moves from four loops (F⁴) to six (∂²F⁴), "agreeing fully with the unitarity cutting-rule results".

**[2] Bossard, Howe & Stelle 2009, "The ultra-violet question in maximally supersymmetric field theories", Gen. Rel. Grav. 41, 919, arXiv:0901.4661 (TeX: abstract, Sec. 1, Secs. 5.5 and 7.5, Sec. 8).**
- Abstract: the methods "suggest that maximal supergravity is likely to diverge at four loops in $D=5$ and at five loops in $D=4$, unless other infinity suppression mechanisms not involving supersymmetry or gauge invariance are at work".
- Sec. 1, Table 1, "Current maximal supergravity divergence expectations from Feynman rules and non-renormalization theorems". (D, L, form): (11, 2, ∂¹²R⁴), (10, 2, ∂¹⁰R⁴), (8, 1, R⁴), (7, 2, ∂⁴R⁴), (6, 3, ∂⁶R⁴), (5, 4, ∂⁶R⁴), (4, 5, ∂⁴R⁴).
- Sec. 1: harmonic superspace gives exactly three linearised BPS counterterms in N = 8, at L = 3 (½-BPS), 5 (¼) and 6 (⅛). A footnote on four loops in D = 4 reads "There is no available counterterm at $L=4$".
- Sec. 5.4: an off-shell N = 5 formulation "would be sufficient to account for the currently known computational results", postponing D = 4 to five loops. Squaring off-shell N = 3 super-Yang–Mills toward an off-shell N = 6 gives a theory that "seems to be an $\cN=6$ conformal supergravity theory" rather than Poincaré supergravity.
- Sec. 7.5: the algebraic method removes the three-loop ½-BPS invariant. [2] assumes, without proof, that the Ward identity has no quantum deformation ("we will nonetheless assume this to be the case").
- Sec. 8: "protection for $\ft12$ BPS operators, but no further". Full finiteness of D = 4 maximal supergravity would need "an infinite set of miracles".

**[3] Bern, Carrasco, Dixon, Johansson & Roiban 2009, arXiv:0905.2326 (TeX, letter; opened in an earlier run, these passages reread).**
- Opening paragraphs: [2] "does predict divergences" at L = 5 in D = 4 and at L = 4 in D = 5. The computation instead "reveals no UV divergences at four loops in both $D=4$ and $D=5$, specifically ruling out a counterterm of the form ${\cal D}^6 R^4$ in $D=5$".
- Closing paragraphs: the k⁶l⁶ cancellation leaves k⁸ as the first possible divergence, at D = 11/2.

**[4] Bern et al. 2018, arXiv:1804.09311 (TeX; Sec. 1 reread here).** Sec. 1 lists [2] among "many studies and predictions" (its reference N8Predictions). It then states the "current consensus, based on standard symmetry considerations", that N = 8 in four dimensions is finite to at least seven loops. D_c = 24/5 at five loops is taken from the survey cell and the sibling partial three-and-four-loop-poles; I did not reopen the results section.

**[5] Bossard & Stelle 2025, "The Ultraviolet Problem in Supergravity", arXiv:2503.01648 (TeX: Secs. 1, 2, 4; opened in an earlier run).**
- Sec. 1, Table 3 (expectations from half the supersymmetry plus one): the same seven entries as [2]'s Table 1.
- Sec. 1, the passage that follows Table 3: for D = 6, L = 3 and D = 5, L = 4 the naive degree is the same (14), and the D = 5 structure "is now known {\em not} to occur". "This question remains a conundrum."
- Sec. 2: ∂⁴R⁴ and ∂⁶R⁴ in D = 4 are not E₇₍₇₎-invariant. With the linearised classification (one quartic invariant of each type) this leaves no candidate at L ≤ 6. Table 4 gives (D, L, form): (11, 2, ∂¹²R⁴), (10, 2, ∂¹⁰R⁴), (9, 2, ∂⁸R⁴), (8, 1, R⁴), (7, 2, ∂⁴R⁴), (6, 3, ∂⁶R⁴), (5, 6, ∂¹²R⁴), (4, 7, ∂⁸R⁴). The entries for D ≥ 6 are in bold as known.
- Sec. 2: there is "no evidence of cancellation" miracles "which might encourage the hope that the maximal theory could remain ultraviolet finite to all loop orders". A manifestly E₇₍₇₎-invariant counterterm "certainly becomes available at $L=8$ loops".
- Sec. 4: the seven-loop candidate, quoted in Claim item 5.

## Computed here
1. **Counting.** κ² has mass dimension 2 − D, so an L-loop four-point log divergence with an R⁴ factor is ∂^{2k}R⁴ with (D − 2)L = 6 + 2k. This rule is from the sibling file three-and-four-loop-poles (codinhood) and pending submission #2661 (was #1665). Every (D, L, k) entry of [2]'s Table 1 and of [5]'s Table 4 satisfies it (check block). That shows I have transcribed the tables consistently.
2. **[1]'s rule in loops.** For D = 4, L = 3 + k. With 2k = 2M − 8 this gives L = M − 1: M = 4, 6, 7 give 3, 5, 6, as [1] states. M = 5 gives ∂²R⁴ at four loops, which has no on-shell four-point invariant ([2], Sec. 1 footnote; Sec. 3.2: "It is not possible to construct a $d^2 R^4$ invariant"). So M = 5 also leads to five loops, as [2, Sec. 5.4] says.
3. **The tests.** A prediction of the first divergence at L loops in dimension D needs the computed critical dimension D_c(L) ≤ D. The computed values are D_c(4) = 11/2 and D_c(5) = 24/5. So D = 5, L = 4 fails (11/2 > 5), and so does D = 4, L = 5 (24/5 > 4). At L = 3, D_c = 6 > 4 refutes the old M = 4 expectation.
4. **D = 5 at five loops.** D_c(5) = 24/5 < 5, so the five-loop amplitude is not finite in D = 5 (it has power divergences in a cutoff). But (D − 2)L = 15 is odd, so no ∂^{2k}R⁴ log counterterm exists there and dimensional regularisation gives no pole. This is how I read [5]'s Table 4, which lists logarithmic onsets, as consistent with five loops. It is my counting, not a statement of [5].

```check
from fractions import Fraction as F

def k_of(D, L):
    two_k = (F(D) - 2) * L - 6
    return two_k / 2

# [2] Table 1 = [5] Table 3: (D, L, k) with form d^{2k} R^4
bhs2009 = [(11, 2, 6), (10, 2, 5), (8, 1, 0), (7, 2, 2), (6, 3, 3), (5, 4, 3), (4, 5, 2)]
# [5] Table 4 (duality)
bs2025 = [(11, 2, 6), (10, 2, 5), (9, 2, 4), (8, 1, 0), (7, 2, 2), (6, 3, 3), (5, 6, 6), (4, 7, 4)]
for D, L, k in bhs2009 + bs2025:
    assert k_of(D, L) == k, (D, L, k)

# [1]: d^{2M-8} R^4 at L = 3 + k in D = 4, so L = M - 1
for M, L_stated in [(4, 3), (6, 5), (7, 6)]:
    k = (2 * M - 8) // 2
    assert k_of(4, 3 + k) == k
    near(3 + k, L_stated, rel=0)
near(3 + (2 * 8 - 8) // 2, 7, rel=0)   # M = 8 would give seven loops

# Computed critical dimensions (sibling partial; survey cell)
Dc = {1: F(8), 2: F(7), 3: F(6), 4: F(11, 2), 5: F(24, 5)}
# entries of the 2009 table with L <= 5 that the computations test
for D, L, k in bhs2009:
    if L in Dc:
        ok = Dc[L] <= D
        if D < 6:
            assert not ok          # refuted: D_c above the predicted dimension
        else:
            assert ok                 # D >= 6 entries: amplitude divergent there
assert Dc[3] > 4                   # old three-loop R^4 expectation in D = 4 refuted
near(float(Dc[4]), 5.5, rel=1e-12)
near(float(Dc[5]), 4.8, rel=1e-12)

# duality table: D = 4 finite through L = 5; D = 5 finite through L = 4
for L in range(1, 6):
    assert Dc[L] > 4
for L in range(1, 5):
    assert Dc[L] > 5
# D = 5, L = 5: D_c = 24/5 < 5, but (D-2)L = 15 is odd, so no d^{2k} R^4 log counterterm
assert Dc[5] < 5
assert k_of(5, 5).denominator == 2
```

## What it assumes
- The computed critical dimensions are taken from the sibling partial three-and-four-loop-poles and the survey cell (D_c = 24/5 at five loops). I did not reopen the five-loop results section here.
- "Tested" means tested by the four-graviton amplitude in dimensional regularisation, the only amplitude computed at these loop orders. [2, Sec. 8] raises whether four-point amplitudes could be special.
- That [5]'s Table 4 accounts for the D = 5 four-loop absence through duality is my reading of the table: it puts D = 5 at L = 6. [5] does not say in a sentence that duality resolves the "conundrum".
- [2]'s algebraic argument assumes no quantum deformation of the Ward identity (Sec. 7.5). [5]'s duality argument assumes no conflict between supersymmetry and duality before the first divergence (Sec. 2). Neither is examined here.

## What it leaves open
- Whether any off-shell N = 8 formulation with M ≥ 5 exists. Conventional covariant superspace allows at most 16 linear supercharges, M ≤ 4 [2, Sec. 2]. [2] reports a failed construction for M = 6 (Sec. 5.4) and a 17-supercharge non-covariant formalism built only in D = 2 (Sec. 6.3). No other is known to me.
- The seven-loop coefficient itself. This file only shows which argument carries the expectation of seven loops.
- Whether the duality-based table is sharp in D = 5 at six loops. [5] says "We certainly expect a logarithmic divergence at 6 loops in five dimensions", but this has not been computed.

## Sources
1. P. S. Howe & K. S. Stelle 2002, "Supersymmetry counterterms revisited", arXiv:hep-th/0211279. **Opened** (TeX, whole paper).
2. G. Bossard, P. S. Howe & K. S. Stelle 2009, "The ultra-violet question in maximally supersymmetric field theories", Gen. Rel. Grav. 41, 919, arXiv:0901.4661. **Opened** (TeX: abstract, Sec. 1, Secs. 5.4, 7.5, 8).
3. Z. Bern, J. J. M. Carrasco, L. J. Dixon, H. Johansson & R. Roiban 2009, "The Ultraviolet Behavior of N = 8 Supergravity at Four Loops", arXiv:0905.2326. **Opened** (TeX, opening and closing paragraphs).
4. Z. Bern et al. 2018, "Ultraviolet Properties of N = 8 Supergravity at Five Loops", Phys. Rev. D 98, 086021, arXiv:1804.09311. **Opened** in part (TeX, Sec. 1).
5. G. Bossard & K. S. Stelle 2025, "The Ultraviolet Problem in Supergravity", arXiv:2503.01648. **Opened** (TeX: Secs. 1, 2, 4).
