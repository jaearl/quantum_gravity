# entire-form-factor-gravity x gw-speed

- verdict: partial
- framework: entire-form-factor-gravity, revision 2

## Basis
`proposals/entire-form-factor-gravity/proposal.md` (revision 2, rule 2) gives the propagator as Einstein's divided by a(−k²), with a = e^H entire and without zeros, and matter minimally coupled to the same metric (rule 1). So the only pole is at k² = 0, where a = 1: the wave detectors respond to moves on the light cone of the metric light moves on, at every frequency (derived, below). It is **partial**: flat background and tree level only. The test asks for a cosmological background, and nothing accepted in the repository gives the framework's wave equation there.

## What the test asks
`constraints/gw-speed.md`: "Derive the propagation speed of the gravitational-wave modes detectors respond to, at the frequency of the event and relative to light, on a cosmological background." Window: −3 × 10⁻¹⁵ ≤ Δv/v_EM ≤ +7 × 10⁻¹⁶. "A theory with equal speeds passes automatically."

## Calculation
The free equation for the helicity-2 field is a(□)□h = 0. Since a has no zeros, its solutions are those of □h = 0: ω = |k| exactly, group and phase velocity 1, no dispersion, at any frequency and not only for ω ≪ M. Light obeys □A = 0 in the same metric. Δv/v_EM = 0, inside the window.

The form factor does not act on a free wave at all: it multiplies the operator by a(0) = 1 on shell. It changes how sources produce the wave only at wavelengths of order 1/M (4.2 µm at M = 0.047 eV); at 100 Hz, k²/M² is below 10⁻²².

On an expanding background: **not derived** from accepted material. The pending note `proposals/form-factor-de-sitter` (submission 971) takes the de Sitter operator from arXiv:1602.08475: (□ − R̄/6) a_dS(□) h = 0. Its massless factor is general relativity's, so the speed is unchanged there; its second factor is the open question of that note.

```check
import math
hbarc = 1.973269804e-7                        # eV m
k = 2 * math.pi * 100 / 2.998e8 * hbarc       # eV, a 100 Hz wave
assert 1e-23 < (k / 0.047) ** 2 < 1e-22
assert abs(hbarc / 0.047 / 4.2e-6 - 1) < 0.01
assert -3e-15 <= 0.0 <= 7e-16
```

## What would change the verdict
- **To reproduces:** the tensor wave equation on a matter-plus-Λ background from the framework's action, with the speed read off.
- **To in-tension:** extra solutions on the observed background that detectors would respond to (the zeros of a_dS in the pending note), or a dressed pole with a different cone (pending attacks).

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2); `constraints/gw-speed.md`; `project/framework-cell.md`.
1. Biswas, Gerwick, Koivisto & Mazumdar 2012, arXiv:1110.5249. **Not opened** by me; Eqs. 11, 13 through the proposal.
