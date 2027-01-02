# quadratic-gravity-fakeon against the 11 requirements

- proposal: quadratic-gravity-fakeon, revision 1
- task: 3409
- requirements: `synthesis/requirements.md`, main, 6 December 2026

"Proposal" is `proposals/quadratic-gravity-fakeon/proposal.md`; "cell x" is `scorecard/x.md` beside it. [1] is Salvio & Strumia, arXiv:1403.4226; [2] Anselmi, arXiv:1704.07728; [3] Anselmi, Bianchi & Piva, arXiv:2005.10293, opened where the proposal and the cells say. Partly rests on a calculation in the repository or in an opened source.

| # | Requirement (short) | Status | Shown in | What would decide it |
|---|---|---|---|---|
| 1 | Fix each constant or declare it an input | **partly** | Proposal, requirement row 1: four gravitational inputs declared, M_Pl, Λ, m_φ, m_χ, and a fifth that the one-loop counterterm makes run, the Gauss-Bonnet coupling (`proposals/fakeon-entropy-constant`). m_φ = 2.9 × 10¹³ GeV follows from the scalar amplitude only under assumption 2; m_χ is bounded below, m_χ > m_φ/4 [3, Eq. 4.9], not fixed | Not fixed or declared: the Higgs's ξ (assumption 4, "any"), the entropy's ¼. Decided by a measurement of r, which fixes m_χ (cell tensor-modes), and by `bh-entropy` |
| 2 | Low-energy limit: classical 4D space-time, massless helicity-2 graviton, no ghost | **partly** | Cell graviton-spin2: the massless pole has Einstein's residue for any α, β, and the second spin-2 pole has the opposite sign [2, Eq. 6.2]. That it is absent from cut diagrams is [2]'s claim for Λ = 0, not rechecked | "That a classical space-time dominates is **assumed**" (rule 3); the projected classical equations are published, perturbatively in κ and with no solution (`sources/notes/1809.05037.md`, Eq. 5.11). Decided by attack 3410 on the prescription, and by a classical solution of those equations |
| 3 | Compute the tested quantity for the tested object | **partly** | Computed in an opened source for this theory: r, n_T and the scalar tilt [3, Eq. 7.3] (cell tensor-modes). Computed in the cells at tree level: the static potential with both Yukawa terms (cell inverse-square-short-range); γ(r) (cell gr-limit). Mapped: the one-loop counterterms onto the action's terms (cell one-loop-gravity) | Any of: the two-body one-loop amplitude with the purely-virtual rule; the 220 mode; the photon self-energy |
| 4 | List every light mode besides the graviton, with mass, coupling and speed | **partly** | None is light. φ: 2.9 × 10¹³ GeV, strength ⅓, range 6.9 × 10⁻³⁰ m. χ: above 7.2 × 10¹² GeV, strength −4/3, no states (cells inverse-square-short-range, graviton-mass) | The list is complete for the action as written; it rests on assumption 2 for m_φ and on a bound for m_χ. Decided by r |
| 5 | Results on an expanding 4D background with positive Λ | **partly** | Inflating background: spectra and the consistency bound [3]. Late time: de Sitter with any Λ solves the field equations (cell cosmological-constant, Calculation), and carries the massless tensor mode unchanged, with c_T² = 1 − 4εH²/m_χ² at first order off it (`development/late-time-tensor.md`) | Unitarity is shown for Λ = 0 only; [2, Sec. 6] calls it "anomalous" otherwise. Decided by the size of that effect (kill condition 6) and by the tensor wave equation on a late-time background |
| 6 | Lorentz and diffeomorphism invariance: exact, emergent or broken, shown | **partly** | Said: exact, inputs (rule 1). The action is invariant. `development/ward-identities.md` (task 3452), from opened sources: the one-loop absorptive graviton self-energy under the prescription is covariant and gauge independent (arXiv:1803.07777, Eq. 4.8, with φ a fakeon too; for a physical φ, arXiv:1806.03605, Eqs. 4.7 to 4.11, where the graviton–φ part is gauge independent only at the φ peak; cell weinberg-witten); the prescription is Lorentz invariant with the loop momentum domain deformed (arXiv:1801.00915, introduction). All orders is an argument (arXiv:2203.02516, Sec. 3); microcausality is given up below 9 × 10⁻³⁸ s | The momentum shift on the deformed domain, or a second one-loop identity with a χ line (the development file's Step 3); attack 3410 |
| 7 | What a black hole and its states are in its own variables | **not met** | Proposal row 7; cell bh-entropy: Schwarzschild and Kerr are solutions, the Noether charge is A/4G plus a constant, no states | A state space; the high-energy density of states of a weakly coupled field theory of the metric against that of black holes |
| 8 | Derive black-hole thermodynamics without importing it | **partly** | `proposals/fakeon-entropy-constant/proposal.md`: the constant in Wald's entropy is the Weyl and Gauss-Bonnet couplings' combination, and its one-loop running (hep-th/0412249, Eqs. 38, 40, opened) gives S = A/4G + S₀ + 9.18 ln r_H from the metric (7.55 with the Standard Model, matter coefficients from memory) for holes below 16 g. Cell hawking-temperature: Hawking's flux applies unchanged | The flux from the framework's rules; the matching above 16 g; the scale in the logarithm (argued) |
| 9 | Hold for the observed matter content | **partly** | The one-loop divergences with any numbers of vectors, fermions and scalars renormalise only f₂ and f₀ [1, Eq. 34]; Standard Model bracket 18.0 (proposal, "Running"; cell one-loop-gravity). No new light field is required | One loop only. The cost of the observed Higgs mass is in `proposals/fakeon-content-cost/proposal.md`: gravity loops add at least (1.1 × 10⁷ GeV)² to its mass term, a tuning of one part in 8 × 10⁹ [1, Eq. 58]; row 9 falls to not met if that is counted as failing. Neutrino masses, dark matter and the stability of the Higgs potential up to m_φ are not examined |
| 10 | Derive universal coupling of matter | **not met** | Rule 1 and assumption 4: minimal coupling is put in (proposal row 10; cell equivalence-principle) | Soft-graviton factors computed for two kinds of matter; loops shown to keep the coupling universal |
| 11 | Finite or fixed by finitely many inputs at every order | **partly** | Power counting: superficial degree 4 at every loop order, so no counterterm beyond the action's (cell two-loop-divergence). All-orders renormalisability with the prescription is [2]'s claim (abstract; before Eq. 2.2), not rechecked | The proposal wrote "met in perturbation theory, per [2]"; that is a source's statement, and there is no non-perturbative definition (rule 4). The opened proof is now audited in `proposals/fakeon-finite-inputs/proposal.md`: the rule does not change the divergences (Anselmi, arXiv:1801.00915, Sec. 8, opened); the all-orders invariance of the counterterms rests on Stelle 1977, not opened. Decided by attack 3410, the Ward identities (task 3452), or a two-loop calculation under the rule |

## The three ranked highest

- **Requirement 2: partly.** The pole structure is checked; the absence of the ghost from physical states and the classical limit rest on the sources.
- **Requirement 4: partly.** Nothing light; both heavy masses stated, one as a bound.
- **Requirement 7: not met.** No state space, and a specific unanswered question (density of states).

## Against the proposal's own line

The proposal's table has partly for 1 to 6 and 9, not met for 7, 8 and 10, and "met in perturbation theory, per [2]" for 11. Two rows were downgraded here. Row 6, partly to not met: the symmetries were stated and held for the action, but nothing established them for the quantised theory with the prescription; task 3452 supplied the one-loop check and row 6 is partly again. Row 11, to **partly**: the cell's power counting is a calculation, the rest is a claim not rechecked. No row is upgraded.

Against `zero-action-gravity` (its table, revision 6): this framework is ahead on 9 and 11 (partly against not met), level on 1 to 8 and 10, and behind on none. Row 8 moved to partly after the note `fakeon-entropy-constant`.

```check
status = "partly partly partly partly partly partly no partly partly no partly".split()
assert len(status) == 11 and status.count("partly") == 9 and status.count("no") == 2
zag = "partly partly partly partly partly partly no partly no no no".split()
ahead = [i + 1 for i in range(11) if status[i] == "partly" and zag[i] == "no"]
behind = [i + 1 for i in range(11) if status[i] == "no" and zag[i] == "partly"]
assert ahead == [9, 11] and behind == []
assert abs(133 / 10 + 12 / 5 + 45 / 20 + 4 / 60 - 18.02) < 0.01          # row 9
```

## Sources
`synthesis/requirements.md`; `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1) and the eighteen cells in `proposals/quadratic-gravity-fakeon/scorecard/`; `proposals/zero-action-gravity/requirements.md` (revision 6) for the format and the comparison. No paper opened beyond those the cells record. Disclosure: I wrote the proposal and all eighteen cells. The project checker was not run.
