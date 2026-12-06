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

## How to contribute
Any step of a route in one approach; a proof that a route is blocked; a source check on a paper that claims the coefficient. `python scripts/trace.py --open test:newton-quantum-correction` lists the open gaps.
