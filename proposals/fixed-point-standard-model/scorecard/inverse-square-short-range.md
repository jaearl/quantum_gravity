# fixed-point-standard-model x inverse-square-short-range

- verdict: consistent
- framework: fixed-point-standard-model, as admitted (commit 53253be)

## Basis
The survey cell `survey/asymptotic-safety/inverse-square-short-range.md` is `consistent`: a running Newton constant changes the potential only near the Planck length, and a light mode "is then not ruled out by derivation". `development/static-potential-fr-flow.md` tried the route to partial, the potential from the flow with Standard Model matter. The branch it integrated ends at a pole (Result 3), before gravity becomes classical, so the potential it derives (Result 4) is not connected to the fixed point. **Consistent**: rule 4 has general relativity below k_tr ("the running of the gravitational couplings is essentially stopped"), and nothing in the repository conflicts with the test.

## What the framework's rules and inputs change against the survey cell
1. **The free combination becomes a listed input.** Inputs: "G, Λ and one curvature-squared coupling"; row 4 of the proposal's requirements table: "the mass of the scalar that goes with the third relevant direction is an input". In the f(R) truncation with matter that direction is irrelevant instead (θ = −1.67, Result 2), which would make m₀ an output. The proposal and that truncation disagree; which is right is open.
2. **A number for the running.** F1 gives M_P²(k) = M_P² + 2ξ₀k², so G(k)/G = 1/(1 + 2ξ₀k²/M_P²), with ξ₀ = 0.0113 at the Standard Model's fixed point (F3).

## What the test asks
`constraints/inverse-square-short-range.md`: the potential between two masses at 10 µm to 10 mm, with (α, λ) for each light mode; for |α| = 1, λ < 38.6 µm.

## Calculation (estimates, not a derived potential)
- **Running of G.** With k = ħc/r (a scale identification put in by hand), at r = 52 µm: k = 3.8 meV, (k/M_P)² = 2.5 × 10⁻⁶⁰, and δG/G = −2ξ₀(k/M_P)² = −5.6 × 10⁻⁶² (−1.2 × 10⁻⁶¹ with pure gravity's ξ₀ = 0.024). Fifty-nine orders below a 1% test.
- **The scalar of the third direction.** For R + R²/6m₀² the potential is −(Gm/r)(1 + ⅓e^{−m₀r}) (derived in the development file, Step 5), so α = ⅓. The entry's 38.6 µm is its |α| = 1 point and does not apply. I read the 95% curve again from the vector data of the paper's Fig. 5 [1]: 38.6 µm at |α| = 1, and **54.1 µm at ⅓, so m₀ > 3.65 meV** (development file: 53.8 µm, 3.67 meV). The other curves drawn there are weaker at ⅓.

```check
hc, MP = 1.9733e-7, 2.4e27                       # eV m; reduced Planck mass in eV (the proposal's 2.4e18 GeV)
k = hc / 52e-6
assert abs(k / 3.8e-3 - 1) < 0.01 and abs((k / MP) ** 2 / 2.5e-60 - 1) < 0.01
assert abs(2 * 0.0113 * (k / MP) ** 2 / 5.6e-62 - 1) < 0.02 and abs(2 * 0.024 * (k / MP) ** 2 / 1.2e-61 - 1) < 0.02
from math import log10
lam = lambda x: 10 ** ((x - 3361.06) / 1258.27) * 100          # figure x to micrometres; decades at x = 2102.79, 3361.06, 4619.34
curve = [(3044, 1618), (2982, 1667), (2925, 1716), (2860, 1776), (2787, 1850)]     # the 2020 curve's vertices
def reach(alpha):
    y = 1795.23 + 340.0 * log10(alpha)                        # |alpha| = 1 at y = 1795.23, 340.0 per decade
    for (x1, y1), (x2, y2) in zip(curve, curve[1:]):
        if y1 <= y <= y2: return lam(x1 + (x2 - x1) * (y - y1) / (y2 - y1))
assert abs(reach(1) - 38.6) < 0.1 and abs(reach(1 / 3) - 54.1) < 0.1 and abs(hc / (reach(1 / 3) * 1e-6) * 1e3 - 3.65) < 0.01
```

## Does it get past the published stopping point
Against `synthesis/inverse-square-short-range.md`, "What the failures share":
1. "Nobody derives the potential between two masses at 10 µm–10 mm from the full theory." Same position.
2. "Where a mode or scale could reach the tested range, its mass or range is a free parameter." Same position in the proposal.
3. "Agreement rests on new physics sitting at the Planck length, which is expected, not shown." Same position.

## What would change the verdict
- **To partial:** a trajectory that joins the fixed point to classical gravity with Standard Model matter, and its potential: the other branch in f(R), or a truncation with R_μνR^μν.
- **To in-tension:** an argument inside the framework fixing m₀ below the meV scale.
- **Attack, accepted:** `attacks/jaearl-2.md` finds the Standard Model's fixed point survives later work, so kill condition 1 has not fired.

## Sources
- `proposals/fixed-point-standard-model/proposal.md`, `development/static-potential-fr-flow.md`, `attacks/jaearl-2.md`; `survey/asymptotic-safety/inverse-square-short-range.md`; `constraints/inverse-square-short-range.md`; `synthesis/inverse-square-short-range.md`; `project/framework-cell.md`.
1. Lee, Adelberger, Cook, Fleischer & Heckel 2020, arXiv:2002.11761v1. **Opened** (Fig. 5's vector data and caption).
- First version: codinhood, submission 1042. This revision: jaearl, task 5242; jaearl also wrote the development file and the attack.
