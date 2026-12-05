# zero-action-gravity x entropy-bounds

- verdict: not-addressed
- framework: zero-action-gravity, revision 3

## Basis
`proposals/zero-action-gravity/proposal.md` does not name this test; it falls under "The rest: not yet checked". The framework has no definition of the entropy on a light-sheet and no state space (rule 4: "State space: **not constructed**"). None of the attacks (`attacks/codinhood-1.md` to `-7.md`) treats the bound. Attack 7 applies a black-hole bound on the number of species (its Sec. 1), which constrains masses and is not an entropy bound on a light-sheet. Nothing in the repository says what the framework gives.

## What the test asks
`constraints/entropy-bounds.md`: say what "entropy on a light-sheet" means in the theory, then derive S(L) ≤ A/4 for all light-sheets in the semiclassical limit, or show the area scaling of the state count. Special cases such as horizons are partial. A controlled violation on a genuine light-sheet is a fail.

## Does it get past the published stopping point
No. `synthesis/entropy-bounds.md` asks for S(L) ≤ A/4 derived without assuming a horizon area law as the definition of S(L), or a value for log N(A) with the states specified. This framework has neither.

## What the framework would have to compute
My judgment; no file supports it, and it supports no verdict.

The framework is unusual here because it requires many light species, and both sides of the bound depend on their number. The bound is A/4G with 1/G = (N₁ − g)/(12πℓ²), so A/4G = (N₁ − g) A/(48πℓ²). The entropy that matter can carry through a light-sheet grows with the plain number of species, N_s + N_w + N_v weighted by their degrees of freedom, not with N₁ = N_s(1 − 6ξ) + N_w − 4N_v. The two counts differ most for gauge vectors, which lower N₁, and for the Higgs option with large negative ξ, which raises N₁ with no new states.

```check
from math import pi
# SM + 3 nu: N_s = 4, N_w = 48, N_v = 12; plus 70 minimal scalars; g = 16 (attack 5)
N1 = 4 + 70 + 48 - 4 * 12
dof = (4 + 70) + 2 * 48 + 2 * 12          # helicity states
assert (N1, dof) == (74, 194) and abs(dof / (N1 - 16) - 3.34) < 0.01
assert abs((N1 - 16) / (48 * pi) - 0.385) < 1e-3      # A/4G in units of A / l^2
# Higgs option, no new field: xi = -2.14 raises N1 by 4 * 6 * 2.14 with the same 124 states
N1h = 4 * (1 + 6 * 2.14) + 48 - 48
assert abs(N1h - 55.4) < 0.1 and 4 + 96 + 24 == 124
```

So the task is definite: with the cutoff ℓ, compute the largest entropy the 194 (or 124) states can put on a light-sheet of area A, and compare with 0.385 A/ℓ² (at N₁ − g = 58). Whether the framework meets the bound is a number, not a matter of interpretation.

## What would change the verdict
- **To partial:** the comparison above done for a horizon (it is then the `bh-entropy` calculation).
- **To consistent or reproduces:** a derivation of S(L) ≤ A/4G on general light-sheets from the framework's rule, with matter entropy cut off at ℓ.
- **To in-tension:** a state of the light species, with all momenta below 1/ℓ, whose entropy on a light-sheet exceeds (N₁ − g) A/(48πℓ²). The Higgs option is where to look first.

## Sources
- `proposals/zero-action-gravity/proposal.md` (revision 3)
- `proposals/zero-action-gravity/attacks/codinhood-1.md` to `codinhood-7.md` (1–4: headers only; 5–7 in full)
- `constraints/entropy-bounds.md` (Statement and test sections), `synthesis/entropy-bounds.md` (shared failures and requirements), `project/framework-cell.md`
- No paper opened. Disclosure: I wrote the seven attacks.
