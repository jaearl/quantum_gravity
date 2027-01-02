# qg: the project's shared functions

A number used in more than one file is computed once, here, and tested against a published value or a closed form. Check blocks and figure scripts import it instead of copying it, so a correction reaches every file that uses it.

```check
from qg.fields import STANDARD_MODEL_NU_R, n1, n2
near(n1(STANDARD_MODEL_NU_R), 4, rel=0)
near(n2(STANDARD_MODEL_NU_R), 292, rel=0)
```

## What is here

| Module | What it gives | Tested against |
|---|---|---|
| `qg.constants` | G, ħ, c, k_B; Planck length, mass and time | CODATA 2018 |
| `qg.fields` | Field content (`STANDARD_MODEL`, `STANDARD_MODEL_NU_R`); `n1`, `n2`, the weights a content gives 1/G and the Weyl-squared term in zero-action-gravity | the proposal's revision 3; `n2` = 120 × anomaly c |
| `qg.anomaly` | Trace-anomaly coefficients a and c of free scalars, Weyl fermions and vectors | Duff, arXiv:hep-th/9308075, Eqs. 30, 31 (opened; checked in task 3906) |
| `qg.newton` | The one-loop quantum correction to Newton's potential, 41/(10π) | `constraints/newton-quantum-correction.md` |
| `qg.heat_kernel` | Non-local form factors of the Weyl-squared term per species; the log kernel L(q) | Codello–Zanusso arXiv:1203.2034 via attack codinhood-2; F(0) and the closed-form constants κ |
| `qg.seeley_dewitt` | Local heat-kernel coefficients per field (scalar with ξ, Dirac, vector with ghosts): the R term and the curvature-squared terms, in three bases; the Riemann-cubed a3 on Ricci-flat backgrounds | Vassilevich, arXiv:hep-th/0306138, Eqs. 4.27, 4.28, 4.29, Table 1; Bern et al., arXiv:1507.06118, Eq. 10; Sen, arXiv:1205.0971, Eq. 2.27; `qg.anomaly`, `qg.fields.n1` |
| `qg.black_holes` | Hawking temperature and Bekenstein-Hawking entropy of Schwarzschild and Kerr black holes (SI and Planck units); Sen's logarithmic-correction coefficients per field and per ensemble | `constraints/hawking-temperature.md`, `constraints/bh-entropy.md`; Sen, arXiv:1205.0971, Eqs. 1.1–1.5, 2.35, 4.5 (212/45); the Smarr relation |

## Adding a function

Through a development task (workstream `development`, label `qg`):

1. Put it in the module it belongs to, or a new one. Its docstring names the source, with the equation number, and the conventions (units, signs, normalisation).
2. Add a test in `qg/tests/test_qg.py` that reproduces a **published** number with it: a value printed in a paper, not one you computed yourself. A closed form you derived counts only beside a published check.
3. Run `python -m unittest discover -s qg/tests -t .` (needs `pip install -r requirements-checks.txt`).
4. Plain Python, numpy, scipy, sympy and mpmath only. No files read or written, no network.

A change to `qg/` is reviewed with extra care, because every check block that imports it depends on it. Changing a function's value is a correction: say which files use it (`grep -rn "from qg" .`) and re-run their checks.
