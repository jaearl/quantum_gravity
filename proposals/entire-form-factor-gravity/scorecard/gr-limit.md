# entire-form-factor-gravity x gr-limit

- verdict: partial
- framework: entire-form-factor-gravity, revision 2

## Basis
`proposals/entire-form-factor-gravity/proposal.md` (revision 2, rule 2) fixes the quadratic action as Einstein's with □ → a(□)□, the same a in the spin-2 and spin-0 parts, and computes the static field of a point mass with Φ = Ψ ("The static potential"). From that the Newtonian limit and γ follow at every distance, with numbers (below). It is **partial** by the test's own definition: the equations' form is found at linear order about flat space, while G and minimal coupling are inputs, and β and the orbital decay are not derived.

## What the test asks
`constraints/gr-limit.md`: take the low-energy limit, say how it is defined, and derive the Newtonian limit, γ − 1 = (2.1 ± 2.3) × 10⁻⁵, β − 1 = (−4.1 ± 7.8) × 10⁻⁵ and the orbital decay 0.999963 ± 0.000063. "Partial: the equations' form is found but G, the matter coupling or the vacuum is put in by hand."

## Calculation
The limit: k² ≪ M², where a → 1 + O((k²/M²)⁸) for γ = 3 (rule 3 of the proposal).

- **Newtonian limit.** Φ = −(Gm/r) f(Mr), f → 1 (the proposal's table; `scorecard/inverse-square-short-range.md` if accepted).
- **γ.** Φ = Ψ for every r because a is the same in both parts of the propagator, so γ = 1 exactly at linear order. A ray grazing the Sun has r of at least one solar radius; with M > 0.047 eV, Mr > 1.6 × 10¹⁴ there, and f − 1 is beyond any digit a check can show. γ − 1 = 0 is inside (2.1 ± 2.3) × 10⁻⁵.
- **β.** Needs the second-order field of a source. **Not derived.** The note `proposals/form-factor-observable-content/proposal.md` (T1) quotes that tree-level graviton amplitudes are Einstein's; that covers the vacuum self-interaction, not the second-order field of matter.
- **Orbital decay.** **Not derived.** At the wavelength of a 7.75-hour binary, 4 × 10¹² m, k²/M² is below 10⁻³⁴, and its eighth power is the size of the correction to the propagator.

```check
hbarc = 1.973269804e-7                        # eV m
Rsun = 6.957e8
x = Rsun * 0.047 / hbarc                      # M r at one solar radius, M at its floor
assert abs(x / 1.6e14 - 1) < 0.04
import math
lam = 2.998e8 * 7.75 * 3600 / 2              # m: wavelength at twice the orbital frequency of a 7.75 h binary
assert abs(lam / 4e12 - 1) < 0.05
k = 2 * math.pi / lam * hbarc                 # eV
assert (k / 0.047) ** 2 < 1e-34
assert abs(0.0 - 2.1e-5) < 2.3e-5             # gamma - 1 = 0 against Cassini
```

## Does it get past the published stopping point
On one of four points (`synthesis/gr-limit.md`, "What the failures share"). Point 3: a weak-field number, γ = 1, is derived and not chosen. Point 4: there is no extra long-range field to remove (no new pole, as the proposal states; pending attacks dispute this at one loop). Not point 1: G and the coupling are inputs. Point 2 does not arise: the metric is the variable.

## What would change the verdict
- **To reproduces:** β from the second-order solution, the quadrupole formula, and G and the coupling derived (the test's condition, which closes "reproduces" while they are inputs).
- **To in-tension:** a long-range term from the dressed propagator (pending attacks, tasks 3466 and 3473).

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2); `proposals/form-factor-observable-content/proposal.md`; `constraints/gr-limit.md`; `synthesis/gr-limit.md`; `project/framework-cell.md`.
- No paper opened. The solar radius and ħc are standard constants.
