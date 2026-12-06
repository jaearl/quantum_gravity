# entire-form-factor-gravity x one-loop-gravity

- verdict: consistent
- framework: entire-form-factor-gravity, revision 2

## Basis
`proposals/entire-form-factor-gravity/proposal.md` (revision 2, "Power counting") takes from its sources that in pure gravity the superficial degree of divergence is D = 4 − 2γ(L − 1), so divergences occur at one loop only, and that with the local Standard Model "The full theory is still renormalizable". The accepted note `proposals/form-factor-matter-loops/proposal.md` (Step 1) quotes the one-loop divergence with matter: counterterms λ, R, C², R² with β_C² = N_s/120 + N_f/20 + N_v/10. So the framework has the ingredients for the test's completion condition, counterterms with matter that follow from finitely many inputs at one loop, and no accepted file conflicts with it. It is **consistent** and not partial: both statements are quoted from sources and counted here, no file in the repository derives a one-loop amplitude with the framework's vertices, and the low-energy logarithms are argued.

## What the test asks
`constraints/one-loop-gravity.md`: general relativity's logarithmic terms at low energy with the theory's own light matter, and, "with matter included, external-matter amplitudes are finite, or their counterterms follow from finitely many inputs". Finiteness for pure gravity only does not count.

## Calculation
- **Counterterms with matter (from sources, counted here).** Operators of dimension up to four: Λ, R, C², R² (the Gauss–Bonnet term is topological). Four couplings, of which Λ and G are already inputs and the two others are new (the proposal's Inputs lists them). For the Standard Model β_C² = 2.36 (check block), and the note finds that the coupling of C² then runs with b = 0.0299.
- **Pure gravity.** D = 4 at L = 1 for any γ: the same four operators. Not counted, by the test's rule.
- **Low-energy logarithms (argued).** A non-analytic term in q² comes from a loop with two massless lines. At loop momenta far below M every propagator and vertex of the framework is Einstein's up to (k²/M²)⁸, so the coefficient of q⁴ ln(−q²) in a graviton or matter amplitude is general relativity's with the same light fields. No file computes it with the framework's vertices.
- **What the form factor does not settle.** The dressed propagator: the pending attacks on `entire-form-factor-gravity` and on the note (tasks 3466 and 3473, not accepted) find that the one-loop term gives it complex poles for every form factor of the class. If accepted, "no new pole" fails at exactly this order and the cell should be re-scored.

```check
betaC2 = 4 / 120 + 22.5 / 20 + 12 / 10        # 4 real scalars, 22.5 Dirac fermions, 12 vectors
assert abs(betaC2 - 2.358) < 1e-3
from math import pi
assert abs(2 * betaC2 / (16 * pi ** 2) - 0.0299) < 1e-4
D = lambda L, g: 4 - 2 * g * (L - 1)
assert all(D(1, g) == 4 for g in (3, 4, 5)) and D(2, 3) == -2
```

## Does it get past the published stopping point
On one of three points (`synthesis/one-loop-gravity.md`, "What the failures share"). Point 2: the content is the Standard Model's, with no supersymmetry. Not point 1: no amplitude with external matter is exhibited. Not point 3: the logarithms are inferred from the low-momentum limit, as in the published approaches.

## What would change the verdict
- **To partial or reproduces:** a development file with a one-loop two-body amplitude from the framework's vertices, its logarithms equal to general relativity's and its divergences absorbed in the four couplings (partial if for one external state or one member of the class).
- **To in-tension:** the dressed complex poles accepted as states (pending attacks), or a divergence that needs a counterterm outside the four.

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2); `proposals/form-factor-matter-loops/proposal.md`; `constraints/one-loop-gravity.md`; `synthesis/one-loop-gravity.md`; `project/framework-cell.md`.
1. Modesto & Rachwał 2015, arXiv:1503.00261. **Opened** (TeX source): Sec. 2 (the action), Sec. 3.
2. Modesto 2012, arXiv:1107.2403. **Not opened** by me; Eq. 32 through the proposal.
