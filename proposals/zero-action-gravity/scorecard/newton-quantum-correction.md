# zero-action-gravity x newton-quantum-correction

- verdict: consistent
- framework: zero-action-gravity, revision 3

## Basis
`proposals/zero-action-gravity/proposal.md`: "`newton-quantum-correction`, `one-loop-gravity`: not computed." The repository holds one of the two ingredients. Prediction 3 gives the matter-loop part of the spin-2 propagator at Q ≪ 1/ℓ: a deviation from 1/Q² of (N₂Q²/(120π m_P²))(ln(1/(Q²ℓ²)) + κ̄), "fixed by the content". Its logarithm is a non-analytic term of the kind the test is about. The other ingredient, the loop of the metric itself in the scattering of two masses, is absent: the metric loop appears only in G (the number g) and, in the accepted result of task 2840, in the pole condition. None of the attacks (`attacks/codinhood-1.md` to `-7.md`) computes the potential. Nothing in the repository conflicts with the entry, which expects "41/(10π) from gravitons, plus computed terms for any other massless particles". Not derived, ingredients partly present, no conflict: **consistent**.

## What the test asks
`constraints/newton-quantum-correction.md`: compute the q² ln(−q²) term in the low-energy scattering of two heavy scalars, with the theory's own massless particles. Pass: 41/(10π) from gravitons plus computed terms for other massless particles.

## Calculation
A pointer for the development task, not a derivation that bears the verdict: it covers the spin-2 sector only and the Fourier transform is mine, not in the repository.

With the static potential's spin-2 part weighted 4/3, and the transform of ln(1/Q²) in three dimensions equal to 1/(2πr³), the kernel above adds to V = −(Gm₁m₂/r)[1 + … + c Għ/(c³r²)] the amount

$$c_{\rm matter,\ spin\text{-}2} = \frac{4}{3}\cdot\frac{N_2}{120\pi}\cdot 4\pi\cdot\frac{1}{2\pi} = \frac{N_2}{45\pi},$$

counting only species massless at the distance r.

```check
from math import pi
from fractions import Fraction as F
assert F(4, 3) * F(1, 120) * 4 * F(1, 2) == F(1, 45)       # coefficient of N2 / pi
graviton = 41 / (10 * pi)
photon   = 12 / (45 * pi)                                  # one gauge vector: N2 = 12
hidden   = 70 / (45 * pi)                                  # 70 massless minimal scalars (g = 16, attack 5)
assert abs(graviton - 1.305) < 1e-3 and abs(photon - 0.085) < 1e-3 and abs(hidden - 0.495) < 1e-3
assert abs((photon + hidden) / graviton - 0.444) < 2e-3
```

If the hidden scalars are massless, they shift the coefficient by some 44 % of the graviton's value from this sector alone. Unobservable (the entry's 3.4 × 10⁻⁴⁰ at 1 fm), but a definite number that separates this framework from general relativity with the Standard Model.

## Does it get past the published stopping point
`synthesis/newton-quantum-correction.md`:

1. **No approach computes the q² ln(−q²) term from its own dynamics.** Not past: the graviton part is not computed, and 41/(10π) would here be inferred from the low-energy Einstein term, the same universality argument the cells use.
2. **Extra light fields change the coefficient, and none is decoupled by a derivation.** The framework requires extra light fields and does not decouple them; their contribution is computable from its own kernel, which is a step beyond the cells.
3. **Where contact is made, it is not through scattering.** No scattering calculation here either.

The synthesis also asks for a gauge-independent coefficient with "no fitted or undetermined parameter". The matter part meets that (it depends on the content only); g does not enter this coefficient.

## What would change the verdict
- **Up to partial:** the full matter contribution, spin-0 sector included, for the massless content.
- **Up to reproduces:** the two-body scattering calculation with the induced propagator, giving 41/(10π) for the metric's loop and reproducing the classical 3G(m₁ + m₂)/(c²r) term.
- **Down to in-tension:** the unimodular rule or the induced kernel giving a graviton-loop coefficient other than 41/(10π) with only a massless graviton at low energy.

## Sources
- `proposals/zero-action-gravity/proposal.md` (revision 3)
- `proposals/zero-action-gravity/attacks/codinhood-1.md` to `codinhood-7.md` (1–4: headers only; 5–7 in full)
- `constraints/newton-quantum-correction.md` (Statement and test sections), `synthesis/newton-quantum-correction.md` (shared failures and requirements), `project/framework-cell.md`
- No paper opened. Disclosure: I wrote the seven attacks and the result of task 2840.
