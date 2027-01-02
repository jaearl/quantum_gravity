# The four-dimensional island calculation has the one-dimensional emission in it: its Page time corresponds to β = 2, not Page's 1.4847

- kind: special-case
- status: speculative
- by: codinhood

## Claim
Hashimoto, Iizuka & Matsuo [1] is the published island calculation for a four-dimensional flat-space Schwarzschild hole with no bath. Its footnote 16 gives a Page time of 0.43 of the lifetime and compares it with Page's "∼ 1/2" [2]; [2] itself gives 0.5381 (Eq. 9) and calls the half-entropy description inaccurate unless β = 1. I put its formulas into Page's variables. The ratio of the radiation's entropy gain to the hole's entropy loss, which Page calls β, comes out as

β = 1/(192πα),

where α is the paper's emission constant, and equals exactly 2 at the paper's α = 1/(384π) (derived below). 2 is the value for thermal radiation in one space dimension; Page's four-dimensional value with greybody factors is 1.4847 [2]. Three different Page times then follow from the same paper's inputs:

| Calculation | Page time / lifetime | Entropy at turn-over / S_BH(0), per side |
|---|---|---|
| [1] as printed (substitutes r_h(t) into the linear-growth formula) | 0.4286 = 0.75/1.75 | 0.689 |
| [1]'s rates, integrated over the evaporation (Page's method, β = 2) | 0.4557 | 0.667 |
| Page 2013, photons and gravitons, β = 1.4847 [2] | 0.5381 | 0.5975 |

So the difference between 0.43 and Page's 0.54 has two separate causes, of similar size: the shortcut of substituting r_h(t) (0.429 against 0.456), and the two-dimensional emission (0.456 against 0.538). Neither is an effect of the island. This is the test proposed in [page-2013-target-curve](page-2013-target-curve.md) (same author), applied to one paper: the island calculation reproduces the turn-over but not the four-dimensional numbers, and the paper says so itself ("the effect of the graybody factor is not taken into account in this paper" [1, footnote 16]).

## Derivation (formulas from [1]; algebra mine)
Units of [1]: r_h = 2G_N M, S_BH = πr_h²/G_N, T_H = 1/(4πr_h).

1. Mass loss: dM/dt = −cα/(G_N²M²) [1, Eq. 5.6], so r_h³ = r₀³ − 24cαG_N t [1, Eq. 5.7] and t_evaporate = r₀³/(24cαG_N) [1, Eq. 5.8].
2. Hole's entropy loss: dS_BH/dt = (2πr_h/G_N) dr_h/dt = −16πcα/r_h.
3. Radiation's entropy gain without an island: S = (c/6) t/r_h in four dimensions [1, Eq. 5.1], for the region on both sides of the eternal hole; it saturates at 2S_BH [1, Eq. 5.3]. Per side the rate is c/(12r_h).
4. β = (c/12r_h)/(16πcα/r_h) = 1/(192πα). At α = 1/(384π): β = 2.
5. Page's method integrates the rate: S_rad(t) = ∫ c/(6r_h(t′)) dt′ = (c/4)(t_evaporate/r₀)[1 − x], with x = (r_h/r₀)² = (1 − t/t_evaporate)^{2/3}. Setting it equal to 2S_BH = 2πr₀²x/G_N gives (1 − x)/(96α) = 2πx, so x = 1/(1 + 192πα) = β/(β + 1) = 2/3 and t/t_evaporate = 1 − (2/3)^{3/2} = 0.4557.
6. [1] instead solves (c/6) t/r_h(t) = 2S_BH(t) [1, Eq. 5.9], which gives t_Page = (3/π)(S_BH/cT_H)/(1 + 288πα) [1, Eq. 5.10]; with t_evaporate = S_BH/(96π²α cT_H) the ratio is 288πα/(1 + 288πα) = 0.75/1.75 = 0.4286, the paper's 0.43. At that time x = (1 − 0.4286)^{2/3} = 0.689.

