# zero-action-gravity x hawking-temperature

- verdict: not-addressed
- framework: zero-action-gravity, revision 4

## Basis
`proposals/zero-action-gravity/proposal.md` names this test only in "`one-loop-gravity`, `hawking-temperature`, `tensor-modes`, `bh-unitarity`: not checked; files under review are not relied on." No file computes emission from a black hole, and none of the attacks (`attacks/codinhood-1.md` to `-7.md`) treats it. The proposal's `bh-entropy` line cites entanglement entropy from abstracts and does not use or derive a temperature.

The framework does assume "Quantum field theory in curved space-time and its heat-kernel expansion" (assumption 1), so the textbook calculation on a prescribed Schwarzschild background is open to it. I do not score that as "consistent", for two reasons taken from the files. First, the framework "claims nothing at momenta |Q| ≥ 1/ℓ" (assumption 2), and whether the standard derivation survives a cutoff on near-horizon modes is exactly what the library entry asks to be addressed. Second, the background is not obtained: that a classical space-time dominates is "**assumed, not computed**" (rule 3). So nothing in the repository says what the framework gives.

## What the test asks
`constraints/hawking-temperature.md`: compute emission from a large, slowly evolving black hole without assuming the semiclassical answer. Pass: T = ħκ/(2πck_B) at leading order, with greybody factors and a stated size of corrections. A different leading temperature, or no radiation, fails "unless a reason is given why the trans-Planckian step fails".

## Does it get past the published stopping point
No. `synthesis/hawking-temperature.md` finds that the published calculations are of radiation on a prescribed background, leaving the dynamics that selects the background outside. The most this framework could do today is the same.

## What the framework would have to compute
My judgment; it supports no verdict.

- **The cutoff.** Show that a proper-time cutoff s ≥ ℓ² on matter loops leaves the outgoing flux thermal at κ/2π for a hole with radius much larger than ℓ, and give the leading correction in ℓ/r_s.
- **The species.** The temperature depends only on G and M, but the flux is summed over light species. The content condition needs many more than the Standard Model has.

```check
# helicity states: Standard Model + 3 right-handed neutrinos, then + 70 minimal scalars (g = 16, attack 5)
sm = 4 + 2 * 48 + 2 * 12
assert sm == 124 and (sm + 70) / sm > 1.56
# hidden states exceed the Standard Model's massless ones (photon 2; the gluons are confined)
assert 70 > 2
```

For a hole too cold to emit massive particles, the Standard Model radiates photons and, in the framework, gravitons; 70 massless hidden scalars would dominate the flux and shorten lifetimes by a large, computable factor (scalars also have the largest greybody factors; from memory of Page's results, not opened). This is a definite difference from general relativity with the Standard Model.

## What would change the verdict
- **To partial:** the temperature and flux derived on a Schwarzschild background with the cutoff in place, corrections stated.
- **To reproduces:** the same with the background derived from the induced equations, and greybody factors for the full content.
- **To in-tension:** the cutoff removing or altering the leading thermal flux for large holes, with no reason given.

## Sources
- `proposals/zero-action-gravity/proposal.md` (revision 4)
- `proposals/zero-action-gravity/attacks/codinhood-1.md` to `codinhood-7.md` (1–4: headers only; 5–7 in full)
- `constraints/hawking-temperature.md` (Statement and test sections), `synthesis/hawking-temperature.md` (shared failures and requirements), `project/framework-cell.md`
- No paper opened. Disclosure: I wrote the seven attacks.
