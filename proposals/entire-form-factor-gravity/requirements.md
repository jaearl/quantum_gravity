# entire-form-factor-gravity against the 11 requirements

- proposal: entire-form-factor-gravity, revision 1 (revision 2 on main agrees with every row)
- task: 3467
- requirements: `synthesis/requirements.md`, main, 6 December 2026

"Proposal" is `proposals/entire-form-factor-gravity/proposal.md`. [1] is Biswas, Gerwick, Koivisto & Mazumdar, arXiv:1110.5249; [2] Modesto, arXiv:1107.2403; [3] Edholm, Koshelev & Mazumdar, arXiv:1604.01989; [4] Briscese & Modesto, arXiv:1803.08827; [5] Shapiro, arXiv:1502.00106; [6] Biswas, Koshelev & Mazumdar, arXiv:1606.01250. No scorecard cell exists yet, so "shown in" points to the proposal or to an opened passage. Partly rests on a calculation in the proposal or on an opened passage that is more than an abstract.

| # | Requirement (short) | Status | Shown in | What would decide it |
|---|---|---|---|---|
| 1 | Fix each constant or declare it an input | **not met** | Declared: M_Pl, Λ, M. Not a constant: the function H, of which only H(0) = 0, entireness and the growth z^{γ+1} are fixed (proposal, rule 2; [2, Eq. 41] is one choice among a class) | A principle that fixes H, or a proof that observables depend on finitely many of its parameters |
| 2 | Low-energy limit: classical 4D space-time, massless helicity-2 graviton, no ghost | **partly** | Propagator: Einstein's divided by a(−k²), with a(0) = 1 and no zeros, so one massless pole with Einstein's residue [1, Eqs. 10, 11, 13]. Tree level only | Loops: [5]'s abstract reports complex poles at the quantum level; whether they are states (attack 3466). A classical space-time is assumed |
| 3 | Compute the tested quantity for the tested object | **partly** | The static potential of a point mass, −(Gm/r) erf(Mr/2) [1, Eq. 21; 3, Eq. 8], recomputed in the proposal's check block, with the bound M > 0.013 eV | Any second quantity: light bending at short range, a two-body one-loop amplitude, a ringdown mode |
| 4 | List every light mode besides the graviton, with mass, coupling and speed | **partly** | None, by construction: "these theories contain no new states as compared to GR" [1, after Eq. 13]. The graviton's speed is unchanged since a = 1 on the light cone (proposal) | The same loop question as row 2; and the choice a = c, which removes the scalar that [2] keeps with a second function |
| 5 | Results on an expanding 4D background with positive Λ | **not met** | Nothing in the proposal. [3, in the text between its Eqs. 2 and 7] speaks of "linearization around maximally symmetric backgrounds", citing arXiv:1602.08475, not opened; [6]'s abstract says infinite-derivative gravity "can also be consistent around such curved vacuum solutions" | [6, Sec. 4.2] and arXiv:1602.08475 (Eqs. 33–35) give the condition, opened by source checks: the spin-2 function has no zeros and the spin-0 function at most one, not tachyonic, at the background curvature. A form factor fixed for one Λ fails at another unless it depends on curvature [6, Sec. 4.3.1]. In [6]'s basis the proposal has F₁ + F₂/4, F₂ and a constant Weyl coupling: check both conditions for that class (`scorecard/cosmological-constant.md` starts this); then a tensor spectrum |
| 6 | Lorentz and diffeomorphism invariance: exact, emergent or broken, shown | **partly** | The action is built from curvatures and □ [1, Eq. 27], and the propagator depends on k² only [1, Eq. 13]: both invariances hold for the classical theory. The gauge fixing and its residual BRST transformation are written in [2, around Eq. 21] | The Ward identities for the continued amplitudes ([4, Sec. V] takes them from other works and does not derive them); locality is given up below 1/M and no causality statement is opened |
| 7 | What a black hole and its states are in its own variables | **not met** | Proposal row 7. The linear solution has one horizon if 2Gm > √π/M and none otherwise (`proposals/form-factor-horizon-entropy/proposal.md`, S3); nothing about states | A non-linear solution and a count |
| 8 | Derive black-hole thermodynamics without importing it | **partly** | `proposals/form-factor-horizon-entropy/proposal.md`: Wald's formula for this action (arXiv:1503.05568, Eq. 9, opened), its reduction redone, gives A/4G to e^{−(GmM)²} on the framework's own linear solution when F₃ = 0; a free F₃ adds a constant. Entropy only: no temperature, flux or first law | The flux or temperature from the framework's propagator; a principle fixing F₃; a non-linear solution |
| 9 | Hold for the observed matter content | **not met** | The proposal says "no content condition", true of the tree-level rule. With matter loops (`proposals/form-factor-matter-loops/proposal.md`, from arXiv:1503.00261, Eq. 22, opened): the C² and R² couplings run at every order, two more inputs, and with the exponential form factor the dressed spin-2 propagator gets a negative-residue pole at 4 to 12 M; the power-law class has none on the real axis | Complex zeros for the power-law class with local matter; or one form factor for all fields (arXiv:1503.00261, Sec. 3), which moves M's bound to colliders |
| 10 | Derive universal coupling of matter | **not met** | Minimal coupling is put in (proposal, rule 1) | Soft-graviton factors: the argument of `proposals/quadratic-gravity-fakeon/development/soft-factor.md` should carry over since a(0) = 1; not done |
| 11 | Finite or fixed by finitely many inputs at every order | **partly** | D = 4 − 2γ(L − 1), so for γ ≥ 3 "only 1-loop divergences exist" [2, Eq. 32], with counterterms R, R², R_μν², Λ. But the action contains a function | Row 1's question; and the one-loop counterterms computed. At tree level: graviton amplitudes do not depend on H (arXiv:1506.04589, abstract); matter annihilation does, and for exponential H tree unitarity fails at √s ≈ 9 to 12 M (`proposals/form-factor-observable-content/proposal.md`) |

