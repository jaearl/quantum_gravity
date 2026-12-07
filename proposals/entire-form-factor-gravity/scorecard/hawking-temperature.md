# entire-form-factor-gravity x hawking-temperature

- verdict: consistent
- framework: entire-form-factor-gravity, revision 2

## Basis
The framework's matter is the local Standard Model on the metric (rule 1), so for a hole whose exterior is Schwarzschild the standard derivation applies to its fields: the temperature is κ/2π with κ the surface gravity of the framework's own solution. For holes with GmM ≫ 1 the linear solution differs from Schwarzschild at the horizon by terms that fall with GmM (exponentially for the exponential form factor; for the power-law class of revision 2, as the oscillating tail of f, within 1% beyond Mr = 13.2). Nothing is derived for emission of gravitons with the form factor, for the non-linear solution, or for back-reaction. **Consistent**: general relativity's temperature is inherited for large holes by an argument about the background, with no computation of the emission in the framework. That is not a derivation, so the cell does not claim partial.

## What the test asks
`constraints/hawking-temperature.md`: compute emission from a large, slowly evolving black hole without assuming the semiclassical answer; pass needs ħκ/2πck_B at leading order, greybody factors and a stated size of corrections that vanish as M grows.

## Calculation
- **Size of corrections (estimate).** The metric function at the horizon differs from Schwarzschild's by |f(Mr_H) − 1|. For a solar mass and M = 0.047 eV, Mr_H = 2GmM = 7 × 10⁸; the proposal's quadrature reaches Mr = 20, where the departure is of order 10⁻³, oscillating with a falling envelope. The fall-off at large argument is not computed, so the size at 7 × 10⁸ is not stated.
- **Where it differs from general relativity.** No horizon below 0.73 M_Pl²/M: 4.1 × 10²¹ kg for M = 0.047 eV. Every hole lighter than the threshold is absent; in general relativity those are the holes hotter than 30 K. The hole whose temperature equals the microwave background's is 4.5 × 10²² kg (the constraint entry), eleven times the threshold. So if M is near its floor, primordial holes of asteroid mass would not radiate as Hawking's.

```check
from math import pi
hbar, c, G, kB = 1.054571817e-34, 2.99792458e8, 6.67430e-11, 1.380649e-23
T = lambda m: hbar * c ** 3 / (8 * pi * G * m * kB)
assert abs(T(4.1e21) / 30 - 1) < 0.02 and abs(4.5e22 / 4.1e21 - 11) < 0.1
assert abs(2 * 1476.6 * 0.047 / 1.97327e-7 / 7.0e8 - 1) < 0.01
```

## Does it get past the published stopping point
No. `synthesis/hawking-temperature.md` says published results compute radiation on a prescribed background, leaving the quantum dynamics that selects it outside the calculation; that is this cell's position. The temperature is the semiclassical one on a background the framework supplies; the trans-Planckian step is untouched, although the form factor softens gravity, not matter, at short distance.

## What would change the verdict
- **To partial:** the non-linear solution and the emission rate, gravitons included, with the correction's size as a function of GmM.
- **To in-tension:** evidence of Hawking-type emission from an object lighter than 0.73 M_Pl²/M for the M fixed by another test.
- **Pending attacks (tasks 3466, 3473, 3475):** 3466 (loop-induced poles) could add fields to what a hole emits; 3475 is on the entropy note, cited here only for the horizon threshold, which is the proposal's. The verdict does not depend on either.

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2); `proposals/form-factor-horizon-entropy/proposal.md`; `constraints/hawking-temperature.md`; `synthesis/hawking-temperature.md`; `project/framework-cell.md`.
- Disclosure: I wrote the proposal and the note. The project checker was not run. Committed by the coordinator from submission 1011 with the peer review's three points applied.
