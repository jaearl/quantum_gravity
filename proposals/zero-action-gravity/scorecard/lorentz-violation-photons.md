# zero-action-gravity x lorentz-violation-photons

- verdict: partial
- framework: zero-action-gravity, revision 5

## Basis
`proposals/zero-action-gravity/proposal.md` says of this test: "the proper-time cut keeps the photon's dispersion Lorentz invariant; the metric's loop is argued (`photon-dispersion.md`, Results 1–3)", under assumption 5: "All matter sits on one metric: Lorentz invariance and universal coupling are inputs". The inputs, from the file:

- Rule 1 assumes "a covariant cutoff ℓ"; rule 2 cuts each loop off "in proper time at s ≥ ℓ²", which is a covariant prescription.
- Assumption 2: "The cutoff stands for some Lorentz-invariant structure at ℓ, not given."
- Kill condition 4: "No Lorentz-invariant structure reproducing the cutoff, or none that meets obligation (a)."

`development/photon-dispersion.md` (task 3182) derives the photon's self-energy from charged-matter loops cut in proper time at s ≥ ℓ²: Π(Q²), transverse and a function of Q² alone (Steps 1–3), positive on the Euclidean axis (Step 4). A real photon has Q² = 0 at every energy, so it moves at c: no delay at any order in E/E_QG (Step 5). For one induced-graviton loop, transversality is derived; dependence on Q² alone holds only if the metric loop is cut off covariantly, which is assumption 2, not rule 2 (Step 6). A derivation in a special case, with the metric part assumed, scores **partial** under `project/framework-cell.md`, as for `bh-entropy` and `hawking-temperature` (ruling: the file's review note 1). Kill condition 4 is untouched.

## What the test asks
`constraints/lorentz-violation-photons.md`: derive the photon dispersion relation at 0.2–7 TeV and the delay law over cosmological distances. Pass: no energy-dependent speed, or E_QG,n above the limits (n = 1: 8.2 and 9.0 Planck energies; n = 2: 5.7 × 10⁻⁸).

## Calculation
What a violation at the framework's own scale would face, if the cutoff turned out to pick a frame (my estimate; E_QG is set equal to 1/ℓ with coefficient one).

```check
from math import pi, sqrt
E_l = sqrt(12 * pi / 58)                 # 1/l in Planck energies; SM + 3 nu + 70 scalars, g = 16
assert abs(E_l - 0.806) < 1e-3
assert 8.2 / E_l > 10 and E_l > 5.7e-8   # n = 1 excluded by a factor ten; n = 2 allowed
E_l2 = sqrt(12 * pi / 108)               # last row of the proposal's table
assert abs(E_l2 - 0.591) < 1e-3 and 8.2 / E_l2 > 13
```

More species lower 1/ℓ, so the content the framework needs makes a linear violation harder to hide, not easier.

## Does it get past the published stopping point
`synthesis/lorentz-violation-photons.md`:

1. **Nobody derives the photon's dispersion relation from the full dynamics.** Partly past: the matter loops are done with the framework's cutoff; the metric loop's invariance rests on assumption 2 and its coefficient is not computed.
2. **Where no effect is claimed, Lorentz invariance is an input, not an output.** This is exactly the framework's position.
3. **Where an effect is claimed, its scale or sign is free.** No effect is claimed; one would have its scale fixed by the content.

A frame-dependent cutoff would appear directly in matter's own dimension-4 terms, where other experiments bind first (my judgment).

## What would change the verdict
- **Down to consistent:** the metric loop shown to need a cut that is not O(4)-invariant.
- **Up to reproduces:** a Lorentz-invariant structure reproducing the cutoff, with the dispersion relation derived from it.
- **Down to in-tension:** a proof that any realisation of the proper-time cutoff as a physical structure selects a frame; the n = 1 limit would then exclude a term at 1/ℓ with order-one coefficient.

## Sources
- `proposals/zero-action-gravity/proposal.md` (revision 5), `development/photon-dispersion.md` (Result, Steps 1–6, review note 1)
- `proposals/zero-action-gravity/attacks/codinhood-1.md` to `codinhood-7.md` (1–4: headers only; 5–7 in full)
- `constraints/lorentz-violation-photons.md` (Statement and test sections), `synthesis/lorentz-violation-photons.md` (shared failures and requirements), `project/framework-cell.md`
- No paper opened. Disclosure: I wrote the seven attacks.
