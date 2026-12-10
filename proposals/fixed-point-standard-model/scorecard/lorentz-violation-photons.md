# fixed-point-standard-model x lorentz-violation-photons

- verdict: consistent
- framework: fixed-point-standard-model, as admitted (commit 53253be)

## Basis
The survey cell `survey/asymptotic-safety/lorentz-violation-photons.md` is `consistent`: "The entry passes automatically for exactly Lorentz-invariant theories. But Lorentz symmetry is imposed, not derived: breaking terms can consistently be set to zero at the fixed point, yet some correspond to relevant directions [2]." `proposals/fixed-point-standard-model/proposal.md` derives no photon dispersion relation, so this cell cannot score above the survey's. **Consistent**: by rule 4 the theory below k_tr "is general relativity with the Standard Model", whose photon has E = pc, and nothing in the repository conflicts.

## What the framework's rules and inputs change against the survey cell
1. **Where the symmetry is imposed is stated.** Rule 2: the effective average action contains "every local invariant" of a four-dimensional metric and the Standard Model fields. Terms that need a preferred frame are not invariants of that field content, so they are outside the theory space by definition. That is the survey's "imposed, not derived", made a rule.
2. **A consequence for the input count (my reading, not in an accepted file).** Rule 3 says "Each relevant direction of the fixed point is one input", and the Inputs list three gravitational ones. If Lorentz-breaking directions are relevant, as the survey reports from its source [3], then the count of three holds only inside the Lorentz-invariant theory space: enlarging it adds inputs, each of which must be set to zero to an accuracy fixed by experiment. The framework does not address this.
3. **No scale between the Fermi and Planck scales.** The entry's first-order limit is 1.0 × 10²⁰ GeV, 6 times the framework's k_tr = 1.6 × 10¹⁹ GeV (F3). So a first-order term of natural size at k_tr is excluded by the entry: the framework needs the breaking to be absent, not small.

## What the test asks
`constraints/lorentz-violation-photons.md`: the photon dispersion relation at 0.2 to 7 TeV; pass with "no energy-dependent speed, or E_QG,n above the limit" (n = 1: 1.0 × 10²⁰ GeV; n = 2: 6.9 × 10¹¹ GeV).

```check
assert abs(1.0e20 / 1.6e19 - 6.25) < 0.01 and 1.6e19 > 6.9e11
```

## Does it get past the published stopping point
No. Against `synthesis/lorentz-violation-photons.md`, "What the failures share":
1. "Nobody derives the photon's dispersion relation from the full dynamics." Same position.
2. "Where no effect is claimed, Lorentz invariance is an input, not an output." Same position; the synthesis lists asymptotic safety ("imposed, not derived"), and item 1 above says where.
3. "Where an effect is claimed, its scale or sign is free or depends on a chosen state." No effect is claimed.

## What would change the verdict
- **To partial:** the photon's self-energy on a trajectory from the fixed point with Standard Model matter, shown to depend on p² alone, in a stated truncation; or a proof that no Lorentz-breaking direction is relevant with that matter.
- **To in-tension:** a relevant Lorentz-breaking direction with Standard Model matter and no symmetry reason for its coupling to vanish, given item 3.
- **Pending attacks (tasks 3696, 3697):** 3697 bears on every cell of this framework; 3696 does not bear on this one.

## Sources
- `proposals/fixed-point-standard-model/proposal.md`; `survey/asymptotic-safety/lorentz-violation-photons.md`; `constraints/lorentz-violation-photons.md`; `synthesis/lorentz-violation-photons.md`; `project/framework-cell.md`.
- No paper opened for this cell; the statement about relevant Lorentz-breaking directions is the survey cell's report of its sources [2, 3].
- Disclosure: I wrote the proposal. The project checker was not run.
