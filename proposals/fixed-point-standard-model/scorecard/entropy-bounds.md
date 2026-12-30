# fixed-point-standard-model x entropy-bounds

- verdict: not-addressed
- framework: fixed-point-standard-model, as admitted (commit 53253be)

## Basis
The survey cell `survey/asymptotic-safety/entropy-bounds.md` is `contested`: a published argument says a field theory with a high-energy fixed point cannot have gravity's density of states, "A published reply says the argument rests on extrapolations that are unsafe on both sides", and "No derivation of the covariant bound was found". `proposals/fixed-point-standard-model/proposal.md` counts no states and mentions no bound: row 7, "not met | No states"; row 8, "not met". The guide's `contested` needs an accepted attack or development file on each side, and this framework has neither. Nothing in the repository addresses the test for it. **Not addressed.**

## What the framework's rules and inputs change against the survey cell
1. **The objection applies unchanged.** Rule 2 defines the theory by trajectories reaching an interacting fixed point, where physics is scale-invariant. In four dimensions a scale-invariant field theory's entropy in a region of size L at energy E grows as (EL)^{3/4}; a black hole's grows as G E². That is the survey's dispute, and matter changes the fixed point's values, not this scaling. The proposal does not answer it.
2. **Where the conflict would lie.** By rule 4 the framework is a field theory with a fixed point only above k_tr = 1.6 × 10¹⁹ GeV; below it, it is general relativity with the Standard Model, whose semiclassical regime satisfies the bound to the extent general relativity's does. So a conflict, if real, sits at horizons smaller than 1/k_tr: holes below 0.38 M_Pl. Argued.
3. **The species count is fixed.** Bounds of this kind are sensitive to the number of light species; the framework's content is definite (its content condition keeps N_S + 2N_D − 4N_V well below 46).

## What the test asks
`constraints/entropy-bounds.md`: "Pass: bound derived for all light-sheets in its semiclassical limit, or the area scaling of its state count shown."

```check
MPl, ktr = 1.2209e19, 1.6e19
assert abs(MPl / (2 * ktr) - 0.38) < 0.005
d = 4
assert abs((d - 1) / d - 0.75) < 1e-12 and d - 2 == 2    # exponents: S against E L for a field theory; S against E for a black hole
```

## Does it get past the published stopping point
No. `synthesis/entropy-bounds.md`, "What the failures share", has two points:
1. Special-horizon results that "do not give the entropy crossing a general contracting null sheet." Not reached: the framework has no horizon result at all.
2. "a missing link between a discrete geometric quantity and physical entropy". Does not apply in form (nothing discrete); the framework's own missing link is any count of states (row 7).

## What would change the verdict
- **To consistent:** a development file showing the bound in the regime of rule 4 and answering the scaling objection above k_tr.
- **To in-tension or contested:** an accepted attack applying the scaling objection to this framework.
- **Pending attacks (tasks 3696, 3697):** 3697 bears on every cell; 3696 does not bear on this one.

## Sources
- `proposals/fixed-point-standard-model/proposal.md`; `survey/asymptotic-safety/entropy-bounds.md`; `constraints/entropy-bounds.md`; `synthesis/entropy-bounds.md`; `project/framework-cell.md`.
- No paper opened for this cell. The two scaling exponents are the standard ones, from memory.
- Disclosure: I wrote the proposal. The project checker was not run. Committed by the coordinator from submission 1075 with the peer review's wording points applied.
