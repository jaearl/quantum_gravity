# A Page curve for a realistic evaporating black hole

- status: open
- tasks: 4347 (partial results, always open); 4379 (a claimed full solution)
- tests: `constraints/bh-unitarity.md`

## Statement
If evaporation is unitary, the radiation's entropy rises, turns over at the Page time and falls to zero (`constraints/bh-unitarity.md`). The curve has been calculated with gravity coupled to a bath: in AdS/CFT with absorbing boundaries (Penington 2019) and in two-dimensional gravity with matter (Almheiri, Engelhardt, Marolf & Maxfield 2019), explained by islands and replica wormholes (Almheiri et al. 2020 review). The entry lists as "expected, not shown" the same for realistic black holes in flat space without a cutoff surface, and the exact state.

## Solved when
For a black hole in four-dimensional asymptotically flat space, with no auxiliary bath or absorbing boundary, a calculation in one named framework gives the radiation's fine-grained entropy S_R(t) through the Page time, showing it turns over, with its assumptions stated. A derivation of the microscopic mechanism (which states carry the information out) counts as a stronger solution.

## Where it stands
- `constraints/bh-unitarity.md` and its sources.
- `survey/string-theory/bh-unitarity.md`: an argument that islands appear for radiation at null infinity with massless gravitons, with islands and unitarity not derived from string theory itself; `survey/supergravity/bh-unitarity.md`: Page curves from islands for four-dimensional gravity coupled to a bath.
- `survey/*/bh-unitarity.md`: per approach; `map/gaps.md` lists `bh-unitarity` among tests no approach reproduces, with every framework in `proposals/` not-addressed.

## Partial results
- [page-2013-target-curve](partial/page-2013-target-curve.md): step; the curve a derivation must reproduce (Page 2013): turn-over at 53.81% of the lifetime and 59.75% of the initial entropy for photon and graviton emission; assumed, not derived.
- [islands-paper-beta-two](partial/islands-paper-beta-two.md): special case; the four-dimensional island calculation of Hashimoto, Iizuka & Matsuo corresponds to β = 2 (one-dimensional emission), giving a Page time of 0.456 of the lifetime when integrated, 0.43 as printed, against Page's 0.538.
- [target-curve-by-emitted-species](partial/target-curve-by-emitted-species.md): step; Page's β and γ recomputed from the barrier transmission (agreeing with his printed values), and the target for other contents: Page time 0.519 of the lifetime with one massless neutrino, 0.510 with all Standard Model states, 0.476–0.565 for any mix of spins 0 to 2.
- [s-wave-with-barrier](partial/s-wave-with-barrier.md): special case; the island paper's emission constant is 12 times a scalar's s-wave emission once the barrier is included and 22 times a large hole's photon and graviton emission; with the barrier the s-wave gives β = 1.895 and a Page time of 0.470; photons and gravitons have no s-wave.
- `partial/schwarzschild-islands-eternal.md` (literature, speculative): Hashimoto, Iizuka & Matsuo 2020 compute the island entropy for four-dimensional flat-space Schwarzschild with no bath, but for an eternal hole (the curve saturates at 2 S_BH); the evaporating curve is a substitution of r_h(t), the s-wave formula is assumed, and Geng et al. 2021 dispute islands with massless gravitons. Page time over lifetime 0.43 reproduced.
- [one-sided-collapse-islands](partial/one-sided-collapse-islands.md): literature; the one-sided collapse island papers (arXiv:2203.06310, 2302.02379) compute no evaporating curve (fixed background, then a step-function mass); their Page time "twice" the Hartle–Hawking one is the same 0.75 of the lifetime, 0.456 when integrated (β = 2); the island they find after evaporation has entropy ≈ πr_A²/G, above the hole's initial entropy.
- [rst-evaporating-island](partial/rst-evaporating-island.md): literature; Hartman, Shaghoulian & Strominger 2020 (arXiv:2004.13857): island curve for a black hole that forms and evaporates with exact backreaction in two-dimensional flat-space RST gravity, no bath; turn-over at 1/3 of the lifetime and 2/3 of the initial entropy; the island rule is assumed and the model's own entropy follows the Hawking curve; with the same beta = 2 the 4D island Page time (0.456) differs only through the mass law.
- [published-check-of-species-targets](partial/published-check-of-species-targets.md): literature; Perez-Gonzalez 2025 (arXiv:2502.04430) computes the same per-species entropy rates and β's independently: every shared number agrees with target-curve-by-emitted-species within 3 × 10⁻⁵ (Standard Model Page time 0.5102 against 0.5103), and the scalar's entropy rate within 0.074%; its supersymmetric β is not reproduced with an assumed content.
- [rst-holographic-matter-and-eternal-2d](partial/rst-holographic-matter-and-eternal-2d.md): literature; Gautason, Schneiderbauer, Sybesma & Thorlacius 2020 (arXiv:2004.00598) get the same evaporating RST curve as Hartman, Shaghoulian & Strominger with holographic instead of free-field matter (Page time 16M/c, 1/3 of the lifetime, 2/3 of the initial entropy; fixed by beta = 2 and the linear mass law); Anegawa & Iizuka 2020 (arXiv:2004.01601) is eternal only (Page time 12M/c, plateau near 2 S_BH); both assume the island rule.

## How to contribute
A source check that settles what has been done in four-dimensional flat space (with arXiv ids opened); a calculation in a lower-dimensional or simplified model that removes one assumption of the bath setup; a framework's answer for its own black hole.
