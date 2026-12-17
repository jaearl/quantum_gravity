# Openings: routes to a new theory that nobody has tried

From `requirements.md` (R1 to R12), the 18 per-test files (cited by test id; "o2" is the second shared obstacle) and `proposals/`; nothing from outside the repository.

## Links between requirements

Would follow:
- **R2 with R5 gives the low-energy logarithms** of R1 and R8: 41/(10π) follows by universality once the limit and massless fields are known (`newton-quantum-correction` o1, o2; `one-loop-gravity` o3). Sourced.
- **R6 gives part of R2.** Zero graviton mass and escape (b) rest on an assumed symmetry (`graviton-mass` o2; `weinberg-witten`, "If (b)"). Sourced.
- **R7 comes before R9** (`bh-unitarity`: "before computing its evaporation"). Sourced.
- **R2 does not settle R10.** A light field coupling by composition breaks universality even with a derived graviton (`equivalence-principle` o3; `graviton-spin2` o3), so R10 also needs R5. Judgment.

Pull against each other:
- **R4 against R8, and R11 against R5.** Parameter-free and finite results need supersymmetric content (`one-loop-gravity` o2; `two-loop-divergence` o2; `cosmological-constant` o2), which brings "254 more massless helicity states" (`newton-quantum-correction` o2). Grouping is judgment.
- **R6 against R11.** Breaking Lorentz invariance buys ultraviolet behaviour in projectable Hořava–Lifshitz gravity (`two-loop-divergence` o2) but costs an extra scalar (`gr-limit` o4), a free β (`gw-speed` o3) and violation fed into matter (`lorentz-violation-photons`). Judgment.
- **R9 against R4, for a general hole.** For four-dimensional Schwarzschild or Kerr, ¼ is parameter-free only where nothing is counted, and counted only with a hand-set coefficient (`bh-entropy` o1, o2); string theory's parameter-free counts are for supersymmetric or near-extremal holes. Sourced.

## Routes tried

**R2, the low-energy limit**
- String theory, supergravity: a graviton about flat space, perturbatively (`graviton-mass` o1; `graviton-spin2` o3).
- Loop quantum gravity, causal sets, causal dynamical triangulations: a sum over geometries; classical dominance unshown (`gr-limit` o2).
- Asymptotic safety: truncated flows, Ward identities unsolved (`graviton-mass` o1, o2).
- Hořava–Lifshitz: γ = β = 1 by parameter choice (`gr-limit` o3).
- `zero-action-gravity`: matter loops induce the action; classical dominance "assumed, not computed"; the Standard Model alone has a tachyon below the cutoff (attacks 2, 4).
- `frg-newton-41`, `ww-asymptotic-safety`, `cdt-newton-binding`: assume the limit. Attacks: sum not done; test held by construction; window not shown.

**R5, the extra modes**
- String theory: dilaton and moduli, "no theory for that mass" (`equivalence-principle` o3).
- Hořava–Lifshitz, supergravity, asymptotic safety: modes with free mass or range (`inverse-square-short-range` o2).
- Loop quantum gravity, causal sets, causal dynamical triangulations: new physics at the Planck length, expected, not shown (`inverse-square-short-range` o3).
- `zero-action-gravity`: needs 67 to 110 hidden light scalars or ξ < −2.06 (its prediction 1); masses neglected.
- `log-neutral-spectrum`: a content rule from the entropy logarithm; broken (attack 1).

**R7, the black hole in the theory's variables**
- Loop quantum gravity, causal sets: states counted, coefficient by hand (`bh-entropy` o1).
- Hořava–Lifshitz, supergravity: ¼ without a count (`bh-entropy` o2).
- Asymptotic safety: improved metrics, scale identified by hand (`kerr-ringdown` o2).
- Causal dynamical triangulations: no invariant definition (`bh-entropy` o3). String theory: parameter-free counts, for supersymmetric and near-extremal holes only (`bh-entropy`).
- `one-length`: one causal-set length for entropy and Λ; its factor 1/160 contradicts its own uncertainty relation (attack 3).
- `rotating-ringdown-estimate`: a Newman–Janis metric; no tensor equation (attacks 2, 3).

