# entire-form-factor-gravity x entropy-bounds

- verdict: not-addressed
- framework: entire-form-factor-gravity, revision 2

## Basis
Nothing in the repository says what the framework gives for the entropy on a light-sheet. The proposal names no count of states (requirements row 7, "not met"), and its only entropy is the Noether charge of `proposals/form-factor-horizon-entropy/proposal.md`, which is a horizon quantity and, by that note, is not A/4G in general: S/(A/4G) = 1 + α{−4F₁(□)G^t_t + 4F₃(□)f′/r}. **Not addressed.**

## What the test asks
`constraints/entropy-bounds.md`: say what "entropy on a light-sheet" means in the theory; pass if S(L) ≤ A/4 is derived for all light-sheets in the semiclassical limit, or the area scaling of the state count is shown; "Partial: only special cases, such as black hole horizons".

## What the framework would have to compute
My own framing; no file states these items. They are work to do, not results.
1. **Which quantity bounds.** If the horizon entropy is the Wald charge and not A/4G, the natural conjecture is S(L) ≤ ΔS_Wald. For F₃ = 0 and Ricci-flat exteriors the two agree; for F₃ ≠ 0 they differ at order α f′/r. No file states which is meant.
2. **The focusing step.** Proofs of the bound in general relativity use Einstein's equation to turn matter's energy into focusing of light rays. Here the relation between curvature and matter carries the form factor: within 1/M of a source the Ricci tensor is the stress tensor smeared by e^{−H}. Whether focusing still bounds the entropy of matter confined below 1/M is the framework-specific question; the smearing length is of order 1/M, 4.2 μm at the proposal's floor M = 0.047 eV.
3. **Objects without horizons.** In the linear solution there is no horizon below m = 0.73 M_Pl²/M (proposal, revision 2). Such objects cannot saturate the bound through a horizon; their entropy would have to be bounded by the focusing argument alone.

```check
assert abs(1.97327e-7 / 0.047 / 4.2e-6 - 1) < 0.01          # 1/M in metres
```

## Does it get past the published stopping point
No. `synthesis/entropy-bounds.md` asks for the bound "without assuming a horizon area law as the definition of S(L)"; the framework has neither a derivation nor a definition, so the answer to each point of its "What the failures share" is the same no.

## What would change the verdict
- **To partial:** the bound, with the Wald charge on the right, shown for the horizon of the framework's static solution under a quasi-static infall of matter.
- **To in-tension:** a configuration of ordinary matter inside 1/M whose entropy exceeds a quarter of the area of a light-sheet that the smeared geometry fails to close.
- **Pending attacks (tasks 3466, 3473, 3475):** 3475 is on the entropy note whose formula is quoted in the Basis (the note's solution uses revision 1's erf form factor; the formula is general in f); the verdict does not depend on it. The others do not bear on this cell.

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2) and its requirements table; `proposals/form-factor-horizon-entropy/proposal.md`; `constraints/entropy-bounds.md`; `synthesis/entropy-bounds.md`; `project/framework-cell.md`.
- No paper opened for this cell.
- Disclosure: I wrote the proposal and the note. The project checker was not run. Committed by the coordinator from submission 1023 with the peer review's remarks applied.
