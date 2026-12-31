# zero-action-gravity x tensor-modes

- verdict: not-addressed
- framework: zero-action-gravity, revision 6
- revised: task 5239, after `development/r2-inflation.md` (task 3771). Verdict unchanged.

## Basis
`proposals/zero-action-gravity/proposal.md` lists this test as "not checked". It has no early-universe background, no initial state and no spectrum, so nothing in it gives r: **not-addressed**. Four files bear on the test indirectly:

- `attacks/codinhood-7.md` (Sec. 2): the Higgs-ξ option "requires H ≲ 10⁸ GeV, tensor-to-scalar ratio below about 10⁻¹³, or else new fields" (now prediction 3 and kill condition 7).
- `development/hidden-scalars.md`: heavy hidden scalars are safe only if T_RH ≲ m/10 to m/20 (Step 2); light ones above about 4 × 10⁻¹² eV overclose for H_I near its bound (Step 3).
- `development/de-sitter-tensors.md`: tensor modes on de Sitter space are general relativity's to 10⁻⁷ at the largest allowed H (Results 1–3); no inflation source.
- `development/r2-inflation.md`: the framework's own R² term gives no inflation (below).

## What the test asks
`constraints/tensor-modes.md`: compute the primordial scalar and tensor power spectra at 0.05 Mpc⁻¹ from the theory's own initial state. Pass: r < 0.036 with a scalar spectrum that fits. "Not applicable: a theory that makes no prediction for the early universe."

## Calculation
Attack 7's number, re-run; then the scalaron mass, rederived from the one-loop coefficient.

```check
from math import pi
H, M_pl, A_s = 1e8, 2.435e18, 2.1e-9          # GeV, reduced Planck mass in GeV, scalar amplitude
r = 2 * H ** 2 / (pi ** 2 * M_pl ** 2 * A_s)
assert 1e-13 < r < 2e-13 and r < 0.036 * 1e-11
from math import e, sqrt
# each real scalar's loop gives (1/2)(1/6 - xi)^2 R^2 / (2 (4 pi)^2) per unit of L = ln(1/H^2 l^2); set equal to M_pl^2 R^2/(12 M^2)
for S, net, mass, c55 in ((74, 58, 5.06, 28.7), (4 * (1 + 6 * 2.15) ** 2, 39.6, 1.57, 1.88)):
    coeff = S / 36 / 4 / (16 * pi ** 2)
    assert abs(sqrt(1 / (12 * coeff)) / mass - 1) < 5e-3                 # M sqrt(L) / M_pl
    c = 2 * 55 * net / (3 * S)                                           # slow roll needs x ln(1/x) = c, x = H^2 l^2
    assert abs(c / c55 - 1) < 5e-3 and c > 1 / e                         # and the left side never exceeds 1/e
    assert 1e10 < 8 * 55 ** 2 / A_s / S < 2e11                           # factor by which S L falls short, at L = 1
```

## Does it get past the published stopping point
No. `synthesis/tensor-modes.md`: r is set by a model put in by hand. This framework has not chosen one.

**The R² route is closed.** This cell had asked whether the induced R² term, which has no free coefficient, could drive Starobinsky-type inflation. It cannot (`development/r2-inflation.md`, Results 1 to 3, derived): its scalaron mass is 5.1 or 1.6 M̄_Pl/√L, against the 1.3 × 10⁻⁵ M̄_Pl the measured amplitude needs, and no slow roll with 55 e-folds exists below the cutoff. The cell's in-tension condition, "a scalar amplitude far from the measured one with no free parameter left to adjust", would be met if that inflation happened (Result 4: 10¹⁰ to 10¹¹ times too large). It does not happen, and the proposal never claimed it, so there is no spectrum to conflict (my judgment, and that file's).

## What would change the verdict
- **To consistent:** a development file stating the early-universe background the framework's equations admit and showing nothing conflicts with r < 0.036.
- **To partial or reproduces:** a named source of inflation among the framework's fields, or a new one declared as an input, then the amplitude, tilt and r from it with the initial state derived. (The kernel at H of order 1/ℓ, where the local R² form fails, is not computed.)
- **To in-tension:** that spectrum missing the measured amplitude or r < 0.036; or, for hidden scalars lighter than H_I, isocurvature power above the limits (`isocurvature.md`, Result 3: closed above 2.5 to 6.3 × 10⁻¹⁸ eV × (0.036/r)²).

## Sources
- `proposals/zero-action-gravity/proposal.md` (revision 6), `development/hidden-scalars.md` (Result, Steps 2–4), `development/de-sitter-tensors.md` (Result), `development/r2-inflation.md` (Results 1–4, Steps 1–5)
- `proposals/zero-action-gravity/attacks/codinhood-1.md` to `codinhood-7.md` (1–4: headers only; 5–7 in full)
- `constraints/tensor-modes.md` (Statement and test sections), `synthesis/tensor-modes.md` (shared failures and requirements), `project/framework-cell.md`
- No paper opened; `r2-inflation.md` cites Planck 2018 VI as opened. Disclosure: codinhood wrote the previous version and the seven attacks; jaearl wrote `r2-inflation.md` and this revision.
