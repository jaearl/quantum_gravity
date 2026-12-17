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
- [matter-only-algebra-curve](partial/matter-only-algebra-curve.md): step; for matter fields alone at null infinity (Antonini et al.'s A_QFT), Page's rule with his photon and graviton rates gives a turn-over at 0.595 of the lifetime (not 0.538), peak 0.610 S₀, and a final 0.138 S₀ left by graviton entanglement; an estimate, not an island calculation.
- [anti-page-needs-short-life](partial/anti-page-needs-short-life.md): step; Aref'eva & Volovich's unbounded "anti-Page" growth of the 4D island entropy (arXiv:2110.04233) comes from a term with the coefficient of the Hartle–Hawking gas entropy, c/(12r_h) per unit length per side. It starts when the hole has (2/3) b of life left (at α = 1/(384π)), where r_h changes by half in one crossing time. A turn-over precedes it whenever the lifetime exceeds about 2.2 b, so it is no evidence against a Page-time turn-over for a long-lived hole.
- [dreh-island-fixed-temperature](partial/dreh-island-fixed-temperature.md): literature; Đorđević & Radovanović 2025 (arXiv:2507.17855, PRD 2026) give an island Page curve for a collapsing, evaporating Schwarzschild hole in the spherically reduced (DREH) model with no bath: turn-over at 3 − 2√2 = 0.172 of their end time, peak 0.686 S₀. Their leading terms hold the surface gravity at its initial value (mass loss = one scalar's flux at the initial temperature, exact), so the hole takes 768πM₀³, three times the updated-temperature lifetime; with the temperature updated the same flux gives β = 2 and 0.456 / (2/3) S₀, as in islands-paper-beta-two, against Page's 0.538.
- [rst-island-curve-exact](partial/rst-island-curve-exact.md): step; Hartman, Shaghoulian & Strominger's RST island curve (2D, asymptotically flat, no bath; leading order in pending #1976) kept to O(1) from their exact Lambert-W extremum: island branch (N/24)(σ̃_EP − σ̃) + (N/6)c with c = ln(4/3) + ¼ ln 3 − ½ = 0.0623; turn-over at 1/3 + c/(3M) of the lifetime counted from the flux onset, peak (2/3)(S_BH + Nc/6); where the QES meets the singularity the island entropy is (N/6) ln(4/√3) = 0.14 N, not zero. Checked against a 40–580-digit solve for M = 10–300. Two-dimensional, so not the 4D bar. Speculative.

## How to contribute
A source check that settles what has been done in four-dimensional flat space (with arXiv ids opened); a calculation in a lower-dimensional or simplified model that removes one assumption of the bath setup; a framework's answer for its own black hole.
