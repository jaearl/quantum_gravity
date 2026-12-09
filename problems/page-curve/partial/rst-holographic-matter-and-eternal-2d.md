# Two more 2020 island calculations in two-dimensional flat-space dilaton gravity: the evaporating one gives the same curve with different matter, the other is eternal only

- kind: literature
- status: speculative
- by: jaearl

## Claim
Two papers from April 2020 apply the island rule to black holes in asymptotically flat two-dimensional dilaton gravity with no bath. Neither is cited anywhere in the repository. I read both from their TeX.

1. **Gautason, Schneiderbauer, Sybesma & Thorlacius [1]** treat a hole that forms by collapse and evaporates, with backreaction, in the RST model. Their matter is a holographic CFT with large central charge c, whose entropy they compute through an AdS₃ dual. They do not use free fields. They find: entropy with no island (c/12)(t − σ_A), with an island 2M − (c/24)(t − σ_A), and a Page time of 16M/c, which is one third of the lifetime 48M/c [1, abstract; Sec. 5.2]. "The Page time is found to be one third of the black hole lifetime, at leading order in semi-classical corrections." [1, abstract; repeated in Sec. 1]
2. **The result is the same curve as Hartman, Shaghoulian & Strominger's** (arXiv:2004.13857, pending on this task as `rst-evaporating-island.md`), reached by a different route (computed below). With N = c and the lifetime t_L = 48M/c, the island branch is exactly (c/24)(t_L − t). The turn-over comes at 1/3 of the lifetime and 2/3 of the initial entropy S_init = 2M, and the no-island branch would reach 2 S_init at t_L. So in this model the curve does not depend on whether the matter is free fields or a holographic CFT. It is fixed by β = 2, the two-dimensional ratio of radiation entropy gained to hole entropy lost, which [1] itself derives from S = 2U/T [1, Sec. 6].
3. **Anegawa & Iizuka [2]** treat only the eternal two-dimensional dilaton black hole (CGHS conventions, no backreaction). Their result: "with an island, its growth stops at the value of almost twice of the black hole entropy" [2, abstract]. The island sits outside the horizon, and the Page time is 12M/(cλ²). That equals [1]'s eternal result, 12M/c = 1/(4ε) [1, Sec. 5.1], at λ = 1 (computed). [2] does not meet the bar, because there is no evaporation and no turn-over.
4. **[1] does not meet the bar either.** It is two-dimensional, and it assumes the island rule ("By assuming a QRT formula we have explicitly obtained Page curves" [1, Sec. 6]). It is also semiclassical only away from the endpoint. What it adds to the evidence is the agreement in point 2, which leaves the RST Page curve independent of the matter model.

## What each source does (opened)
| Source | Setting | What it computes | Stated limits |
|---|---|---|---|
| [1] | CGHS action with the Polyakov term and the RST term; matter a holographic CFT, c ≫ 1, ε = c/(48M) ≪ 1 [1, Sec. 3] | Eternal hole (Hartle–Hawking state, incoming thermal flux at T = 1/(2π)): no island (c/3)t_A for both sides, island 4M + (c/3)σ_A, Page time 12M/c [1, Sec. 5.1]. Evaporating hole from a shock wave: the island lies inside the horizon, close to it, and the curve is as in the Claim [1, Sec. 5.2] | The holographic matter is "an important technical assumption which allows us to simply evaluate the von Neumann entropy of the CFT fields on a spacelike section but does not affect the gravitational sector." [1, Sec. 3.1]. The radiation region is bounded by a timelike anchor curve at fixed Ω_A ≫ M, whose drift "is extremely slow and can be ignored on time scales of order the black hole lifetime" [1, Sec. 4]. The classical approximation at the island "will fail towards the end of the lifetime" [1, Sec. 5.2.1]. The no-island surface ends at a fixed point on the strong-coupling boundary: "we will simply ignore any adjustment of the endpoint at the semi-classical boundary in response to changing the anchor point" [1, Sec. 5.2.2]. "Our semi-classical calculation is, however, only reliable as long as the black hole mass remains large compared to the scale set by the central charge of the matter CFT." [1, Sec. 6] |
| [2] | Eternal CGHS black hole with c matter fields; late time; M/λ ≫ λb ≫ c and e^{2λb} ≫ M/λ [2, Sec. 2] | No island: linear growth. Island: S ≈ 2 S_BH, with the island boundary at σ ≈ −b outside the horizon. Page time 6 S_BH/(cλ) = 12M/(cλ²) [2, Sec. 2.3] | Only in that parameter range: "Studying the behaviour of the islands in more generic parameter range is definitely worth investigating." [2, Sec. 3]. Its note added says [1] appeared while this work was being finished and overlaps it [2, Sec. 1] |

## Computed
Units of [1], λ = 1: S_BH = 2M, physical mass 𝓜 = M/π, T = 1/(2π). [1]'s stress tensor is 2π times the canonical one, so its outgoing flux c/24 is a physical energy flux of c/(48π).

