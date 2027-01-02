# The seven-loop question is the coefficient of one operator, D⁸R⁴, and the five-loop paper says what would be needed to get it

- kind: reduction
- status: speculative
- by: jaearl

Merges submissions 1665 (`seven-loop-one-operator`) and 1675 (`five-loop-paper-on-seven-loops`). Related files on main go further on single points: `e7-soft-limits-past-six-points`, `five-loop-symmetry-factors`, `seven-loop-counterterm-dispute`.

## Claim

(a) From Beisert et al. 2010 [1]: in four dimensions every candidate counterterm below seven loops is excluded by E₇₍₇₎, and at seven loops every candidate with more than four fields is excluded. So this problem's bar reduces to the coefficient of D⁸R⁴ in the seven-loop four-graviton amplitude, which [1] does not exclude. (b) By dimension counting (mine, check block), D²ᵏR⁴ gives a logarithmic divergence at L loops in D = 2 + (6 + 2k)/L. For D⁸R⁴ this passes through 11/2 at four loops and 24/5 at five, the computed critical dimensions [2, 4], and reaches 4 at L = 7. (c) From Bern et al. 2018 [4]: the five-loop amplitude is finite in D = 22/5 and diverges in D = 24/5 with coefficient about −17.9 (reproduced from the paper's prefactor and master integrals). The paper says this does not imply a seven-loop divergence in D = 4, and names two routes to the six- and seven-loop critical dimensions, one of them resting on a conjecture. The coefficient in D = 4 is not computed here or in any source opened here.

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
assert dim_div(F(22, 5), 5) == dim_op(3)            # D^6R^4 at five loops, where the amplitude is finite
# the paper's numbers: prefactor 16 x 629 / 25, masters 0.563 and 0.523 with weights 1/48 and 1/16
pref = F(16 * 629, 25)
near(float(pref), 402.56, rel=1e-9)
total = float(pref) * (0.563 / 48 + 0.523 / 16)
near(total, 17.9, rel=0.005)                         # the paper quotes -17.9
assert 0.563 > 0 and 0.523 > 0                       # same sign: the two terms add
# regulator: eps = (24/5 - D)/2, so D = 24/5 - 2 eps
assert F(24, 5) - 2 * F(1, 10) == F(23, 5)
```

**Where the computed points are (from sources).** Four loops: the amplitude is finite for D < 11/2, a D⁶R⁴ counterterm is ruled out in D = 5, and the first potential divergence goes as the eighth power of the external momentum, at D = 11/2 [2, closing section, the paragraph after the vacuum-relations figure and the summary]. Five loops: the first divergence is at D = 24/5, from D⁸R⁴ [4, result subsection]. Both are on the k = 4 line of the check block. The line D = 4 + 6/L, which matches N = 4 Yang–Mills and holds for supergravity through four loops, is the k = L line; at five loops it would give 26/5, and the computed value is lower by 2/5.

**What follows (argued).** Up to four loops the critical dimension moved along operators of rising dimension (D⁶R⁴ at three loops in D = 6, D⁸R⁴ at four). At five loops it stayed on D⁸R⁴ and did not move to D¹⁰R⁴. If it stays there, the line reaches four dimensions at seven loops, the order at which [1] finds its symmetry argument stops. Two independent routes (operator counting under E₇₍₇₎ in D = 4; explicit integrals in D > 4) point at the same operator and the same loop order. Neither settles the coefficient.

**The five-loop result (from [4]; shown there).**

- In D = 22/5 all divergences cancel [4, Sec. VI, result subsection]. By the counting above this is the D⁶R⁴ dimension at five loops; the check block confirms 2 + 12/5 = 22/5.
- In D = 24/5 the leading divergence is a number times (s² + t² + u²)² s t u times the tree amplitude, times two five-loop vacuum integrals with weights 1/48 and 1/16; the prefactor is 16 × 629/25 [4, Sec. VI, result subsection]. The paper evaluates the two integrals numerically as 0.563 and 0.523 (each over (4π)¹² and over the regulator) and gives the total as −17.9 [4, same place]. It says an exact analytic value is left for the future.
- No cancellation is left: both vacuum integrals are positive definite after Wick rotation, "proving that no further hidden cancellations are present" [4, Sec. VI, result subsection]. The same result was obtained a second way, from an older integrand keeping only maximal-cut vacuum integrals [4, Sec. V; conclusions].
- The introduction's formula D_c = 6/L + 4 holds for two to four loops and would give 26/5 at five; the computed 24/5 is lower [4, introduction; table in the section on observed patterns].

**What it says about seven loops (from [4]; quotations from its text).**

- The operator is the same one: a footnote to the dimensional analysis says this is the term that may appear at seven loops in D = 4, and the conclusions call it a potential D = 4 divergence believed consistent with E₇₍₇₎ [4, Sec. IV, footnote; conclusions].
- It does not carry over: the conclusions say the D = 24/5 result does not clearly point to a seven-loop divergence "because the existence of counterterms does not transfer trivially between dimensions and loop orders" [4, conclusions]. The example given: a one-loop R⁴ counterterm exists in D = 8 for N = 4 and N = 5 supergravity, yet both are finite at three loops in D = 4 [4, conclusions].
- An asymmetry the paper calls surprising: N = 5 supergravity at four loops in D = 4 has cancellations beyond symmetry arguments, while N = 8 at five loops in D = 24/5 has none [4, conclusions].
- Feasibility, as first stated: "direct analysis at seven loops would seem out of reach" [4, introduction].
- Route one: only integrals with maximal cuts at the vacuum level contribute to the divergence in the critical dimension for one to five loops; applying this at higher loops may make it possible "to directly determine the critical dimension of the six- and seven-loop" amplitudes [4, conclusions]. This is an observed trend through five loops, not a theorem.
- Route two: the subdiagram relations among leading vacuum diagrams at different loop orders. The paper says "in our case they remain a conjecture" [4, conclusions], and that enforcing them might give the critical dimensions "bypassing the construction of complete loop integrands" [4, conclusions].
- The closing sentence says seven-loop N = 8 supergravity in four dimensions "may now be within reach of direct investigations" [4, conclusions].

**What follows for the bar (argued).** The missing object is the coefficient of the leading vacuum integrals of the seven-loop amplitude at D = 4. The five-loop number shows that the D⁸R⁴ coefficient is nonzero at one point of its line; the R⁴ example in N = 4 and N = 5 shows that a nonzero value at one point has failed to predict D = 4 before. A six-loop critical dimension would be the next data point: 13/3 if D⁸R⁴ again, lower if D⁶R⁴ reappears.

## What it assumes

- The results of [1] and [4] as stated. I did not redo [1]'s soft-limit computations, nor [4]'s integrand, integral reduction or master integrals.
- That E₇₍₇₎ is a symmetry of the perturbative amplitudes (non-anomalous), which [1] assumes; `e7-anomaly-freedom-scope` covers this.
- That candidate counterterms are local supersymmetric operators classified at the linearized level, as in [1].

## What it leaves open

- The coefficient of D⁸R⁴ at seven loops in D = 4. E₇₍₇₎ is the duality group of the four-dimensional theory only, and the coefficient on the line can vanish at one point.
- Whether a six- or seven-loop critical dimension has been published since 2018: one web search (6 December 2026) returned none.
- Whether the maximal-cut trend and the subdiagram relations hold past five loops; [4] reports them through five loops in supergravity and six in N = 4 Yang–Mills.

## Sources

1. Beisert, Elvang, Freedman, Kiermaier, Morales & Stieberger 2010, "E7(7) constraints on counterterms in N=8 supergravity", arXiv:1009.1643. **Opened** in part (TeX source): abstract, introduction, the 7-loop table, section on 7-loop counterterms.
2. Bern, Carrasco, Dixon, Johansson & Roiban 2009, "The Ultraviolet Behavior of N=8 Supergravity at Four Loops", arXiv:0905.2326. **Opened** in part (TeX source): abstract, closing section.
3. `survey/supergravity/two-loop-divergence.md` (the survey cell on the same results).
4. Bern, Carrasco, Chen, Edison, Johansson, Parra-Martinez, Roiban & Zeng 2018, "Ultraviolet Properties of N = 8 Supergravity at Five Loops", arXiv:1804.09311. **Opened** in part (TeX source): introduction, the footnote in the vacuum-expansion section, the result subsection of the full-integration section, the table and opening of the section on observed patterns, conclusions. Integrand construction and integration sections not read.
