# entire-form-factor-gravity x newton-quantum-correction

- verdict: consistent
- framework: entire-form-factor-gravity, revision 2

## Basis
No file in the repository computes the q² ln(−q²) term of two-body scattering with this framework's vertices, so nothing is derived. The ingredients are there: `proposals/entire-form-factor-gravity/proposal.md` (revision 2, rules 2 and 3) has one massless helicity-2 pole with Einstein's residue, no other light gravitational mode, and a → 1 for k² ≪ M² with corrections of order (k²/M²)⁸. The entry's universality argument (the non-analytic term comes from massless particles at low energy) then gives general relativity's coefficient, as an **argument, not a derivation**. Nothing accepted conflicts with it. One restriction is particular to this framework and is computed below: the argument holds only at distances well beyond 1/M.

## What the test asks
`constraints/newton-quantum-correction.md`: "Compute the q² ln(−q²) term in the low-energy scattering of two heavy scalars, with the theory's own massless particles." Pass: "41/(10π) from gravitons, plus computed terms for any other massless particles."

## Calculation
Only the range of validity is computed; the coefficient is not.

- **Massless content.** The graviton and, from the Standard Model, the photon. The entry notes that other massless particles add their own 1/r³ terms; the framework would need the photon's, with its minimal coupling.
- **Where the argument can hold.** The loop that gives the 1/r³ term has momenta of order 1/r. The framework's propagator and vertices are Einstein's only for k ≪ M, and its tree-level potential is within 1% of Newton's only beyond r = 13.2/M (the proposal's "laboratory bound"). With M at its floor of 0.047 eV that is 55 µm. So the coefficient 41/(10π) can be claimed for r ≫ 55 µm at that M, and for all tested distances only if M is far larger. The entry's illustration at 1 fm lies inside 1/M for any M below 0.2 GeV.
- **Size there.** At 56 µm the quantum term is 1.1 × 10⁻⁶¹ of the Newtonian one, against a tree-level departure of 1%: at the distance where the framework first agrees with Newton, its own tree-level term exceeds the quantum term by 59 orders of magnitude.

```check
import math
hbarc = 1.973269804e-7                                   # eV m
assert abs(13.2 * hbarc / 0.047 / 55e-6 - 1) < 0.02      # 13.2/M at M = 0.047 eV, in metres
assert abs(hbarc / 1e-15 / 0.2e9 - 1) < 0.02             # 1/(1 fm) is 0.2 GeV
G, hbar, c = 6.67430e-11, 1.054571817e-34, 2.99792458e8
q = 41 / (10 * math.pi) * G * hbar / (c ** 3 * (56e-6) ** 2)
assert abs(q / 1.1e-61 - 1) < 0.05
assert 58.5 < math.log10(0.01 / q) < 59.5
```

## Does it get past the published stopping point
No (`synthesis/newton-quantum-correction.md`, "What the failures share"). Point 1: the term is not computed from the framework's own dynamics; the universality argument is used, as in the published approaches. Point 2 is better here: there is no extra light gravitational field to decouple at tree level (pending attacks, tasks 3466 and 3473, dispute the pole content at one loop). Point 3 does not apply.

## What would change the verdict
- **To partial or reproduces:** a development file with the one-loop scattering of two heavy scalars from the framework's vertices, showing 41/(10π) for r ≫ 1/M, and the photon's term.
- **To in-tension:** a different coefficient from that calculation, or a light pole from the dressed propagator that adds a long-range term.

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2); `constraints/newton-quantum-correction.md`; `synthesis/newton-quantum-correction.md`; `project/framework-cell.md`.
- No paper opened.
