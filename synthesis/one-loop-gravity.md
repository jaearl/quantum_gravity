# Where the approaches stop: one-loop gravity, with and without matter

- test: one-loop-gravity
- approaches read: 7

## Where each approach stops
- **String theory** (partial): one-loop amplitudes are finite, but in "supersymmetric theories in ten flat dimensions"; "I found no explicit check in a vacuum with the observed matter".
- **Loop quantum gravity** (consistent): the claimed finiteness is "of an operator, not of graviton amplitudes"; "I found no calculation recovering general relativity's one-loop logarithms".
- **Asymptotic safety** (partial): a fixed point survives the counterterm-type interactions, but these are "fixed points of truncated, Euclidean flows, not finite amplitudes with external matter".
- **Causal dynamical triangulations** (not-addressed): "the observables are geometric" and neither of the entry's tests "has been tried".
- **Causal sets** (not-addressed): "no published one-loop calculation of gravity"; scalars live on a fixed background set and their back-reaction is not computed.
- **Hořava–Lifshitz** (partial): pure projectable gravity is renormalisable, which "does not count"; with a scalar, loops give "evidence that higher order time derivatives may be generated", and "I found no calculation of general relativity's one-loop non-analytic terms".
- **Supergravity** (partial): pure theories pass, but "matter multiplets fail at one loop", and "no source fits realistic matter into N ≥ 5 multiplets".

The non-commutative geometry cell was not on `main` when this was written. For the two `not-addressed` approaches nobody has done the work; their cells show no amplitude-like matter observable to compute (my reading).

## What the failures share
1. **Nobody computes an amplitude with external matter of the observed kind.** What is shown finite is something else: an operator (loop quantum gravity), a truncated Euclidean flow (asymptotic safety), amplitudes whose matter sits in the gravity multiplet (string theory, supergravity), geometric observables (causal dynamical triangulations). Sourced per cell; the grouping is my judgment.
2. **The passing cases are not our matter content.** String theory and supergravity pass only with supersymmetric content; Hořava–Lifshitz passes for pure gravity only. Sourced.
3. **The low-energy logarithms are inferred, not derived.** Loop quantum gravity, causal dynamical triangulations and asymptotic safety make them conditional on `gr-limit`; Hořava–Lifshitz and causal sets have no calculation; in string theory "the pure-gravity logarithms are not isolated". Sourced.

## What is particular
- **Supergravity:** the only approach where the entry's test was computed and failed (four-matter amplitudes).
- **Hořava–Lifshitz:** the scalar graviton couples strongly to matter; curing the induced Lorentz violation needs extra terms or fine tuning.
- **Asymptotic safety:** whether a Euclidean fixed point gives finite observables is disputed.

## What a new theory would need
- Must give the one-loop amplitude for external matter exchanging gravitons and show it finite, or derive the coefficient that replaces (203/80)R² from finitely many inputs.
- Must state the matter content for which this holds and show the observed content is within it, without assuming all matter lies in the gravity multiplet.
- Must derive, not infer from a general-relativity limit, the non-analytic one-loop terms for its own light matter.
- If Lorentz invariance is broken: must show matter loops generate no terms outside its action.

## Leads
- In asymptotic safety, does the fixed point with counterterm-type interactions fix the R² coefficient of gravity with a scalar as the flow reaches k = 0?
- In string theory, does a one-loop amplitude with external non-supersymmetric matter in a four-dimensional vacuum exist, with general relativity's threshold for that matter?
- On a causal triangulation, which invariant two-point observable of a scalar would show a one-loop logarithm?

## Sources
- `constraints/one-loop-gravity.md`; `survey/by-test.md`, one-loop gravity section.
- `survey/string-theory/one-loop-gravity.md`, `survey/loop-quantum-gravity/one-loop-gravity.md`, `survey/asymptotic-safety/one-loop-gravity.md`, `survey/causal-dynamical-triangulations/one-loop-gravity.md`, `survey/causal-sets/one-loop-gravity.md`, `survey/horava-lifshitz/one-loop-gravity.md`, `survey/supergravity/one-loop-gravity.md` (all read on `main`, 2 December 2026).
- No papers opened beyond the cells.
