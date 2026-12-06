# The horizon temperature in entire-form-factor-gravity: the linear solution fixes it only above GmM ≈ 30, and its two published readings disagree on where evaporation ends

- id: form-factor-horizon-temperature
- kind: note
- status: speculative
- task: 826 (bears on requirement 8 and prediction 3 of `entire-form-factor-gravity`)

## The idea
Row 8 of `proposals/entire-form-factor-gravity/requirements.md` is "partly" with the gap "Entropy only: no temperature, flux or first law". This note computes the temperature and the first law on the framework's own static solution, for the form factor of revision 2.

1. In areal coordinates the linear solution has two different functions in g_tt and g_rr. The horizon note and the proposal use the first for both; Modesto, Moffat & Nicolini [1] and Frolov [2] use the second. They agree only where the potential's factor f has stopped oscillating.
2. Where they agree, the surface gravity is Schwarzschild's: to 1% for GmM > 32, to 10⁻³ for GmM > 40. The first law holds with S = A/4G to 1% for GmM > 18.
3. Below that the two readings differ in kind. One cools to zero at 0.73 M_Pl²/M; the other stops at a zero-temperature hole of 10.7 M_Pl²/M, fifteen times heavier. The linear theory cannot say which, so prediction 3 of the proposal is a range.

## Assumptions
1. The proposal's rules, revision 2: potential Φ = −(Gm/r) f(Mr), with f the proposal's function (H of its rule 2, γ = 3), and equal potentials Φ = Ψ.
2. A horizon of the non-linear solution lies where the linear one puts it, to the accuracy with which the two readings agree. **Assumed**; at a horizon 2|Φ| = 1.
3. Temperature is surface gravity over 2π. **Imported** from the semiclassical calculation; the emission is not computed.

## Mathematical structure
**T1, the linear solution in areal coordinates (derived).** From ds² = −(1 + 2Φ)dt² + (1 − 2Φ)(dρ² + ρ²dΩ²) with r = ρ(1 − Φ), to first order in Gm:

$$-g_{tt}=1-\frac{2Gm}{r}\,\mu_L(y),\qquad \frac{1}{g_{rr}}=1-\frac{2Gm}{r}\,\mu_S(y),\qquad \mu_L=f,\quad \mu_S=f-yf',\quad y=Mr.$$

μ_S is the enclosed mass of the smeared source, the function [1] puts in both components ("the additional condition, g₀₀ = −g_rr⁻¹"), and the one in [2]'s apparent-horizon function. μ_L in both is the horizon note's reading. With different functions the zeros of g_tt and of 1/g_rr do not coincide and κ = ½(−g_tt)′(−g_tt g_rr)^(−1/2) is zero or infinite: the linear solution has a regular horizon only up to μ_L − μ_S = y f′.

**T2, each reading taken alone.** For −g_tt = 1/g_rr = 1 − 2Gmμ(y)/r: horizon at 2GmM = y/μ; with T_H = 1/(8πGm),

