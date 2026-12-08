# entire-form-factor-gravity x bh-entropy

- verdict: not-addressed
- framework: entire-form-factor-gravity, revision 2

## Basis
The framework names no black-hole states (requirements row 7, "not met"), so steps 1 and 2 of the test are not attempted. What exists is a Noether-charge result, which the test classes as "not a count": `proposals/form-factor-horizon-entropy/proposal.md` applies the Wald formula of [1, Eq. 9] to this action and finds, for a horizon of the form −f dt² + dr²/f + r²dΩ²,

S/(A/4G) = 1 + α{−4F₁(□)G^t_t + 4F₃(□)f′/r} at the horizon,

with α the note's coupling in front of the quadratic terms. With the framework's choice F₃ = 0 the correction is the Einstein tensor at the horizon, of order e^{−(GmM)²} for the linear solution of the exponential form factor; for the power-law class of revision 2 its size is not computed. **Not addressed**: an entropy from the action, no count.

## What the test asks
`constraints/bh-entropy.md`: define the hole's states within the theory, count them or derive the entropy without the first law, and compare the leading term with A/4 including the coefficient.

## Calculation
None new. Two numbers from accepted files, for orientation:
- A horizon exists in the linear solution only for m above 0.73 M_Pl²/M (revision 2): 4.1 × 10²¹ kg if M is at 0.047 eV. Lighter objects have no horizon and no entropy of this kind.
- For a solar mass and M = 0.047 eV, GmM = 3.5 × 10⁸, so the horizon is in the regime where the solution is Schwarzschild to exponential accuracy (exponential form factor) and the Wald entropy is A/4G with F₃ = 0.

```check
hbarc = 1.97327e-7                                # eV m
GmM = 1476.6 * 0.047 / hbarc                      # G m / c^2 for the Sun in metres, times M
assert abs(GmM / 3.5e8 - 1) < 0.01
MPl_kg, MPl_eV = 2.1764e-8, 1.2209e28
assert abs(0.73 * MPl_kg * MPl_eV / 0.047 / 4.1e21 - 1) < 0.02
```

## Does it get past the published stopping point
No. Against `synthesis/bh-entropy.md`, "What the failures share": its point 3 ("The theory has not said what a black hole's states are in its own quantum variables") and point 2 ("Where ¼ comes out with no free parameter for a non-extremal hole, nothing is counted") both describe this framework. [1] concludes the area law holds exactly for this class; the note finds two correction terms and a free function F₃, which is progress on the Noether charge only.

## What would change the verdict
- **To partial:** a state space for the hole in the framework's variables with an entropy proportional to area.
- **To in-tension:** F₃ ≠ 0 forced by consistency with a coefficient that changes the leading term.
- **Pending attacks (tasks 3466, 3473, 3475):** 3475 is on `form-factor-horizon-entropy` itself (whether [1]'s Eq. 10 is really wrong and F₃ really free). The formula quoted in the Basis depends on its outcome; the verdict does not, since either way there is no count. 3466 and 3473 do not bear on this cell.

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2), `requirements.md`; `proposals/form-factor-horizon-entropy/proposal.md`; `constraints/bh-entropy.md`; `synthesis/bh-entropy.md`; `project/framework-cell.md`.
1. Conroy, Mazumdar & Teimouri 2015, arXiv:1503.05568. **Opened** for the note; not reread.
- Disclosure: I wrote the proposal and the note. The project checker was not run. Committed by the coordinator from submission 1010 with the peer review's two points applied.
