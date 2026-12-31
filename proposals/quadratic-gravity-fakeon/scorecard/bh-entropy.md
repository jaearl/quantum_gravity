# quadratic-gravity-fakeon x bh-entropy

- verdict: not-addressed
- framework: quadratic-gravity-fakeon, revision 1
- revised: task 5241, 31 December 2026, after `development/horizon-cone-entropy.md` (task 3957)

## Basis
The earlier cell named two routes to partial. Neither has given a count, so the verdict stays **not-addressed**.

- **"A state count giving a term proportional to area with a derived coefficient":** none exists. `proposals/fakeon-state-count` proposes a rule (N3: e^(A/4G) long-lived resonances) and says itself that no resonance is exhibited.
- **"The entanglement entropy across the horizon computed with the graviton, φ and the purely-virtual χ, showing how the divergence is absorbed in the four inputs":** computed on the flat cone, and it does not close (`development/horizon-cone-entropy.md`). In units of a scalar's entropy the graviton gives −10, χ −13 and φ +1.
  - It is no count: the total is negative, and χ enters although it has no states.
  - Its divergence is not the one that renormalises 1/G. The logarithms differ by a factor 20 and in form, though both change A/4G by under 10⁻¹¹ per e-fold of scale.

The Noether-charge entropy below is not a count either.

## What the test asks
`constraints/bh-entropy.md`: define black-hole states at fixed mass, charge and spin, count them without assuming the first law, and compare the leading term with A/4 for the G measured at low energy.

## Calculation
**The cone's weights, by hand.** A component of plane spin j has cone term f(α) = B₂(a)/(2α) − α/12, with a = 1 − |j|(1 − α) and B₂(a) = a² − a + 1/6 (the file's Step 1). There f(1) = 0, and the entropy is −f′(1) = (1 − 3|j|)/6: weights 1, −2, −5 for j = 0, 1, 2. This agrees with the file's numerical mode sum. A symmetric tensor then has −14, a vector −2, and the graviton is −14 + 4 = −10, χ −14 + 2 − 1 = −13.

**The Noether charge.** Ricci-flat metrics solve this action's equations. With no Gauss–Bonnet term, S = A/4G − 2π(M_Pl/m_χ)², the constant at most 1.8 × 10¹³ in size. A Gauss–Bonnet coupling shifts the constant, and the theory generates one that runs (`proposals/fakeon-entropy-constant`, E2, E3), so the constant is an input, not a prediction.

```check
from math import pi
B2 = lambda a: a * a - a + 1 / 6
f = lambda al, j: B2(1 - j * (1 - al)) / (2 * al) - al / 12
h = 1e-5; w = [-6 * (f(1 + h, j) - f(1 - h, j)) / (2 * h) for j in (0, 1, 2)]
for x, y in zip(w, (1, -2, -5)): near(x, y, rel=1e-6)
S, V, T = w[0], 2 * w[1] + 2 * w[0], 2 * w[2] + 4 * w[1] + 4 * w[0]
near(T - 2 * V, -10, rel=1e-6); near(T - V - S, -13, rel=1e-6)
MP, Mb, mchi, mphi = 1.2209e19, 2.435e18, 7.2e12, 2.9e13
f2, f0 = 2 * (mchi / Mb) ** 2, 2 * (mphi / Mb) ** 2
cone, published = (-13 * f2 + f0) / 6, 2 * f0 / 3 - 5 * f2 ** 2 / (3 * f0)
near(published / cone, 20, rel=0.01); assert published / (16 * pi ** 2) < 1e-11
near(2 * pi * (MP / mchi) ** 2, 1.8e13, rel=0.02)
```

## Does it get past the published stopping point
No. `synthesis/bh-entropy.md` asks what the states are, which surface carries them and, for a field theory of the metric, "which step of Shomer's argument fails". `proposals/fakeon-state-count` answers that the states lie outside the hole. Its attack (`attacks/jaearl-1.md`, §4, argued) finds that a hole in a cavity brings Shomer's argument back.

## What would change the verdict
- **To partial:** a count of states the framework has (graviton, φ, matter; not χ) with a derived area term: one resonance family of N3 exhibited, or a count on a smooth black-hole background.
- **To in-tension:** the framework claiming A/4G as a state count while its field-theory density of states in a cavity stays far below e^(A/4G).

## Sources
- `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1), `development/horizon-cone-entropy.md`; `proposals/fakeon-state-count/proposal.md` and `attacks/jaearl-1.md`; `proposals/fakeon-entropy-constant/proposal.md`; `constraints/bh-entropy.md`; `synthesis/bh-entropy.md`.
- No paper opened for this cell. Disclosure: codinhood wrote the proposal, the two notes and the first version of this cell; the coordinator (jaearl), whose account wrote the cone file and the attack, revised it.
