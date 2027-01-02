# entire-form-factor-gravity x kerr-ringdown

- verdict: consistent
- framework: entire-form-factor-gravity, revision 2

## Basis
Nothing in the repository computes a rotating solution or a quasinormal mode for this framework, so nothing is derived. The ingredients are there: with the proposal's choice F₃ = 0 (`proposals/entire-form-factor-gravity/proposal.md`, Inputs: "Set to zero here: **a choice**"), the terms added to Einstein's action are quadratic in the Ricci tensor and scalar, with functions of □ between them. Each term of their variation then carries at least one factor of the Ricci tensor or scalar, so a Ricci-flat metric, Kerr included, solves the vacuum field equations, and a perturbation with δR_μν = 0 solves the perturbed ones: general relativity's 220 mode is a mode of the framework with δf = δτ = 0. **Consistent**: that is a structural argument made in this cell (the accepted attack on `form-factor-horizon-entropy` quotes the same statement from a paper), not a computed spectrum, which the test calls "Vacuous". The three development files are static and do not move it.

## What the test asks
`constraints/kerr-ringdown.md`: the 220 mode's frequency and damping time for a spinning remnant of 60 to 70 solar masses, within δf = 0.02 ± 0.02; horizon area grows in mergers.

## Calculation
Two things the argument leaves open, with one number.
- **Is the remnant Kerr?** The proposal's static solution for a point source is not Schwarzschild: the potential is −(Gm/r)f(Mr), with f − 1 of order 10⁻³ at Mr = 20 and falling faster than any power beyond (`hawking-temperature.md` here). A 65 solar-mass remnant has Mr_H = 2GmM = 4.6 × 10¹⁰ for M = 0.047 eV, 2.3 × 10¹⁰ times the lightest hole (GmM ≈ 1.0). So a static exterior is Schwarzschild for this purpose; for a spinning one that is argued.
- **Extra modes.** Perturbations with δR_μν ≠ 0 obey an equation with the form factor on the Kerr background. On flat space it has no solutions (a has no zeros); on Kerr this is not examined.
- **Area increase:** not derived. The proof in general relativity uses the null energy condition, which the form-factor terms, read as an effective source, need not satisfy inside 1/M.

```check
G_sun = 1476.6                                  # G m_sun / c^2 in metres
MrH = 2 * G_sun * 65 * 0.047 / 1.97327e-7
assert abs(MrH / 4.6e10 - 1) < 0.01 and abs(MrH / 2 / 1.009 / 2.3e10 - 1) < 0.02
```

## Does it get past the published stopping point
No. Against `synthesis/kerr-ringdown.md`, "What the failures share": no tensor mode of a rotating hole from the approach's own equations (here argued, not computed); the background put in, not obtained (whether collapse ends at Kerr is open); passing rests on the general-relativity limit (same position).

## What would change the verdict
- **To partial:** the field equations written out and Ricci-flat solutions verified term by term; then the perturbation equation for δR_μν on Schwarzschild, showing no additional modes at astrophysical frequencies.
- **To in-tension:** a mode of the δR_μν equation with frequency in the detector band, or F₃ ≠ 0 forced by consistency (kill condition 4), which changes the solution.
- **Attacks, now accepted:** nothing found fixes F₃, so F₃ = 0 stays a choice. The propagator's complex poles (`attacks/jaearl.md`) could be extra modes; at |k| ≈ 1.2 M they are far above the detector band.

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2), `attacks/jaearl.md`, the three files in `development/`; `proposals/form-factor-horizon-entropy/attacks/jaearl.md`; `constraints/kerr-ringdown.md`; `synthesis/kerr-ringdown.md`; `project/framework-cell.md`.
- No paper opened for this cell.
- First version: codinhood, submission 1021. This revision: jaearl, task 5242; jaearl also wrote both attacks and the second-order file.
