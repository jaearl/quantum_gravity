# entire-form-factor-gravity x two-loop-divergence

- verdict: partial
- framework: entire-form-factor-gravity, revision 2

## Basis
`proposals/entire-form-factor-gravity/proposal.md` (revision 2, "Power counting"): in pure gravity D = 4 − 2γ(L − 1), which is negative at two loops for γ ≥ 3, so "only 1-loop divergences exist" [its source 2, Eq. 32]. The two-loop divergence of general relativity, the R³ term with coefficient 209/1440, therefore has no counterpart: there is nothing to renormalise at that order, and the coefficient of R³ is finite and fixed by the inputs. That is the test's "passes as a completion", by power counting. It is **partial**: no two-loop amplitude is computed; with local matter the counting changes (below); and the low-energy logarithm is argued.

## What the test asks
`constraints/two-loop-divergence.md`: "Agrees at low energy: its two-loop four-graviton amplitude has the general-relativity dependence on ln μ², or its counterpart in the theory's own logarithms. Passes as a completion: it makes high-energy amplitudes finite, or fixes the R³ coefficient and all later ones from finitely many inputs."

## Calculation
- **Pure gravity, γ = 3.** D = 4, −2, −8 at L = 1, 2, 3: every diagram beyond one loop converges. No R³ divergence, and none of the later ones.
- **With local matter.** Matter lines do not carry the form factor, so D does not fall with L: divergences persist "at any order in the loop expansion", with the theory "still renormalizable" (quoted in the proposal from arXiv:1503.00261, Sec. 3). Renormalisable here means the divergences stay in operators of dimension up to four. R³ has dimension six, so it is still not a counterterm; its coefficient is finite, but now depends on the couplings of C² and R² as well as on H. Whether the power counting behind "renormalizable" holds diagram by diagram with gravitons inside matter loops is taken from the source, **not checked**.
- **The low-energy logarithm (argued).** In general relativity the identical-helicity two-loop amplitude depends on ln μ² as −K(N_b − N_f)/8 (the constraint's robust quantity). Here μ cannot appear, since nothing diverges at that order; the counterpart must be ln M² with the same coefficient, because below M the loops are Einstein's. Not computed.
- **High-energy amplitudes.** Not finite in the sense of bounded: the note `proposals/form-factor-observable-content/proposal.md` finds tree-level matter annihilation growing with s for the exponential class, and bounded for the power-law class revision 2 adopts.

```check
D = lambda L, g: 4 - 2 * g * (L - 1)
assert [D(L, 3) for L in (1, 2, 3)] == [4, -2, -8]
assert all(D(L, g) < 0 for L in (2, 3, 4) for g in (3, 4))
assert D(2, 2) == 0 and D(2, 1) == 2          # gamma >= 3 is what makes two loops converge
dim_R3, dim_max = 6, 4
assert dim_R3 > dim_max
```

## What would change the verdict
- **To reproduces:** the two-loop identical-helicity amplitude in this theory with ln M² in place of ln μ² and the coefficient of the constraint.
- **To in-tension:** a two-loop divergence of dimension six with matter, or the dressed poles of the pending attacks spoiling the convergence argument.

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2); `proposals/form-factor-observable-content/proposal.md`; `constraints/two-loop-divergence.md`; `project/framework-cell.md`.
1. Modesto & Rachwał 2015, arXiv:1503.00261. **Opened** (TeX source): Sec. 3.
2. Modesto 2012, arXiv:1107.2403. **Not opened** by me; Eq. 32 through the proposal.
