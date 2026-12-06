# entire-form-factor-gravity x tensor-modes

- verdict: not-addressed
- framework: entire-form-factor-gravity, revision 2

## Basis
`proposals/entire-form-factor-gravity/proposal.md` has no early universe: no inflaton, and its rule a = c excludes the scalar that R² inflation needs. So r is not derived, and an inflaton would be matter put in by hand. What the framework would fix, once any inflaton is supplied, is a factor: published work on this class of actions gives the tensor power as the local value divided by the form factor at the graviton's pole [1, Eqs. 5.13, 5.47]. With the framework's power-law form factor that factor is at most 1, so r is never raised. **Not addressed**: the proposal's own record says "`tensor-modes`, `cosmological-constant`: not addressed", and nothing in the repository gives the framework's r; by the test this is its "Not applicable" case. The factor below is worked out in this cell from [1] as a lead; it is not in an accepted file.

## What the test asks
`constraints/tensor-modes.md`: r < 0.036 at 0.05 Mpc⁻¹ with a scalar spectrum that fits; "Not applicable: a theory that makes no prediction for the early universe".

## Calculation (a lead, not a result of revision 2)
Assumption (mine): rule 2 is stated on the background, so the tensor operator is (□ − R̄/6)e^{H(□/M²)}. Without that restatement the de Sitter operator has a complex zero near |□| = 1.29 M² (scorecard cell `cosmological-constant`). Then, with H_inf the Hubble rate and z = R̄/(6M²) = 2H_inf²/M²,

r = r_local × e^{−H(z)}, H(z) = ½Ein(z⁸) ≥ 0.

- r ≤ r_local for every M; for z ≫ 1, e^{−H} → 0.749 z⁻⁴.
- For any inflaton, r = [M²/(π²M̄²A_s)] z e^{−H(z)}, and z e^{−H} is at most 0.748 (at z = 0.856). So a detection at r = 10⁻³ would require M > 1.3 × 10¹³ GeV; in the framework's short-range window (M of order 0.05 eV) r is negligible.
- The tilt gains zH′(z) times d ln z/d ln k, which is not the slow-roll consistency value.

```check
from math import pi, log, exp, sqrt
def Ein(w):
    if w > 40: return 0.5772156649015329 + log(w)
    s, t = 0.0, 1.0
    for k in range(1, 400):
        t = t * w / k; s += (-1) ** (k + 1) * t / k
    return s
H = lambda z: 0.5 * Ein(z ** 8)
assert all(H(i / 50) >= 0 for i in range(1, 200))
assert abs(exp(-H(3.0)) * 81 - 0.749) < 1e-3
best = max((z * exp(-H(z)), z) for z in [i / 1000 for i in range(1, 3000)])
assert abs(best[0] - 0.748) < 1e-3 and abs(best[1] - 0.856) < 2e-3
Mbar, As = 2.435e18, 2.099e-9
assert abs(Mbar * sqrt(1e-3 * pi ** 2 * As / best[0]) / 1.3e13 - 1) < 0.02
```

## Does it get past the published stopping point
No. Against `synthesis/tensor-modes.md`, "What the failures share": (1) "r is set by a model put in by hand, not by the theory": here there is not even a model; an inflaton would be put in. (2) "Where a number is given, it is the standard inflationary one": the lead above would give one that is not, but only once an inflaton and the rule on a curved background are supplied, neither of which the framework has. (3) "No tensor spectrum from the full theory": same position.

## What would change the verdict
- **To consistent:** a revision that names an inflaton and states rule 2 on a curved background, so that the factor above belongs to the framework.
- **To partial:** r and the tilt then computed for that background (for instance giving up a = c for one scalar zero, as [2, Eqs. 34, 35] allows).
- **To in-tension:** rule 2 kept as stated on flat space, with the de Sitter zero then a ghost during inflation.
- **Pending attacks (tasks 3466, 3473, 3475):** none bears on this cell; 3466 (loop-induced poles) could add tensor states.

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2); `proposals/form-factor-matter-loops/proposal.md` (the form of H); `proposals/entire-form-factor-gravity/scorecard/cosmological-constant.md`; `constraints/tensor-modes.md`; `synthesis/tensor-modes.md`; `project/framework-cell.md`.
1. Koshelev, Modesto, Rachwał & Starobinsky 2016, arXiv:1604.03127. **Opened** in part (ar5iv): Eqs. 5.12 to 5.19, 5.46, 5.47.
2. Biswas, Koshelev & Mazumdar 2016, arXiv:1602.08475. **Opened** in part: Sec. 3.2.
- Disclosure: I wrote the proposal. The project checker was not run. Committed by the coordinator from submission 1032; references to a board post and to a note not in the repository are replaced by the accepted cosmological-constant cell, and "r = 0" reads "negligible".
