# entire-form-factor-gravity x hawking-temperature

- verdict: consistent
- framework: entire-form-factor-gravity, revision 2

## Basis
Nothing in the repository computes emission in this framework. It has the ingredients: a classical metric with a horizon for masses above a threshold (`proposals/entire-form-factor-gravity/proposal.md`, revision 2, "Horizons"; `proposals/form-factor-horizon-entropy/proposal.md`, S3) and local, minimally coupled matter fields on it (rule 1), which is the setting of the semiclassical calculation. The calculation below gives the one number the framework's own solution fixes, the surface gravity of the linear solution, and it tends to Schwarzschild's for large holes. That is not a computation of emission, so the verdict is **consistent**, not partial.

## What the test asks
`constraints/hawking-temperature.md`: "Compute emission from a large, slowly evolving black hole without assuming the semiclassical answer." Pass: "temperature ħκ/2πck_B … at leading order in (Planck mass/M), with greybody factors, and a stated size of corrections." "Corrections: must vanish as M grows".

## Calculation
Linear solution: −g_tt = 1 − (2Gm/r) f(Mr), f as in `scorecard/inverse-square-short-range.md` (same function). With y = M r_H the horizon is at 2GmM = y/f(y), and with T_H = 1/(8πGm):

$$\frac{T}{T_H}=\frac{\kappa}{1/4Gm}=\frac{f(y)-y f'(y)}{f(y)^2}.$$

| y = M r_H | 3 | 5 | 8 | 12 | 20 | 30 | 50 | 80 |
|---|---|---|---|---|---|---|---|---|
| GmM | 1.30 | 2.57 | 3.96 | 6.10 | 10.0 | 15.0 | 25.0 | 40.0 |
| T/T_H | 0.891 | 1.456 | 0.679 | 1.070 | 0.915 | 1.019 | 0.999 | 1.000 |

- A horizon exists only if 2GmM > 1/max[f(y)/y] = 1/0.688 = 1.45 (the proposal's threshold).
- For GmM above 40 the surface gravity is Schwarzschild's to three digits; a solar mass with M = 0.047 eV has GmM = 3.5 × 10⁸. So the correction vanishes as the mass grows, as the test requires of corrections.
- Caveats that keep this from being a derivation: at the horizon the linear solution is outside its validity (|2Φ| = 1), as the horizon note says; −g_tt g_rr = 1 is assumed in using κ = f′/2; the emission itself, greybody factors and the trans-Planckian step are not examined. Below GmM of about 15 the linear solution's κ swings by tens of per cent; whether the non-linear solution does is not known.

```check
import numpy as np
from scipy import integrate, special
gE = 0.5772156649015329
def V(k):
    w = k ** 16
    if w == 0: return 1.0
    return np.exp(-0.5 * (gE + np.log(w) + (special.exp1(w) if w < 600 else 0.0)))
def f(x):
    a = integrate.quad(lambda k: np.sin(k * x) / k * V(k), 0, 3, limit=600)[0]
    return 2 / np.pi * (a + integrate.quad(lambda k: V(k) / k, 3, np.inf, weight='sin', wvar=x)[0])
def fp(x):
    a = integrate.quad(lambda k: np.cos(k * x) * V(k), 0, 3, limit=600)[0]
    return 2 / np.pi * (a + integrate.quad(lambda k: V(k), 3, np.inf, weight='cos', wvar=x)[0])
for y, gm, t in ((3, 1.30, 0.891), (5, 2.57, 1.456), (8, 3.96, 0.679), (12, 6.10, 1.070),
                 (20, 10.0, 0.915), (30, 15.0, 1.019), (50, 25.0, 0.999), (80, 40.0, 1.000)):
    F = f(y)
    assert abs(y / F / 2 - gm) < 0.011 and abs((F - y * fp(y)) / F ** 2 - t) < 1.5e-3
ys = np.linspace(0.02, 3, 150)
assert abs(max(f(y) / y for y in ys) - 0.688) < 2e-3 and abs(1 / 0.688 - 1.45) < 0.005
G, c, hbar, eV, Msun = 6.6743e-11, 2.99792458e8, 1.054571817e-34, 1.602176634e-19, 1.98847e30
assert abs(G * Msun / c ** 2 * 0.047 * eV / (hbar * c) / 3.5e8 - 1) < 0.02     # GmM for a solar mass
```

## What would change the verdict
- **To partial:** the Bogoliubov calculation on the framework's (non-linear) solution, or on Schwarzschild if that is shown to be the exterior solution for F₃ = 0 (stated in a source cited by the pending attack on `form-factor-horizon-entropy`).
- **To in-tension:** a horizonless non-linear solution for large masses, or dressed poles (pending attacks) changing the propagation of the emitted modes.

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2); `proposals/form-factor-horizon-entropy/proposal.md`; `constraints/hawking-temperature.md`; `project/framework-cell.md`.
