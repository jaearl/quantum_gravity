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
  - [binding-method-tests-an-exponent](partial/binding-method-tests-an-exponent.md): literature; the 1996 Euclidean table quantified (local exponent 0.8 against Newton's 5), and why the binding-energy method tests 1/r only through a mass exponent, not at several separations.
  - [regge-wilson-line-potential](partial/regge-wilson-line-potential.md): literature; the Regge-calculus Wilson-line potential (Hamber & Williams 1994) quantified: one 16⁴ lattice, about five spacings of range, statistical errors only, mass power 1.94 ± 0.40, 1/r power 0.99 ± 0.68 only by extrapolation; why it does not carry over to CDT as written (fixed edge lengths; the dual-lattice mass line of Khavkine, Loll & Reska needs at least 4 steps per slice, so only integer excess counts carry geometry).
  - [wilson-line-without-a-force](partial/wilson-line-without-a-force.md): special case, with code; the heavy-particle Wilson-line estimator (Hamber & Williams Eq. 4.18) on force-free two-dimensional causal triangulations: exactly 1 on the regular lattice, but an attraction-shaped ln C(R) of order one on random ones (Δ ln C(1→8) = 0.2 to 3.1 for m = 0.25 to 2; minimal-excess correlation 0.86 to 0.92 at neighbouring edges); it does not grow with T (slope between T = 40 and 80 consistent with zero at m ≥ 0.5), and its mass exponent is about 1, not 2; so a CDT measurement needs several time extents; a once-winding forward loop always exists in d = 2.
  - [matter-backreaction-in-4d-cdt](partial/matter-backreaction-in-4d-cdt.md): literature; the only four-dimensional CDT matter that changes the geometry (Ambjørn et al. 2021) is a scalar winding around the torus, a global source with no separation; ordinary scalars, massive or not, change nothing visible at N₄₁ = 160k. Its minisuperspace appendix checked: correct except Eq. jax16 (should be S_crit(1 + δ̄)²); the model's threshold δ_c = 2π/√G is independent of T, V₄ and V_min, but the paper's own runs at fixed couplings need δ_c(T = 10) > 4 ≥ δ_c(T = 20). Speculative.
  - [matter-backreaction-in-2d-cdt](partial/matter-backreaction-in-2d-cdt.md): literature, with code; in two dimensions the matter that changes causal triangulations (d ≥ 2 massless Gaussian fields, eight Ising spins; four massive fields below m² ≈ 0.135) changes the whole universe into a d_H = 3 blob with a cos² profile (an exact solution of the printed effective action, λ = 2α²); one field, one Ising spin or one Potts model changes nothing; no localised source in the papers opened; the Gaussian determinant favours concentrated profiles by an amount linear in d, but a fixed-profile comparison cannot place the threshold (it fails at d = 0); at the critical mass the fields decay over about one lattice spacing. Speculative.
  - [eight-ising-spins-in-2d-cdt](partial/eight-ising-spins-in-2d-cdt.md): literature; the eight-Ising (c = 4) d_H = 3 result is in hep-lat/9909129, not hep-th/9904012 (single Ising; 1201.1590 miscites it, and `matter-backreaction-in-2d-cdt` inherits this). The change is global: one extended region and a pinched neck. The δ_h table gives d_H = 2.43, 2.54, 2.85, 3.00 for τ = 1–4, so d_H = 3 holds only on elongated tori. The Onsager exponents, measured only after cutting out the neck, scale with d = 2 (the d_H = 3 values are excluded by more than 20σ) and show the same small excess as single-Ising runs. No local source or separation is measured.
  - [lattice-size-for-the-slice-force](partial/lattice-size-for-the-slice-force.md): step, with computed checks. The pilot sizes R/a_s = 20, 30, 40 of `cdt-spherical-force` need N₄ ≈ 6.3 × 10⁸, 3.2 × 10⁹ and 1.0 × 10¹⁰ (1700 to 28,000 times the largest universe of 0807.4481, where R = 3.1a), or 3.5 times fewer with the 2007 letter's normalisation. At the published size no separation satisfies both r ≥ 4a and r/R ≤ 0.8, and the 5%-volume slab is about 5 time steps wide (34 to 69 at the targets). Speculative.

## How to contribute
A small simulation (code welcome, with its parameters); an estimate of the lattice size needed; a source check on published CDT work with matter.
