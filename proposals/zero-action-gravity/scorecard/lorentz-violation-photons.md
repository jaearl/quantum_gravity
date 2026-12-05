# zero-action-gravity x lorentz-violation-photons

- verdict: consistent
- framework: zero-action-gravity, revision 4

## Basis
`proposals/zero-action-gravity/proposal.md` lists this test among those that follow from inputs: "`gw-speed`, `equivalence-principle`, `lorentz-violation-photons`: inputs (assumption 5)", with assumption 5: "All matter sits on one metric: Lorentz invariance and universal coupling are inputs". The inputs, from the file:

- Rule 1 assumes "a covariant cutoff ℓ"; rule 2 cuts each loop off "in proper time at s ≥ ℓ²", which is a covariant prescription.
- Assumption 2: "The cutoff stands for some Lorentz-invariant structure at ℓ, not given."
- Kill condition 4: "No Lorentz-invariant structure reproducing the cutoff."

If Lorentz invariance is exact, the photon has no energy-dependent speed, which is the entry's pass. But the photon's dispersion relation is derived nowhere in the repository, and the invariance is assumed, not shown. None of the attacks (`attacks/codinhood-1.md` to `-7.md`) tests it or reports a conflict. Not derived, ingredients present, nothing conflicting: **consistent**.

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

1. **Nobody derives the photon's dispersion relation from the full dynamics.** Not past. The photon here is a Maxwell field, not a scalar stand-in, and its self-energy from metric loops is a defined calculation in the 1/N expansion; it has not been done.
2. **Where no effect is claimed, Lorentz invariance is an input, not an output.** This is exactly the framework's position.
3. **Where an effect is claimed, its scale or sign is free.** No effect is claimed. If one arose, its scale would be fixed by the content (the numbers above), which is more than the cells in point 3 offer.

The synthesis also notes that Lorentz violation in gravity feeds into matter at low energy, so other experiments bind first. That applies with force here: every gravitational coupling is induced by matter loops cut off at ℓ, so a frame-dependent cutoff would appear directly in matter's own dimension-4 terms (my judgment; no file treats it).

## What would change the verdict
- **Up to partial:** the photon self-energy from metric loops with the induced propagator, shown to depend on Q² only at leading order in 1/N.
- **Up to reproduces:** a Lorentz-invariant structure reproducing the cutoff, with the dispersion relation derived from it.
- **Down to in-tension:** a proof that any realisation of the proper-time cutoff as a physical structure selects a frame; the n = 1 limit would then exclude a term at 1/ℓ with order-one coefficient.

## Sources
- `proposals/zero-action-gravity/proposal.md` (revision 4)
- `proposals/zero-action-gravity/attacks/codinhood-1.md` to `codinhood-7.md` (1–4: headers only; 5–7 in full)
- `constraints/lorentz-violation-photons.md` (Statement and test sections), `synthesis/lorentz-violation-photons.md` (shared failures and requirements), `project/framework-cell.md`
- No paper opened. Disclosure: I wrote the seven attacks.
