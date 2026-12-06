# entire-form-factor-gravity x graviton-mass

- verdict: partial
- framework: entire-form-factor-gravity, revision 2

## Basis
`proposals/entire-form-factor-gravity/proposal.md` (revision 2, rule 2): the propagator is Einstein's divided by a(−k²), a = e^H, "As long as a(□) has no zeroes, these theories contain no new states as compared to GR". The massless pole keeps Einstein's residue and position, so the helicity-2 mode is massless with general relativity's dispersion relation, and there is no second spin-2 mode (derived, below). It is **partial**: flat background and tree level. Generation of waves is general relativity's only up to corrections in (ω/M)¹⁶, argued from the propagator and not derived as a waveform.

## What the test asks
`constraints/graviton-mass.md`: "Derive the low-energy dispersion relation of the helicity-2 mode at 10–1000 Hz". Pass: "massless, or mass below 1.92 × 10⁻²³ eV/c² with GR-like generation." "Not directly comparable: environment-dependent mass, altered generation, or several modes."

## Calculation
- **Dispersion.** a(□)□h = 0 with a free of zeros has the solutions of □h = 0: ω² = k², m_g = 0 exactly. A mass would be a zero of k²a(−k²) away from k² = 0; there is none. (See `scorecard/gw-speed.md`.)
- **Other modes.** None at tree level: no zero of a, and the spin-0 part has the same a (rule 2), so no scalar. This differs from `quadratic-gravity-fakeon`, which has two heavy poles to dispose of.
- **Generation.** The retarded field of a source is Einstein's with the source smeared over 1/M: T → e^{−H}T. For γ = 3, e^{−H} = 1 − (k²/M²)⁸/2 + …; at 1000 Hz and M = 0.047 eV, k²/M² is below 10⁻²⁰. **Argued**, linear order.
- **The scale M against the bound.** M is not a graviton mass, but for scale: 0.047 eV is 2.4 × 10²¹ times the bound.

```check
import math
hbarc = 1.973269804e-7                        # eV m
k = 2 * math.pi * 1000 / 2.998e8 * hbarc      # eV, a 1000 Hz wave
assert 1e-21 < (k / 0.047) ** 2 < 1e-20
assert abs(0.047 / 1.92e-23 / 2.4e21 - 1) < 0.03
import sympy as sp
z = sp.symbols('z')
assert sp.series(sp.exp(-z ** 8 / 2), z, 0, 9).removeO() == 1 - z ** 8 / 2     # e^{-H} with H = z^8/2 + ...
```

## What would change the verdict
- **To reproduces:** the dispersion relation on the observed background (Λ > 0, matter) and a waveform.
- **To in-tension or not comparable:** several modes after all: the complex zeros of the dressed propagator (pending attacks on `entire-form-factor-gravity` and `form-factor-matter-loops`) or of the de Sitter operator (pending note `form-factor-de-sitter`), if they are states.

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2); `constraints/graviton-mass.md`; `project/framework-cell.md`.
1. Biswas, Gerwick, Koivisto & Mazumdar 2012, arXiv:1110.5249. **Not opened** by me; the quotation and Eqs. 11, 13 through the proposal.
