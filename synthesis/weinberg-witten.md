# Where the approaches stop: the Weinberg–Witten theorem

- test: weinberg-witten
- approaches read: 6

## Where each approach stops
- **String theory** (consistent): escapes (a) and (c) are argued, but "I found no full derivation that T_{μν} behaves as required"; neither is "a worked case in flat space with the observed matter".
- **Loop quantum gravity** (not-addressed): no paper applies the theorem; "I found nobody showing which escape holds once gravitons emerge".
- **Asymptotic safety** (not-addressed): no paper applies the theorem; escape (b) is the cell's inference, and it "needs diffeomorphism invariance to survive quantisation", where the shift Ward identities "do not currently have a satisfactory solution".
- **Causal dynamical triangulations** (not-addressed): the approach "has not identified a graviton", so "its assumptions cannot yet be checked one by one".
- **Causal sets** (not-addressed): "no graviton has been identified in it", "so nobody has had to say which assumption fails".
- **Hořava–Lifshitz** (partial): escape (d), and (b), follow from the theory's definition, but "nobody is shown to have checked T_{μν}"; the cost of (d) at low energy is unworked.

The supergravity cell was not on `main` when this was written. For the four `not-addressed` approaches nobody has done the work; their cells suggest the theorem's flat-space assumptions don't fit the fundamental theory and no graviton has been isolated.

## What the failures share
1. **Nobody computes the graviton's T_{μν} matrix elements.** String theory and Hořava–Lifshitz say so explicitly; in the other four no paper treats the theorem at all. Sourced.
2. **The escape depends on a low-energy graviton the approach has not yet derived.** Causal dynamical triangulations and causal sets have no identified graviton; loop quantum gravity's escape is open "once gravitons emerge" and turns on `gr-limit`; asymptotic safety's turns on diffeomorphism invariance surviving the cutoff. Sourced.
3. **Escape (b) is assigned by analogy with general relativity.** Loop quantum gravity, asymptotic safety, causal dynamical triangulations and Hořava–Lifshitz each name (b) as their cell's inference or judgment, not a published result. Sourced per cell; grouping is my judgment.

## What is particular
- **String theory:** two escapes from two descriptions, one resting on a conjectured duality.
- **Hořava–Lifshitz:** escape (d) brings the entry's cost: it must also pass `gw-speed`, `equivalence-principle` and Lorentz tests, and how strongly the theorem bites at low energy is unworked.
- **Causal sets:** nonlocality may be the assumption that fails at short distance, but "at long distance locality should return, and the question returns with it".

## What a new theory would need
- Must name which of the entry's escapes (a)–(d) holds for its massless spin-2 state, and compute ⟨p′|T_{μν}|p⟩ for it, or show T_{μν} is absent or not gauge invariant.
- Must exhibit a massless helicity-2 state in its low-energy limit; a spin-2 pole alone does not count.
- If (b): must show the gauge symmetry survives quantisation or the continuum limit, not assume it.
- If (c): must state the space-time its constituents live in and show the graviton lives in a different one.
- If (d): must give the size of Lorentz violation in the graviton sector at low energy and check it against `gw-speed` and `equivalence-principle`.

## Leads
- In asymptotic safety, does a solution of the shift Ward identities keep the graviton's stress tensor gauge dependent at the fixed point?
- Without a background metric (causal dynamical triangulations, causal sets), what observable would play the role of T_{μν}, so that escape (a) could be tested?
- In Hořava–Lifshitz gravity at low energy, given the gw-speed bound on β, how nearly does the theorem's conclusion apply?

## Sources
- `constraints/weinberg-witten.md`; `survey/by-test.md`, Weinberg–Witten section.
- `survey/string-theory/weinberg-witten.md`, `survey/loop-quantum-gravity/weinberg-witten.md`, `survey/asymptotic-safety/weinberg-witten.md`, `survey/causal-dynamical-triangulations/weinberg-witten.md`, `survey/causal-sets/weinberg-witten.md`, `survey/horava-lifshitz/weinberg-witten.md` (all read on `main`, 2 December 2026).
- No papers opened beyond the cells.
