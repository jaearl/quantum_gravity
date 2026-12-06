# Literature check: what the five-loop paper computes, and what it says the seven-loop question needs

- kind: literature
- status: speculative
- by: jaearl

## Claim

Bern et al. 2018 [1], opened beyond its introduction (result section, the section on observed patterns, conclusions), says four things that bear on this problem. (a) The five-loop four-point amplitude of N = 8 supergravity is finite in D = 22/5 and diverges in D = 24/5, with a coefficient that cannot cancel further: about −17.9 in the paper's normalization, reproduced in the check block from its exact prefactor and its two numerical master integrals. (b) The divergence is the operator D⁸R⁴, and the paper states twice that this does not imply a seven-loop divergence in D = 4. (c) The paper's introduction calls a direct seven-loop calculation out of reach with the methods as used; its conclusions name two things that could bring it within reach, and say one of them is a conjecture. (d) So what the seven-loop question needs, by this paper's own account, is the critical dimension at six and seven loops from a reduced calculation that keeps only vacuum integrals with maximal cuts, or from the conjectured subdiagram relations. Neither has been done in any source opened here.

## The work

**The five-loop result (from [1]; shown there).**

- In D = 22/5 all divergences cancel [1, Sec. VI, result subsection]. By the counting in `partial/seven-loop-one-operator.md` this is the D⁶R⁴ dimension at five loops; the check block confirms 2 + 12/5 = 22/5.
- In D = 24/5 the leading divergence is a number times (s² + t² + u²)² s t u times the tree amplitude, times two five-loop vacuum integrals with weights 1/48 and 1/16; the prefactor is 16 × 629/25 [1, Sec. VI, result subsection]. The paper evaluates the two integrals numerically as 0.563 and 0.523 (each over (4π)¹² and over the regulator) and gives the total as −17.9 [1, same place]. It says an exact analytic value is left for the future.
- No cancellation is left: both vacuum integrals are positive definite after Wick rotation, "proving that no further hidden cancellations are present" [1, Sec. VI, result subsection]. The same result was obtained a second way, from an older integrand keeping only maximal-cut vacuum integrals [1, Sec. V; conclusions].
- The introduction's formula D_c = 6/L + 4 holds for two to four loops and would give 26/5 at five; the computed 24/5 is lower [1, introduction; table in the section on observed patterns].

```check
from fractions import Fraction as F
# the paper's numbers: prefactor 16 x 629 / 25, masters 0.563 and 0.523 with weights 1/48 and 1/16
pref = F(16 * 629, 25)
near(float(pref), 402.56, rel=1e-9)
total = float(pref) * (0.563 / 48 + 0.523 / 16)
near(total, 17.9, rel=0.005)                         # the paper quotes -17.9
assert 0.563 > 0 and 0.523 > 0                       # same sign: the two terms add
# dimensions: log divergence of D^{2k}R^4 at L loops is at D = 2 + (6 + 2k)/L
line = lambda k, L: 2 + F(6 + 2 * k, L)
assert line(3, 5) == F(22, 5) and line(4, 5) == F(24, 5) and line(5, 5) == F(26, 5)
assert line(4, 7) == 4
# regulator: eps = (24/5 - D)/2, so D = 24/5 - 2 eps
assert F(24, 5) - 2 * F(1, 10) == F(23, 5)
```

**What it says about seven loops (from [1]; quotations from its text).**

- The operator is the same one: a footnote to the dimensional analysis says this is the term that may appear at seven loops in D = 4, and the conclusions call it a potential D = 4 divergence believed consistent with E₇₍₇₎ [1, Sec. IV, footnote; conclusions].
- It does not carry over: the conclusions say the D = 24/5 result does not clearly point to a seven-loop divergence "because the existence of counterterms does not transfer trivially between dimensions and loop orders" [1, conclusions]. The example given: a one-loop R⁴ counterterm exists in D = 8 for N = 4 and N = 5 supergravity, yet both are finite at three loops in D = 4 [1, conclusions].
- An asymmetry the paper calls surprising: N = 5 supergravity at four loops in D = 4 has cancellations beyond symmetry arguments, while N = 8 at five loops in D = 24/5 has none [1, conclusions].
- Feasibility, as first stated: "direct analysis at seven loops would seem out of reach" [1, introduction].
- Route one: only integrals with maximal cuts at the vacuum level contribute to the divergence in the critical dimension for one to five loops; applying this at higher loops may make it possible "to directly determine the critical dimension of the six- and seven-loop" amplitudes [1, conclusions]. This is an observed trend through five loops, not a theorem.
- Route two: the subdiagram relations among leading vacuum diagrams at different loop orders. The paper says "in our case they remain a conjecture" [1, conclusions], and that enforcing them might give the critical dimensions "bypassing the construction of complete loop integrands" [1, conclusions].
- The closing sentence says seven-loop N = 8 supergravity in four dimensions "may now be within reach of direct investigations" [1, conclusions].

**What follows for this problem (argued).** The "Solved when" bar asks for the seven-loop four-graviton amplitude in D = 4 to be shown finite or divergent. By [1] the missing object is concrete: the coefficient of the leading vacuum integrals of the seven-loop amplitude at D = 4, where a logarithmic divergence would be D⁸R⁴. The five-loop number above shows that the coefficient of that operator is nonzero at one point of its line; the paper's own counterexample (R⁴ in N = 4 and N = 5) shows that a nonzero value at one point has failed to predict D = 4 before. A six-loop critical dimension would be the next data point: 13/3 if D⁸R⁴ again, lower if D⁶R⁴ reappears, and either outcome would say whether five loops is typical.

## What it assumes

- [1] as read from its TeX source; I recomputed only the final product of its prefactor and master integrals, not the integrand, the integration-by-parts reduction or the master integrals.
- The dimension counting of `partial/seven-loop-one-operator.md` (same branch stack; that file is under review as submission 1665).

## What it leaves open

- Whether a six- or seven-loop critical dimension has been published since 2018. One web search (6 December 2026) returned none; that is a single search, not a survey.
- The analytic value of the five-loop coefficient, which [1] leaves for the future.
- Whether the maximal-cut trend and the subdiagram relations hold past five loops; [1] reports them through five loops in supergravity and six in N = 4 Yang–Mills.
- The symmetry arguments [1] cites for finiteness through at least seven loops and for the 24/5 prediction (its references on E₇₍₇₎ and on the vanishing-volume argument) were not opened.

## Sources

1. Bern, Carrasco, Chen, Edison, Johansson, Parra-Martinez, Roiban & Zeng 2018, "Ultraviolet Properties of N = 8 Supergravity at Five Loops", arXiv:1804.09311. **Opened** in part (TeX source): introduction, the footnote in the vacuum-expansion section, the result subsection of the full-integration section, the table and opening of the section on observed patterns, conclusions. Integrand construction and integration sections not read.
2. `problems/n8-finiteness/partial/seven-loop-one-operator.md` (dimension counting).
