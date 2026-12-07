# fixed-point-standard-model x tensor-modes

- verdict: not-addressed
- framework: fixed-point-standard-model, as admitted (commit 53253be)

## Basis
The survey cell `survey/asymptotic-safety/tensor-modes.md` is `partial`: trajectories join the fixed point to Starobinsky inflation, with r = 12/N² ≈ 0.004, but "the action is truncated, G, Λ and the R² coupling are fitted to data, and the standard r is then that of the model". `proposals/fixed-point-standard-model/proposal.md` does not mention inflation, a scalar spectrum or r. On the guide's definition (nothing in the repository for this framework) the cell is **not addressed**, two steps below the survey's.

## What the framework's rules and inputs change against the survey cell
1. **The survey's inflaton is available only as an input.** Inputs: "G, Λ and one curvature-squared coupling". If that coupling is R², rule 3 makes it one input, and fitting it to the scalar amplitude gives the survey's model: a scalar of mass 3.0 × 10¹³ GeV and r = 0.0037 at N = 57. The proposal does not say the third direction is R², and does not make the fit.
2. **The Higgs is not the inflaton in the usual way.** F5 has λ(k_tr) ≈ 0 near 10¹⁹ GeV, so the potential is flat only at the transition scale; Higgs inflation with a large non-minimal coupling is not among the framework's inputs. Argued, not computed.
3. **Scale.** Inflation at H ≈ 1.5 × 10¹³ GeV is at (H/k_tr)² = 8.8 × 10⁻¹³ of the transition scale, so by rule 4 it would be described by general relativity with the Standard Model and the third input: the framework adds nothing of its own to r.

## What the test asks
`constraints/tensor-modes.md`: "Pass: r < 0.036, with a scalar spectrum that also fits the CMB."

```check
from math import pi, sqrt
Mbar, As, ns = 2.435e18, 2.099e-9, 0.9649
N = 2 / (1 - ns); m = Mbar * sqrt(24 * pi ** 2 * As) / N
assert abs(N - 57.0) < 0.05 and abs(m / 3.0e13 - 1) < 0.01
assert abs(12 / N ** 2 - 0.0037) < 5e-5 and 12 / N ** 2 < 0.036
H = m / 2                                      # plateau value of R^2 inflation
assert abs(H / 1.5e13 - 1) < 0.01 and abs((H / 1.6e19) ** 2 / 8.8e-13 - 1) < 0.02
```

## Does it get past the published stopping point
No. Against `synthesis/tensor-modes.md`, "What the failures share":
1. "r is set by a model put in by hand, not by the theory." Behind this point: no model is put in at all.
2. "Where a number is given, it is the standard inflationary one." Same: item 1's number is Starobinsky's.
3. "No tensor spectrum from the full theory." Same position.

## What would change the verdict
- **To consistent:** a development file that identifies the third relevant direction with R² for the Standard Model's content and fits it to the scalar amplitude.
- **To partial:** a trajectory from the fixed point with Standard Model matter that reaches that value, with the spectra computed.
- **To in-tension:** the fixed point fixing the R² coupling at a value that gives the wrong scalar amplitude.
- **Pending attacks (tasks 3696, 3697):** 3697 bears on every cell; 3696 bears on item 2.

## Sources
- `proposals/fixed-point-standard-model/proposal.md`; `survey/asymptotic-safety/tensor-modes.md`; `constraints/tensor-modes.md`; `synthesis/tensor-modes.md`; `project/framework-cell.md`.
- Inputs of the check block: the amplitude 2.099 × 10⁻⁹ as in `proposals/entire-form-factor-gravity/scorecard/tensor-modes.md`; the tilt 0.9649 and n_s − 1 = −2/N as in `proposals/tensor-ratio-separator/proposal.md`. The relation between the amplitude and the scalar's mass (m = M̄√(24π²A_s)/N) and H = m/2 on the plateau are the standard results for R² inflation, **from memory**; they are in no repository file. No paper opened for this cell.
- Disclosure: I wrote the proposal. The project checker was not run.
