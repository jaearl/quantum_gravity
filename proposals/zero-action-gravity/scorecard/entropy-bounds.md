# zero-action-gravity x entropy-bounds

- verdict: consistent
- framework: zero-action-gravity, revision 5
- revised: task 3141, after `development/light-sheet-entropy.md` (task 3133). Was not-addressed.

## Basis
The earlier cell asked for one number: the largest entropy the framework's species can put on a light-sheet, against A/4G = (N₁ − g)A/(48πℓ²). `development/light-sheet-entropy.md` computes it for a uniform thermal gas on a sheet that starts with zero expansion and runs to its caustic.

- **Fluid count** (its Result 1, Steps 1–3): S = (T/T\*) A/4G with (T\*ℓ)² = 7.5(N₁ − g)/(π⁴g_*), so T\* = 0.157/ℓ for the 70-scalar content and 0.165/ℓ for the Higgs-ξ content (ξ = −2.15, `development/kernel-poles-g16.md`).
- **Where the bound is guaranteed** (Step 5): the Flanagan–Marolf–Wald condition holds for T ≤ T\*/8 ≈ 0.02/ℓ; with the other constants their proof allows, T ≤ T\*/2 (review note 2 in that file).
- **The naive count exceeds the bound.** With all momenta below 1/ℓ it peaks at **1.66 and 1.51 times A/4G** for the two contents (Result 2, Step 4).
- **This is not a controlled violation** (Result 3, Step 5): wherever the count is at or above A/4G, the sheet is shorter than 2.7ℓ, under half the shortest allowed wavelength 2πℓ, so a fluid entropy density cannot be assigned to it.

## Why consistent
`project/framework-cell.md`: "not derived, but the framework has the ingredients and nothing in the repository conflicts with the test."

- **Ingredients:** G is fixed by the content and ℓ, and the species are listed, so both sides of the bound are numbers. In the one regime where a published proof applies, the framework satisfies its condition.
- **No conflict:** the test's fail is "a controlled violation on a genuine light-sheet". The only excess found is on sheets where the count is not defined.
- **Not partial:** the horizon case equals A/4G only if the vectors' contact term, the ξ term and the metric's share are counted with their signs (Result 4; `proposals/sector-entropy-positivity`). Counting bulk entanglement alone gives 2.52 and 1.92 times A/4G. That reading is not established.
- **Not reproduces:** no entropy on a light-sheet is defined (rule 4: "State space: **not constructed**") and no bound is derived.

## Does it get past the published stopping point
No. `synthesis/entropy-bounds.md` asks for S(L) ≤ A/4 derived without assuming the area law, or log N(A) with the states specified.

```check
from math import pi, sqrt
Tstar = lambda n1g, gs: sqrt(7.5 * n1g / (pi ** 4 * gs))        # in units of 1/l
a, b = Tstar(58, 182), Tstar(39.6, 112)
assert abs(a - 0.157) < 1e-3 and abs(b - 0.165) < 1e-3
assert abs(a / 8 - 0.0196) < 1e-4 and abs(b / 8 - 0.0206) < 1e-4
assert 2.7 < 2 * pi / 2                                          # sheet under half of 2 pi l
```

The ratios 1.66, 1.51, 2.52 and 1.92 are quoted from the development file, not recomputed here.

## What would change the verdict
- **To partial:** the horizon entropy shown to be A/4G with every share derived (the `bh-entropy` and `sector-entropy-positivity` question).
- **To reproduces:** a von Neumann entropy on the light-sheet defined in the framework, and S(L) ≤ A/4G derived for sheets longer than the cutoff wavelength.
- **To in-tension:** a state with all momenta below 1/ℓ, on a sheet longer than 2πℓ, whose entropy exceeds A/4G. Gauge vectors are where to look: each adds 2 to g_* and takes 4 from N₁.

## Sources
- `proposals/zero-action-gravity/development/light-sheet-entropy.md` (Result, Steps 1–6, review notes)
- `proposals/zero-action-gravity/proposal.md` (revision 5); `constraints/entropy-bounds.md`; `synthesis/entropy-bounds.md`; `project/framework-cell.md`
- No paper opened for this revision. Disclosure: I wrote the development file and the earlier cell.
