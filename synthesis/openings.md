# Openings: routes to a new theory that nobody has completed

From `requirements.md` (R1 to R12), the 18 per-test files (cited by test id; "o2" is the second shared obstacle) and `proposals/`.

## Links between requirements

Would follow:
- **R2 with R5 gives the low-energy logarithms** of R1 and R8: 41/(10π) follows by universality once the limit and massless fields are known (`newton-quantum-correction` o1, o2; `one-loop-gravity` o3). Sourced.
- **R6 gives part of R2.** Masslessness and escape (b) rest on an assumed symmetry (`graviton-mass` o2; `weinberg-witten`, "If (b)"). Sourced.
- **R7 comes before R9** (`bh-unitarity`: "before computing its evaporation"). Sourced.
- **R2 does not settle R10.** A light field coupling by composition breaks universality even with a derived graviton (`equivalence-principle` o3; `graviton-spin2` o3), so R10 also needs R5. Judgment.

Pull against each other:
- **R4 against R8, and R11 against R5.** Parameter-free or finite results need supersymmetry (`one-loop-gravity` o2; `two-loop-divergence` o2; `cosmological-constant` o2), which brings "254 more massless helicity states" (`newton-quantum-correction` o2). Grouping is judgment.
- **R6 against R11.** Breaking Lorentz invariance buys ultraviolet behaviour in projectable Hořava–Lifshitz gravity (`two-loop-divergence` o2) but costs a scalar (`gr-limit` o4), a free β (`gw-speed` o3) and violation in matter (`lorentz-violation-photons`). Judgment.
- **R9 against R4, for a general hole.** For four-dimensional Schwarzschild or Kerr, ¼ is parameter-free only where nothing is counted, and counted only with a hand-set coefficient (`bh-entropy` o1, o2); string theory's parameter-free counts are for supersymmetric or near-extremal holes. Sourced.

## Routes tried

**R2, the low-energy limit**
- String theory, supergravity: a graviton about flat space (`graviton-mass` o1; `graviton-spin2` o3).
- Loop quantum gravity, causal sets, causal dynamical triangulations: classical dominance unshown (`gr-limit` o2).
- Asymptotic safety: truncated flows, Ward identities unsolved (`graviton-mass` o1, o2).
- Hořava–Lifshitz: γ = β = 1 by parameter choice (`gr-limit` o3).
- `zero-action-gravity`: matter loops induce the action; classical dominance "assumed, not computed"; the minimally coupled Standard Model alone gives G < 0 with g = 16 (content table; attack 5).
- `quadratic-gravity-fakeon`, `entire-form-factor-gravity`: classical dominance assumed. Attacks: strict unitarity needs Λ ≡ 0; infinitely many complex poles. `fixed-point-standard-model`: extra poles open.
- `frg-newton-41`, `ww-asymptotic-safety`, `cdt-newton-binding`: assume the limit. Attacks: sum not done; test held by construction; window not shown.