## Openings

All judgment. "Past": the stopping point it would get past. "First": a first calculation.

1. **Can Lorentz invariance be an output?** Targets R6, hence R2. Past `lorentz-violation-photons` o2 and its third lead. First: whether the one-loop speed difference between two species flows to zero.
2. **Can matter and the helicity-2 mode be excitations of one variable, with no coupling put in?** Targets R10, R1. Past `equivalence-principle` o2, `graviton-spin2` o2, `gw-speed` o2. Done about flat space only (string theory). First: the soft factor for two different matter excitations.
3. **Which one quantity decides whether a classical four-dimensional space-time dominates?** Targets R2. Past `gr-limit` o2 and its first lead. First: not the volume profile or its fluctuations, already measured in causal dynamical triangulations (`gr-limit`), but a finite-size scaling test telling classical dominance from a look-alike profile, beyond the volume mode.
4. **Can a black hole be defined by an observable computed in the sum, with no background?** Targets R7. Past `bh-entropy` o3 and its horizon-finder lead. First: log N(A) for a non-rotating hole, with G its own low-energy value.
5. **Can one microscopic calculation give both the temperature and what a distant detector receives?** Targets R9. Past `hawking-temperature` o2 and its lead. First: dS/dM from the count, and the lowest scalar partial wave's transmission probability.
6. **At fixed four-volume, what selects Λ's integration constant?** Targets R12, R8. Past `cosmological-constant` o1, o3 and its leads. `zero-action-gravity` fixes √−g; the selection is untried. First: the variance of Λ over a four-volume V.
7. **Can the helicity-2 mode be derived on an expanding positive-Λ ground state?** Targets R3. Past `graviton-mass` o1, `cosmological-constant` o3. Causal dynamical triangulations have a de Sitter-like universe but no graviton (`cdt-newton-binding`). First: the helicity-2 dispersion relation at 10–1000 Hz on that solution.
8. **Can the rule fix the tensor modes' initial state with no inflaton potential?** Targets R4, R3. Past `tensor-modes` o1, o2 and its third lead. `quadratic-gravity-fakeon` takes the potential from its own R² term, assuming it drives inflation. First: the tensor two-point function beyond the horizon.

## Dead ends

- **A particle-content rule from the entropy logarithm.** The constant is 0, 1 or 3 by ensemble (`log-neutral-spectrum`, attack 1).
- **Induced gravity with the minimally coupled Standard Model alone.** Tachyon below the cutoff (`zero-action-gravity`, attacks 2, 4).
- **Renormalisation-group improvement of the potential**: wrong sign (`newton-quantum-correction` o3).
- **Ringdown from a Newman–Janis or improved metric.** Background put in (`kerr-ringdown` o2); one tone is degenerate with Kerr (`rotating-ringdown-estimate`, attacks 2, 3).
- **The derivative expansion for the two-loop logarithm**: −43/42 of the required value (`frg-two-loop-log`, attack 1).
- **Birefringence to separate approaches.** Loop quantum gravity fixes no coefficient (`birefringence-separator`, attack 1).
- **Discreteness alone as an ultraviolet cure**: "not synonymous with an ultraviolet cutoff" (`two-loop-divergence` o3).
- **The regulator term as a split-symmetry test.** It vanishes by construction (`ww-asymptotic-safety`, attack jaearl-2).

## Sources
- `synthesis/requirements.md` as on `main`, commit 7b50667.
- The 18 files `synthesis/<test-id>.md` as on `main`, commit dc203dd: "What the failures share", "What a new theory would need" and "Leads".
- The 21 proposals added since dc203dd, checked against the openings by their opening paragraphs only (`main`, 3ded073); `quadratic-gravity-fakeon` also its assumption 2.
- `proposals/README.md` and, for each of the nine proposals, "The idea" in `proposal.md` and the opening and outcome of each file in `attacks/`, as on `main`, commit dc203dd. For `zero-action-gravity` also "The framework", "What it predicts" and "What would kill it".
