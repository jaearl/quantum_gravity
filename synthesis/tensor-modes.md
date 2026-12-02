# Where the approaches stop: the bound on primordial gravitational waves

- test: tensor-modes
- approaches read: 7

## Where each approach stops
- **String theory** (consistent): "I found no derivation that picks one" inflation model; models run from r ≈ 10⁻¹⁰ to 0.13.
- **Loop quantum gravity** (partial): r = 4.3 × 10⁻³ comes from loop quantum cosmology "with an inflaton and potential put in by hand"; "I found no r derived from the full theory".
- **Asymptotic safety** (partial): Starobinsky-like r ≈ 0.004 to 0.01, but "the action is truncated, G, Λ and the R² coupling are fitted to data, and the standard r is then that of the model".
- **Causal dynamical triangulations** (not-addressed): no tensor spectrum; the one scenario tested "takes r as an input", so "the entry's number is not predicted".
- **Causal sets** (not-addressed): "Without a graviton … or an early-universe model that fixes the background, the entry's test cannot be run."
- **Hořava–Lifshitz** (consistent): "r depends on the inflaton potential and couplings, so the theory alone doesn't fix it".
- **Supergravity** (consistent): "one can fit any desirable choice of inflationary parameters n_s and r"; "such freedom is no prediction".

The non-commutative geometry cell was not on `main` when this was written. For the two `not-addressed` approaches nobody has done the work; their cells name missing observables or a missing graviton.

## What the failures share
1. **r is set by a model put in by hand, not by the theory.** String theory, supergravity, Hořava–Lifshitz, loop quantum gravity (potential) and asymptotic safety (fitted R² coupling). Sourced.
2. **Where a number is given, it is the standard inflationary one.** Loop quantum gravity ("the standard inflationary value, since the pivot scale leaves the horizon long after the bounce"), asymptotic safety (Starobinsky's 12/N²), supergravity and string theory (ordinary fluctuations in an effective theory). Sourced per cell; that passing then says nothing about the quantum gravity behind it is my judgment.
3. **No tensor spectrum from the full theory.** Causal dynamical triangulations, causal sets and loop quantum gravity. Sourced.

## What is particular
- **Hořava–Lifshitz:** one paper finds the consistency relation between r and the tensor tilt violated, and another circularly polarised waves; such spectra are "not comparable" with the fitted bound.
- **Asymptotic safety:** the R_{μν}R^{μν} term belongs to the same relevant directions and "could dramatically change the result".
- **Loop quantum gravity:** predictions are tied to the initial state; one deformed-algebra version is excluded by B-mode data.
- **Causal dynamical triangulations:** one dispersion-based scenario is excluded, through the scalar index.

## What a new theory would need
- Must give r at 0.05 Mpc⁻¹, with the scalar amplitude and tilt, without choosing an inflaton potential or fitting the coupling that sets r.
- Must derive the initial state of the tensor modes, not assume it.
- Must exhibit the tensor perturbation on its own early-universe background, not a symmetry-reduced model's.
- Must give a value for a tensor quantity that differs from standard slow roll: the tilt, the polarisation or the spectrum's shape.
- If the shape differs: must redo the B-mode fit, not quote 0.036.

## Leads
- In asymptotic safety, does r stay at 12/N² once R_{μν}R^{μν} is included at the fixed point?
- In Hořava–Lifshitz gravity, what limit on r follows when the B-mode fit drops the consistency relation and allows circular polarisation?
- On a causal set, does the Sorkin–Johnston state give tensor correlations beyond the horizon without inflation, and of what amplitude?

## Sources
- `constraints/tensor-modes.md`; `survey/by-test.md`, tensor-modes section.
- `survey/string-theory/tensor-modes.md`, `survey/loop-quantum-gravity/tensor-modes.md`, `survey/asymptotic-safety/tensor-modes.md`, `survey/causal-dynamical-triangulations/tensor-modes.md`, `survey/causal-sets/tensor-modes.md`, `survey/horava-lifshitz/tensor-modes.md`, `survey/supergravity/tensor-modes.md` (all read on `main`, 2 December 2026).
- No papers opened beyond the cells.
