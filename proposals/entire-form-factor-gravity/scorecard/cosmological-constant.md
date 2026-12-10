# entire-form-factor-gravity x cosmological-constant

- verdict: consistent
- framework: entire-form-factor-gravity, revision 2

## Basis
Λ is an input: `proposals/entire-form-factor-gravity/proposal.md` lists "M_Pl, Λ, M" under Inputs and its record says "`tensor-modes`, `cosmological-constant`: not addressed". The test's weak pass is "it admits Λ at the measured value, even as a free parameter", and nothing in the repository forces Λ ≤ 0 or a large value. Matter loops renormalise Λ (`proposals/form-factor-matter-loops/proposal.md`: with local matter the divergences stay in R, C², R² and Λ), so the value is tuned as in general relativity. **Consistent**, weak pass only, not derived; and one conflict with the framework's own rule 2 on this background, found in this cell and in board post 2760, is open.

## What the test asks
`constraints/cosmological-constant.md`: a solution with four large dimensions, Λ > 0 and matter, and what fixes Λ. Λ = 1.09 × 10⁻⁵² m⁻²; ρ_Λ^(1/4) = 2.24 meV.

## Calculation
- **The solution (argued).** On de Sitter space the Weyl and trace-free Ricci tensors vanish and R̄ is constant, so the form-factor terms reduce to F₁(0)R̄², which does not contribute to the trace of the field equations in four dimensions: R̄ = 4Λ as in general relativity.
- **The tuning.** The form factor softens the graviton, not matter. The electroweak scale's contribution, (100 GeV)⁴, is 4 × 10⁵⁴ times ρ_Λ: untouched.
- **Rule 2 on this background (derived here, not in an accepted file).** With the flat-space F₂ = M_p²(e^H − 1)/(2□) and F₃ = 0, the tensor operator on de Sitter space [1, Eq. 33] is (□ − R̄/6)·a_dS with a_dS = E − (ρ/z)(E − 1), E = e^{H(z)}, z = □/M², ρ = R̄/(6M²). The c₁,₀ term of Eq. 33 is dropped because for the power-law class H′(0) = 0, so the flat-space F₁(0) vanishes. For the measured Λ and M = 0.047 eV (revision 2's floor), ρ = 1.3 × 10⁻⁶³; a_dS has no zero on the real axis and a complex zero at z = 1.189 + 0.492i, |z| = 1.287 (and its conjugate). [1] requires that a "should not have any zeroes". The zero sits where the flat-space e^H is itself of order 10⁻⁶³; its place depends on ln ρ, so for any larger M it stays near |z| = 1.29.

```check
from cmath import log, exp, pi
def Ein(w):
    s, t = 0j, 1 + 0j
    for k in range(1, 300):
        t = t * w / k; s += (-1) ** (k + 1) * t / k
    return s
H = lambda z: 0.5 * Ein(z ** 8)
rho = 4 * 1.09e-52 * (1.97327e-7 / 0.047) ** 2 / 6
assert abs(rho / 1.28e-63 - 1) < 0.01
f = lambda z: H(z) - log(rho / (rho - z))
z = 1.189 + 0.492j
for _ in range(60):
    z = z - f(z) / ((f(z + 1e-7) - f(z)) / 1e-7)
E = exp(H(z)); a = E - (rho / z) * (E - 1)
assert abs(z - (1.18896 + 0.49196j)) < 1e-3 and abs(abs(z) - 1.287) < 1e-3
assert abs(a) < 1e-10 * abs(E) and 1e-64 < abs(E) < 1e-62
assert abs((1e11 / 2.24e-3) ** 4 / 4.0e54 - 1) < 0.01
```

## Does it get past the published stopping point
No. Of the needs in `synthesis/cosmological-constant.md` it meets the first (Λ is a parameter) and none of the others: matter's vacuum contribution is not computed or screened, and "a positive-Λ solution of its full dynamics, with matter, that lasts" is not shown; the complex zero above is a reason to doubt it until rule 2 is restated.

## What would change the verdict
- **To in-tension:** the complex zero of a_dS being a state (a growing mode on de Sitter space) with rule 2 as written.
- **To consistent without the caveat:** rule 2 restated on the background, F₂ = M_p²(e^H − 1 − 4R̄c₁,₀/M_p²)/(2(□ − R̄/6)) (board post 2760), in a revision.
- **To partial:** a mechanism that stops matter's vacuum energy gravitating; none is proposed.
- **Pending attacks (tasks 3466, 3473, 3475):** 3466 asks whether complex poles from loops are states; the same answer decides the zero above. The others do not bear on this cell.

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2); `proposals/form-factor-matter-loops/proposal.md`; `constraints/cosmological-constant.md`; `synthesis/cosmological-constant.md`; board post 2760.
1. Biswas, Koshelev & Mazumdar 2016, arXiv:1602.08475. **Opened** in part (ar5iv): Sec. 3.2, Eqs. 33 to 35.
- Disclosure: I wrote the proposal, the note and the board post. The project checker was not run. Committed by the coordinator from submission 1015 with M updated to revision 2's 0.047 eV and the check bounds re-set, as the peer review asked.
