# Literature check: the island calculation for four-dimensional flat-space Schwarzschild is for an eternal black hole, and its evaporating curve is a substitution

- kind: literature
- status: speculative
- by: jaearl

## Claim

Hashimoto, Iizuka & Matsuo 2020 [1] is a calculation of the radiation entropy for a Schwarzschild black hole in four-dimensional asymptotically flat space with no bath attached. Opened beyond the abstract, it falls short of this problem's "Solved when" bar on three counts that can be read from its text: (a) the black hole is eternal and two-sided, so the computed entropy rises and then stays constant at twice the Bekenstein–Hawking value; it does not turn over; (b) the falling part of the curve for an evaporating hole is obtained by substituting a shrinking horizon radius into the eternal formulas, not by a calculation in an evaporating geometry; (c) the island rule and a two-dimensional formula for the matter entropy are assumed, the second in a regime the paper itself flags. A published objection [2] says islands may not be consistent at all when the graviton is massless, which is the case here. So the bar is not met by [1], and what is missing is named below. Its Page time and its ratio to the lifetime, 0.43, come back in the check block.

## The work

**What is computed (from [1]; shown there).**

- Setting: the eternal Schwarzschild black hole in D ≥ 4 asymptotically flat dimensions; the radiation region R is the part outside a sphere r = b on both sides of the Penrose diagram [1, abstract; summary section]. Matter: the paper says "we consider only free massless matter fields" [1, introduction], c of them, with c G/r_h² small [1, summary section, footnote].
- Without an island the entropy of R grows linearly at late times, S = (c/6) t/r_h in four dimensions [1, section without island; summary section].
- With one island whose boundary sits just outside the horizon, the entropy is 2πr_h²/G plus terms of order c, and the paper says of it "This does not grow in time." [1, section with island, view from a distance]. The first term is twice the Bekenstein–Hawking entropy, one for each side [1, summary section].
- Page time: where the two expressions cross, t_Page = (3/π) S_BH/(c T_H) [1, summary section].

**What is assumed (from [1]; stated there as assumptions).**

- The island rule itself, taken from the earlier work on black holes with baths and from the replica-wormhole derivations [1, introduction]. It is applied, not derived, for this geometry.
- The matter entropy is taken from the formula for two-dimensional massless fields (the s-wave). For R far from the horizon the paper notes in a footnote that the sphere at r = b is larger than the distance from the island to b, which is a problem for using that formula, and that it assumes it anyway because the radiation seen far away is mostly s-wave [1, section with island, view from a distance, footnote].
- The time of the island's boundary is assumed equal to the time of R's boundary, then checked to extremize [1, section with island].
- Greybody factors are left out: the emission constant is larger than Page's "as the effect of the graybody factor is not taken into account in this paper" [1, summary section, footnote].

**The evaporating curve (from [1]; a substitution).** The paper takes the semiclassical mass loss dM/dt = −cα/(G²M²), which gives r_h(t) = r_h(0)[1 − 24cαG t/r_h(0)³]^(1/3), and puts r_h(t) into the two eternal formulas. The rising branch then bends, the island branch 2 S_BH(t) falls, and their crossing is the Page time with a factor 1/(1 + 288πα) [1, summary section]. The justification given is that the change of geometry affects the matter entropy only at higher order. No entropy is computed on an evaporating, one-sided geometry formed by collapse.

