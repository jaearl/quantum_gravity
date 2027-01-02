# zero-action-gravity x hawking-temperature

- verdict: partial
- framework: zero-action-gravity, revision 6
- revised: task 5239, after `development/hawking-spectrum.md` (task 3775). Verdict unchanged.

## Basis
`development/hawking-temperature.md` (task 3129) derives, for a Schwarzschild hole much larger than ℓ with rule 2's cutoff in place, the flux of each outgoing partial wave: κ²/(48π), the blackbody value at T = κ/2π (Step 3). The cutoff adds only local terms to the action, which carry no flux on a static metric (Steps 1, 2). Corrections: relative order (l_P/r_s)² through the metric (Step 4, an estimate), and a remainder not computed. A derivation in a special case scores **partial**. Its conditions:

- The effective action is defined with the Euclidean heat kernel (the file's assumption 1, marked assumed; rule 2 does not say so). On the Lorentzian section the local expansion is not available and the question is the trans-Planckian problem, undecided.
- The thermal spectrum is derived for the state defined on the Euclidean section (`development/hawking-spectrum.md`, Results 1 and 2): thermal at κ/2π, with the uncut spectral density up to order e^{−R²/ℓ²} at distance R from the horizon, for a scalar in the Rindler approximation. It fails within a few ℓ of the horizon (Result 4). That collapse produces this state is assumed (Result 5).
- Partial waves with L ≳ r_s/ℓ are not covered, and the reduction to two dimensions is assumed to commute with the cutoff.
- The background is prescribed, not obtained (rule 3).

## What the test asks
`constraints/hawking-temperature.md`: compute emission from a large, slowly evolving black hole without assuming the semiclassical answer. Pass: T = ħκ/(2πck_B) at leading order, with greybody factors and a stated size of corrections. A different leading temperature, or no radiation, fails "unless a reason is given why the trans-Planckian step fails".

## Calculation
The flux file's headline numbers, and two from the spectrum file by another route: the removed fraction ε from the kept part of the spectral integral (the file integrates the removed tail), and the power ratio.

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
from math import cos, cosh, exp, sinh
from scipy.integrate import quad
def eps(mu, X):                                # int_0^X e^-x K_{i mu} dx = int_0^inf cos(mu u) (1 - e^{-X(1 + cosh u)})/(1 + cosh u) du
    k = quad(lambda u: cos(mu * u) * (1 - exp(-X * (1 + cosh(u)))) / (1 + cosh(u)), 0, 40, limit=400, epsabs=1e-13)[0]
    return 1 - k * sinh(pi * mu) / (pi * mu)
assert abs(eps(1, 2) / 0.0216 - 1) < 5e-3 and abs(eps(1, 8) / 8.3e-8 - 1) < 5e-3     # R = 2 l and 4 l, omega = kappa
hot = 4 * 0.267 + 12 * 0.147 + 84 * 0.142 + 24 * 0.060 + 2 * 0.007                   # published power per state
assert abs(1 + 70 * 0.267 / hot - 2.15) < 5e-3
```

With 70 massless hidden scalars the power rises 140-fold for holes too cold to emit massive particles (`development/evaporation-rate.md`) and 2.15-fold for holes hotter than every mass (`development/hawking-spectrum.md`, Result 6). Both use published emission coefficients (quoted).

## Does it get past the published stopping point
No. `synthesis/hawking-temperature.md`: published calculations are of radiation on a prescribed background. So is this one; it adds a cutoff shown harmless under the Euclidean reading only.

## What would change the verdict
- **Up to reproduces:** rule 2 stated on the Lorentzian section and the outgoing state of a collapse computed with it (Bogoliubov coefficients), which would replace the assumed Euclidean state; and the background from the induced equations.
- **Down to in-tension:** a Lorentzian form of rule 2 that removes or alters the leading flux for large holes, with no reason given.
- **Down to not-addressed:** the Euclidean reading shown to be inconsistent with rule 2 as the proposal states it.

## Sources
- `proposals/zero-action-gravity/development/hawking-temperature.md` (assumptions 1–4, Steps 1–4, "Not done"), `development/kerr.md` (Result 1), `development/evaporation-rate.md` (Results 1–3), `development/hawking-spectrum.md` (Results 1–6, Steps 1–5), `proposal.md` (revision 6)
- `constraints/hawking-temperature.md`, `synthesis/hawking-temperature.md` (as quoted in the previous version of this cell), `project/framework-cell.md`
- No paper opened for this revision; the development files cite Robinson & Wilczek 2005, Vassilevich 2003 and Carr et al. 2010 as opened. Disclosure: codinhood wrote the previous version, the proposal and `evaporation-rate.md`, and reviewed `hawking-temperature.md` (reviews 744 and 764); jaearl wrote `hawking-spectrum.md` and this revision.
- Coordinator's ruling on the held question (5 December 2026): partial. The cell's previous route to partial was the flux derived with the cutoff in place and corrections stated; that is met, with the Euclidean reading named as an assumption, as `bh-entropy` is partial with the metric's share assumed.
