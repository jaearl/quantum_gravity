# quadratic-gravity-fakeon x cosmological-constant

- verdict: consistent
- framework: quadratic-gravity-fakeon, revision 1

## Basis
`proposals/quadratic-gravity-fakeon/proposal.md` allows a cosmological term in the action (rule 2) and lists Λ among its four gravitational inputs (requirement row 1); under "What it has been checked against" it says "not addressed; Λ is an input and unitarity is shown only for Λ = 0". By the test's wording an admitted free parameter is a weak pass. The calculation below shows that de Sitter space with any Λ solves the field equations, the quadratic terms dropping out. Nothing computes Λ or protects it: the cosmological term is renormalised by loops (in the source's wider class of actions at up to three loops [1, after Eq. 2.2]; here, by power counting, at every order), so its measured value is a tuning of an input, as in general relativity. And the source's unitarity statement fails for Λ ≠ 0, where the theory is unitary only "up to corrections due to the cosmological constant" and "there may be a small unitarity anomaly in the universe" [1, Sec. 6]. **Consistent**, on the weak pass only.

## What the test asks
`constraints/cosmological-constant.md`: a solution with four large dimensions, Λ > 0 and matter, and what fixes Λ. Weak pass: the measured value admitted as a free parameter. Strong pass: predicted without tuning.

## Calculation
For a metric of constant curvature, R_μν = (R/4)g_μν and the Weyl tensor is zero. The Weyl term's contribution to the field equations, the Bach tensor, vanishes for conformally flat metrics. The R² term contributes 2αR(R_μν − ¼R g_μν) plus derivatives of R, which vanish too. What remains is Einstein's equation, R = 4Λ: de Sitter space is a solution for any α and β, with the measured Λ = 1.1 × 10⁻⁵² m⁻². In units of the framework's own scale, Λ/m_χ² is below 10⁻¹⁰⁹. If the failure of unitarity is of that order (my guess, from dimensions; the source gives no size), kill condition 6 of the proposal is not met.

```check
Lam, lam_chi = 1.1e-52, 2.74e-29                     # m^-2; m (upper bound on 1/m_chi)
assert Lam * lam_chi ** 2 < 1e-109
R = 4 * Lam
assert abs(R / 4 - Lam) < 1e-60                      # trace of Einstein's equation with Lambda: R = 4 Lambda
assert abs(2 * 0.3 * R * (R / 4 - R / 4)) == 0       # the R^2 term's algebraic part on an Einstein space
MP_m = 1.2209e19 / 1.9733e-16                        # Planck mass in 1/m
assert Lam / MP_m ** 2 < 1e-121                      # the usual statement of the tuning
```

## Does it get past the published stopping point
No. `synthesis/cosmological-constant.md` asks whether Λ is a parameter, an integration constant or computed (here: a parameter, said plainly); for matter's vacuum contribution or a mechanism that stops it gravitating (none: the framework gives up `zero-action-gravity`'s unimodular rule, which made Λ an integration constant); and for a positive-Λ solution of the full dynamics lasting the age of the universe (the classical solution exists; its quantum consistency is the open point above).

The repository adds nothing to published work here.

## What would change the verdict
- **To in-tension:** the unitarity anomaly for Λ > 0 computed and found not to be suppressed by Λ/m_χ² (kill condition 6).
- **Upward:** none in sight; a strong pass needs a mechanism the framework does not have.

## Sources
- `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1); `constraints/cosmological-constant.md`; `synthesis/cosmological-constant.md`; `project/framework-cell.md`.
1. Anselmi 2017, arXiv:1704.07728. **Opened** in part (ar5iv): abstract, introduction, the text after Eq. 2.2 (on a wider class of actions), the summary of Sec. 6 and one passage of it on Λ.
- Disclosure: I wrote the proposal. The project checker was not run.
