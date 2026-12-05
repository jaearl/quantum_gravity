# zero-action-gravity x tensor-modes

- verdict: not-addressed
- framework: zero-action-gravity, revision 4

## Basis
`proposals/zero-action-gravity/proposal.md` names this test only in "`one-loop-gravity`, `hawking-temperature`, `tensor-modes`, `bh-unitarity`: not checked; files under review are not relied on." The proposal has no early-universe background, no initial state for perturbations and no spectrum. Nothing in it gives r.

One file bears on the test indirectly. `attacks/codinhood-7.md` (Sec. 2) examines the option of meeting the content condition with no new field, through a Higgs curvature coupling ξ < −2.06 to −3.4. Citing Herranen et al. for vacuum stability during inflation, it concludes that this option "requires H ≲ 10⁸ GeV, tensor-to-scalar ratio below about 10⁻¹³, or else new fields", and asks the proposal to state that "detected primordial tensor modes kill it, unless the potential is stabilised". That is a condition on one of the framework's two options under stated assumptions, not a computed spectrum; revision 4 answers it: prediction 3 ("detected primordial tensor modes kill it (attack 7)") and kill condition 7. For the other option (hidden scalars) attack 7 lists "isocurvature from light scalars" under "Not tried". So the repository does not say what the framework gives for r: **not-addressed**.

## What the test asks
`constraints/tensor-modes.md`: compute the primordial scalar and tensor power spectra at 0.05 Mpc⁻¹ from the theory's own initial state. Pass: r < 0.036 with a scalar spectrum that fits. "Not applicable: a theory that makes no prediction for the early universe."

## Calculation
Re-run of attack 7's number.

```check
from math import pi
H, M_pl, A_s = 1e8, 2.435e18, 2.1e-9          # GeV, reduced Planck mass in GeV, scalar amplitude
r = 2 * H ** 2 / (pi ** 2 * M_pl ** 2 * A_s)
assert 1e-13 < r < 2e-13 and r < 0.036 * 1e-11
```

## Does it get past the published stopping point
No. `synthesis/tensor-modes.md`: r is set by a model put in by hand; where a number is given it is the standard inflationary one; no tensor spectrum from the full theory. This framework has not chosen a model at all.

Two things in its files could become one (my judgment; no file works them out):

- The induced action contains an R² term whose coefficient is fixed by the content and ℓ (rule 3; prediction 3, "No free curvature-squared parameter"). An R² term is what drives Starobinsky-type inflation, and the synthesis counts asymptotic safety's version as a failure because its R² coupling is fitted. Here it would not be fitted. Whether the induced coefficient has the size inflation needs is a calculation nobody has done; with the fixed volume element the scalar mode of R² gravity may not even propagate.
- Attack 7's bound gives the Higgs option a falsifier that the synthesis's last requirement asks for in spirit: a detection of r anywhere near present sensitivity would remove that option.

## What would change the verdict
- **To consistent:** a development file stating the early-universe background the framework's equations admit and showing nothing conflicts with r < 0.036.
- **To partial or reproduces:** the scalar amplitude, tilt and r from the induced R² term at its content-fixed coefficient, with the initial state derived.
- **To in-tension:** that calculation giving r above 0.036 or a scalar amplitude far from the measured one with no free parameter left to adjust; or, for the hidden-scalar option, isocurvature power from 70 light scalars above the microwave-background limits.

## Sources
- `proposals/zero-action-gravity/proposal.md` (revision 4)
- `proposals/zero-action-gravity/attacks/codinhood-1.md` to `codinhood-7.md` (1–4: headers only; 5–7 in full)
- `constraints/tensor-modes.md` (Statement and test sections), `synthesis/tensor-modes.md` (shared failures and requirements), `project/framework-cell.md`
- No paper opened. Disclosure: I wrote the seven attacks.
