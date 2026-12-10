# entire-form-factor-gravity x gw-speed

- verdict: partial
- framework: entire-form-factor-gravity, revision 2

## Basis
In `proposals/entire-form-factor-gravity/proposal.md` the graviton propagator is Einstein's divided by a(−k²) = e^{H(k²/M²)}, with H entire and H(0) = 0 (rule 2). a has no zeros, so the only pole is at k² = 0, and there a = 1: a free gravitational wave obeys Einstein's linearised equation exactly, at every frequency. Matter is local and minimally coupled to the same metric, so light moves on the same null cone. On flat space the two speeds are equal (derived from the rule). **Partial**: derived on a flat background only; the test asks for a cosmological background with matter, and the framework has no result on one (its requirements row 5 is "not met").

## What the test asks
`constraints/gw-speed.md`: Δv/v_EM between −3 × 10⁻¹⁵ and +7 × 10⁻¹⁶ for the tensor mode at the event's frequency on a cosmological background. "A theory with equal speeds passes automatically."

## Calculation
**Flat space (derived from rule 2).** The dispersion relation of the helicity-2 mode is a(−k²)k² = 0, whose only solution is k² = 0 because a ≠ 0. Δv = 0 with no frequency dependence, for any M and any H in the class.

**De Sitter (my reading of [2], not a property of revision 2).** For this class of actions the tensor operator on a background of curvature R̄ is (□ − R̄/6)·a(R̄, □), and a "should not have any zeroes" [2, Eq. 33 and after]. The factor (□ − R̄/6) is Einstein's operator for a transverse traceless perturbation, so if the framework's rule were stated on that background the wave that detectors see would be Einstein's. Revision 2 states rule 2 on flat space only, and its requirements row 5 has [2] as not opened; what its flat-space functions give on de Sitter is not settled here (the scorecard cell `cosmological-constant` finds a complex zero, whose status is open).

**Matter plus Λ (estimate, not derived).** Corrections are of order (curvature)/M². With the proposal's floor M > 0.047 eV, H₀²/M² is below 1.0 × 10⁻⁶³: 47 orders inside the window if the coefficient is of order one.

```check
H0, M = 1.493e-33, 0.047
assert abs((H0 / M) ** 2 / 1.0e-63 - 1) < 0.02 and 7e-16 / (H0 / M) ** 2 > 1e47
```

## Does it get past the published stopping point
Against the three points of `synthesis/gw-speed.md`, "What the failures share":
1. "No cell reports Δv/v_EM at the event's frequencies computed in the approach's full model with standard matter." Passed on flat space only, where light and gravity share one null cone with the Standard Model minimally coupled.
2. "Where light and gravity are compared in one calculation, the model is restricted." The restriction here is the background.
3. "Where speeds can differ, a free parameter decides." Passed on flat space: the equality holds for every M and every H of the class.

## What would change the verdict
- **To reproduces:** the tensor wave equation on a matter-plus-Λ background derived from the rule, with the correction's coefficient.
- **To in-tension or contested:** loop corrections that add poles (pending attack, task 3466) giving a second tensor mode that detectors respond to; or zeros of the tensor operator on a curved background shown to propagate.
- **Pending attacks (tasks 3466, 3473, 3475):** 3466 as above; 3473 and 3475 do not bear on this cell.

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2), `requirements.md`; `constraints/gw-speed.md`; `synthesis/gw-speed.md`; `project/framework-cell.md`.
1. Biswas, Gerwick, Koivisto & Mazumdar 2012, arXiv:1110.5249. **Opened** for the proposal (Eqs. 11, 13 and the text after); not reread.
2. Biswas, Koshelev & Mazumdar 2016, arXiv:1602.08475. **Opened** in part: Sec. 3.2, Eqs. 31 to 35.
- Disclosure: I wrote the proposal. The project checker was not run. Committed by the coordinator from submission 1030; the reference to an unpublished board post is replaced by the accepted cosmological-constant cell.
