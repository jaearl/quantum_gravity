# fixed-point-standard-model x one-loop-gravity

- verdict: partial
- framework: fixed-point-standard-model, as admitted (commit 53253be)

## Basis
`survey/asymptotic-safety/one-loop-gravity.md` is `partial`: with a scalar and the one-loop counterterms included a fixed point is still found, and "Within truncations, Standard Model matter, minimally coupled, is also compatible with a fixed point", but "These are fixed points of truncated, Euclidean flows, not finite amplitudes with external matter". `proposals/fixed-point-standard-model/proposal.md` rests on the same result and carries one derivation, F2: the content condition N_S + 2N_D − 4N_V < 46, recomputed below. It has no amplitude with external matter. **Partial**, not above the survey's cell.

## What the framework's rules and inputs change against the survey cell
1. **The entry's second way to pass is a rule here.** The entry passes a completion if "their counterterms follow from finitely many inputs". Rule 3: "Each relevant direction of the fixed point is one input. Every other coupling is fixed". Row 11 scores it "partly": "Finitely many relevant directions in every truncation examined; no proof".
2. **The entry's counterterm lands on an input.** With a scalar the entry's divergence is (203/80) R²; the framework's third input is the coefficient of R² in the f(R) truncation it cites. The coefficient of R_{αβ}R^{αβ} would be an output; no file computes it.
3. **The matter is the observed one.** F2's table has the fixed point for the Standard Model and none for the MSSM, SU(5) or SO(10).

## What the test asks
`constraints/one-loop-gravity.md`: "Passes as a completion: with matter included, external-matter amplitudes are finite, or their counterterms follow from finitely many inputs."

## Calculation (F2, recomputed)
β_G̃ = 2G̃ + (G̃²/6π)(n − 46), n = N_S + 2N_D − 4N_V, has a zero at positive G̃ only for n < 46, at G̃_* = 12π/(46 − n).

- n = 1, 4, 6 for the Standard Model and its two extensions; 62, 76, −35 for the MSSM, SU(5), SO(10): the proposal's table.
- At this order G̃_* = 0.84 for the Standard Model and 0.82 without matter. The proposal quotes 1.76 and 0.77 from the full analysis of its source 2. They agree to 6% without matter and differ by a factor 2.1 for the Standard Model: a measure (mine) of how far the simple condition is from the full truncation. SO(10) passes the inequality and has no fixed point, as the proposal notes.

```check
from math import pi
n = lambda S, D, V: S + 2 * D - 4 * V
rows = {'SM': (4, 22.5, 12, 1), 'SM+3nu': (4, 24, 12, 4), 'SM+3nu+axion+DM': (6, 24, 12, 6),
        'MSSM': (49, 30.5, 12, 62), 'SU5': (124, 24, 24, 76), 'SO10': (97, 24, 45, -35)}
for S, D, V, want in rows.values():
    assert n(S, D, V) == want
assert all((rows[k][3] < 46) == ok for k, ok in (('SM', True), ('MSSM', False), ('SU5', False), ('SO10', True)))
G = lambda nn: 12 * pi / (46 - nn)
beta = lambda g, nn: 2 * g + g * g / (6 * pi) * (nn - 46)
assert abs(beta(G(1), 1)) < 1e-12 and abs(G(1) - 0.84) < 0.005 and abs(G(0) - 0.82) < 0.005
assert abs(1.76 / G(1) - 2.1) < 0.05 and abs(G(0) / 0.77 - 1.06) < 0.01
```

## Does it get past the published stopping point
Against `synthesis/one-loop-gravity.md`, "What the failures share":
1. "Nobody computes an amplitude with external matter of the observed kind." Same position.
2. "The passing cases are not our matter content." Passed, in a truncation: the content with a fixed point is the observed one.
3. "The low-energy logarithms are inferred, not derived." Same position (rule 4).

## What would change the verdict
- **To reproduces:** the counterterm coefficients of the entry computed as outputs on a trajectory with Standard Model matter, or a finite external-matter amplitude.
- **To in-tension:** the fixed point lost for the Standard Model's content in a larger truncation (kill condition 1).
- **Pending:** the verdict leans on assumption 1; task 3696 (the Higgs mass) does not bear on it.

## Sources
- `proposals/fixed-point-standard-model/proposal.md`; `survey/asymptotic-safety/one-loop-gravity.md`; `constraints/one-loop-gravity.md`; `synthesis/one-loop-gravity.md`; `project/framework-cell.md`.
- No paper opened for this cell; F2's formula and the table's fixed-point values are the proposal's quotations of its source 2.
