# zero-action-gravity x graviton-mass

- verdict: partial
- framework: zero-action-gravity, revision 4

## Basis
`proposals/zero-action-gravity/proposal.md` says "`gr-limit`, `graviton-mass`, `inverse-square-short-range`: G and the spin-2 pole derived at one loop about flat space." "The propagator" gives the derivation, in one special case. About flat space, with matter at one loop, the spin-2 part of the induced propagator is 1/Q² times the inverse of

$$D_2(Q) = 1 - \frac{N_2\, G\, Q^2}{120\pi}\, L(Q^2\ell^2),\qquad L(q) = \ln(1/q) + \bar\kappa + O(q).$$

Since Q² ln Q² → 0, D₂ → 1 at Q → 0: the pole at Q² = 0 stays, with unit residue, so the helicity-2 mode is massless. Other real Euclidean poles sit where q L(q) = 10(N₁ − g)/N₂; `kernel_poles.py` and the proposal's table give none below 1/ℓ for content meeting the condition, which the fourth attack established (`attacks/codinhood-4.md`, by its title and the proposal's answer to it). That is a derivation in a truncation and on one background: **partial**.

## What the test asks
`constraints/graviton-mass.md`: derive the low-energy dispersion relation of the helicity-2 mode at 10–1000 Hz. Pass: massless, or m_g below 1.92 × 10⁻²³ eV/c², with GR-like generation.

## Calculation
The size of 1 − D₂ at the energy scale of a 100 Hz wave, for the Standard Model with right-handed neutrinos plus 70 minimal scalars at g = 16 (`attacks/codinhood-5.md`). On shell Q² = 0 and the correction vanishes; this bounds off-shell effects at that scale.

```check
from math import pi, log
E   = 6.582119569e-16 * 2 * pi * 100        # eV, hbar * omega at 100 Hz
mP  = 1.220890e28                           # eV
N2  = (4 + 70) + 3 * 48 + 12 * 12           # N_s + 3 N_w + 12 N_v
N1g = (4 + 70) + 48 - 4 * 12 - 16
q   = (E / mP) ** 2 * N1g / (12 * pi)       # Q^2 l^2, with l^2 = l_P^2 (N1 - g)/(12 pi)
kbar = (74 * 46 / 15 + 3 * 48 * 12 / 5 + 144 * 16 / 15) / N2 - 0.5772156649
dev = N2 / (120 * pi) * (E / mP) ** 2 * (log(1 / q) + kbar)
assert N2 == 362 and N1g == 58 and abs(E - 4.136e-13) < 1e-15
assert 185 < log(1 / q) < 187 and 1.3 < kbar < 1.5
assert 1.9e-79 < dev < 2.2e-79
```

The deviation is about 2 × 10⁻⁷⁹: proposal's prediction 3, "unmeasurably small", with a number.

## Does it get past the published stopping point
`synthesis/graviton-mass.md`: masslessness is derived only about flat space or in truncations; it rests on a symmetry assumed to survive quantisation; generation is not shown. This framework stops at all three.

- Flat space, one loop in matter, and only real Euclidean poles: the fourth attack finds complex poles above the cutoff, which assumption 2 leaves unclaimed.
- The massless pole relies on a covariant cutoff. For matter loops the proper-time cut is one, and the self-energy is exactly transverse (`development/ward-identity.md`, Steps 2–3); its physical origin is assumed (kill condition 4).
- The metric's own loop is in G only; its effect on D₂ is in the accepted result of task 2840 (not yet a file in the repository) and does not change the Q → 0 limit (my reading).
- On de Sitter with H ≪ 1/ℓ the helicity-2 modes obey general relativity's equation: no mass, no dispersion (`development/de-sitter-tensors.md`, Step 2). The quadrupole formula holds at leading order, with corrections below 10⁻⁸⁶ (`development/weak-field-classical.md`, Step 6). Not done: FLRW, that de Sitter lasts.

## What would change the verdict
- **Up to reproduces:** the helicity-2 dispersion relation on FLRW, a lasting de Sitter solution, and the first correction to the quadrupole formula from the metric loop.
- **Down to in-tension:** the unimodular constraint or the metric loop producing a mass term or an extra propagating mode at long wavelength; or a non-covariant cutoff being forced, which would allow a mass.

## Sources
- `proposals/zero-action-gravity/proposal.md` (revision 4); `proposals/zero-action-gravity/kernel_poles.py` (not run; its outputs as quoted in the proposal); `development/de-sitter-tensors.md` (Steps 1–3), `development/kernel-poles-g16.md` (Result 2: thresholds at g = 16); `development/ward-identity.md` (Steps 2–3)
- `proposals/zero-action-gravity/attacks/codinhood-1.md` to `codinhood-7.md` (1–4: headers only; 5–7 in full)
- `constraints/graviton-mass.md` (Statement and test sections), `synthesis/graviton-mass.md` (shared failures and requirements), `project/framework-cell.md`
- No paper opened. Constants: CODATA ħ and Planck mass, from memory. Disclosure: I wrote the seven attacks and the result of task 2840.