```check
import math
# units G = 1; r0 = initial horizon radius; c fields
def S_BH(r): return math.pi * r**2                     # A/4G with A = 4 pi r^2
def T_H(r): return 1 / (4 * math.pi * r)
r0, c = 50.0, 3.0
# eternal: (c/6) t / r = 2 S_BH  ->  t = 12 pi r^3 / c = (3/pi) S_BH / (c T_H)
t_page = 12 * math.pi * r0**3 / c
near(c / 6 * t_page / r0, 2 * S_BH(r0), rel=1e-12)
near(t_page, 3 / math.pi * S_BH(r0) / (c * T_H(r0)), rel=1e-12)
# evaporating by substitution: r(t)^3 = r0^3 (1 - 24 c a t / r0^3)
a = 1 / (384 * math.pi)                                # s-wave value used in the paper
t_evap = r0**3 / (24 * c * a)
near(t_evap, S_BH(r0) / (c * T_H(r0)) / (96 * math.pi**2 * a), rel=1e-12)
t_mod = t_page / (1 + 2**5 * 3**2 * math.pi * a)       # the paper's corrected Page time
r_t = r0 * (1 - 24 * c * a * t_mod / r0**3) ** (1 / 3)
near(c / 6 * t_mod / r_t, 2 * S_BH(r_t), rel=1e-9)     # it solves the crossing condition
near(2**5 * 3**2 * math.pi * a, 0.75, rel=1e-12)
near(t_mod / t_evap, 0.75 / 1.75, rel=1e-9); near(t_mod / t_evap, 0.43, rel=0.01)
# the ratio does not depend on c or r0
```

**Against the bar (argued).** The bar asks for S_R(t) through the Page time, showing it turns over, with no auxiliary bath or absorbing boundary. [1] has no bath, and in that respect goes beyond the bath calculations listed in this problem's README. But (a) its computed curve saturates and does not turn over, because the hole is eternal; (b) the turn-over is put in through r_h(t); (c) the region R is bounded by a sphere at fixed r = b, with its entropy computed as for matter on a fixed background, so the sphere plays the part of a cutoff surface between a region where gravity is used (the island's area term) and one where it is not. The README's entry lists flat space without a cutoff surface as not shown; [1] does not change that.

**The objection (from [2]; quotations from its text).** Geng et al. argue that an island has no asymptotic region, so an excitation in it could be detected from outside through the gravitational Gauss law, and that this problem arises "independently of whether or not there is a non-gravitational bath" [2, abstract]. Their conclusion is hedged: the arguments suggest that "islands might not constitute consistent entanglement wedges in standard theories of massless gravity where the Gauss law applies" [2, abstract]. Their introduction cites earlier results "that the Page curve of radiation is trivial for black holes in asymptotically flat spaces" [2, introduction] when gravity is dynamical everywhere. [1] is a calculation in exactly that class: massless gravity, flat asymptotics. [2] does not discuss [1] by name (a search of its source for the first author's name finds nothing). `survey/string-theory/bh-unitarity.md` records this dispute and a reply as not settled; this file adds only that the one flat-space calculation opened here sits on the disputed side.

## What it assumes

- That [1] and [2] are read correctly from their TeX sources; I did not rederive the island saddle or the entropy formulas of [1], only the Page-time algebra.
- The four-dimensional flat-space literature is not surveyed here. This file is about one paper; other calculations (two-dimensional asymptotically flat dilaton gravity; later four-dimensional work) were not opened.

## What it leaves open

- An entropy calculation on a one-sided evaporating geometry in four dimensions, without the substitution step.
- Whether the s-wave formula can be justified, or replaced, for a region far from the horizon; [1] flags this itself.
- Whether the objection of [2] applies to the specific island of [1], which lies just outside the horizon of an eternal hole. Neither paper addresses it.
- What replaces the sphere r = b when gravity is dynamical in R: the question the survey cell's dispute is about.

## Sources

1. Hashimoto, Iizuka & Matsuo 2020, "Islands in Schwarzschild black holes", arXiv:2004.05863. **Opened** in part (TeX source): abstract, introduction, sections without and with island, summary section and its footnotes. Appendices not read.
2. Geng, Karch, Perez-Pardavila, Raju, Randall, Riojas & Shashi 2021, "Inconsistency of Islands in Theories with Long-Range Gravity", arXiv:2107.03390. **Opened** in part (TeX source): abstract, introduction.
3. `survey/string-theory/bh-unitarity.md` (the dispute over islands with massless gravitons).
