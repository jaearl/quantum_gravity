# zero-action-gravity x gw-speed

- verdict: consistent
- framework: zero-action-gravity, revision 5

## Basis
`proposals/zero-action-gravity/proposal.md` lists `gw-speed` with one other test as following from inputs: "`gw-speed`, `equivalence-principle`: inputs (assumption 5)", with assumption 5: "All matter sits on one metric: Lorentz invariance and universal coupling are inputs". The argument, from the files:

- Light is one of the N_v gauge vectors quantised on the metric g (rule 1); gravitational waves are perturbations of the same g. Both follow its null cone.
- About flat space the induced spin-2 propagator depends on Q² only and keeps a massless pole ("The propagator"; see the `graviton-mass` cell, where the deviation at 100 Hz is about 2 × 10⁻⁷⁹). A massless mode of a Lorentz-invariant propagator moves at the invariant speed.
- The cutoff is "covariant" and "stands for some Lorentz-invariant structure at ℓ, not given" (assumption 2).

So Δv = 0 about flat space, but as a consequence of an input, not as a derived number: the Lorentz invariance of the cutoff is assumed, and kill condition 4 is "No Lorentz-invariant structure reproducing the cutoff, or none that meets obligation (a)". The library entry asks for the speed on a cosmological background, relative to light. For de Sitter with H ≪ 1/ℓ the helicity-2 modes obey general relativity's equation and move on the metric's light cone (`development/de-sitter-tensors.md`, Step 2); the photon's propagation on that background is not computed with matter loops. None of the attacks (`attacks/codinhood-1.md` to `-7.md`) addresses propagation speed or reports a conflict. Not derived, ingredients present, nothing conflicting: **consistent**.

## What the test asks
`constraints/gw-speed.md`: derive the propagation speed of the gravitational-wave modes detectors respond to, at the event's frequency and relative to light, on a cosmological background. Pass: Δv/v_EM inside −3 × 10⁻¹⁵ to +7 × 10⁻¹⁶. A theory with equal speeds passes automatically; a frequency-dependent speed must also meet `graviton-mass`.

## Does it get past the published stopping point
`synthesis/gw-speed.md`:

1. **No Δv/v_EM computed in the full model with standard matter.** Not past. The framework does contain standard matter and gravity in one rule, which several approaches lack, but the number is not computed.
2. **Where light and gravity are compared, the model is restricted.** Here both would come from one calculation (the photon's self-energy from metric loops, and the metric's from matter loops), at the same order in 1/N. Not done.
3. **Where speeds can differ, a free parameter decides.** There is no Lorentz-violating coupling to set. The price is that the cutoff's covariance is unexplained.

`de-sitter-tensors.md` bears out the first of two framework-specific points: the Weyl term changes the tensor amplitude at order (Hℓ)² times a logarithm (Step 4) and the speed not at all. The second is still my judgment: the fixed volume element removes no tensor mode, so it should not change the speed.

## What would change the verdict
- **Up to partial:** the photon's propagation with matter loops on the same de Sitter background, to set beside the tensor modes' (`de-sitter-tensors.md`).
- **Up to reproduces:** the same on FLRW at 10–1000 Hz, with every extra mode's speed given.
- **Down to in-tension:** a demonstration that any structure reproducing the proper-time cutoff picks a frame; a Lorentz-violating correction at relative order (E ℓ)ⁿ would then have to be compared with the window.

## Sources
- `proposals/zero-action-gravity/proposal.md` (revision 5), `development/de-sitter-tensors.md` (Steps 2, 4)
- `proposals/zero-action-gravity/attacks/codinhood-1.md` to `codinhood-7.md` (1–4: headers only; 5–7 in full)
- `constraints/gw-speed.md` (Statement and test sections), `synthesis/gw-speed.md` (shared failures and requirements), `project/framework-cell.md`
- No paper opened. Disclosure: I wrote the seven attacks.
