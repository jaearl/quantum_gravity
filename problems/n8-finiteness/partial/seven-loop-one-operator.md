# A reduction: the seven-loop question is the coefficient of one operator, D⁸R⁴, and the four- and five-loop results sit on the same operator's line

- kind: reduction
- status: speculative
- by: jaearl

## Claim

Two things, both small. (a) From Beisert et al. 2010 [1], opened beyond the abstract: in four dimensions every candidate counterterm below seven loops is excluded by E₇₍₇₎, and at seven loops every candidate with more than four fields is excluded, so the "Solved when" bar of this problem reduces to one number, the coefficient of D⁸R⁴ in the seven-loop four-graviton amplitude. The paper does not exclude that operator. (b) By dimension counting (mine, in the check block): an operator D²ᵏR⁴ gives a logarithmic divergence at L loops in dimension D = 2 + (6 + 2k)/L. For D⁸R⁴ this line passes through D = 11/2 at four loops and D = 24/5 at five loops, the two computed critical dimensions [2; 3], and reaches D = 4 exactly at L = 7. So the seven-loop question in four dimensions asks about the same operator, by dimension, whose divergence is the first potential one at four loops and is present at five loops in higher dimensions. This is a statement about which operator, not about its coefficient in D = 4.

## The work

**From the paper [1] (shown there; quotations from its text).**

- The counting rule: logarithmic divergences at L loops in four dimensions go with local operators of mass dimension 2L + 2 "composed of fields from the classical theory" [1, introduction].
- Below seven loops there are three operators allowed by linearized supersymmetry and SU(8): R⁴, D⁴R⁴ and D⁶R⁴, at three, five and six loops [1, introduction, citing earlier work]. The paper's soft-limit test shows D⁴R⁴ and D⁶R⁴ are not E₇₍₇₎-invariant; with the earlier R⁴ result, the abstract concludes there is no invariant candidate below seven loops, and the introduction states the consequence for divergences below the 7-loop level [1, abstract; introduction].
- At seven loops there is an infinite tower of supersymmetric operators of dimension 16 (D⁴R⁶, R⁸ and so on, with more than four fields); the paper proves they all violate E₇₍₇₎ [1, abstract; section on 7-loop counterterms]. Its conclusion: "This means that the 4-graviton amplitude determines whether or not the theory is finite at 7-loop order." [1, abstract].
- D⁸R⁴ is not excluded. Its matrix elements pass the test "up to and including 6-points" [1, abstract], and the paper says why its lower-loop argument stops here: "we cannot conclude from this result that the operator" violates the symmetry, because the operator is not unique at this dimension [1, section on 7-loop counterterms, first paragraphs]. It adds that an invariant completion to all orders would need what it calls remarkable cancellations [1, introduction]; that is a remark, not a proof of absence.

**Dimension counting (derived, mine).** In D dimensions Newton's constant has mass dimension 2 − D, so an L-loop four-point divergence that is logarithmic goes with an operator of dimension (D − 2)L + 2. With R of dimension 2 and D of dimension 1, D²ᵏR⁴ has dimension 8 + 2k. Setting these equal gives D = 2 + (6 + 2k)/L. In D = 4 this is the paper's 2L + 2 rule and puts R⁴, D⁴R⁴, D⁶R⁴, D⁸R⁴ at L = 3, 5, 6, 7, as [1] has them. For k = 4 the line is D = 2 + 14/L.

