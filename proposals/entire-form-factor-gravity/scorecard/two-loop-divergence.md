# entire-form-factor-gravity x two-loop-divergence

- verdict: consistent
- framework: entire-form-factor-gravity, revision 2

## Basis
`proposals/entire-form-factor-gravity/proposal.md` (revision 2, "Power counting"): in pure gravity D = 4 − 2γ(L − 1), negative at two loops for γ ≥ 3, so "divergences at one loop only" (the proposal's words, from its source 2, Eq. 32). General relativity's two-loop R³ divergence (coefficient 209/1440) then has no counterpart, and the R³ coefficient is finite and fixed by the inputs: the test's completion condition. It is **consistent** and not partial: this is power counting quoted from a source, no two-loop amplitude is in the repository, the counting with local matter is taken from a source unchecked, and the low-energy logarithm is argued.

## What the test asks
`constraints/two-loop-divergence.md`: the two-loop four-graviton amplitude has general relativity's dependence on ln μ² "or its counterpart in the theory's own logarithms", and the theory "makes high-energy amplitudes finite, or fixes the R³ coefficient and all later ones from finitely many inputs."

## Calculation
- **Pure gravity, γ = 3.** D = 4, −2, −8 at L = 1, 2, 3: every diagram beyond one loop converges by counting.
- **With local matter (from the source, not checked).** Matter lines carry no form factor, so matter changes the beta functions "at any order in the loop expansion" [1, Sec. 3], and the proposal quotes from the same place that the full theory "is still renormalizable": they stay in operators of dimension up to four. R³ has dimension six, so its coefficient is finite, but depends on the couplings of C² and R² as well as on H.
- **The low-energy logarithm (argued).** General relativity's coefficient of ln μ² is −K(N_b − N_f)/8. Here nothing diverges at that order, so the counterpart must be ln M² with the same coefficient, because below M the loops are Einstein's. Not computed.

```check
D = lambda L, g: 4 - 2 * g * (L - 1)
assert [D(L, 3) for L in (1, 2, 3)] == [4, -2, -8]
assert all(D(L, g) < 0 for L in (2, 3, 4) for g in (3, 4))
assert D(2, 2) == 0 and D(2, 1) == 2          # gamma >= 3 is what makes two loops converge
dim_R3, dim_max = 6, 4
assert dim_R3 > dim_max
```

## Does it get past the published stopping point
On one of three points (`synthesis/two-loop-divergence.md`, "What the failures share"). Point 2: the ultraviolet statement is for the whole class with γ ≥ 3 and the observed matter, with no supersymmetry or truncation; but it is a counting argument, not a proof. Not point 1: the ln μ² coefficient is not computed. Point 3 does not apply (no lattice or cutoff).

## What would change the verdict
- **To partial or reproduces:** a development file with the two-loop identical-helicity amplitude in this theory with ln M² in place of ln μ² and the coefficient of the constraint.
- **To in-tension:** a two-loop divergence of dimension six with matter, or the dressed poles of the pending attacks (tasks 3466, 3473) spoiling the convergence argument.

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2); `constraints/two-loop-divergence.md`; `synthesis/two-loop-divergence.md`; `project/framework-cell.md`.
1. Modesto & Rachwał 2015, arXiv:1503.00261. **Opened** (TeX source): Sec. 3.
2. Modesto 2012, arXiv:1107.2403. **Not opened** by me; Eq. 32 through the proposal.
