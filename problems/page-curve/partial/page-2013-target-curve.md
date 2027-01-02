# The curve a flat-space derivation has to reproduce: Page's 2013 numbers and what they assume

- kind: step
- status: speculative
- by: codinhood

## Claim
For a large Schwarzschild black hole in four-dimensional flat space with no bath, the expected radiation entropy S_R(t) has been written down in closed form by Page [1], with numbers: it rises as 1.4847 times the entropy the hole has lost, turns over at 53.81% of the lifetime (t_* = 4786 M₀³ in Planck units), where it equals 59.75% of the initial Bekenstein–Hawking entropy, and then follows the hole's entropy down to zero. This is the target for the problem's "Solved when": a calculation that meets the bar must reproduce these three numbers to leading order, or say which of Page's assumptions it changes. The curve is assumed, not derived: [1] says "I shall assume without proof" that information returns. I recomputed every number from the two inputs β = 1.4847 and γ = 8895 (check block). One consequence worth stating: the Page time is not the half-entropy time. The radiation's entropy grows β times faster than the hole's falls, which moves the turn-over from 64.6% of the lifetime (β = 1) to 53.8%.

## The curve (formulas from [1]; arithmetic recomputed)
Planck units. Mass: M(t) = M₀(1 − t/t_decay)^{1/3} with t_decay = γM₀³, γ ≈ 8895 [1, Eqs. 3–5]. Semiclassical entropies [1, Eqs. 6–7]:

- hole: S̃_BH(t) = 4πM₀²(1 − t/t_decay)^{2/3};
- radiation: S̃_rad(t) = 4πβM₀²[1 − (1 − t/t_decay)^{2/3}], β ≈ 1.4847.

Page's assumption is that the true entropy of the radiation is the smaller of the two: "the von Neumann entropy of the radiation is very nearly that given by the semiclassical approximation up to the point where that equals the Bekenstein-Hawking entropy of the remaining black hole, and thereafter is very nearly the same as the Bekenstein-Hawking entropy of the shrinking hole" [1, introduction]. So S_R(t) = min(S̃_rad, S̃_BH), with a kink at the crossing.

| Quantity | Formula | Value [1] | Recomputed |
|---|---|---|---|
| Page time / lifetime | ε = 1 − (β/(β+1))^{3/2} [1, Eq. 9] | 0.53810 | 0.53810 |
| Page time | εγM₀³ [1, Eq. 8] | 4786 M₀³ = 6.236 × 10⁶⁶ (M₀/M_⊙)³ yr | 4786; 6.24 × 10⁶⁶ yr |
| Mass at the Page time | (β/(β+1))^{1/2} M₀ [1, Eq. 10] | 0.77301 M₀ | 0.77301 |
| Entropy at the turn-over | (β/(β+1)) 4πM₀² [1, Eq. 11] | 0.59754 S̃_BH(0) = 7.5089 M₀² = 6.268 × 10⁷⁶ (M₀/M_⊙)² | 0.59754; 7.5089; 6.27 × 10⁷⁶ |
| Lifetime | γM₀³ [1, Eq. 4] | 1.159 × 10⁶⁷ (M₀/M_⊙)³ yr | 1.16 × 10⁶⁷ yr |
| Page time / half-area time | ε/(1 − 2^{−3/2}) | "about 83.24%" | 0.8324 |

Slopes at the kink (derived from the two formulas): before it dS_R/dt = +β|dS̃_BH/dt|, after it dS_R/dt = −|dS̃_BH/dt|, so the slope changes by a factor −1/β = −0.674 and its magnitude drops by a third. A derivation that produced a symmetric curve would be wrong for this black hole.

## What it assumes (read from [1])
1. Unitarity and information return, "without proof" [1, introduction].
2. Nearly maximal entanglement between hole and radiation (fast scrambling) [1, abstract].
3. Emission of photons and gravitons only: the hole is "sufficiently large (and hence at low enough Hawking temperature) that they emit essentially only massless particles, which I shall assume are only photons and gravitons" [1, introduction]. With other massless species β and γ change; so do the three numbers.
4. A hole formed in a pure state. For a maximally mixed initial state the maximum is instead "about 119.51% of the original BH entropy" [1, abstract].
5. β and γ come from Page's 1976 numerical emission rates, not recomputed in [1] or here.

## Why it is a step on this problem (argued)
The problem's bar asks for S_R(t) "through the Page time, showing it turns over", in four-dimensional flat space with no bath. The comparison with these numbers is a concrete test of any candidate: an island calculation for an evaporating four-dimensional hole should give t_*/t_decay = 0.538 and S_*/S̃_BH(0) = 0.598 if it includes the greybody factors for photons and gravitons, and 0.646 and 0.5 if it treats the emission as reversible (β = 1). Which of the two a given paper reproduces says whether it has the four-dimensional emission in it. I have not made that comparison for any published calculation.

```check
from math import pi
beta, gamma = 1.4847, 8895.0
r = beta / (beta + 1)
eps = 1 - r**1.5
near(eps, 0.53810, rel=1e-4)
near(eps * gamma, 4786, rel=1e-3)
near(r**0.5, 0.77301, rel=1e-4)
near(r, 0.59754, rel=1e-4)
near(r * 4 * pi, 7.5089, rel=1e-4)
near(1 - r, 0.4025, rel=1e-3)                     # entropy lost by the hole at the Page time
# unit conversion: Planck mass 2.176434e-8 kg, Planck time 5.391247e-44 s, year 3.15576e7 s
m = 1.98841e30 / 2.176434e-8
yr = 5.391247e-44 / 3.15576e7
near(gamma * m**3 * yr, 1.159e67, rel=2e-3)
near(eps * gamma * m**3 * yr, 6.236e66, rel=2e-3)
near(r * 4 * pi * m**2, 6.268e76, rel=1e-3)
near(4 * pi * m**2, 1.049e77, rel=1e-3)
# half-area time and the beta = 1 case
half = 1 - 2**-1.5
near(half, 0.6464, rel=1e-3)
near(eps / half, 0.8324, rel=1e-3)
near(1 - (1 / 2)**1.5, 0.646, rel=1e-3)           # Page time if beta were 1
# the two branches meet at t = eps * t_decay
x = (1 - eps)**(2 / 3)
near(beta * (1 - x), x, rel=1e-9)
near(1 / beta, 0.674, rel=1e-3)
# mixed initial state: maximum 2 * beta / (beta + 1) of the initial entropy
near(2 * r, 1.1951, rel=1e-4)
near(2 * r * 4 * pi, 15.018, rel=1e-4)
```

## What it leaves open
- A derivation. This file states the target; it derives nothing about why the entropy follows the smaller branch.
- The corrections near the kink, where neither branch is exact. [1] expects the kink to be rounded over a time of order M₀² and the peak lowered by O(M₀), from fluctuations in the emission rate and in the hole's position (text after Fig. 1; added from source check 4852).
- β and γ for the Standard Model's actual massless content, and for a hole hot enough to emit massive particles.
- Whether any published island calculation reproduces 0.538 rather than 0.646. Not searched.
- Which observables at null infinity this entropy refers to. Page's curve is for "the radiation"; whether that is an algebra with or without the mass is the subject of a separate dispute this file does not enter.

## Sources
1. Page 2013, "Time Dependence of Hawking Radiation Entropy", arXiv:1301.4995. **Opened** (ar5iv): abstract, the introduction's statement of assumptions, Eqs. 3–11 and the paragraph after Eq. 11. The mixed-state sections and the discussion of corrections not read.
