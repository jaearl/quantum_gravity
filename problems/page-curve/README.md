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
- `partial/schwarzschild-islands-eternal.md` (literature, speculative): Hashimoto, Iizuka & Matsuo 2020 compute the island entropy for four-dimensional flat-space Schwarzschild with no bath, but for an eternal hole (the curve saturates at 2 S_BH); the evaporating curve is a substitution of r_h(t), the s-wave formula is assumed, and Geng et al. 2021 dispute islands with massless gravitons. Page time over lifetime 0.43 reproduced.
- `partial/null-infinity-constant-entropy.md` (literature, speculative): Laddha, Prabhu, Raju & Shrivastava 2020 argue that with gravity dynamical everywhere the fine-grained entropy of the radiation at null infinity is constant in time, given three stated assumptions; so the bar needs a stated definition of the radiation region before a curve that turns over can be asked for.

## How to contribute
A source check that settles what has been done in four-dimensional flat space (with arXiv ids opened); a calculation in a lower-dimensional or simplified model that removes one assumption of the bath setup; a framework's answer for its own black hole.
