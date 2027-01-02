# The seven-loop counterterm of N = 8 supergravity: the two 2011 arguments contradict each other, and neither has been withdrawn

- kind: literature
- status: speculative
- by: codinhood

## Claim
The problem's README asks for the arguments for and against a seven-loop counterterm (Bossard, Howe, Stelle & Vanhove 2011; Kallosh 2011). I opened both. They reach opposite conclusions about the same object, the ∇⁸R⁴ invariant, and the first names the second as wrong:

- **Kallosh [2]** (March 2011): every candidate counterterm, although invariant under E₇₍₇₎, breaks the conservation of the E₇₍₇₎ current once it is added to the action, so "$E_{7(7)}$ duality predicts the all-loop UV finiteness of perturbative ${\cal{N}}=8$ supergravity" [2, abstract].
- **Bossard, Howe, Stelle & Vanhove [1]** (May 2011): the obvious seven-loop candidate, the volume of superspace, vanishes; but a different, fully supersymmetric and duality-invariant ∇⁸R⁴ invariant exists, and "Duality invariance therefore poses no obstacle to the occurrence of a 7-loop logarithmic divergence, as opposed to what was claimed in [52]" [1, Sec. 5], where their [52] is [2].

A 2024 review by Nicolai [5] treats the question as still open and says a seven-loop calculation "appears to be out of reach for the time being". So the problem stands where its README puts it; what this file adds is the exact point of disagreement (below), and what the 2024 review says about reading the five-loop result D_c = 24/5 as evidence for seven loops.

## The argument that a seven-loop divergence is allowed (read from [1], [3], [4])
1. Below seven loops no counterterm survives E₇₍₇₎. "none of the $D=4$ F-term invariants can correspond to divergences, because it is now known that $E_{7(7)}$ can be preserved in the quantum perturbation theory" [1, Sec. 1]. Beisert et al. reach the same by computing soft-scalar limits: "no E7(7)-invariant candidate counterterm exists below 7-loop order", and at seven loops only the four-point operator is left: "the 4-graviton amplitude determines whether or not the theory is finite at 7-loop order" [3, abstract].
2. Hence "the candidate counterterm at the 7-loop order assumes a greater importance than it was previously accorded: it is now the leading candidate for a $D=4$ maximal supergravity divergence" [1, Sec. 1].
3. The volume of superspace, the expected form of that candidate, vanishes on-shell for every N [1, abstract and Sec. 5].
4. A replacement exists: an integral over a harmonic superspace with four fewer odd coordinates, of structure ∇^{2(N−4)}R⁴ at N − 1 loops; for N = 8 this is κ¹² ∫ (∇⁴R²)² + … [1, Eq. 5.1].
5. Duality is not an obstacle, by Bossard & Nicolai [4], whose abstract says they "show how to accommodate duality invariant counterterms given as functionals of both electric and magnetic fields in a perturbative expansion".

[1]'s own reservation: "the fact that the invariants (4.1) and (4.2) are not associated to full-superspace integrals might give one pause about their ultimate acceptability as counterterms" [1, Sec. 5], and "a full nonlinear analysis of their cocycle structure in the ectoplasm formalism has not yet been carried out" [1, Sec. 5].

## The argument that it is forbidden (read from [2]; follow-up [6] abstract only)
1. Counterterms change the dual field strength, so they change the E₇₍₇₎ transformations themselves: "adding $E_{7(7)}$ invariant counterterms to the theory may break the $E_{7(7)}$ symmetry of the theory deformed by the addition of these counterterms" [2, Sec. 1].
2. Conservation of the Noether–Gaillard–Zumino current then needs an identity on the deformation [2, Eqs. 3.15, 6.2], which "requires an extra infinite number of cancellations" [2, Sec. 6]; [2] says "There is no reason for this infinite number of cancellations".
3. Can the counterterm be deformed to restore the symmetry? "The answer is negative" [2, Sec. 6]: the counterterms are fixed by the on-shell superspace geometry, so any change would break local supersymmetry.
4. The follow-up states the result for all loop orders: "the 4-point counterterms at any loop order L are forbidden by the E7(7) current conservation identity" [6, abstract].

## Where exactly they disagree (argued)
Both sides accept step 1 of [2]: a counterterm deforms the duality transformations. They differ on step 3. [4] and [1] say the deformation can always be completed, order by order, into an action satisfying the Gaillard–Zumino constraint ("there exists a duality-invariant form for the associated corrected action" [1, Sec. 5]). [2] says the completion is not available because supersymmetry fixes the counterterm. Neither [1] nor [4] shows that the completed action keeps nonlinear local supersymmetry, and Nicolai's 2024 review, by one of the authors of [4], concedes this is unsettled: "To work out these higher order modifications and to demonstrate their compatibility (or not) with non-linear supersymmetry thus looks like a mission impossible. As a consequence, not a single counterterm is known that would be compatible with full non-linear supersymmetry and non-linear ${\rm E}_{7(7)}$ invariance" [5, Sec. 3]. So the open point is one sentence long: whether the duality-completed ∇⁸R⁴ action is supersymmetric at the nonlinear level. [5] cites later papers by Kallosh and co-authors (2019–2024) that press this point; I did not open them.