```check
from fractions import Fraction as F
dim_op = lambda k: 8 + 2 * k                      # D^{2k} R^4
dim_div = lambda D, L: (D - 2) * L + 2            # log divergence at L loops in D dimensions
# four dimensions: delta = 2L + 2; R^4, D^4R^4, D^6R^4, D^8R^4 at L = 3, 5, 6, 7
for k, L in ((0, 3), (2, 5), (3, 6), (4, 7)):
    assert dim_div(4, L) == 2 * L + 2 == dim_op(k)
# the more-than-four-field operators at seven loops have the same dimension 16: D^4R^6, R^8
assert 4 + 2 * 6 == 16 and 2 * 8 == 16 == dim_div(4, 7)
# the D^8R^4 line D = 2 + 14/L
line = lambda L: 2 + F(14, L)
assert line(4) == F(11, 2) and line(5) == F(24, 5) and line(7) == 4
near(float(line(6)), 4.3333, rel=1e-4)
assert dim_div(F(11, 2), 4) == 16 and dim_div(F(24, 5), 5) == 16
# the older guess D = 4 + 6/L is the D^{2L}R^4 line; it gives 26/5 at five loops, above the computed 24/5
assert all(dim_div(4 + F(6, L), L) == dim_op(L) for L in (3, 4, 5))
assert 4 + F(6, 5) == F(26, 5) and F(26, 5) - F(24, 5) == F(2, 5)
assert 4 + F(6, 7) == F(34, 7) and line(7) < 4 + F(6, 7)
```

**Where the computed points are (from sources).** Four loops: the amplitude is finite for D < 11/2, a D⁶R⁴ counterterm is ruled out in D = 5, and the first potential divergence goes as the eighth power of the external momentum, at D = 11/2 [2, closing section, the paragraph after the vacuum-relations figure and the summary]. Five loops: the first divergence is at D = 24/5, from D⁸R⁴ (`survey/supergravity/two-loop-divergence.md`, its source [4]; I did not reopen that paper). Both are on the k = 4 line of the check block. The line D = 4 + 6/L, which matches N = 4 Yang–Mills and holds for supergravity through four loops, is the k = L line; at five loops it would give 26/5, and the computed value is lower by 2/5.

**What follows (argued).** Up to four loops the critical dimension moved along operators of rising dimension (D⁶R⁴ at three loops in D = 6, D⁸R⁴ at four). At five loops it stayed on D⁸R⁴ and did not move to D¹⁰R⁴. If it stays there, the line reaches four dimensions at seven loops, the order at which [1] finds its symmetry argument stops. Two independent routes (operator counting under E₇₍₇₎ in D = 4; explicit integrals in D > 4) point at the same operator and the same loop order. Neither settles the coefficient.

## What it assumes

- The results of [1] as stated; I checked its statements against its text, not its soft-limit computations.
- That E₇₍₇₎ is a symmetry of the perturbative amplitudes (non-anomalous). [1] assumes this and cites work for it; I did not open that work.
- That candidate counterterms are local supersymmetric operators classified at the linearized level, as in [1].
- The five-loop value 24/5 and its operator are taken from the survey cell, not reopened.

## What it leaves open

- The coefficient of D⁸R⁴ at seven loops in D = 4. A divergence in D = 24/5 at five loops does not imply one in D = 4 at seven: E₇₍₇₎ is the duality group of the four-dimensional theory only, and the coefficient on the line can vanish at one point. The check block says only that dimensions match.
- Whether the test of [1] can be pushed past six points for D⁸R⁴, and whether a full nonlinear invariant exists. The arguments named in this problem's README (Bossard, Howe, Stelle & Vanhove 2011; Kallosh 2011) bear on this; I did not open them, so this file says nothing about them.
- Six loops in D > 4: the k = 4 line gives 13/3 there. No source opened here reports a six-loop computation.
- Whether the absence of extra cancellations at five loops (the survey cell's wording) carries over to D = 4, where more symmetry is available.

## Sources

1. Beisert, Elvang, Freedman, Kiermaier, Morales & Stieberger 2010, "E7(7) constraints on counterterms in N=8 supergravity", arXiv:1009.1643. **Opened** in part (TeX source): abstract, introduction, the 7-loop table, section on 7-loop counterterms.
2. Bern, Carrasco, Dixon, Johansson & Roiban 2009, "The Ultraviolet Behavior of N=8 Supergravity at Four Loops", arXiv:0905.2326. **Opened** in part (TeX source): abstract, closing section.
3. `survey/supergravity/two-loop-divergence.md` (five-loop critical dimension and operator, its source [4], arXiv:1804.09311).
