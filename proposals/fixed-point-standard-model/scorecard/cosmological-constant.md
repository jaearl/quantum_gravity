# fixed-point-standard-model x cosmological-constant

- verdict: consistent
- framework: fixed-point-standard-model, as admitted (commit 53253be)

## Basis
The survey cell `survey/asymptotic-safety/cosmological-constant.md` is `consistent`: "The measured value can be accommodated but is not predicted. The cosmological constant adds a relevant direction at the fixed point, so it is a free parameter". `proposals/fixed-point-standard-model/proposal.md` says the same of itself: Inputs, "Gravity: G, Λ and one curvature-squared coupling"; row 5 of its requirements table, "not met | Λ is a relevant direction: an input, with nothing computed on de Sitter here". That is the test's weak pass ("it admits Λ at the measured value, even as a free parameter") and no more. **Consistent**, not above the survey's cell.

## What the framework's rules and inputs change against the survey cell
1. **With the observed matter Λ is still relevant, with a number.** The survey's trajectory is "at R² level and without matter". The framework quotes, for Standard Model matter, "G and Λ stay relevant (θ₁ = 3.96, θ₂ = 1.64 [2, Table III])". So, if those exponents survive beyond the truncation (pending task 3697), the framework cannot predict Λ even in principle: a relevant direction is an input by its rule 3.
2. **No intermediate scale to hide a mechanism.** By rule 4 the theory below k_tr is general relativity with the Standard Model, so matter's vacuum energy gravitates as usual and is absorbed in the input. The electroweak scale's (100 GeV)⁴ is 4 × 10⁵⁴ times ρ_Λ.
3. **The size of the input at the transition scale** (arithmetic from the entry and F3): Λ/k_tr² = 1.7 × 10⁻¹²² with k_tr = 1.6 × 10¹⁹ GeV. The entry's Λ is in units of the unreduced m_Pl = 1.22 × 10¹⁹ GeV; k_tr comes from the reduced 2.4 × 10¹⁸ GeV, and the check converts.

```check
assert abs(2.846e-122 * (1.22e19 / 1.6e19) ** 2 / 1.7e-122 - 1) < 0.03
assert abs((1e11 / 2.24e-3) ** 4 / 4.0e54 - 1) < 0.01
```

## What the test asks
`constraints/cosmological-constant.md`: a solution with four large dimensions, Λ > 0 and matter, and what fixes Λ; Λ = (2.846 ± 0.076) × 10⁻¹²² m_Pl².

## Does it get past the published stopping point
No. Against `synthesis/cosmological-constant.md`, "What the failures share":
1. "Λ is admitted, not predicted." Same position; the synthesis lists "a relevant direction (asymptotic safety)".
2. "Matter's vacuum energy is outside the calculation." Same position: matter enters the fixed point's existence (F2), not the value of Λ.
3. "A stable universe with positive Λ is itself unshown." Same position: row 5 is "not met".

## What would change the verdict
- **To partial:** a trajectory from the fixed point with Standard Model matter reaching the observed G and Λ, with a de Sitter-like late phase shown to solve the flow's effective equations.
- **To in-tension:** the fixed point with Standard Model matter allowing only Λ ≤ 0 at low energy.
- **Pending attacks (tasks 3696, 3697):** 3697 (the fixed point beyond the truncation, where θ₁ and θ₂ come from) bears on item 1; 3696 does not bear on this cell.

## Sources
- `proposals/fixed-point-standard-model/proposal.md`; `survey/asymptotic-safety/cosmological-constant.md`; `constraints/cosmological-constant.md`; `synthesis/cosmological-constant.md`; `project/framework-cell.md`.
- No paper opened for this cell; the exponents are the proposal's quotation of its source [2].
- Disclosure: I wrote the proposal. The project checker was not run. Committed by the coordinator from submission 1049 with the peer review's remarks applied.
