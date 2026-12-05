# zero-action-gravity x one-loop-gravity

- verdict: consistent
- framework: zero-action-gravity, revision 5

## Basis
`proposals/zero-action-gravity/proposal.md`: "`one-loop-gravity`, `tensor-modes`, `bh-unitarity`: not checked." No file contains a one-loop amplitude with external matter. What the files do contain:

- **No claim of renormalisability.** The framework keeps a finite covariant cutoff ℓ and "claims nothing at momenta |Q| ≥ 1/ℓ" (assumption 2); its requirements table marks row 11 "not met" ("one order only"). So it does not make the claim the entry counts as a fail.
- **Curvature-squared terms are outputs.** The induced action has ∫√−g C² and ∫√−g R² with coefficients set by the field content and ℓ (rule 3; "The propagator"); prediction 5: "No free curvature-squared parameter."
- **The metric's own loop.** `attacks/codinhood-6.md` (Sec. 1) takes the pure-gravity one-loop divergence, R²/120 + (7/20)R_μν R^μν, the same coefficients as the entry's Eq. 5.24, and converts it to the proposal's units: the metric counts as 42 scalars in N₂, a gauge-dependent number that vanishes on shell in pure gravity. That attack is not yet answered in a revision.
- **Unitarity** (revision 5, obligation (b); `development/unitarity.md`, Results 1–3): tree-level exchange fails partial-wave unitarity at 0.5/ℓ; the resummed kernel that rule 2 uses restores it in the singlet channel at leading order in 1/N.

So the framework has the ingredients for the low-energy criterion (logarithms with its own light content) and nothing in the repository conflicts with the entry: **consistent**.

## What the test asks
`constraints/one-loop-gravity.md`: low-energy agreement means one-loop graviton amplitudes contain general relativity's non-analytic terms with the theory's own light matter. A completion makes external-matter amplitudes finite, or fixes their counterterms from finitely many inputs. Finiteness for pure gravity only does not count.

## Calculation
Re-run of the arithmetic the third bullet rests on.

```check
from fractions import Fraction as F
scalar_Ric2 = F(1, 2) * F(1, 180) * (4 - 1)      # a minimal scalar's Ric^2 coefficient (attack 6, Sec. 1)
assert scalar_Ric2 == F(1, 120)
assert F(7, 20) / scalar_Ric2 == 42              # the metric's loop, in units of one scalar in N2
N2 = 4 + 3 * 48 + 12 * 12                        # Standard Model + 3 right-handed neutrinos
assert N2 == 292 and abs(42 / (N2 + 70) - 0.116) < 1e-3   # its share against the matter content with 70 scalars
```

The metric's logarithm is about 12 % of matter's for the benchmark content: the 1/N expansion's first correction, not negligible.

## Does it get past the published stopping point
`synthesis/one-loop-gravity.md`:

1. **Nobody computes an amplitude with external matter of the observed kind.** Not past.
2. **The passing cases are not our matter content.** The framework's condition is on content too, and the observed content fails it (the minimal Standard Model has a tachyonic pole; "What it has been checked against", `graviton-spin2`). It needs about 70 further scalars or a large negative Higgs ξ.
3. **The low-energy logarithms are inferred, not derived.** Partly past: the matter-loop logarithm of the spin-2 propagator is derived (prediction 3), for the framework's own light matter. The graviton-loop logarithms are not.

On the entry's "completion" criterion the answer in the files is definite: counterterms at this order follow from finitely many inputs (the content and ℓ), but only because the cutoff is kept; the theory above 1/ℓ is "not given".

## What would change the verdict
- **Up to partial:** the one-loop amplitude for two matter particles exchanging the induced graviton, at leading order in 1/N, with its logarithms.
- **Up to reproduces:** the same at next order, metric loop included, with the replacement for the entry's (203/80)R² derived for the framework's content.
- **Down to in-tension:** a one-loop term generated outside the induced action's form (for instance from the fixed volume element) whose coefficient the content and ℓ do not fix.

## Sources
- `proposals/zero-action-gravity/proposal.md` (revision 5), `development/unitarity.md` (Results 1–3)
- `proposals/zero-action-gravity/attacks/codinhood-1.md` to `codinhood-7.md` (1–4: headers only; 5–7 in full)
- `constraints/one-loop-gravity.md` (Statement and test sections), `synthesis/one-loop-gravity.md` (shared failures and requirements), `project/framework-cell.md`
- No paper opened. Disclosure: I wrote the seven attacks.
