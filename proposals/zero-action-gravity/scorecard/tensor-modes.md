# zero-action-gravity x tensor-modes

- verdict: not-addressed
- framework: zero-action-gravity, revision 4

## Basis
`proposals/zero-action-gravity/proposal.md` names this test only in "`one-loop-gravity`, `hawking-temperature`, `tensor-modes`, `bh-unitarity`: not checked; files under review are not relied on." The proposal has no early-universe background, no initial state for perturbations and no spectrum. Nothing in it gives r.

Three files bear on the test indirectly. `attacks/codinhood-7.md` (Sec. 2) examines the option of meeting the content condition with no new field, through a Higgs curvature coupling ξ < −2.06 to −3.4. It concludes that this option "requires H ≲ 10⁸ GeV, tensor-to-scalar ratio below about 10⁻¹³, or else new fields"; revision 4 adopts this as prediction 3 and kill condition 7. For the other option, `development/hidden-scalars.md` (task 3135) sorts the hidden scalars by mass: heavy ones (H_I ≪ m ≲ 0.1/ℓ) are safe only if T_RH ≲ m/10 to m/20 (Step 2); light ones above about 4 × 10⁻¹² eV overclose for H_I near its bound (Step 3); the isocurvature limit is not established there (Step 4). And `development/de-sitter-tensors.md` (task 3171) shows that de Sitter space solves the framework's equations and that tensor modes on it are general relativity's to 10⁻⁷ at the largest allowed H (Results 1–3); it gives no inflation source and no r. So the repository does not say what the framework gives for r: **not-addressed**.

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

One thing in its files could become a model (my judgment; no file works it out). The induced action contains an R² term whose coefficient is fixed by the content and ℓ (rule 3; prediction 3, "No free curvature-squared parameter"). An R² term drives Starobinsky-type inflation; here its coefficient would not be fitted. Whether its size suits inflation, or its scalar mode propagates at fixed volume, is not computed.

## What would change the verdict
- **To consistent:** a development file stating the early-universe background the framework's equations admit and showing nothing conflicts with r < 0.036.
- **To partial or reproduces:** the scalar amplitude, tilt and r from the induced R² term at its content-fixed coefficient, with the initial state derived.
- **To in-tension:** that calculation giving r above 0.036 or a scalar amplitude far from the measured one with no free parameter left to adjust; or, for hidden scalars lighter than H_I only, isocurvature power above the microwave-background limits (`hidden-scalars.md`, Step 4: Planck β_iso < 0.038 gives f ≲ 3 × 10⁻⁴, illustrative).

## Sources
- `proposals/zero-action-gravity/proposal.md` (revision 4), `development/hidden-scalars.md` (Result, Steps 2–4), `development/de-sitter-tensors.md` (Result)
- `proposals/zero-action-gravity/attacks/codinhood-1.md` to `codinhood-7.md` (1–4: headers only; 5–7 in full)
- `constraints/tensor-modes.md` (Statement and test sections), `synthesis/tensor-modes.md` (shared failures and requirements), `project/framework-cell.md`
- No paper opened. Disclosure: I wrote the seven attacks.
