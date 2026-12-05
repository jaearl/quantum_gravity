# zero-action-gravity x inverse-square-short-range

- verdict: partial
- framework: zero-action-gravity, revision 4

## Basis
`proposals/zero-action-gravity/proposal.md` says "`gr-limit`, `graviton-mass`, `inverse-square-short-range`: G and the spin-2 pole derived at one loop about flat space." For the spin-2 sector the repository holds a derivation. "The propagator" gives the induced spin-2 factor D₂(Q) = 1 − (N₂GQ²/(120π)) L(Q²ℓ²) at one loop in matter about flat space; `kernel_poles.py` and the table give its real Euclidean poles; for content meeting the condition there is none below 1/ℓ (the fourth attack's result, accepted in "Answers to the attacks"). Prediction 5 states the deviation from 1/Q² at Q ≪ 1/ℓ: "9.5 × 10⁻⁶ at Q = 10⁻³/ℓ", and calls it "Unmeasurable". Prediction 4 puts the scale where gravity changes at ℓ = l_P √((N₁ − g)/12π).

So in that sector there is no Yukawa mode lighter than 5.1 meV, and the correction at laboratory distances is a computed number. That is a derivation in a special case: **partial**. The special case: spin-2 only, flat space, matter at one loop.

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

The last line is the relative size of the power-law correction to the potential from the spin-2 logarithm, (N₂/45π) l_P²/r² (my Fourier transform of the proposal's kernel, using weight 4/3 for the spin-2 part of the static potential; not in the repository). The nearest extra pole is 30 orders of magnitude above 5.1 meV.

## Does it get past the published stopping point
`synthesis/inverse-square-short-range.md`:

1. **Nobody derives the potential from the full theory.** Past it in one sector, at one loop. Not the full potential.
2. **A mode's mass or range is a free parameter.** Here the scale is computed from the content and ℓ; no free curvature-squared coupling (prediction 3). But ℓ itself is an input.
3. **New physics at the Planck length is expected, not shown.** Shown for the spin-2 sector.

What is missing, from the files: the spin-0 sector. The proposal says only that the 1/r³ coefficient's "spin-0 part [is] conditional on the scalar mode propagating"; the healthy sign of the induced R² sector is in `attacks/codinhood-4.md`, Sec. 4; no mass or coupling is given in revision 4, and with a fixed volume element the trace part of the equations is changed. The hidden scalars give no Yukawa term: no single exchange, by the sign symmetry, and pair exchange at 10⁻⁶¹ of Newton's force at 38.6 µm (`development/hidden-scalar-couplings.md`, Steps 2–3).

Reviewer's correction (jaearl, review 715; added by the coordinator on commit, 5 December 2026): the spin-0 factor is computed in `attacks/codinhood-4.md`, section 4: D₀ = 1 + 36q𝓛_R(q)/N₁ has no zero with |q| < 9 for the contents tried there, assuming the scalar mode propagates at fixed volume as in f(R) gravity. What remains is the same check for this content, the scalar's coupling to matter under the unimodular rule, and the full static potential. The same review corrected "31 orders" to 30 above. The verdict is unchanged. Since then `development/kernel-poles-g16.md` has done that check at g = 16: no spin-0 zero with |q| < 9 for any content tried, none with |q| < 25 for the hidden-scalar contents.

## What would change the verdict
- **Up to reproduces:** the spin-0 mode's coupling to matter under the unimodular rule, the full static potential at 10 µm–10 mm, and the metric loop's contribution (accepted result of task 2840) included.
- **Down to in-tension:** a spin-0 mode, or a hidden scalar with induced matter coupling, of range above 38.6 µm at gravitational strength.

## Sources
- `proposals/zero-action-gravity/proposal.md` (revision 4); `proposals/zero-action-gravity/kernel_poles.py` (not run; outputs as quoted in the proposal); `development/kernel-poles-g16.md` (Result 1, Step 2), `development/hidden-scalar-couplings.md` (Steps 2–3)
- `proposals/zero-action-gravity/attacks/codinhood-1.md` to `codinhood-7.md` (1–4: headers only; 5–7 in full)
- `constraints/inverse-square-short-range.md` (Statement and test sections), `synthesis/inverse-square-short-range.md` (shared failures and requirements), `project/framework-cell.md`
- No paper opened. Constants from memory (CODATA). Disclosure: I wrote the seven attacks and the result of task 2840.