$$\frac{T}{T_H}=\frac{\mu-y\mu'}{\mu^{2}},\qquad T\,dS_A=\mu(y)\,dm,\quad S_A=\frac{A}{4G}.$$

So the first law with the area entropy fails by the factor μ(y) at the horizon. It holds exactly with S = (2π/G)∫ r dr/μ(Mr), which is A/4G plus a term of relative size below 4 × 10⁻³ beyond y = 22 (S) and 10⁻⁴ (L). Whether Wald's formula for this action gives that term is **not computed**; it would be a test of `form-factor-horizon-entropy`.

**T3, numbers (computed; outermost horizon).**

| GmM | 0.75 | 1.218 | 3 | 8 | 10.75 | 15 | 20 | 30 | 40 |
|---|---|---|---|---|---|---|---|---|---|
| T/T_H, L | 0.143 | 0.811 | 1.246 | 1.086 | 0.992 | 1.019 | 1.000 | 1.000 | 1.000 |
| T/T_H, S | none | 0 | 3.85 | 2.11 | 0.488 | 1.613 | 0.747 | 1.015 | 0.999 |

- |T/T_H − 1| stays below 1% for GmM above 17.9 (L) and 32.1 (S); below 10⁻³ above 25.6 and 40.5.
- |μ − 1| stays below 1% for GmM above 6.6 (L) and 17.9 (S); at y = 60 it is 7 × 10⁻⁶ and 4 × 10⁻⁴.
- L: y/f is monotonic (no zero of f − yf′ on a grid of step 0.05 to y = 120). One horizon for GmM > 0.726; T has a maximum 0.0289 M at GmM = 1.66 and falls to zero linearly in r_H as the mass falls to 0.726 M_Pl²/M.
- S: y/μ_S has seven extrema. No horizon below GmM = 1.218. The outermost branch ends at y = 22.24, GmM = 10.70, where T = 0; on it T never exceeds 0.0071 M.

**T4, the end of evaporation (argued).** A hole losing mass slides down the outermost branch. Near its end T ∝ δy and m − m₀ ∝ δy², so with luminosity ∝ T⁴ the approach takes infinite time, as in the noncommutative-inspired hole, which [1] shows is this theory's solution for the exponential form factor: "cooling down phase towards a zero temperature remnant configuration". End state: 0.726 (L) or 10.70 (S) M_Pl²/M. For M at the proposal's floor, 0.0465 eV: 4.1 × 10²¹ kg or 6.1 × 10²² kg (0.83 lunar masses, r_H = 94 μm), and no hole is ever hotter than 16 K (L) or 3.8 K (S).

```check
import numpy as np
from scipy import integrate, special
gE = 0.5772156649015329
def V(k):
    w = k ** 16
    return 1.0 if w == 0 else np.exp(-0.5 * (gE + np.log(w) + (special.exp1(w) if w < 600 else 0.0)))
def four(g, tail, wt, x):
    a = integrate.quad(lambda k: g(k, x), 0, 3, limit=2000)[0]
    return 2 / np.pi * (a + integrate.quad(tail, 3, np.inf, weight=wt, wvar=x)[0])
f = lambda x: four(lambda k, x: np.sin(k * x) / k * V(k), lambda k: V(k) / k, 'sin', x)
fp = lambda x: four(lambda k, x: np.cos(k * x) * V(k), V, 'cos', x)
fpp = lambda x: four(lambda k, x: -k * np.sin(k * x) * V(k), lambda k: -k * V(k), 'sin', x)
def L(y): a, b = f(y), fp(y); return y / a / 2, (a - y * b) / a ** 2, a - y * b, a
def S(y):
    a, b, c = f(y), fp(y), fpp(y); mu = a - y * b; d = mu + y * y * c
    return y / mu / 2, d / mu ** 2, d, mu
assert abs(f(0.05) / 0.05 - 0.688) < 1e-3 and abs(1 / (2 * 0.6885) - 0.726) < 1e-3
for y, gm, t in ((0.676, 0.75, 0.143), (2.819, 1.218, 0.811), (5.626, 3, 1.246), (16.115, 8, 1.086),
                 (21.566, 10.75, 0.992), (29.990, 15, 1.019), (40.006, 20, 1.000)):
    g, r, d, mu = L(y); assert abs(g / gm - 1) < 2e-3 and abs(r - t) < 3e-3 and d > 0
for y, gm, t in ((5.874, 3, 3.85), (17.524, 8, 2.11), (22.661, 10.75, 0.488), (30.352, 15, 1.613),
                 (39.987, 20, 0.747), (60.016, 30, 1.015), (79.999, 40, 0.999)):
    g, r, d, mu = S(y); assert abs(g / gm - 1) < 2e-3 and abs(r - t) < 6e-3
assert S(3.3)[2] < 0 < S(3.5)[2] and abs(S(3.406)[0] - 1.218) < 2e-3          # global minimum of y/mu_S
assert S(22.0)[2] < 0 < S(22.5)[2] and abs(S(22.244)[0] - 10.70) < 5e-3       # outermost extremum: T = 0
assert all(S(y)[2] > 0 for y in (23, 25, 28, 33, 45))
TM = lambda P, y: P(y)[2] / (4 * np.pi * y * P(y)[3])                         # T/M = (mu - y mu')/(4 pi y mu)
assert abs(TM(L, 3.70) - 0.0289) < 2e-4 and TM(L, 3.70) > max(TM(L, 3.2), TM(L, 4.2)) and abs(L(3.70)[0] - 1.66) < 0.01
assert abs(TM(S, 24.45) - 0.0071) < 1e-4 and TM(S, 24.45) > max(TM(S, 23.9), TM(S, 25.0), TM(S, 30.9))
assert abs(TM(L, 0.1) / TM(L, 0.05) - 2) < 0.01                               # linear in r_H near the L endpoint
assert abs(L(13.2)[3] - 1) > 0.0099 and abs(S(60.0)[3] - 1) < 5e-4 and abs(L(60.0)[3] - 1) < 1e-5
# T1 with a test function: g_rr in areal radius, first order in Gm
from math import erf, exp, pi, sqrt
t = lambda x: erf(x / 2); tp = lambda x: exp(-x * x / 4) / sqrt(pi)
Gm, rho, h = 1e-6, 1.7, 1e-4
Phi = lambda p: -Gm * t(p) / p
ra = lambda p: p * (1 - Phi(p))
grr = (1 - 2 * Phi(rho)) / ((ra(rho + h) - ra(rho - h)) / (2 * h)) ** 2
assert abs((grr - 1) / (2 * Gm * (t(rho) - rho * tp(rho)) / rho) - 1) < 1e-4
# units, M = 0.0465 eV
unit = (1.2209e28) ** 2 / 0.0465 * 1.7827e-36                                 # kg
assert abs(0.726 * unit / 4.1e21 - 1) < 0.02 and abs(10.70 * unit / 6.1e22 - 1) < 0.01 and abs(10.70 * unit / 7.35e22 - 0.83) < 0.01
assert abs(22.24 * 1.97327e-7 / 0.0465 / 94e-6 - 1) < 0.01
assert abs(0.0289 * 0.0465 * 11604.5 - 15.6) < 0.1 and abs(0.0071 * 0.0465 * 11604.5 - 3.8) < 0.1
```

## What it has been checked against
- Large holes: both readings give Schwarzschild's κ; a solar mass at M = 0.0465 eV has GmM = 3.5 × 10⁸.
- The exponential form factor: μ_L = erf(y/2) is the horizon note's solution and μ_S = γ(3/2, y²/4)/Γ(3/2) is [1]'s; T1 relates them.
- Not checked: any non-linear solution; rotation; the scorecard cell `hawking-temperature` (pending) has reading L only.

## Requirements it meets

| # | Status | Where |
|---|---|---|
| 8 | partly, narrowed | T2, T3: surface gravity Schwarzschild's and first law with A/4G to 1% for GmM > 32; undetermined below GmM ≈ 11. Emission not computed |
| 7 | unchanged | no states |

## How it differs from existing approaches
[1] has reading S for the exponential form factor and cites the remnant; [2] has the mass gap. Here: T1, the power-law class of revision 2, where S has many extrema and a far heavier endpoint, and the first-law factor. Not searched: thermodynamics papers on regular black holes beyond [1].

## What it predicts
1. No horizon below 0.73 to 1.22 M_Pl²/M (replaces prediction 3's single number).
2. No evaporation to nothing: holes end at T = 0, at 0.73 or 10.7 M_Pl²/M; none hotter than 0.029 M (L), 0.0071 M on S's outer branch.
3. Hence, if M < 0.4 GeV, no primordial hole is in its final burst today (that needs a horizon at 5 × 10¹¹ kg; mass from memory).

## What would kill it
1. A non-linear static solution whose horizon or κ differs from both readings at GmM > 32.
2. Wald's entropy on that solution not satisfying dm = T dS.
3. Observation of an evaporating hole, with M below the bound in prediction 3.
4. Φ ≠ Ψ in the framework's linear solution.

## Derived, argued, assumed
Derived: T1, T2, T3. Argued: T4. Imported: T = κ/2π. Assumed: 1, 2.

## Sources
1. Modesto, Moffat & Nicolini 2010, arXiv:1010.0680. **Opened** (TeX source): the field equations, the smeared source, m(r), the metric, and the paragraph on thermodynamics.
2. Frolov 2015, arXiv:1505.00492. **Opened** (TeX source): abstract, the apparent-horizon function and the mass-gap paragraph, summary.
3. In this repository: `proposals/entire-form-factor-gravity/proposal.md` (revision 2) and `requirements.md`; `proposals/form-factor-horizon-entropy/proposal.md`.
