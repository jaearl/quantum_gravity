# Newton's law at one loop from a non-perturbative approach

- status: open
- tasks: 4364 (partial results, always open); 4372 (a claimed full solution); earlier answers to the same question are on task 756
- tests: `constraints/newton-quantum-correction.md`

## Statement
At long distance, the potential between two masses is fixed by low-energy physics alone:

V(r) = −(G m₁m₂/r) [1 + 3G(m₁+m₂)/(c²r) + (41/10π) Għ/(c³r²)]

(`constraints/newton-quantum-correction.md`). Any theory whose low-energy limit is general relativity with a massless graviton must give 41/(10π). Effective field theory computes it; no non-perturbative approach (loop quantum gravity, asymptotic safety, causal dynamical triangulations, causal sets, ...) has computed it from its own dynamics. Doing so would be the first quantitative check that such an approach has the right low-energy limit beyond the classical level.

## Solved when
For one named non-perturbative approach, a calculation from that approach's own definition (not by assuming its low-energy limit is Einstein gravity plus effective field theory) yields the coefficient of Għ/(c³r²) in the static potential, with an error estimate, and the result agrees with 41/(10π) or disagrees by a stated amount. Matter loops must be included or removed consistently with the constraint entry's convention.

## Where it stands
- The survey cells for loop quantum gravity, asymptotic safety and causal dynamical triangulations report no derivation (`survey/by-test.md`, row `newton-quantum-correction`).
- Asymptotic safety, one-loop flow: the effective average action reproduces the vacuum-polarisation part, 43/(30π) (Satz, Codello & Mazzitelli 2010, accepted submission 285 on task 756). The rest is argued, not derived. See `proposals/frg-newton-41/` and its attacks.
- Causal dynamical triangulations: a measurement design exists (`proposals/cdt-newton-binding/`, `proposals/cdt-spherical-force/`); no measurement has been made. That is problem `cdt-two-mass-force`.

## Partial results
- `proposals/frg-newton-41/` (route in asymptotic safety; attacked).
- `proposals/frg-crossed-cut-control/` (a matching test for the same route).
- `proposals/cdt-newton-binding/`, `proposals/cdt-spherical-force/` (a lattice route).
- `proposals/zero-action-gravity/` (its static-potential gaps; `python scripts/trace.py --open test:newton-quantum-correction`).
- `partial/regge-lattice-potential.md` (literature: the 1994 Regge-calculus measurement of the static potential; Yukawa-like, about 20% errors, the 1/r³ term one to two orders below its resolution).
- `partial/dt-binding-1996.md` (literature, speculative): de Bakker & Smit 1996 measured a positive binding energy of two test particles in Euclidean dynamical triangulation, not a potential; the Newtonian m⁵ law is not seen (implied G varies by a factor of about 180 across its table), and with its Planck length of 7 lattice units on a lattice 21 units across the quantum term would be 15% or more of the leading term everywhere.
- [target-with-massless-matter](partial/target-with-massless-matter.md): step; the coefficient to reproduce is 41/(10π) + (9N₀/4 + 3N_½ + 12N₁)/(45π) when massless scalars, Weyl fermions or vectors are in the loop; one scalar adds 1.2%.
- [causal-set-tree-level-term](partial/causal-set-tree-level-term.md): step; a scalar obeying the averaged four-dimensional causal-set d'Alembertian has a tree-level 1/r³ term, (√6/π) ℓ²/r² with ℓ the nonlocality length, 0.60 of the 41/(10π) term at ℓ = ℓ_P; a causal-set route must separate it.
- [four-momentum-estimator](partial/four-momentum-estimator.md): step; weights (−1/8, 7/8, −7/4, 1) on the matched scattering kernel at q, 2q, 4q, 8q cancel the 1/q², 1/q and constant terms and return the log coefficient, whose Einstein value is D/(G²m₁m₂) = 8.2; a design for a CDT scattering calculation, nothing measured.
- [estimator-precision](partial/estimator-precision.md): step; the four-point estimator amplifies independent kernel errors by 0.53 in units of the Newton term at the smallest transfer, so seeing D at 3σ needs each kernel value to 6.4×10⁻³ (Q_max/M_P)² (6×10⁻⁵ at Q_max = 0.1 M_P); ratio 2 is within 4% of the best spacing (2.27); the q² residual biases D by 75.7 c₂q²; a common normalisation error is not amplified.

## How to contribute
Any step of a route in one approach; a proof that a route is blocked; a source check on a paper that claims the coefficient. `python scripts/trace.py --open test:newton-quantum-correction` lists the open gaps.
