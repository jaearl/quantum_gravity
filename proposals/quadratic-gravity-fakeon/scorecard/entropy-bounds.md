# quadratic-gravity-fakeon x entropy-bounds

- verdict: not-addressed
- framework: quadratic-gravity-fakeon, revision 1

## Basis
`proposals/quadratic-gravity-fakeon/proposal.md` does not name this test, has no state count (requirement 7, "not met") and no entropy result (requirement 8, "not derived"). It does not say what "entropy on a light-sheet" means in the framework. Nothing in the repository gives the framework's answer, so the verdict is **not-addressed**. The calculation below states the difficulty the framework would have to face, and the one case where ordinary physics already satisfies the bound.

## What the test asks
`constraints/entropy-bounds.md`: say what the entropy on a light-sheet is in the theory, and derive S(L) ≤ A/4 for all light-sheets in the semiclassical limit, or show the area scaling of the state count.

## Calculation
Two sizes. First, below the heavy masses the framework is general relativity with the Standard Model, and there the bound holds in the usual way: a ball of radiation of radius R that has not collapsed has energy below R/2G, so its entropy is at most of order (R/l_P)^{3/2}, far below A/4 = π(R/l_P)². For R = 1 m that is 10⁵² against 10⁷⁰. Second, the framework is a quantum field theory of the metric that stays weakly coupled above the Planck energy (f₂² of order 10⁻¹¹, proposal "Numbers"). A field theory's entropy in a box grows as (ER)^{3/4}, a black hole's as E²: the field-theory count stays below the hole's only if states of energy above R/2G are removed by collapse. Whether collapse does that when the gravitational coupling runs to zero at high energy is exactly the question the test asks, and the proposal is silent on it.

```check
from math import pi
lP = 1.616255e-35
x = 1.0 / lP                                         # R = 1 m in Planck lengths
S_gas, S_bound = (x * x / 2) ** 0.75, pi * x * x
assert 1e51 < S_gas < 1e53 and 1e70 < S_bound < 2e70 and S_gas / S_bound < 1e-17
# crossover: (R^2/2)^(3/4) = pi R^2 only at R = 0.036 Planck lengths
assert abs((0.5 ** 0.75 / pi) ** 2 - 0.036) < 0.001
f22 = 1.73e-11
assert f22 < 1e-10
```

## Does it get past the published stopping point
No. `synthesis/entropy-bounds.md` asks for S(L) ≤ A/4 derived "without assuming a horizon area law as the definition of S(L)", or a value for log N(A) with the states specified. The framework has neither. Against `zero-action-gravity` it is behind: that framework has `development/light-sheet-entropy.md` and an entanglement reading of the area term, both tied to its cutoff, which this framework removes.

The repository adds nothing to published work here.

## What would change the verdict
- **To consistent:** a development file showing that in this theory a region's states above the collapse threshold are removed, with the running of f₂ and f₀ included, so that the low-energy argument above extends to all energies.
- **To in-tension:** the opposite: a controlled family of states, on a genuine light-sheet, whose entropy exceeds A/4 because the high-energy theory is a weakly coupled field theory.

## Sources
- `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1); `proposals/zero-action-gravity/development/light-sheet-entropy.md` (named only); `constraints/entropy-bounds.md`; `synthesis/entropy-bounds.md`; `project/framework-cell.md`.
- No paper opened for this cell; the scaling argument is the standard one, from memory. Disclosure: I wrote the proposal. The project checker was not run.
