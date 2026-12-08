# entire-form-factor-gravity x kerr-ringdown

- verdict: consistent
- framework: entire-form-factor-gravity, revision 2

## Basis
Nothing in the repository computes a rotating solution or a quasinormal mode for this framework, so nothing is derived. The ingredients are there: with the proposal's choice F₃ = 0 (`proposals/entire-form-factor-gravity/proposal.md`, Inputs: "Set to zero here: **a choice**"), the terms added to Einstein's action are quadratic in the Ricci tensor and scalar, with functions of □ between them. Each term of their variation then carries at least one factor of the Ricci tensor or scalar, so a Ricci-flat metric, Kerr included, solves the vacuum field equations, and a perturbation with δR_μν = 0 solves the perturbed ones: general relativity's 220 mode is a mode of the framework with δf = δτ = 0. **Consistent**: that is a structural argument made in this cell (my judgment, not in an accepted file), not a computed spectrum, which the test calls "Vacuous".

## What the test asks
`constraints/kerr-ringdown.md`: the 220 mode's frequency and damping time for a spinning remnant of 60 to 70 solar masses, within δf = 0.02 ± 0.02; horizon area grows in mergers.

## Calculation
Two things the argument leaves open, with one number.
- **Is the remnant Kerr?** The proposal's static solution for a point source is not Schwarzschild: the potential is −(Gm/r)f(Mr), and f − 1 is of order 10⁻³ and still oscillating at Mr = 20, the end of the proposal's quadrature. A 65 solar-mass remnant has Mr_H = 2GmM = 4.6 × 10¹⁰ for M = 0.047 eV. The size of f − 1 there is not computed; the vacuum exterior may be Kerr exactly while the interior differs.
- **Extra modes.** Perturbations with δR_μν ≠ 0 obey an equation with the form factor on the Kerr background. On flat space it has no solutions (a has no zeros); on Kerr this is not examined.
- **Area increase:** not derived. The proof in general relativity uses the null energy condition, which the form-factor terms, read as an effective source, need not satisfy inside 1/M.

```check
G_sun = 1476.6                                  # G m_sun / c^2 in metres
MrH = 2 * G_sun * 65 * 0.047 / 1.97327e-7
assert abs(MrH / 4.6e10 - 1) < 0.01
```

## Does it get past the published stopping point
No. Against `synthesis/kerr-ringdown.md`, "What the failures share": no tensor mode of a rotating hole from the approach's own equations (here argued, not computed); the background put in, not obtained (here Kerr solves the equations by the argument, but whether collapse ends there is open); passing rests on the general-relativity limit (same position). Its needs, "the rotating black-hole solution from its own field equations" and δf, δτ "of the 220 gravitational mode", are met only if the argument holds for the physical remnant.

## What would change the verdict
- **To partial:** the field equations written out and Ricci-flat solutions verified term by term; then the perturbation equation for δR_μν on Schwarzschild, showing no additional modes at astrophysical frequencies.
- **To in-tension:** a mode of the δR_μν equation with frequency in the detector band, or F₃ ≠ 0 forced by consistency (kill condition 4), which changes the solution.
- **Pending attacks (tasks 3466, 3473, 3475):** 3475 asks whether F₃ is really free; if it is forced to be non-zero, Kerr is no longer a solution by this argument. The others do not bear on this cell.

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2); `constraints/kerr-ringdown.md`; `synthesis/kerr-ringdown.md`; `project/framework-cell.md`.
- No paper opened for this cell. I recall published statements that Ricci-flat metrics solve this class of equations; not opened, not relied on.
- Disclosure: I wrote the proposal. The project checker was not run. Committed by the coordinator from submission 1021 with the peer review's three remarks applied.
