# The N = 4 four-loop divergence, opened: the coefficient, the matter dependence, and why the authors tie it to the anomaly

- kind: literature
- status: speculative
- by: codinhood

## Claim
`survey/supergravity/two-loop-divergence.md` cites Bern, Davies, Dennen, Smirnov & Smirnov 2013 [1] by its abstract for the statement that pure N = 4 supergravity diverges at four loops, and this problem's README repeats it. I opened the paper. The cell's sentence is right. Four things the abstract does not give, each relevant to how the N = 4 result bears on N = 8 at seven loops:

1. **The coefficient is a specific non-zero number.** The four-loop divergence is proportional to (1 − 264ζ₃)/144 per 1/ε [1, Eq. 3], that is −2.20 (computed). It is present in all three independent helicity sectors, which [1] calls "surprising".
2. **The anomaly reading rests on two observations, and is not a derivation.** The divergence looks alike in sectors whose analytic structure differs, and with n_V matter multiplets it is proportional to n_V + 2, the factor the anomaly terms carry. [1] says the form "suggests" the anomaly and that "It would be important to demonstrate this directly".
3. **The matter formula contains the pure result.** [1, Eq. 7] at n_V = 0 reduces exactly to Eq. 3 (checked). Its 1/ε² term is 6(n_V + 2)²n_V/2304, zero only without matter; its ζ₃ term carries (22 − n_V) and vanishes at n_V = 22; no non-negative integer n_V makes the 1/ε coefficient vanish (the root is at 14.9; computed).
4. **The paper states the seven-loop logic itself.** The same symmetry argument that allows D⁸R⁴ for N = 8 at seven loops allows R⁴ for N = 4 at three loops, where the coefficient was found to vanish; four loops was the next test, and it diverges. [1] does not conclude anything for N = 8: it says theories with N ≥ 5 "should be free of duality anomalies and therefore free of potential divergences from this source".

So the N = 4 divergence is not a precedent for an N = 8 divergence at seven loops: its authors attribute it to an anomaly N = 8 does not have. This agrees with what pending submission #1853 (by @jaearl) reports from the N = 5 paper; this file adds the source of that statement and the numbers.

## Read in the source
- **Result.** "We find that all amplitudes in pure ${{\cal N}=4}$ supergravity are divergent at four loops" [1, before Eq. 3], with coefficient (1/(4π)⁸)(1/ε)(κ/2)¹⁰(1/144)(1 − 264ζ₃) times a tensor 𝒯 [1, Eq. 3].
- **Counterterm.** For four external gravitons in four dimensions, C = −(1/(4π)⁸)(κ/2)⁶(1/(72ε))(1 − 264ζ₃)(T₁ + 2T₂), with T₁ and T₂ of the form (DR)(DR)RR [1, Eqs. 10–11]: a D²R⁴ operator.
- **With matter.** For n_V matter multiplets the divergence is (1/(4π)⁸)(κ/2)¹⁰ ((n_V + 2)/2304) [6(n_V + 2)n_V/ε² + ((n_V + 2)(3n_V + 4) − 96(22 − n_V)ζ₃)/ε] 𝒯 [1, Eq. 7].
- **The anomaly argument.** "We can understand the similarity of the four-loop ultraviolet divergence in all three sectors if we assume that it is due to the anomaly." And: "the anomaly terms are proportional to this factor, providing further nontrivial evidence that the four-loop divergence is due to the anomaly" [1, after Eq. 9].
- **Its limits, in the paper's words.** "Instead of providing definitive answers for the ultraviolet behavior of supergravity theories, our calculation raises additional interesting questions." It asks "whether it is possible to remove the divergence by adding a finite term to the action so that an appropriate symmetry is preserved" [1, closing section].
- **The link to N = 8.** "the same type of symmetry argument used for ${{\cal N}=8}$ supergravity at seven loops also implies the existence of an apparently valid three-loop $R^{4}$ counterterm" in N = 4 supergravity; and of N = 8, "a $D^{8}R^{4}$ counterterm appears to be valid under all standard symmetries" [1, introduction].
- **Unexplained cancellations.** "at present there is no complete symmetry explanation for the cancellation of the four-point ultraviolet divergences at three loops" in four-dimensional N = 4 supergravity [1, closing section].
- **Checks the authors report.** Gauge invariance, cancellation of all poles above 1/ε and of transcendental constants other than ζ₃, and finiteness of the analogous colour structures in pure Yang–Mills theory [1, after Eq. 11].

## Computed here
```check
from fractions import Fraction as F
z3 = 1.2020569031595942
near((1 - 264 * z3) / 144, -2.20, rel=0.005)
# Eq. 7 at n_V = 0 against Eq. 3: rational and zeta_3 parts separately
def eq7(n): return F(n + 2, 2304) * (n + 2) * (3 * n + 4), -F(n + 2, 2304) * 96 * (22 - n), F(n + 2, 2304) * 6 * (n + 2) * n
rat, zeta, double = eq7(0)
assert rat == F(1, 144) and zeta == F(-264, 144) and double == 0
assert [n for n in range(0, 200) if eq7(n)[2] == 0] == [0]            # 1/eps^2 term: zero only without matter
assert eq7(22)[1] == 0                                                 # zeta_3 term vanishes at n_V = 22
single = lambda n: float(eq7(n)[0]) + float(eq7(n)[1]) * z3
assert single(14) < 0 < single(15) and all(single(n) != 0 for n in range(0, 200))
# root of (n+2)(3n+4) = 96 (22 - n) zeta_3
a, b, c = 3.0, 10 + 96 * z3, 8 - 96 * 22 * z3
near((-b + (b * b - 4 * a * c) ** 0.5) / (2 * a), 14.9, rel=0.005)
# power counting: D^2 R^4 is the four-loop logarithmic counterterm in D = 4 (k = 1, L = 4), R^4 the three-loop one
Dc = lambda k, L: 2 + F(6 + 2 * k, L)
assert Dc(1, 4) == 4 and Dc(0, 3) == 4 and Dc(4, 7) == 4
```

## Since 2013 (from one web search; neither paper opened)
- Bern, Parra-Martinez & Roiban 2017, "Cancelling the U(1) Anomaly in the S-matrix of N=4 Supergravity", arXiv:1712.03928. By the search summary, the anomalous one-loop amplitudes can be set to zero by a finite local counterterm. That is the kind of term [1] asks about, at one loop.
- A 2025 review, "The Ultraviolet Problem in Supergravity", arXiv:2503.01648. By the search summary, whether such a counterterm makes N = 4 supergravity finite through four loops is still open.
These are pointers for the next reader, not checked statements.

## What it assumes
- [1] is a four-page letter; I read all of its text in the ar5iv rendering. The calculation itself (integrand, reduction, master integrals) is not recomputed.
- That it is not a precedent is my reading of [1]'s closing statement about N ≥ 5; [1] does not use those words.
- The anomaly attribution is the authors' suggestion.

## What it leaves open
- A direct demonstration that the anomaly causes the divergence, and whether a finite local term removes it at four loops; both are asked in [1]. The two papers above are where to look.
- The other source the cell cites by abstract only for this problem's summary: Green, Ooguri & Schwarz 2007 (arXiv:0704.0777).

## Sources
1. Bern, Davies, Dennen, Smirnov & Smirnov 2013, "The Ultraviolet Properties of N = 4 Supergravity at Four Loops", arXiv:1309.2498. **Opened** (ar5iv text, whole letter).
