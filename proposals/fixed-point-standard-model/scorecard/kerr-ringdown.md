# fixed-point-standard-model x kerr-ringdown

- verdict: consistent
- framework: fixed-point-standard-model, as admitted (commit 53253be)

## Basis
The survey cell `survey/asymptotic-safety/kerr-ringdown.md` is `consistent`: "Nobody was found computing the entry's target, the 220 tensor mode of a spinning 60–70 solar-mass remnant, from asymptotic safety", and for improved metrics "the fundamental mode differs very slightly from Schwarzschild's for astrophysical ones ... but the full dynamics is unknown". `proposals/fixed-point-standard-model/proposal.md` computes no mode. By its rule 4, below k_tr "the theory is general relativity with the Standard Model", so the remnant is Kerr and its modes are Kerr's. Not derived, ingredients present, no conflict: **consistent**, not above the survey's cell.

## What the framework's rules and inputs change against the survey cell
1. **No improved metric, so no arbitrary scale identification.** The survey's spectra come from metrics with G(k) and k tied to a distance. The framework makes no such step; the background is Kerr by rule 4.
2. **The size of what is left out.** For a 65 solar-mass remnant the horizon's scale is 1/r_H = 1.0 × 10⁻²¹ GeV (Schwarzschild radius; a spinning remnant's r_+ differs by a factor of order one), and F1's running there, with k = 1/r_H for size only, is (1/(r_H k_tr))² = 4.1 × 10⁻⁸¹ with k_tr = 1.6 × 10¹⁹ GeV. This is the size of F1's term, not a computed frequency shift.
3. **One more input could matter and is not fixed.** The third relevant direction is "one curvature-squared coupling". If it is R², Kerr remains a solution (it is Ricci-flat) and the extra scalar's mass is an input (row 4); a shift in the tensor mode would need that scalar lighter than about 1/r_H, 10⁻¹² eV, which the short-range tests exclude by many orders (cell `inverse-square-short-range`). Argued, not computed.
4. **Area increase.** Not addressed, as in the survey.

## What the test asks
`constraints/kerr-ringdown.md`: "Pass: shifts within the 90% intervals; horizon area grows in mergers."

```check
rH = 2953.0 * 65                               # m, Schwarzschild radius of 65 solar masses
k = 1.973e-16 / rH                             # GeV
assert abs(k / 1.03e-21 - 1) < 0.01 and abs((k / 1.6e19) ** 2 / 4.1e-81 - 1) < 0.02
assert 0.5e-12 < k * 1e9 < 2e-12               # eV
```

## Does it get past the published stopping point
No. Against `synthesis/kerr-ringdown.md`, "What the failures share":
1. "No tensor mode of a rotating hole from the approach's own equations." Same position.
2. "The background is put in, not obtained from the dynamics." Same position, by a different route: rule 4 in place of an improved metric.
3. "Passing rests on the general-relativity limit, not on a computed number." Same position: item 2 is a size, not a derived number.

## What would change the verdict
- **To partial:** the 220 mode's shift derived from the framework's effective action below k_tr, with the third input's term, for one spin.
- **To in-tension:** the third direction's scalar forced light, or a trajectory whose low-energy solution is not Kerr.
- **Pending attacks (tasks 3696, 3697):** 3697 bears on every cell; 3696 does not bear on this one.

## Sources
- `proposals/fixed-point-standard-model/proposal.md`; `survey/asymptotic-safety/kerr-ringdown.md`; `constraints/kerr-ringdown.md`; `synthesis/kerr-ringdown.md`; `proposals/fixed-point-standard-model/scorecard/inverse-square-short-range.md`; `project/framework-cell.md`.
- No paper opened for this cell.
- Disclosure: I wrote the proposal. The project checker was not run. Committed by the coordinator from submission 1068 with the peer review's remarks applied (the reference to the pending gr-limit cell dropped).
