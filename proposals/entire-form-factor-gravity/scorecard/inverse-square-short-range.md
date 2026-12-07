# entire-form-factor-gravity x inverse-square-short-range

- verdict: partial
- framework: entire-form-factor-gravity, revision 2

## Basis
`proposals/entire-form-factor-gravity/proposal.md` (revision 2) gives the static potential of a point mass as Φ(r) = −(Gm/r) f(Mr), with f(x) = (2/π)∫₀^∞ dk sin(kx) e^{−H(k²)}/k and the power-law form factor of [2, Eq. 41] with γ = 3. There is no light mode besides the graviton, so there is no Yukawa term: the departure from 1/r is the function f, which is 0.34 at Mr = 0.5, overshoots to 1.16 at Mr = 2.95 and is within 1% of 1 beyond Mr = 13.2. M is an input. **Partial**: the shape is derived and M is bounded below, but the test's own procedure for a non-Yukawa potential (recompute the torques) is not carried out, and M is not predicted.

## What the test asks
`constraints/inverse-square-short-range.md`: the potential between two masses at 10 µm to 10 mm, with (α, λ) for each light mode; for |α| = 1, λ < 38.6 µm; Newtonian gravity fits from 52 µm to 3.0 mm [1]. "Not comparable directly: power laws, many modes or screening; recompute the torques."

## Calculation
The framework's potential is in the "not comparable directly" class. Without the experiment's geometry, three criteria bracket the bound on M, each requiring |f − 1| below a tolerance at every separation from 52 µm up:

| Tolerance on Φ/Φ_N | needs Mr above | M above |
|---|---|---|
| 26% (the size at 52 µm of the excluded Yukawa, \|α\| = 1, λ = 38.6 µm) | 1.18 | 0.0045 eV |
| 10% | 3.81 | 0.014 eV |
| 1% | 13.2 | 0.050 eV |

The first row is the weakest reading, and agrees with the 0.004 eV that [3] quotes for the exponential form factor; the last is the proposal's criterion (0.047 eV, taken at 56 µm). The force, not the potential, is what a torsion balance measures; its departure is f − x f′, not computed here.

A difference from every Yukawa model: the departure changes sign. Between Mr = 1.82 and 4.69 gravity is stronger than Newton's, by up to 16% (at 2.94); below 1.82 it is weaker, and again from 4.69 (−7% near Mr = 6).

```check
from math import exp
hc = 1.9733e-7                                   # eV m
assert abs(exp(-52 / 38.6) - 0.26) < 0.002
for x, M in ((1.18, 0.0045), (3.81, 0.0145), (13.23, 0.0502)):
    assert abs(x * hc / 52e-6 / M - 1) < 0.01
assert abs(13.23 * hc / 56e-6 / 0.047 - 1) < 0.01
assert abs(hc / 38.6e-6 * 1e3 - 5.11) < 0.01     # the test's own 5.11 meV
```
(The values of Mr, the crossings 1.82 and 4.69 and the maximum at 2.94 are from the quadrature in the proposal's check block, rerun on a finer grid.)

## Does it get past the published stopping point
Against the three points of `synthesis/inverse-square-short-range.md`, "What the failures share":
1. "Nobody derives the potential between two masses at 10 µm–10 mm from the full theory." Passed at tree level: the potential is derived, with numbers.
2. "Where a mode or scale could reach the tested range, its mass or range is a free parameter." Not passed: M is an input.
3. "Agreement rests on new physics sitting at the Planck length, which is expected, not shown." Not relied on: M is bounded from the data and may be far below the Planck mass.

## What would change the verdict
- **Stays partial, sharper:** the torques recomputed with Φ = −(Gm/r) f(Mr) would turn the bracket 0.0045 to 0.050 eV into one bound on M.
- **To reproduces:** only if something fixed M.
- **To in-tension:** a measured Yukawa-type departure (one sign, exponential), which this framework cannot produce (its kill condition 3).
- **Pending attacks (tasks 3466, 3473, 3475):** none bears on this cell; it uses the tree-level potential only.

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2); `constraints/inverse-square-short-range.md`; `synthesis/inverse-square-short-range.md`; `project/framework-cell.md`.
1. Lee et al. 2020, as cited in the constraint entry. **Not opened** here; figures are the entry's.
2. Modesto 2012, arXiv:1107.2403. **Opened** for the proposal (Eq. 41); not reread.
3. Edholm, Koshelev & Mazumdar 2016, arXiv:1604.01989. **Opened** for the proposal; not reread.
- Disclosure: I wrote the proposal. The project checker was not run. Committed by the coordinator from submission 1029.