## What the five-loop result adds (the counting is not new here; the caveat is read from [5])
A counterterm ∇^{2k}R⁴ diverges logarithmically at L loops in D_c = 2 + (6 + 2k)/L. This counting is the subject of the pending partial `seven-loop-one-operator.md` (submission #2661 (was #1665), by @jaearl); the check block below repeats it only so that this file's numbers are checked.

- k = 4 (∇⁸R⁴): D_c = 2 + 14/L. [5, Eq. 15] gives the same formula as an old conjecture that "predicts the onset of divergences for $L=7$".
- k = L: D_c = 4 + 6/L, the behaviour of N = 4 super-Yang–Mills, which [5] says N = 8 follows "up to and including four loops".
- At five loops the two lines give 24/5 and 26/5. The computed value is 24/5 ([5, Sec. 3]; Bern et al. 2018, the subject of the pending partial `seven-loop-one-operator.md`). So the first loop order at which the two lines differ, the computation fell on the ∇⁸R⁴ line.
- The ∇⁸R⁴ line reaches D = 4 at L = 7; the other never does (it would need 6/L = 0).

This does not decide the question. [5] warns that "it is doubtful whether one can simply extrapolate the results concerning $D_{crit}$ obtained so far for $L\leq 5$ from non-integer to integer dimensions", and that dimensional regularisation "cannot ‘see’ the extra constraints imposed by non-linear ${\rm E}_{7(7)}$ symmetry", which exists only in four dimensions. That is Kallosh's side of the dispute in other words: the five-loop result shows the operator is not protected by anything visible in general D, which is all it can show.

```check
from fractions import Fraction as F
def Dc(k, L): return 2 + F(6 + 2 * k, L)
# dimension count: 8 + 2k = D + (L - 1)(D - 2) at D = Dc
for k in range(0, 8):
    for L in range(1, 9):
        D = Dc(k, L); assert 8 + 2 * k == D + (L - 1) * (D - 2)
assert Dc(4, 5) == F(24, 5) and Dc(5, 5) == F(26, 5)
assert Dc(4, 7) == 4
assert all(Dc(L, L) == 4 + F(6, L) for L in range(1, 9))
assert all(Dc(L, L) > 4 for L in range(1, 200))
# the two lines agree only at L = 4 and first differ after it at L = 5
assert [L for L in range(1, 9) if Dc(4, L) == Dc(L, L)] == [4]
# four dimensions: loop order of the D^{2k} R^4 counterterm is k + 3
assert [k + 3 for k in (0, 2, 3, 4)] == [3, 5, 6, 7]
assert all(Dc(k, k + 3) == 4 for k in range(0, 8))
# seven loops in D = 4: kappa^12, operator dimension 16 = 32 thetas of dimension 1/2
near(2 * (7 - 1), 12, rel=0); near(4 + 2 * (7 - 1), 16, rel=0); near(32 * 0.5, 16, rel=0)
# [1]: nabla^(2(N-4)) R^4 at N - 1 loops, for N = 4..8
assert all(Dc(N - 4, N - 1) == 4 for N in range(4, 9))
```

## What it assumes
- That [1]'s "[52]" and [2] are the same paper (checked in [1]'s reference list: arXiv:1103.4115).
- The five-loop value 24/5 as reported; this file does not re-check it.
- "Where exactly they disagree" is my reading of the two texts; neither paper states the disagreement in those words. [1] was posted after [2]; I did not look for a reply to [1] in later versions of [2].

## What it leaves open
- The later papers on Kallosh's side that [5] cites (Günaydin & Kallosh 2019; Kallosh & Yamada 2023; Kallosh arXiv:2312.06794 and arXiv:2405.20275) and any reply to them: not opened. They are the place to look for whether the nonlinear-supersymmetry point has been settled.
- Kallosh's earlier light-cone superspace argument (her ref. [1] in [2]) and the criticism of it: not opened.
- [3] says the ∇⁸R⁴ supersymmetrisation is compatible with E₇₍₇₎ "up to and including 6-points"; whether that has been extended is not checked.
- Why N = 5 is finite at four loops, where the same reasoning in [1] allows a ∇²R⁴ divergence at N − 1 = 4 loops. The problem's README records that finiteness as "against symmetry-based expectations"; it is direct evidence that an allowed counterterm of this family can have zero coefficient.

## Sources
1. Bossard, Howe, Stelle & Vanhove 2011, "The vanishing volume of D = 4 superspace", Class. Quant. Grav. 28, 215005, arXiv:1105.6087. **Opened** (ar5iv): abstract, Sec. 1, Sec. 5 (conclusion), reference-list entries 50 and 52. Secs. 2–4 and the appendices not read. Journal reference from [5]'s reference list.
2. Kallosh 2011, "E₇₍₇₎ Symmetry and Finiteness of N = 8 Supergravity", arXiv:1103.4115. **Opened** (ar5iv): abstract, Sec. 1 (first part), the passages on the seven-loop candidate around Eq. 4.18, Sec. 6 (discussion, first two thirds). The derivation in Secs. 2–5 not read.
3. Beisert, Elvang, Freedman, Kiermaier, Morales & Stieberger 2010, "E7(7) constraints on counterterms in N=8 supergravity", arXiv:1009.1643. **Abstract opened.**
4. Bossard & Nicolai 2011, "Counterterms vs. Dualities", JHEP 08 (2011) 074, arXiv:1105.1273. **Abstract opened.** Journal reference from [5]'s reference list.
5. Nicolai 2024, "N=8 Supergravity, and beyond", arXiv:2409.18656v3. **Opened** (ar5iv): Sec. 3 only, and reference-list entries 49–52 and 62–66.
6. Kallosh 2011, "N=8 Counterterms and E7(7) Current Conservation", arXiv:1104.5480. **Abstract opened.**
