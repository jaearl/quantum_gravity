# fixed-point-standard-model x inverse-square-short-range

- verdict: consistent
- framework: fixed-point-standard-model, as admitted (commit 53253be)

## Basis
The survey cell `survey/asymptotic-safety/inverse-square-short-range.md` is `consistent`: in the calculations it found, a running Newton constant changes the potential only near the Planck length, and "one combination of R² and R_{μν}R^{μν} is likely a free parameter", so a light mode "is then not ruled out by derivation". `proposals/fixed-point-standard-model/proposal.md` derives no potential between two masses, so this cell cannot score above the survey's. **Consistent**: rule 4 has general relativity below k_tr ("the running of the gravitational couplings is essentially stopped"), and nothing in the repository conflicts with the test.

## What the framework's rules and inputs change against the survey cell
1. **The free combination becomes a listed input.** Inputs: "G, Λ and one curvature-squared coupling"; row 4 of the proposal's requirements table: "the mass of the scalar that goes with the third relevant direction is an input". The survey's "likely" is here a rule: one Yukawa mode, with a mass m₀ the framework does not predict.
2. **A number for the running.** F1 gives M_P²(k) = M_P² + 2ξ₀k², so G(k)/G = 1/(1 + 2ξ₀k²/M_P²), with ξ₀ = 0.0113 at the Standard Model's fixed point (F3).

## What the test asks
`constraints/inverse-square-short-range.md`: the potential between two masses at 10 µm to 10 mm, with (α, λ) for each light mode; for |α| = 1, λ < 38.6 µm.

## Calculation (estimates, not a derived potential)
- **Running of G.** With k = ħc/r (a scale identification put in by hand), at r = 52 µm: k = 3.8 meV, (k/M_P)² = 2.5 × 10⁻⁶⁰, and δG/G = −2ξ₀(k/M_P)² = −5.6 × 10⁻⁶² (−1.2 × 10⁻⁶¹ with pure gravity's ξ₀ = 0.024). Fifty-nine orders below a 1% test.
- **The scalar of the third direction.** Its exchange adds a Yukawa term of gravitational strength and range ħc/m₀ (the exact α is not in the repository and is not used here). The entry's limit for |α| = 1 corresponds to m₀ > 5.11 meV. So the test bounds the framework's third gravitational input from below, at the meV scale, and says nothing more.

```check
hc, MP = 1.9733e-7, 2.4e27                       # eV m; reduced Planck mass in eV (the proposal's 2.4e18 GeV)
k = hc / 52e-6
assert abs(k / 3.8e-3 - 1) < 0.01 and abs((k / MP) ** 2 / 2.5e-60 - 1) < 0.01
assert abs(2 * 0.0113 * (k / MP) ** 2 / 5.6e-62 - 1) < 0.02 and abs(2 * 0.024 * (k / MP) ** 2 / 1.2e-61 - 1) < 0.02
assert abs(hc / 38.6e-6 * 1e3 - 5.11) < 0.01
```

## Does it get past the published stopping point
Against `synthesis/inverse-square-short-range.md`, "What the failures share":
1. "Nobody derives the potential between two masses at 10 µm–10 mm from the full theory." Same position: the number above is an estimate with a scale identification.
2. "Where a mode or scale could reach the tested range, its mass or range is a free parameter." Same position, and the synthesis names it: "asymptotic safety (the R² combination)". Here it is an input.
3. "Agreement rests on new physics sitting at the Planck length, which is expected, not shown." Same position; k_tr is 1.6 × 10¹⁹ GeV by F3, in a truncation.

## What would change the verdict
- **To partial:** the static potential derived from the flow with Standard Model matter, including the mode of the third relevant direction, in a stated truncation.
- **To in-tension:** an argument inside the framework fixing m₀ below the meV scale.
- **Pending attacks (tasks 3696, 3697):** 3697 (does the fixed point exist beyond the truncation) bears on every cell of this framework; 3696 (the Higgs mass) does not bear on this one.

## Sources
- `proposals/fixed-point-standard-model/proposal.md`; `survey/asymptotic-safety/inverse-square-short-range.md`; `constraints/inverse-square-short-range.md`; `synthesis/inverse-square-short-range.md`; `project/framework-cell.md`.
- No paper opened for this cell.
- Disclosure: I wrote the proposal. The project checker was not run. Committed by the coordinator from submission 1042 with the peer review's remarks applied (the from-memory α = 1/3 removed).
