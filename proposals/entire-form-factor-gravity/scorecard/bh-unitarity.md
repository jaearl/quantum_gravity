# entire-form-factor-gravity x bh-unitarity

- verdict: not-addressed
- framework: entire-form-factor-gravity, revision 2

## Basis
The repository has no calculation of the radiation's entropy for this framework, no black-hole states (requirements row 7, "not met") and no statement of which assumption of the firewall argument is given up. The proposal's unitarity statements are perturbative and about flat space, and its kill condition 2 ("The continuation from Euclidean momenta failing to give unitary amplitudes in gravity") is open. **Not addressed.**

## What the test asks
`constraints/bh-unitarity.md`: derive S_R(t) returning to zero, with a mechanism, for a hole that evaporates fully, or a definite mixed final state; "Fail: assumes unitarity or information loss and calls it a result".

## What the framework would have to compute
One thing in the repository bears on the endpoint, and it is a lead, not a result. In the linear solution a horizon exists only for m above 0.73 M_Pl²/M (proposal, revision 2). Read naively, a hole that radiates down to that mass loses its horizon and leaves a horizonless object, from which nothing prevents the remaining information coming out. For M = 0.047 eV the threshold is 4.1 × 10²¹ kg, about a twentieth of the Moon's mass, where general relativity's temperature is 30 K. So, **in the linear solution and with M near its floor, no hole reaches the Planck regime**: the endpoint question moves from the Planck mass to an object of lunar-fraction mass at 30 K.

What is missing, in the survey's order: the non-linear solution near the threshold; the Page time against the time the horizon is lost (the threshold is reached long after the Page time for any hole that starts much heavier, so the lead does not by itself give the turn-over); back-reaction; and which assumption of the firewall argument fails.

```check
from math import pi
hbar, c, G, kB = 1.054571817e-34, 2.99792458e8, 6.67430e-11, 1.380649e-23
m = 4.1e21
assert abs(hbar * c ** 3 / (8 * pi * G * m * kB) / 30 - 1) < 0.02
assert m / 7.35e22 < 0.06                      # a twentieth of the Moon's mass
```

## Does it get past the published stopping point
No. `synthesis/bh-unitarity.md` asks to "state the endpoint: complete evaporation, a transition or a remnant, with a value", and its point 3 of "What the failures share" is that the endpoint is not fixed. The lead above names a candidate (a transition at 0.73 M_Pl²/M) from the linear solution only.

## What would change the verdict
- **To partial:** the entropy of the radiation through the loss of the horizon, in a model of the framework's static solution with slowly decreasing mass.
- **To in-tension:** the non-linear solution keeping a horizon at all masses, with the semiclassical curve unchanged and no mechanism named.
- **Pending attacks (tasks 3466, 3473, 3475):** 3466 bears on perturbative unitarity (kill conditions 1 and 2), which this cell quotes as open; the verdict does not depend on it.

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2) and its requirements table; `constraints/bh-unitarity.md`; `synthesis/bh-unitarity.md`; `project/framework-cell.md`.
- No paper opened for this cell.
- Disclosure: I wrote the proposal. The project checker was not run. Committed by the coordinator from submission 1024 with the peer review's remarks applied (the from-memory lifetime dropped, the bold claim restricted to the linear solution).