**R5, the extra modes**
- String theory: dilaton and moduli, "no theory for that mass" (`equivalence-principle` o3).
- Hořava–Lifshitz, supergravity, asymptotic safety: modes with free mass or range (`inverse-square-short-range` o2).
- Loop quantum gravity, causal sets, causal dynamical triangulations: new physics at the Planck length, expected, not shown (`inverse-square-short-range` o3).
- `zero-action-gravity`: needs 70 hidden scalars (74 to 84 with attack 6's shift; 51 to 70 for smoother cuts), or a Higgs ξ below about −2.15 (−1.67 for smoother cuts) (prediction 1).
- `quadratic-gravity-fakeon`: one heavy mass fitted, one only bounded (requirements table).
- `log-neutral-spectrum`: a content rule from the entropy logarithm; broken (attack 1).

**R7, the black hole in the theory's variables**
- Loop quantum gravity, causal sets: states counted, coefficient by hand (`bh-entropy` o1).
- Hořava–Lifshitz, supergravity: ¼ without a count (`bh-entropy` o2).
- Asymptotic safety: improved metrics, scale identified by hand (`kerr-ringdown` o2).
- Causal dynamical triangulations: no invariant definition (`bh-entropy` o3). String theory: parameter-free counts, special holes only (`bh-entropy`).
- `one-length`: one causal-set length for entropy and Λ; its factor 1/160 contradicts its own uncertainty relation (attack 3).
- `rotating-ringdown-estimate`: a Newman–Janis metric; no tensor equation (attacks 2, 3).
- `horizon-states-induced`: the edge term is "a measure, not a count" (attack 2).
- `fakeon-black-hole`, `fakeon-state-count`: Schwarzschild solves the action, uniqueness unshown (attack 1); the Fock states that fit inside are too few.

## Openings

All judgment. "Past": the stopping point. "Done": what `proposals/` supplies (`zero/`, `quad/`: the `development/` folders of `zero-action-gravity`, `quadratic-gravity-fakeon`). "First": a calculation no file here has.

1. **Can Lorentz invariance be an output?** Targets R6. Past `lorentz-violation-photons` o2 and its third lead. Done: photons at c, with an invariant rule put in (`zero/photon-dispersion.md`, `quad/photon-self-energy.md`). First: give two interacting species different speeds; does the one-loop difference flow to zero? (Two metrics: argued unstable, `zero/two-metrics.md`.)
2. **Can matter and the helicity-2 mode be excitations of one variable, with no coupling put in?** Targets R10, R1. Past `equivalence-principle` o2, `graviton-spin2` o2, `gw-speed` o2. Done: equal soft factors across species, with one metric put in (`zero/soft-factor.md`, `quad/soft-factor.md`); string theory, about flat space. First: two excitations' soft-coupling ratio when neither is written on a metric.
3. **Which quantity decides whether a classical four-dimensional space-time dominates?** Targets R2. Past `gr-limit` o2 and its first lead. Done: "untouched" (`zero/weak-field-classical.md`). First: a finite-size scaling test separating classical dominance from a look-alike, beyond the volume mode measured in causal dynamical triangulations (`gr-limit`).
4. **Can a black hole be defined by an observable computed in the sum, with no background?** Targets R7. Past `bh-entropy` o3 and its horizon-finder lead. Done: states on a given horizon (`zero/horizon-lattice.md`). First: log N(A) for a non-rotating hole, with G its own low-energy value.
5. **Can one microscopic calculation give both the temperature and what a distant detector receives?** Targets R9. Past `hawking-temperature` o2 and its lead. Done, on a prescribed hole, no count: flux and a Euclidean thermal state at κ/2π (`zero/hawking-temperature.md`, `zero/hawking-spectrum.md`). First: dS/dM from a count of states, against the flux from a collapse.
6. **What fixes Λ's mean, or a size that does not fluctuate at every epoch?** Targets R12, R8. Past `cosmological-constant` o1, o3 and its second lead. Done: causal sets give the spread, about 1/√V, assuming zero mean, with disputed fits (R12); `one-length` builds on it. `zero-action-gravity` leaves an integration constant, tuned to 55 digits (`zero/vacuum-term.md`). First: that constant's mean in a fixed-four-volume sum, and whether shifting matter's vacuum energy moves it.
7. **Can the helicity-2 mode be derived on an expanding positive-Λ ground state?** Targets R3. Past `graviton-mass` o1, `cosmological-constant` o3. Done twice, metric put in: on de Sitter, general relativity's equation, speed c, no mass (`zero/de-sitter-tensors.md`; `quad/late-time-tensor.md`, with a shift of order 1/m_χ² off de Sitter). First: in causal dynamical triangulations' de Sitter-like universe, does the curvature correlator's spin-2 part hold a massless mode?
8. **Can the rule fix the tensor modes' initial state with no inflaton potential?** Targets R4, R3. Past `tensor-modes` o1, o2 and its third lead. Done: r from `quadratic-gravity-fakeon`'s own R² term, assumed to drive inflation, Bunch–Davies state imposed (`quad/inflation-spectra.md`); the induced R² term is too weak to inflate (`zero/r2-inflation.md`). First: the tensor two-point function beyond the horizon, in a state the rule selects.

## Dead ends

- **A particle-content rule from the entropy logarithm.** The constant is 0, 1 or 3 by ensemble (`log-neutral-spectrum`, attack 1).
- **Induced gravity with the minimally coupled Standard Model alone.** G < 0 once the metric's loop is counted (`zero-action-gravity`, attack 5 and content table).
- **Renormalisation-group improvement of the potential**: wrong sign (`newton-quantum-correction` o3).
- **Ringdown from a Newman–Janis or improved metric.** Background put in (`kerr-ringdown` o2); one tone is degenerate with Kerr (`rotating-ringdown-estimate`, attacks 2, 3).
- **The derivative expansion for the two-loop logarithm**: −43/42 of the required value (`frg-two-loop-log`, attack 1).
- **Birefringence as separator.** Loop quantum gravity fixes no coefficient (`birefringence-separator`, attack 1).
- **Discreteness alone as an ultraviolet cure**: "not synonymous with an ultraviolet cutoff" (`two-loop-divergence` o3).
- **The regulator term as a split-symmetry test.** It vanishes by construction (`ww-asymptotic-safety`, attack jaearl-2).

## Sources
- `synthesis/requirements.md` as on `main`, commit 7b50667 (unchanged at 264ab60).
- The 18 files `synthesis/<test-id>.md` as on `main`, commit 264ab60: "What the failures share", "What a new theory would need" and "Leads".
- The "Result" section of all 68 files in `proposals/*/development/` as on `main`, commit 264ab60, checked against each opening.
- `proposals/README.md`; "The idea" in each proposal named here, and the opening and outcome of each file in its `attacks/`; for the four frameworks also "The framework", predictions and requirements table (264ab60). The frameworks' tables number the requirements in the older order, so none of their row numbers is quoted.
- `survey/causal-sets/cosmological-constant.md` and `survey/causal-dynamical-triangulations/graviton-mass.md`, for openings 6 and 7. The second reports one published measurement of curvature correlators, read there as a possible massive state and not a graviton.