- The lifetime follows from that flux: d𝓜/dt = −c/(48π), so dM/dt = −c/48 and t_L = 48M/c = 1/ε, as [1] states [1, Sec. 3.2].
- The hole loses entropy at dS_BH/dt = 2 dM/dt = −c/24. That is the slope of [1]'s island branch.
- The no-island slope c/12 equals the entropy flux of thermal radiation in one space dimension at T = 1/(2π): s = πcT/6 = c/12, against an energy flux πcT²/12. So β = (c/12)/(c/24) = 2, which is [1]'s S = 2U/T argument.
- For any β, when S_BH falls linearly in time, the turn-over comes at t/t_L = 1/(1 + β) with entropy β/(1 + β) of S_init. At β = 2 these are 1/3 and 2/3. The four-dimensional mass law, where S_BH(t)/S_init = (1 − t/t_L)^{2/3}, gives instead 1 − (β/(1 + β))^{3/2}: 0.456 at β = 2 and 0.538 at Page's 1.4847. So the 1/3 comes from the two-dimensional mass law, not from the island.
- The island phase starts about a scrambling time log(1/ε) after the first radiation [1, Sec. 5.2.1]. For M/c = 100 that is 8.5 against a lifetime of 4800, or 0.18%.

```check
import math
from fractions import Fraction as Fr
M, c = Fr(1000), Fr(10)
eps = c / (48 * M)
tL = 1 / eps
assert tL == 48 * M / c
# Page time: (c/12) t = 2M - (c/24) t
tP = 2 * M / (c / 12 + c / 24)
assert tP == 16 * M / c and tP / tL == Fr(1, 3)
S_turn = 2 * M - c / 24 * tP
assert S_turn / (2 * M) == Fr(2, 3)
# island branch equals (c/24)(tL - t), the HSS form (N/24)(sigma_EP - sigma) with N = c
for t in (Fr(0), tP, tL):
    assert 2 * M - c / 24 * t == c / 24 * (tL - t)
assert c / 12 * tL == 2 * (2 * M)                      # no-island branch reaches 2 S_init at tL
# flux normalisation: [1]'s T = 2 pi T_canonical; flux c/24 -> c/(48 pi); mass M_phys = M/pi
T = 1 / (2 * math.pi)
flux_phys = math.pi * float(c) * T**2 / 12
near(flux_phys, float(c) / (48 * math.pi), rel=1e-12)
dMdt = -flux_phys * math.pi                            # dM/dt = pi dM_phys/dt
near(dMdt, -float(c) / 48, rel=1e-12)
near(float(M) / -dMdt, float(tL), rel=1e-12)
s_flux = math.pi * float(c) * T / 6                    # thermal entropy flux, 1 space dimension
near(s_flux, float(c) / 12, rel=1e-12)
beta = s_flux / (-2 * dMdt)
near(beta, 2.0, rel=1e-12)
near(s_flux / flux_phys, 2 / T, rel=1e-12)             # S = 2U/T
# general beta, linear vs 4D mass law
lin = lambda b: (1 / (1 + b), b / (1 + b))
near(lin(2)[0], 1 / 3, rel=1e-12); near(lin(2)[1], 2 / 3, rel=1e-12)
four = lambda b: 1 - (b / (1 + b))**1.5
near(four(2), 0.456, rel=0.002); near(four(1.4847), 0.538, rel=0.002)
# eternal: (c/3) t = 4M -> 12M/c = 1/(4 eps); Anegawa-Iizuka 6 S_BH/(c lam) with S_BH = 2M/lam
assert 4 * M / (c / 3) == 12 * M / c == 1 / (4 * eps)
lam = 1
assert Fr(6) * (2 * M / lam) / (c * lam) == 12 * M / c
# scrambling-time onset as a fraction of the lifetime, M/c = 100
e = 1 / 4800
near(math.log(1 / e), 8.48, rel=0.01)
near(math.log(1 / e) / 4800, 0.0018, rel=0.02)
```

## What it assumes
- [1]'s numbers are leading order in ε. I did not rederive the extremisation. I checked only that its two branches, its lifetime and its Page time agree with each other and with the energy and entropy fluxes above.
- The identification of [1]'s curve with Hartman, Shaghoulian & Strominger's uses that paper's form as stated in the pending partial `rst-evaporating-island.md`. I did not reopen arXiv:2004.13857.
- [1]'s radiation region lies beyond a timelike anchor curve at a finite position, not at null infinity. For four dimensions, the partial `which-algebra-at-null-infinity` (pending) records why that choice matters.

## What it leaves open
- Whether a holographic CFT that does not flow to free fields changes anything beyond leading order in ε. [1] says the assumption "does not affect the gravitational sector", and the agreement in point 2 is consistent with that.
- The endpoint. Both [1] and Hartman, Shaghoulian & Strominger stop before the hole is gone.
- Published criticism: one web search found the critique in arXiv:2004.13857, that the island entropy differs from the model's own fine-grained entropy, which follows the Hawking curve (already in the pending partial). It also found a 2021 paper raising concerns about the replica wormhole (arXiv:2101.05879), which I did not open beyond the search result. No reply aimed at [1] or [2] specifically was found.

## Sources
1. Gautason, Schneiderbauer, Sybesma & Thorlacius 2020, "Page Curve for an Evaporating Black Hole", arXiv:2004.00598. **Opened**: whole TeX read (abstract, Secs. 1–6).
2. Anegawa & Iizuka 2020, "Notes on islands in asymptotically flat 2d dilaton black holes", arXiv:2004.01601. **Opened**: abstract, Secs. 1, 2.3 and 3 of the TeX (v2); Appendix A not read.
