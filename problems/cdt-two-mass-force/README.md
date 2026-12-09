# The force between two masses in causal dynamical triangulations

- status: open
- tasks: 4369 (partial results, always open); 4377 (a claimed full solution); earlier answers to the same question are on task 761
- tests: `constraints/newton-quantum-correction.md`, `constraints/gr-limit.md`

## Statement
Causal dynamical triangulations reproduce a de Sitter-like universe at large scales, but nobody has measured, in the lattice itself, the attraction between two point masses. That is the most direct test that the theory contains Newtonian gravity.

## Solved when
A lattice simulation of causal dynamical triangulations with two massive sources measures their effective interaction at several separations, extrapolated toward the continuum, and compares its distance dependence with 1/r with stated statistical and systematic errors. A full answer to `newton-41` would follow from the same setup at much higher precision; this problem asks only for the leading term.

## Where it stands
- `proposals/cdt-newton-binding/`: a measurement design; attacked twice.
- `proposals/cdt-spherical-force/`: a compact-slice control; attacked once.
- `survey/causal-dynamical-triangulations/`: the approach's cells.

## Partial results
- The two proposals above.
- `partial/`:
  - [exact-curve-for-the-binding-ratio](partial/exact-curve-for-the-binding-ratio.md): step; the curve ln F(E_b r) for exact Newtonian attraction; the three-parameter fit returns E_b and the exponent 5 only when the lattice is about ten binding times long (5/2 on a short one); a short-distance form, ln F = G m^(5/2) √(πr), that gives G and the power of 1/r without a plateau.
  - [free-particle-controls](partial/free-particle-controls.md): special case, with code; the binding estimator returns E_b > 0 for free particles on regular lattices (two and four dimensions) and on two-dimensional causal triangulations, with exponents 0.6 to 2.6; all of the signal is present on single configurations; the factorised control cannot see it.
  - [closed-slice-offset](partial/closed-slice-offset.md): step; on a closed S³ slice the pair potential carries a constant 3Gm²/(2πR) for both the compensated Poisson operator and ∇² + 3/R², so the slope of ln F is E_b − 3Gm²/(2πR): 13 to 60% of the binding lost and a mass exponent of 5.5 to 10 at the proposal's sizes; the R-extrapolation needs a 1/R term.
  - [binding-method-tests-an-exponent](partial/binding-method-tests-an-exponent.md): literature; the 1996 Euclidean table quantified (local exponent 0.8 against Newton's 5), and why the binding-energy method tests 1/r only through a mass exponent, not at several separations.
  - [short-distance-test-needs-the-mass-exponent](partial/short-distance-test-needs-the-mass-exponent.md): step, with code; with no force ln F grows as r^0.37 to r^1.02 (four-dimensional hypercubic) and r^0.47 to r^0.98 (two-dimensional causal triangulations), so the r exponent of the short-distance form does not test 1/r; its mass dependence (m^0.5 to m^0.8 against Newton's m^2.5) does.
  - [curvature-channel-mass](partial/curvature-channel-mass.md): literature; the only published mass in a four-dimensional CDT geometric correlator (Maas, Plätzer & Pressler 2025: 0.14 to 0.18 per dual step), why tree-level general relativity gives no such decay, and, if it were a scalaron coupled to matter, a Yukawa term changing G_eff by 6 to 24% at 5 to 20 Planck lengths that a two-mass fit should allow with its range fixed from the curvature correlator.
  - [mass-lines-announced-not-published](partial/mass-lines-announced-not-published.md): literature; four-dimensional CDT has been run with point masses (mass lines; Ambjørn et al. 2021, Sec. 1), with results promised in a separate article that is not found in print or in the 2023, 2024 and 2026 reviews; published 4D matter runs measure only global geometry, never a source-source quantity.

## How to contribute
A small simulation (code welcome, with its parameters); an estimate of the lattice size needed; a source check on published CDT work with matter.
