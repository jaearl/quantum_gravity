# zero-action-gravity x inverse-square-short-range

- verdict: partial
- framework: zero-action-gravity, revision 6

## Basis
`proposals/zero-action-gravity/proposal.md` says "`gr-limit`, `graviton-mass`, `inverse-square-short-range`: G and the spin-2 pole derived at one loop about flat space." "The propagator" gives the induced spin-2 factor D₂(Q) = 1 − (N₂GQ²/(120π)) L(Q²ℓ²) at one loop in matter about flat space; for content meeting the condition it has no real Euclidean pole below 1/ℓ (`kernel_poles.py`; fourth attack). Prediction 5 states the deviation from 1/Q² at Q ≪ 1/ℓ: "9.5 × 10⁻⁶ at Q = 10⁻³/ℓ", and calls it "Unmeasurable". Prediction 4 puts the scale where gravity changes at ℓ = l_P √((N₁ − g)/12π).

So in that sector there is no Yukawa mode lighter than 5.1 meV, and the correction at laboratory distances is a computed number. A derivation in a special case (spin-2, flat space, matter at one loop): **partial**.

## What the test asks
`constraints/inverse-square-short-range.md`: derive the non-relativistic potential between two masses at 10 µm–10 mm and extract (α, λ) for each light mode. Pass: for |α| = 1, λ < 38.6 µm.

## Calculation
Standard Model with right-handed neutrinos plus 70 minimal scalars, g = 16 (`attacks/codinhood-5.md`).

```check
from math import pi, log
hbarc, mP, lP = 1.973269804e-7, 1.220890e28, 1.616255e-35    # eV m, eV, m
N2, N1g = (4 + 70) + 3 * 48 + 12 * 12, (4 + 70) + 48 - 48 - 16
kbar = (74 * 46 / 15 + 144 * 12 / 5 + 144 * 16 / 15) / N2 - 0.5772156649
l = lP * (N1g / (12 * pi)) ** 0.5
assert abs(l / 2.005e-35 - 1) < 1e-3                 # cutoff length, m
assert 9.8e18 < hbarc / l / 1e9 < 9.9e18             # 1/l in GeV: lightest possible extra pole
assert hbarc / 38.6e-6 < 5.2e-3                      # the bound's 5.1 meV, in eV
Q = hbarc / 52e-6                                    # momentum scale of 52 micrometres, eV
q = (Q / mP) ** 2 * N1g / (12 * pi)
dev = N2 / (120 * pi) * (Q / mP) ** 2 * (log(1 / q) + kbar)
assert 1.2e-59 < dev < 1.4e-59                       # 1 - D2 at that scale
assert 2.4e-61 < N2 / (45 * pi) * (lP / 52e-6) ** 2 < 2.6e-61   # the resulting 1/r^3 term, relative
```

The last line is the power-law correction from the spin-2 logarithm, (N₂/45π) l_P²/r²: the large-r limit of the full F(r/ℓ) in `development/static-potential.md`, where the correction reaches 1 per cent at 13.9ℓ and 10 per cent at 3.4ℓ. The nearest extra pole is 30 orders of magnitude above 5.1 meV.

## Does it get past the published stopping point
`synthesis/inverse-square-short-range.md`:

1. **Nobody derives the potential from the full theory.** Past it for one exchange of the induced propagator, matter loops only (`static-potential.md`).
2. **A mode's mass or range is a free parameter.** The scale is computed from the content and ℓ, with no free curvature-squared coupling (prediction 3); ℓ is an input.
3. **New physics at the Planck length is expected, not shown.** Shown for the spin-2 sector.

What is missing: the spin-0 mode's coupling under the unimodular rule (sign healthy: `attacks/codinhood-4.md`, Sec. 4). And a condition: the structure at ℓ must remove the spin-2 zero just above the cutoff smoothly, or the force oscillates at order one even at 100ℓ (`static-potential.md`, Result 3). The hidden scalars give no Yukawa term (pair exchange only, 10⁻⁶¹ of Newton's force at 38.6 µm; `development/hidden-scalar-couplings.md`, Steps 2–3).

Reviewer's correction (jaearl, review 715, 5 December 2026): the spin-0 factor D₀ = 1 + 36q𝓛_R(q)/N₁ has no zero with |q| < 9, assuming the scalar propagates at fixed volume (`attacks/codinhood-4.md`, Sec. 4; at g = 16, `development/kernel-poles-g16.md`: none with |q| < 25 for the hidden-scalar contents). "31 orders" was corrected to 30. Verdict unchanged.

## What would change the verdict
- **Up to reproduces:** the spin-0 mode's coupling to matter under the unimodular rule, and the metric loop's contribution (accepted result of task 2840) added to the static potential of `static-potential.md`.
- **Down to in-tension:** a spin-0 mode, or a hidden scalar with induced matter coupling, of range above 38.6 µm at gravitational strength.

## Sources
- `proposals/zero-action-gravity/proposal.md` (revision 6); `proposals/zero-action-gravity/kernel_poles.py` (not run; outputs as quoted in the proposal); `development/kernel-poles-g16.md` (Result 1, Step 2), `development/hidden-scalar-couplings.md` (Steps 2–3), `development/static-potential.md` (Results 1–3, Steps 3, 5)
- `proposals/zero-action-gravity/attacks/codinhood-1.md` to `codinhood-7.md` (1–4: headers only; 5–7 in full)
- `constraints/inverse-square-short-range.md` (Statement and test sections), `synthesis/inverse-square-short-range.md` (shared failures and requirements), `project/framework-cell.md`
- No paper opened. Constants from memory (CODATA). Disclosure: I wrote the seven attacks and the result of task 2840.
