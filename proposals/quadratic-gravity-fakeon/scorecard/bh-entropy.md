# quadratic-gravity-fakeon x bh-entropy

- verdict: not-addressed
- framework: quadratic-gravity-fakeon, revision 1

## Basis
`proposals/quadratic-gravity-fakeon/proposal.md` says "Black-hole tests: not checked" and scores its requirements 7 and 8 "not met: no account of a hole's states" and "not derived". Nothing in the repository defines black-hole states in this framework or counts them. The calculation below gives the one thing the action does fix, the Noether-charge entropy of a Schwarzschild hole, and the test rules that out as an answer: not a count is "deriving S from the first law, or from the classical Euclidean action." So the verdict is **not-addressed**.

## What the test asks
`constraints/bh-entropy.md`: define black-hole states at fixed mass, charge and spin, count them without assuming the first law, and compare the leading term with A/4 for the G measured at low energy.

## Calculation
Not a count; recorded so that nobody repeats it. Ricci-flat metrics solve this action's field equations (the R² and C² terms contribute only through the Ricci tensor and the Bach tensor, both zero there), so Schwarzschild and Kerr are solutions. On a Ricci-flat background C² differs from the Euler density by terms that vanish, so the Weyl term's Noether charge is the Gauss–Bonnet one, a constant set by the horizon's topology; the R² term contributes 2αR = 0. With |β| = 1/(2m_χ²):

$$S = \frac{A}{4G} + 4\pi\beta M_{\rm Pl}^2 = \frac{A}{4G} \pm 2\pi\Big(\frac{M_{\rm Pl}}{m_\chi}\Big)^2 .$$

The constant is at most 1.8 × 10¹³ in size (its sign depends on the sign convention of β, not fixed here), against 1.05 × 10⁷⁷ for a solar mass. It equals the area term for a hole of 1.5 × 10²⁵ GeV, 26 grams. The relation of β to m_χ and the Gauss–Bonnet charge are standard results from memory, not opened.

```check
from math import pi, sqrt
MP, mchi = 1.2209e19, 7.2e12
const = 2 * pi * (MP / mchi) ** 2
assert abs(const / 1.8e13 - 1) < 0.02 and const / 1.05e77 < 1e-63
M_eq = MP * sqrt(const / (4 * pi))                    # A/4G = 4 pi (M/MP)^2 equals the constant
assert abs(M_eq / 1.5e25 - 1) < 0.03 and abs(M_eq * 1.7827e-27 / 0.026 - 1) < 0.03   # GeV to kg
```

## Does it get past the published stopping point
No. `synthesis/bh-entropy.md` asks what the states are, which surface carries them, and, for a quantum field theory of the metric, its high-energy density of states and "which step of Shomer's argument fails". This framework is such a theory, with couplings that stay small up to the Planck scale (proposal, "Numbers"), so the question applies to it directly and is not answered. `proposals/horizon-states-induced` names states for an induced-gravity framework; its rule needs 1/G to be induced and does not carry over, since here G is an input.

The repository adds the size of the Noether-charge constant for the masses fixed by inflation.

## What would change the verdict
- **To partial:** a state count giving a term proportional to area with a derived coefficient; or the entanglement entropy across the horizon computed with the graviton, φ and the purely-virtual χ, showing how the divergence is absorbed in the four inputs.
- **To in-tension:** the high-energy density of states of this theory shown to exceed that of black holes with no mechanism to reconcile them.

## Sources
- `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1); `proposals/horizon-states-induced/proposal.md`; `constraints/bh-entropy.md`; `synthesis/bh-entropy.md`; `project/framework-cell.md`.
- No paper opened for this cell. Disclosure: I wrote the proposal and `horizon-states-induced`. The project checker was not run.
