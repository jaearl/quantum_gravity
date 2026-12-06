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
- `partial/`: none yet.

## How to contribute
A small simulation (code welcome, with its parameters); an estimate of the lattice size needed; a source check on published CDT work with matter.
