# zero-action-gravity x cosmological-constant

- verdict: consistent
- framework: zero-action-gravity, revision 3

## Basis
`proposals/zero-action-gravity/proposal.md`, "Cosmological term": "The 1/ℓ⁴ term [1, Eq. 18] drops out at fixed √−g; Λ is an integration constant." Under "What it has been checked against" the proposal says "`cosmological-constant`: not passed [9, 10]", and kill condition 5 is "The 1/ℓ⁴ term gravitating after all [10]", where [10] (Padilla & Saltas) is marked "Abstract opened". So the framework has an ingredient that admits any Λ, the measured one included, and names the mechanism by which matter's vacuum energy would not gravitate. It derives neither: the statement is one sentence, with no calculation in the repository, and none of the attacks (`attacks/codinhood-1.md` to `-7.md`) tested it. Attack 5 confirms only that the unimodular rule has the tracefree field equations (its Sec. 2, citing Percacci). Nothing conflicts with the measurement, so: **consistent**.

## What the test asks
`constraints/cosmological-constant.md`: whether the theory has a solution with four large dimensions, Λ > 0 and matter, and what fixes Λ. Weak pass: admits the measured value, even as a free parameter. Strong pass: predicts it without tuning. Undecided: the value depends on an uncomputed choice.

## Calculation
Only the size of what the mechanism must remove (my estimate; the coefficient of the 1/ℓ⁴ term is set to one, so this is an order of magnitude).

```check
from math import pi
rho_obs = 1.13e-123                      # rho_Lambda / rho_Planck, constraints/cosmological-constant.md (Planck 2018)
l2 = 108 / (12 * pi)                     # (l / l_P)^2, last row of the proposal's table
assert abs(l2 ** 0.5 - 1.69) < 0.01
induced = 1 / l2 ** 2                    # 1/l^4 in Planck units, coefficient omitted
assert 0.1 < induced < 0.13 and 1e121 < induced / rho_obs < 2e122
```

The dropped term is about 10¹²² times the observed density. The whole hierarchy rests on the fixed volume element.

## Does it get past the published stopping point
`synthesis/cosmological-constant.md`: Λ is admitted and not predicted in six of seven approaches, and matter's vacuum energy is outside the calculation. On the first point this framework is in the same place: an integration constant is a free input. On the second it goes one step further in naming a mechanism, since the vacuum term is computed (the 1/ℓ⁴ term) and then claimed not to gravitate. The synthesis asks to "name the mechanism that stops it gravitating"; naming is done, showing is not. No positive-Λ solution with matter is exhibited: that a classical space-time dominates is "**assumed, not computed**" (rule 3).

## What would change the verdict
- **Up to partial:** a development file showing, in the unimodular rule with the metric at one loop, that the 1/ℓ⁴ term does not enter the tracefree equations, with the coefficient computed for the proposal's field content.
- **Down to in-tension:** the objection of the proposal's [10] carried through for this rule: radiative corrections regenerating a gravitating vacuum term, or the integration constant needing retuning at each order. That is kill condition 5.
- No route to the strong pass is in sight: nothing in the framework fixes the integration constant.

## Sources
- `proposals/zero-action-gravity/proposal.md` (revision 3)
- `proposals/zero-action-gravity/attacks/codinhood-1.md` to `codinhood-7.md` (1–4: headers only; 5–7 in full)
- `constraints/cosmological-constant.md` (Statement and test sections), `synthesis/cosmological-constant.md` (shared failures and requirements), `project/framework-cell.md`
- No paper opened. Disclosure: I wrote the seven attacks.
