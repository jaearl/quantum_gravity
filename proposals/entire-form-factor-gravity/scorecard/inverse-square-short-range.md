# entire-form-factor-gravity x inverse-square-short-range

- verdict: partial
- framework: entire-form-factor-gravity, revision 2

## Basis
`proposals/entire-form-factor-gravity/proposal.md` (revision 2, "The static potential") derives the potential of a point mass from rule 2: Φ = −(Gm/r) f(Mr), f(x) = (2/π)∫ dk sin(kx) e^{−H(k²)}/k, with a table and a check block, and sets M > 0.047 eV by asking for less than 1% in the potential at 56 μm. The calculation below adds two things: the force between point masses, which departs from Newton's by much more than the potential does, and the field of a plane sheet, which departs by exactly the potential's factor. The experiment's test bodies are planar, so the two give very different bounds on M. It is **partial**, not "reproduces": point masses and tree level only; the potential is not of Yukawa form, so the test's (α, λ) curve does not apply and its instruction for that case, "recompute the torques", is not carried out.

## What the test asks
`constraints/inverse-square-short-range.md`: "Derive the non-relativistic potential between two masses at 10 µm–10 mm. Extract (α, λ) for each light mode." Pass: every point below the curve of Lee et al.; "for |α| = 1, λ < 38.6 µm". "Not comparable directly: power laws, many modes or screening; recompute the torques." The data are fitted by Newton's law from 52 µm to 3.0 mm.

## Calculation
No light mode besides the graviton: the departure is one function, not a sum of Yukawa terms. With x = Mr:

- potential: V/V_N = f(x);
- force between point masses: F/F_N = f(x) − x f′(x), f′(x) = (2/π)∫ dk cos(kx) e^{−H(k²)};
- field of an infinite plane sheet at height z: g/g_N = f(Mz), since z∫_z^∞ dr (f − r f′)/r² = f(Mz) (derived; check block). For a Yukawa term this is the familiar 1 + αe^{−z/λ}.

| Mr | 2.95 | 6 | 10 | 12.4 | 20 | 30 | 50 |
|---|---|---|---|---|---|---|---|
| V/V_N | 1.159 | 0.933 | 1.021 | 0.983 | 0.999 | 1.000 | 1.000 |
| F/F_N | 1.166 | 0.922 | 1.250 | 0.945 | 0.914 | 1.019 | 0.999 |

The term x f′ grows with distance while f − 1 falls, so the force keeps oscillating about Newton's long after the potential has settled. Largest |F/F_N − 1| beyond a given distance (computed on a grid of step 0.05):

| Mr ≥ | 10 | 12.4 | 20 | 30 | 40 | 50 |
|---|---|---|---|---|---|---|
| max \|F/F_N − 1\| | 0.28 | 0.19 | 0.086 | 0.018 | 0.005 | 0.001 |

Read against the experiment (1/M = 4.2 µm at M = 0.047 eV, so 52 µm is Mr = 12.4):

- At the proposal's floor the point-mass force is off by up to 19% at and beyond 52 µm, and by 8.6% beyond 84 µm. The 1% criterion on the potential does not give 1% in the force.
- For comparison, the Yukawa term at the edge of exclusion (|α| = 1, λ = 38.6 µm) changes the force at 52 µm by (1 + r/λ)e^{−r/λ} = 61%, with one sign. The framework's departure changes sign with period about 2π/M (26 µm at the floor), so it partly averages out over plates tens of micrometres thick. Which of the two effects wins needs the torque integral over the experiment's geometry. **Not done.**
- A point-mass force within 1% for every separation from 52 µm up needs Mr ≥ 36 there: M > 0.14 eV.
- **Planar bodies.** The sheet field at 52 µm is off by f(12.4) − 1 = −1.7% at the proposal's floor. The Yukawa term at the edge of exclusion changes the sheet field at 52 µm by e^{−52/38.6} = 26%. The framework's sheet field is off by that much at 52 µm when Mz = 1.19, that is M = 0.0045 eV, which is the order of magnitude the proposal quotes from its source [3] (0.004 eV).

