# entire-form-factor-gravity x gr-limit

- verdict: partial
- framework: entire-form-factor-gravity, revision 2

## Basis
`proposals/entire-form-factor-gravity/proposal.md` (revision 2, rule 2) fixes the quadratic action as Einstein's with □ → a(□)□, the same a in the spin-2 and spin-0 parts, and derives the static field of a point mass with Φ = Ψ ("The static potential"). From that the Newtonian limit and γ follow at every distance, with numbers (below). The note `proposals/form-factor-observable-content/proposal.md` (T1) quotes a published result that tree-level graviton amplitudes are Einstein's for any form factor. It is **partial**: derived at linear order about flat space only, the case the test calls "not enough" for a pass; β and the orbital decay are not derived; G and minimal coupling are inputs.

## What the test asks
`constraints/gr-limit.md`: "Take its low-energy limit, say how the limit is defined, and derive" the Newtonian limit, γ − 1 = (2.1 ± 2.3) × 10⁻⁵, β − 1 = (−4.1 ± 7.8) × 10⁻⁵, the orbital decay 0.999963 ± 0.000063, and the cells for waves, coupling and black holes. "Partial: the equations' form is found but G, the matter coupling or the vacuum is put in by hand."

## Calculation
The limit: k² ≪ M², where a → 1 + O((k²/M²)⁸) for γ = 3 (rule 3 of the proposal).

- **Newtonian limit.** Φ = −(Gm/r) f(Mr), f → 1; see `scorecard/inverse-square-short-range.md`.
- **γ.** Φ = Ψ for every r because a is the same in both parts of the propagator, so γ(r) = 1 exactly at linear order. The Cassini measurement used rays passing the Sun at 1.6 solar radii or more; with M > 0.047 eV, Mr > 2.6 × 10¹⁴ there, and f − 1 is beyond any digit the check block can show. γ − 1 = 0 is inside (2.1 ± 2.3) × 10⁻⁵.
- **β.** Needs the second-order field of a source. **Not derived.** The tree-level graviton amplitudes being Einstein's (T1 of the note) covers the vacuum self-interaction, not the coupling of the second-order field to matter.
- **Orbital decay.** Quadrupole radiation from the framework's rules: **not derived.** At the Hulse–Taylor wavelength, 4 × 10¹² m, k²/M² is below 10⁻³⁴, and its eighth power is the size of the correction to the propagator.

```check
hbarc = 1.973269804e-7                        # eV m
Rsun = 6.957e8
x = 1.6 * Rsun * 0.047 / hbarc                # M r at the Cassini impact parameter, M at its floor
assert abs(x / 2.6e14 - 1) < 0.03
import math
lam = 2.998e8 * 7.75 * 3600 / 2              # m: wavelength at twice the orbital frequency of a 7.75 h binary
assert abs(lam / 4e12 - 1) < 0.05
k = 2 * math.pi / lam * hbarc                 # eV
assert (k / 0.047) ** 2 < 1e-34
assert abs(0.0 - 2.1e-5) < 2.3e-5             # gamma - 1 = 0 against Cassini
```

## What would change the verdict
- **To reproduces:** β from the second-order solution; the quadrupole formula; G and the coupling derived (the test's own condition, which closes "reproduces" while they are inputs).
- **To in-tension:** a long-range term from the dressed propagator (pending attacks on `entire-form-factor-gravity` and `form-factor-matter-loops`), or from the de Sitter background (pending note `form-factor-de-sitter`).

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2); `proposals/form-factor-observable-content/proposal.md`; `constraints/gr-limit.md`; `project/framework-cell.md`.
1. Bertotti, Iess & Tortora 2003 (Cassini). **Not opened**; the impact parameter of 1.6 solar radii is from memory, and the argument needs only that it exceeds a solar radius.
