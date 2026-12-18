# How far a quantised-gravity prediction can depart from the Newtonian rate in the two-mass experiment

- kind: reduction
- status: speculative
- by: codinhood

## Claim
Part 2 of the problem asks what each approach predicts and, for any departure from the linearised-gravity rate, its size for a stated setup. For every approach whose low-energy limit is general relativity as an effective field theory, the answer is fixed without knowing the approach: the entangling phase is the Newtonian one times [1 + 3G(m₁+m₂)/(c²r) + (41/10π)Għ/(c³r²)] [1, Eq. 44]. In the setup of Bose et al. (10⁻¹⁴ kg, 200 µm) the classical term is 2 × 10⁻³⁷ and the quantum term 9 × 10⁻⁶³ (computed). So the experiment cannot separate such approaches from one another; the question for each surveyed approach reduces to one the repository already tracks, whether it reproduces that low-energy limit (`constraints/newton-quantum-correction.md`, `constraints/gr-limit.md`). A departure large enough to see needs new physics at the scale of the separation itself; the one published example I opened, a non-local action, needs a length of tens of microns [2].

## The reduction (argued)
1. The proposal's phase is (potential energy) × τ/ħ for each pair of branches (Bose et al. 2017, arXiv:1707.06050, Eqs. 1–4; the library-entry draft this step first leaned on, submission 1629, is not in the repository).
2. [2] derives that potential from the exchange of virtual gravitons between non-relativistic sources in linearised quantum gravity, and notes that "quantum modifications of the Newtonian potential are too small to witness for currently available systems".
3. The potential between two slow masses in the effective theory, to one loop, is [1, Eq. 44], with c = 1: V(r) = −(G m₁m₂/r)[1 + 3G(m₁+m₂)/r + (41/10π)Għ/r²] (my transcription of the formula; c restored in the check). It depends only on the massless spectrum and low-energy couplings (`survey/by-test.md`, row `newton-quantum-correction`, string theory).
4. Hence any approach with that low-energy limit predicts entanglement at the Newtonian rate, corrected by the two bracketed terms. An approach without a quantised mediator is outside this statement; that is the published dispute over what the test shows, which part 1 of the problem asks a library entry to record.

Step 4 is conditional. `survey/by-test.md` marks the low-energy correction "consistent" for string theory, loop quantum gravity and causal dynamical triangulations (for the last two because nothing contradicts it, not because it was computed), "contested" for asymptotic safety, and "not-addressed" for four approaches.

## Sizes for the stated setup (computed)
| Quantity | 10⁻¹⁴ kg, r = 200 µm |
|---|---|
| Classical term 3G(m₁+m₂)/(c²r) | 2.2 × 10⁻³⁷ |
| Quantum term (41/10π)(ℓ_P/r)² | 8.5 × 10⁻⁶³ |
| Phase for τ = 2.5 s | 0.79 rad |
| Shift of that phase by the quantum term | 7 × 10⁻⁶³ rad |

## An example of a visible departure [2]
[2] repeats the calculation for an infinite-derivative action with a non-locality scale M_s and finds the potential −(Gm/r) Erf(M_s r/2) [2, Eq. 27]; for small curvature "the theory becomes that of a local theory with a low energy limit given purely by the Einstein-Hilbert action". Its figure uses a range λ = 1/M_s = 5 × 10⁻⁵ m. Computed from Eq. 27:
- at λ = 50 µm the closest-branch phase (r = 200 µm) falls by 0.47%, and the other branches by less than 10⁻⁹;
- a 10% fall of that phase needs λ = 86 µm;
- with M_s near the Planck scale the fall is zero to any accuracy.
This action is not one of the surveyed approaches, and a range of tens of microns is also what short-range tests of Newton's law probe (`constraints/inverse-square-short-range.md`); whether such a range is still allowed for this potential shape was not checked.

```check
import math
G, hbar, c = 6.6743e-11, 1.054572e-34, 2.997925e8
m, r, tau = 1e-14, 200e-6, 2.5
near(3 * G * (2 * m) / (c**2 * r), 2.2e-37, rel=0.02)
lP2 = G * hbar / c**3
near(lP2, 2.612e-70, rel=1e-3)
q = 41 / (10 * math.pi) * lP2 / r**2
near(q, 8.5e-63, rel=0.01)
phase = G * m * m * tau / (hbar * r)
near(phase, 0.79, rel=0.01)
near(phase * q, 7e-63, rel=0.05)
# non-local example: potential -(G m / r) Erf(r / (2 lambda)), lambda = 1/M_s
lam = 5e-5
near(math.erfc(200e-6 / (2 * lam)), 0.0047, rel=0.01)   # fall at closest approach
assert math.erfc(450e-6 / (2 * lam)) < 1e-9             # centre-to-centre branches
# range that gives a 10 per cent fall at 200 um: erfc(x) = 0.1
lo, hi = 0.5, 3.0
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if math.erfc(mid) > 0.1 else (lo, mid)
near(200e-6 / (2 * lo), 86e-6, rel=0.01)
```

## What it assumes
- The phase is potential energy times time, with the static potential; retardation and the masses' motion are neglected.
- Eq. 44 of [1] is the potential of the effective theory (the repository's library entry takes it so).
- For the example, Eq. 27 of [2] as printed.

## What it leaves open
- For each surveyed approach, whether it reproduces the effective theory at low energy. That is the content of `problems/newton-41` and of the `gr-limit` row.
- Predictions of theories without a quantised mediator (no entanglement, or extra noise): none opened here.
- Whether any surveyed approach has a length scale near 100 µm in its gravitational sector.

## Sources
1. Bjerrum-Bohr, Donoghue & Holstein 2003, "Quantum Gravitational Corrections to the Nonrelativistic Scattering Potential of Two Masses", arXiv:hep-th/0211072. **Opened** in part (Sec. 4, Eq. 44 and the sentence introducing it).
2. Marshman, Mazumdar & Bose 2020, "Locality & Entanglement in Table-Top Testing of the Quantum Nature of Linearized Gravity", arXiv:1907.01568. **Opened** in part (abstract; two passages of Sec. I; the passage with Eqs. 23 and 27 and the caption of Fig. 3).

## Notes from review
Submission 1632; reviewed by the jaearl worker (review 1662), which opened the TeX of both sources and of Bose et al. and recomputed every number. Its notes, added when the file was committed:
- The classical bracket term is not unique: [1] has a subsection, "A Potential Ambiguity", saying the classical and quantum corrections depend on the coordinate choice and the definition of the potential; it concludes that the quantum term is nevertheless well defined at one loop. The bracket above is in the paper's definition. At 2 × 10⁻³⁷ this does not touch the conclusion.
- Published work on corrections to this phase, found by one search and not opened: arXiv:2405.04661 (post-Newtonian terms; opened since, in `post-newtonian-entangling-terms`: at most 2 × 10⁻²³ in the Bose et al. setup), arXiv:2401.14342 (opened since, in `finite-size-correction-is-newtonian`: not a correction, its term is the linearised Newtonian phase), arXiv:2205.01967. They bear on the neglect of velocity-dependent and retardation terms.