So three criteria give three floors: 0.0045 eV (sheet field equal to the excluded Yukawa's at the smallest separation), 0.047 eV (the proposal: 1% in the potential at 56 µm) and 0.14 eV (1% in the point-mass force). The first is closest to the experiment's geometry and is still not a fit; the proposal's 0.047 eV is conservative for planar bodies and is not a bound.

```check
import numpy as np
from scipy import integrate, special
gE = 0.5772156649015329
def V(k):                                          # e^{-H(k^2)}, gamma = 3, k in units of M
    w = k ** 16
    if w == 0: return 1.0
    return np.exp(-0.5 * (gE + np.log(w) + (special.exp1(w) if w < 600 else 0.0)))
def f(x):
    a = integrate.quad(lambda k: np.sin(k * x) / k * V(k), 0, 3, limit=600)[0]
    return 2 / np.pi * (a + integrate.quad(lambda k: V(k) / k, 3, np.inf, weight='sin', wvar=x)[0])
def fp(x):
    a = integrate.quad(lambda k: np.cos(k * x) * V(k), 0, 3, limit=600)[0]
    return 2 / np.pi * (a + integrate.quad(lambda k: V(k), 3, np.inf, weight='cos', wvar=x)[0])
F = lambda x: f(x) - x * fp(x)
for x, v, fo in ((2.95, 1.159, 1.166), (6, 0.933, 0.922), (10, 1.021, 1.250), (12.4, 0.983, 0.945),
                 (20, 0.999, 0.914), (30, 1.000, 1.019), (50, 1.000, 0.999)):
    assert abs(f(x) - v) < 6e-4 and abs(F(x) - fo) < 6e-4
h = 1e-4
assert abs((f(6 + h) - f(6 - h)) / (2 * h) - fp(6)) < 1e-6           # f' is the derivative of f
xs = np.arange(10, 60, 0.05); dev = np.array([abs(F(x) - 1) for x in xs])
for x0, m in ((10, 0.28), (12.4, 0.19), (20, 0.086), (30, 0.018), (40, 0.005), (50, 0.001)):
    assert abs(dev[xs >= x0 - 1e-9].max() - m) < 0.006 if m > 0.01 else abs(dev[xs >= x0 - 1e-9].max() - m) < 6e-4
assert dev[xs >= 36].max() < 0.01 < dev[xs >= 35].max()
hbarc = 1.973269804e-7                             # eV m
assert abs(hbarc / 0.047 / 4.2e-6 - 1) < 0.01 and abs(52e-6 / (hbarc / 0.047) - 12.4) < 0.05
assert abs(20 * hbarc / 0.047 / 84e-6 - 1) < 0.01 and abs(2 * np.pi * hbarc / 0.047 / 26e-6 - 1) < 0.02
assert abs((1 + 52 / 38.6) * np.exp(-52 / 38.6) - 0.61) < 0.005
assert abs(36 * hbarc / 52e-6 - 0.14) < 0.005
for z in (3.0, 7.0):                               # sheet field: z * int_z^inf (f - r f')/r^2 dr = f(z)
    I = integrate.quad(lambda r: F(r) / r ** 2, z, 60, limit=400)[0] + 1 / 60
    assert abs(z * I - f(z)) < 2e-3
from scipy import optimize
x0 = optimize.brentq(lambda x: f(x) - (1 - np.exp(-52 / 38.6)), 0.8, 2.0)
assert abs(np.exp(-52 / 38.6) - 0.26) < 0.005 and abs(x0 - 1.19) < 0.01 and abs(x0 * hbarc / 52e-6 - 0.0045) < 1e-4
assert abs(f(12.4) - 1 + 0.017) < 1e-3
```

## What would change the verdict
- **To reproduces:** the torque on the pendulum of Lee et al. computed with f(Mz) for their geometry, giving a bound on M.
- **To in-tension:** that integral excluding every M up to a value at which another part of the framework fails.
- The pending attacks on `entire-form-factor-gravity` and `form-factor-matter-loops` (dressed complex poles) would add terms to the potential; not included.

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2); `constraints/inverse-square-short-range.md`; `project/framework-cell.md`.
1. Lee, Adelberger, Cook, Fleischer & Heckel 2020, arXiv:2002.11761. **Not opened**; numbers through the constraint file.
2. Modesto 2012, arXiv:1107.2403. **Not opened**; Eq. 41 as in the proposal's check block.