## The three ranked highest

- **Requirement 2: partly.** The tree-level pole structure is from an opened source; the loop-level question is the framework's first kill condition.
- **Requirement 4: partly.** Nothing besides the graviton, at tree level, by the choice a = c.
- **Requirement 7: not met.** One mass scale from the linear theory; no solution, no states.

## Against the proposal's own line

The proposal's table has not met for 1, 5, 7, 8 and 10 and partly for 2, 3, 4, 6, 9 and 11. One row is downgraded here. Row 9, partly to **not met**: nothing opened treats matter loops in this action, and the proposal's own text said they were "not examined". Row 5 stays not met: the two passages found are a citation and an abstract. The others stand, each now with its passage.

Against `zero-action-gravity` (its table, revision 6): ahead on 11 (partly against not met); behind on 1 and 5 (not met against partly); level on the rest. Against `quadratic-gravity-fakeon` (its table as on main today): ahead on none; behind on 1, 5 and 9; level on the rest. (Row 8 moved to partly here after `form-factor-horizon-entropy`, and there after `fakeon-entropy-constant`.) On this count it is the weakest of the three. What it has that they lack is not a row: no cutoff structure to supply and no prescription to defend.

```check
names = "1 2 3 4 5 6 7 8 9 10 11".split()
efg = "no partly partly partly no partly no partly no no partly".split()
zag = "partly partly partly partly partly partly no partly no no no".split()
fak = "partly partly partly partly partly partly no partly partly no partly".split()
assert len(efg) == len(zag) == len(fak) == 11
assert efg.count("partly") == 6 and efg.count("no") == 5
ahead = lambda a, b: [i + 1 for i in range(11) if a[i] == "partly" and b[i] == "no"]
assert ahead(efg, zag) == [11] and ahead(zag, efg) == [1, 5]
assert ahead(efg, fak) == [] and ahead(fak, efg) == [1, 5, 9]
prop = "no partly partly partly no partly no no partly no partly".split()      # the proposal's own table
assert [i + 1 for i in range(11) if prop[i] != efg[i]] == [8, 9]
D = lambda L, g: 4 - 2 * g * (L - 1)                                           # row 11
assert D(1, 3) == 4 and D(2, 3) < 0
```

## Sources
`synthesis/requirements.md` (row texts as in the other two frameworks' tables); `proposals/entire-form-factor-gravity/proposal.md`; `proposals/zero-action-gravity/requirements.md` (revision 6) and `proposals/quadratic-gravity-fakeon/requirements.md` (read on main, 6 December 2026) for the format and the comparison. Papers: [1] **opened** (Eqs. 10, 11, 13, 21, 27); [2] **opened** in part (abstract, the passage with Eq. 21, Eqs. 32, 41); [3] **opened** in part (abstract, the text between Eqs. 2 and 8); [4] **opened** in part (by source check 3913: Secs. I, V, VI); [5], [6] **opened**: abstracts only. Disclosure: I wrote the proposal and both other frameworks. The project checker was not run.
