# zero-action-gravity x hawking-temperature

- verdict: partial
- framework: zero-action-gravity, revision 4

## Basis
`development/hawking-temperature.md` (task 3129) derives, for a Schwarzschild hole much larger than ℓ and with rule 2's cutoff in place, the flux of each outgoing partial wave: κ²/(48π), the two-dimensional blackbody value at T = κ/2π (Step 3, by the anomaly method). The cutoff adds only local terms to the matter effective action (Step 1), and local terms carry no flux on a static metric (Step 2). Corrections are stated: through the metric, of relative order (l_P/r_s)² (Step 4, an estimate), and a remainder beyond the local expansion, not computed. A derivation in a special case scores **partial** under `project/framework-cell.md`. Its conditions:

- The effective action is defined with the Euclidean heat kernel (the file's assumption 1, marked assumed; rule 2 does not say so). On the Lorentzian section the local expansion is not available and the question is the trans-Planckian problem, undecided.
- The flux is derived; the thermal spectrum is not. T is read from the blackbody form of the flux.
- Partial waves with L ≳ r_s/ℓ are not covered, and the reduction to two dimensions is assumed to commute with the cutoff.
- The background is prescribed, not obtained (rule 3).

## What the test asks
`constraints/hawking-temperature.md`: compute emission from a large, slowly evolving black hole without assuming the semiclassical answer. Pass: T = ħκ/(2πck_B) at leading order, with greybody factors and a stated size of corrections. A different leading temperature, or no radiation, fails "unless a reason is given why the trans-Planckian step fails".

## Calculation
Re-run of the file's headline numbers.

```check
from math import pi, sqrt
kappa = 0.25                                   # Schwarzschild, M = 1 (G = 1): f' / 2 at r = 2
flux = (2 * kappa) ** 2 / (192 * pi)           # (f'^2 + f'' f)/(192 pi) at the horizon, f = 0
assert abs(flux - kappa ** 2 / (48 * pi)) < 1e-15
T = sqrt(12 * flux / pi)                       # blackbody beam: flux = (pi/12) T^2
assert abs(T - kappa / (2 * pi)) < 1e-15 and abs(T - 1 / (8 * pi)) < 1e-15
lP, rs = 1.616255e-35, 2 * 1476.625 * 65       # m; 65 solar masses
assert 2e-80 < 3.21 * (lP / rs) ** 2 < 3e-80   # metric correction, development/kerr.md coefficient
assert 9e39 < rs / (1.2404 * lP) < 1e40        # partial waves beyond the local expansion
sm = 4 + 2 * 48 + 2 * 12                       # helicity states, Standard Model + 3 nu_R
assert sm == 124 and sm + 70 == 194 and 70 > 2 # hidden scalars against the photon's two states
```

For a hole too cold to emit massive particles, 70 massless hidden scalars would dominate the flux over the photon and graviton: a factor 140 for cold holes and about 11 for holes finishing today, in the light mass range only (`development/evaporation-rate.md`).

## Does it get past the published stopping point
No. `synthesis/hawking-temperature.md` finds the published calculations are of radiation on a prescribed background, with the dynamics that selects the background left outside. This is the same, with one addition: the cutoff is in place and shown harmless under the Euclidean reading. The entry's trans-Planckian question is answered only under that reading.

## What would change the verdict
- **Up to reproduces:** the spectrum derived with the cutoff (Bogoliubov coefficients, or rule 2 stated and applied on the Lorentzian section); the background from the induced equations; greybody factors for the full content.
- **Down to in-tension:** a Lorentzian form of rule 2 that removes or alters the leading flux for large holes, with no reason given.
- **Down to not-addressed:** the Euclidean reading shown to be inconsistent with rule 2 as the proposal states it.

## Sources
- `proposals/zero-action-gravity/development/hawking-temperature.md` (assumptions 1–4, Steps 1–4, "Not done"), `development/kerr.md` (Result 1), `development/evaporation-rate.md` (Results 1–3), `proposal.md` (revision 4)
- `constraints/hawking-temperature.md`, `synthesis/hawking-temperature.md` (as quoted in the previous version of this cell), `project/framework-cell.md`
- No paper opened for this revision; the development file cites Robinson & Wilczek 2005 and Vassilevich 2003 as opened. Disclosure: I wrote the proposal and reviewed the development file (reviews 744 and 764).
- Coordinator's ruling on the held question (5 December 2026): partial. The cell's previous route to partial was the flux derived with the cutoff in place and corrections stated; that is met, with the Euclidean reading named as an assumption, as `bh-entropy` is partial with the metric's share assumed.