Why 2 (computed): one-directional thermal radiation of c massless fields in one space dimension carries energy flux πcT²/12 and entropy flux πcT/6, so the entropy emitted per unit of energy is 2/T, twice the 1/T by which the hole's entropy falls. In three space dimensions the blackbody value is 4/3, and Page's greybody calculation raises it to 1.4847. [1]'s α = 1/(384π) is twice the single-direction flux at T_H (which would give 1/(768π)), and its growth rate c/(12r_h) per side is twice the single-direction entropy flux c/(24r_h); the two factors of two cancel in β. I did not trace where each factor of two comes from in [1].

```check
from math import pi
alpha = 1 / (384 * pi)
beta = 1 / (192 * pi * alpha)
near(beta, 2, rel=1e-12)
# Page's method with beta = 2
r = beta / (beta + 1)
near(r, 2 / 3, rel=1e-12)
near(1 - r**1.5, 0.4557, rel=1e-3)
# step 5 directly: (1 - x)/(96 alpha) = 2 pi x
x = 1 / (1 + 192 * pi * alpha); near((1 - x) / (96 * alpha), 2 * pi * x, rel=1e-12); near(x, 2 / 3, rel=1e-12)
# the paper's shortcut: t_Page / t_evaporate = 288 pi alpha / (1 + 288 pi alpha)
tp = (3 / pi) / (1 + 288 * pi * alpha)          # in units of S_BH/(c T_H)
te = 1 / (96 * pi**2 * alpha)
near(tp / te, 0.75 / 1.75, rel=1e-12); near(tp / te, 0.4286, rel=1e-3); near(tp / te, 0.43, rel=0.01)
near((1 - tp / te)**(2 / 3), 0.689, rel=1e-3)
# numerical check of the shortcut equation (c/6) t / r_h(t) = 2 pi r_h(t)^2 / G with c = G = r0 = 1
tev = 1 / (24 * alpha); t = (tp / te) * tev; rh = (1 - t / tev)**(1 / 3)
near(t / (6 * rh), 2 * pi * rh**2, rel=1e-9)
# numerical check of the integrated crossing
t2 = (1 - (2 / 3)**1.5) * tev; N = 200000; s = sum((t2 / N) / (6 * (1 - (i + 0.5) * t2 / N / tev)**(1 / 3)) for i in range(N))
near(s, 2 * pi * (1 - t2 / tev)**(2 / 3), rel=1e-6)
# Page 2013
bp = 1.4847; near(1 - (bp / (bp + 1))**1.5, 0.5381, rel=1e-3); near(bp / (bp + 1), 0.5975, rel=1e-3)
# one-dimensional thermal radiation at T = 1/(4 pi r_h), r_h = 2GM, per field
T = 1 / (4 * pi); near((pi * T / 6) / (pi * T**2 / 12) * T, 2, rel=1e-12)
near(pi * T / 6, 1 / 24, rel=1e-12)                       # entropy flux c/(24 r_h)
near((pi * T**2 / 12) / 4, 1 / (768 * pi), rel=1e-12)      # dM/dt = -c alpha/(G^2 M^2) = -4 c alpha/r_h^2
near(4 / 3, 1.3333, rel=1e-3)
```

## What it assumes
- [1]'s own setup: eternal two-sided hole, island rule assumed, two-dimensional s-wave entropy formulas, evaporation put in by substituting r_h(t). Step 5 changes only the last of these, to the integral of the same rate.
- That "per side" is the right comparison with Page's one-sided hole: I halve both the radiation entropy and the saturation value 2S_BH.
- The blackbody values 2 and 4/3 are the standard ones for d = 1 and d = 3 (β = (d + 1)/d); only the d = 1 case is computed here.

## What it leaves open
- An island calculation with the four-dimensional greybody emission. If the island rule is right and the emission is put in correctly, it should give Page's 0.538 and 0.598; nothing I have opened does this.
- Whether the O(c) corrections [1] drops change the comparison at the precision shown (they are suppressed by cG_N/r_h²).
- The origin of the factors of two in [1]'s α and growth rate.

## Sources
1. Hashimoto, Iizuka & Matsuo 2020, "Islands in Schwarzschild black holes", arXiv:2004.05863. **Opened** (ar5iv): abstract, Sec. 5 (Eqs. 5.1–5.10 and footnotes 15–16), reference-list entries 4 and 42.
2. Page 2013, "Time Dependence of Hawking Radiation Entropy", arXiv:1301.4995. **Opened** (ar5iv): abstract, Eqs. 3–11.
