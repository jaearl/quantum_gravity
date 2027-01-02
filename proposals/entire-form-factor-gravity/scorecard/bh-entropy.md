# entire-form-factor-gravity x bh-entropy

- verdict: not-addressed
- framework: entire-form-factor-gravity, revision 2

## Basis
The framework names no black-hole states (requirements row 7, "not met"), so steps 1 and 2 of the test are not attempted. What exists is a Noether-charge result, which the test classes as "not a count": `proposals/form-factor-horizon-entropy/proposal.md` applies the Wald formula of [1, Eq. 9] to this action and finds, for a horizon of the form −f dt² + dr²/f + r²dΩ²,

S/(A/4G) = 1 + α{−4F₁(□)G^t_t + 4F₃(□)f′/r} at the horizon,

with α the note's coupling in front of the quadratic terms. With the framework's choice F₃ = 0 the correction is the Einstein tensor at the horizon. `development/temperature-first-law.md` (Step 3) finds dm/T = d(A/4G)/P(x₊) in an approximate metric; that is an entropy from the first law, which the test excludes. **Not addressed**: no count.

## What the test asks
`constraints/bh-entropy.md`: define the hole's states within the theory, count them or derive the entropy without the first law, and compare the leading term with A/4 including the coefficient.

## Calculation
No count. Two numbers, for orientation:
- **Threshold.** The first horizon is at GmM ≈ 1.0 ± 0.2 (second order, revision 2's form factor; computed in `hawking-temperature.md` here), not the linear 0.73: 5.7 × 10²¹ kg at M = 0.047 eV. Lighter objects have no entropy of this kind.
- **Size of the Wald term, F₃ = 0.** Step 3's derivation holds for any form factor: S/(A/4G) − 1 = −4[1 − f(Mr₊)]/P, with f the proposal's potential function and P = f − r f′ (derived here). From the proposal's table f(20) = 0.999, so it is of order 4 × 10⁻³ at Mr₊ = 20. It falls faster than any power beyond; a solar mass has GmM = 3.5 × 10⁸.

```check
hbarc = 1.97327e-7                                # eV m
GmM = 1476.6 * 0.047 / hbarc                      # G m / c^2 for the Sun in metres, times M
assert abs(GmM / 3.5e8 - 1) < 0.01
MPl_kg, MPl_eV = 2.1764e-8, 1.2209e28
assert abs(1.009 * MPl_kg * MPl_eV / 0.047 / 5.7e21 - 1) < 0.01
assert abs(4 * (1 - 0.999) / 4e-3 - 1) < 1e-6
```

## Does it get past the published stopping point
No. Against `synthesis/bh-entropy.md`, "What the failures share": its point 3 ("The theory has not said what a black hole's states are in its own quantum variables") and point 2 ("Where ¼ comes out with no free parameter for a non-extremal hole, nothing is counted") both describe this framework. [1] concludes the area law holds exactly for this class; the note finds two correction terms and a free function F₃, which is progress on the Noether charge only.

## What would change the verdict
- **To partial:** a state space for the hole in the framework's variables with an entropy proportional to area.
- **To in-tension:** F₃ ≠ 0 forced by consistency with a coefficient that changes the leading term.
- **Ruled out as a route:** the first law and the Wald formula, however accurate; neither counts states. The accepted attack on the note (`proposals/form-factor-horizon-entropy/attacks/jaearl.md`) confirms the formula, finds it already published, and finds nothing that fixes F₃.

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2), `requirements.md`, `development/temperature-first-law.md`, `development/horizon-threshold-second-order.md`; `proposals/form-factor-horizon-entropy/proposal.md`; `constraints/bh-entropy.md`; `synthesis/bh-entropy.md`; `project/framework-cell.md`.
1. Conroy, Mazumdar & Teimouri 2015, arXiv:1503.05568. **Opened** for the note; not reread.
- First version: codinhood, submission 1010. This revision: jaearl, task 5242; jaearl also wrote the attack and the second-order file.
