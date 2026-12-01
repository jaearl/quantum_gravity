# One length: horizon entropy fixes how much Λ fluctuates in causal set theory

- id: one-length
- status: speculative

## The idea
Causal set theory builds space-time from discrete elements, and the spacing ℓ between them, in Planck lengths, is its one basic number. Two of the theory's best-known results each depend on that number. One is the entropy of a black hole, found by counting elements near the horizon. The other is a cosmological constant that fluctuates because the number of elements in a volume fluctuates. Each result has been used separately to say what ℓ is. I propose that they must agree, which removes ℓ and leaves a relation with no free parameter. Put to the published numbers, the relation fails by a factor of about 24 to 160, so at least one of the two results needs changing.

## Assumptions
1. Elements are sprinkled into space-time at one per ℓ⁴, with Poisson fluctuations.
2. The same ℓ enters horizon counting and cosmology.
3. A horizon of area A has entropy S = σA/ℓ², with σ a pure number that a horizon count determines, and S = A/(4ℓ_p²). Here ℓ_p = √G and ħ = c = k_B = 1.
4. Λ and the four-volume V are conjugate, and the state saturates the uncertainty relation, so ΔΛ/(8πG) = ½/ΔV, with ΔV = ℓ²√V [1, Eqs. 3.5–3.6]. Λ's mean is zero.
5. V is the volume of the past light cone, as in "Model 1" [1, 2].

## Mathematical structure
- From 3: **ℓ² = 4σ ℓ_p²**.
- From 4: ΔΛ = 4π(ℓ_p/ℓ)²/√V = 8πα/√V, with **α = ½(ℓ_p/ℓ)²** [1, Eqs. 3.6, 3.9, 3.13].
- Eliminating ℓ: **α σ = 1/8**.

σ is calculable from causal sets alone. α is measurable from the expansion history. Neither can be adjusted. Other unknown factors (the action per element, and what volume to use) enter as α → μα/√v, with μ the size of one element's contribution and v the factor multiplying V. The bare relation is μ = v = 1.

## The numbers (computed from the cited values)

| Horizon count | ℓ/ℓ_p | σ | α predicted |
|---|---|---|---|
| Horizon molecules, Schwarzschild simulation [3, Eqs. 43–44] | 0.603 | 0.091 | **1.4** |
| Maximal elements, spherical bound in flat space [4] | 6^(1/4) = 1.57 | 0.61 | **0.20** |

| What cosmology says | α | ℓ/ℓ_p | σ needed |
|---|---|---|---|
| Supernova fit, Model 1 [2, Eq. 4.5] | 0.0085 ± 0.0017 | 7.7 (7.0–8.6) | **15** (12–18) |
| Range quoted from Ahmed et al. [5, Sec. 2.1] | 0.01–0.02 | 7.1–5.0 | 13–6 |

**Normalisation check (computed).** For matter domination the past light cone has H⁴V = (4π/3)·16·B(9,4) = 0.034, so the typical |Ω_Λ| = 8πα/(3H²√V) = 46α. An Ω_Λ of 0.7 then needs α of about 0.015, inside the fitted range, so the fits use the same α.

The predicted α is 24 times (spherical bound) or 160 times (molecules) the fitted one, giving |Ω_Λ| of about 9 or 60. In [1]'s simulations 535 of 10,000 universes reach today at α = 0.012, and fewer than 10 at 0.02; the rest hit negative H².

Read the other way: with α = 0.0085, each patch of area ℓ² must carry 15 units of entropy (nats). With √3/10 = 0.173 links per patch [3], that is about **85 nats per link**. Elements of a causal set have no internal structure, so a link would need e⁸⁵ configurations from its surroundings.

If Λ also varies from place to place, the microwave background limits α more strongly: below about 10⁻⁵ [6], or 10⁻⁶–10⁻⁷ [7]. I didn't check their normalisations in detail; taken as the same α, they put σ above 10⁴.

**What would close the gap:** μ/√v between 1/160 and 1/24. From v alone, V would be 580 to 26,000 times the past light cone's volume. From μ alone, the elements' contributions would have to be strongly correlated.

## What it has been checked against
- `bh-entropy`: the ¼ is an input (3). Partial, as in the survey cell.
- `cosmological-constant`: checked above. With present numbers, **failed** for the relation plus Model 1.
- `entropy-bounds`: gives the second σ. `hawking-temperature`: follows only through the first law.
- All others: not yet checked.

## How it differs from existing approaches
- [1] already reads α as a ratio of scales and says to take that "with a grain of salt". It doesn't compare with horizon counts.
- [3] and [4] each derive ℓ and do not compare with Λ.
- [8], Sorkin, says the fitted parameter is in principle calculable, but for now set by hand. The relation is a way to calculate it.
- Searched on 30 November 2026: two web searches combining the Λ model with horizon entropy and the discreteness length, and the text of [1]–[8]. No earlier statement of ασ = 1/8 or of this mismatch was found. This is weak evidence.

## What it predicts
1. **ασ = 1/8**, for every valid count of horizon entropy. Two counts that differ in σ (0.091 and 0.61 above) cannot both be right for one ℓ. That alone is a test within the theory, with no cosmology.
2. Given the molecules' σ, dark energy today would fluctuate by about 160 times what Model 1 fits, so the simple model is excluded by the universe having lived this long. Given Model 1's fit, a correct horizon count must give σ = 15 (12–18).

## What would kill it
1. **Different lengths.** A reason why horizons and volumes see different effective scales, for instance coarse-graining or the proposed intermediate nonlocality scale. Then assumption 2 fails and the relation is empty.
2. **Wrong conjugacy.** [1] says there is no proof that Λ and V are conjugate in the commutator sense. If the uncertainty isn't saturated, α is larger than ½(ℓ_p/ℓ)², which *worsens* the mismatch. If the fluctuations of the action are smaller than Poisson, it shrinks.
3. **Non-independent elements.** A calculation of the variance of the causal set action, which [9] has begun, that gives μ of 1/24 or less.
4. **A mean that isn't zero,** so that fluctuations needn't explain dark energy and α can be anything small. Then prediction 2's second half goes, but the first half is stronger: a large α is still excluded.
5. **Entropy that isn't the logarithm of molecule statistics.** [3] computes σ from the distribution of molecule sizes. If the true entropy counts something else, σ is unknown. [10] says which molecules are right is unknown without the dynamics.

The easiest attack is 5, since the two published σ already disagree by a factor of 7.

## Derived, argued, assumed
- **Derived:** ασ = 1/8 from assumptions 3–4; the tables' arithmetic.
- **From sources:** σ, ℓ, the α values, run counts, Eqs. cited.
- **Argued:** the gap-closing factors; that links have no internal structure.
- **Not done:** no simulation, no new fit. The α values come from one family of models, and [1] notes that the results depend on the step size and start time.

## Sources
1. Das, Nasiri & Yazdi 2023, "Aspects of Everpresent Λ (I)", arXiv:2304.03819v2, Secs. 3, 5, Eqs. 3.5–3.16. **Opened** in part.
2. Das, Nasiri & Yazdi 2023, "Aspects of Everpresent Λ (II)", arXiv:2307.13743, abstract, Sec. 4, Eq. 4.5. **Opened** in part.
3. Homsak & Veroni 2024, arXiv:2404.11670, Eqs. 40–44. **Opened** in part.
4. Rideout & Zohren 2006, arXiv:gr-qc/0606065, abstract, conclusions. **Opened** in part.
5. Zwane, Afshordi & Sorkin 2017, arXiv:1703.06265, Sec. 2.1. **Opened** in part.
6. Barrow 2006, arXiv:gr-qc/0612128v2, Eq. 6. **Opened** in part.
7. Zuntz 2007, arXiv:0711.2904v1, Secs. I–II, V. **Opened** in part.
8. Sorkin 2007, arXiv:0710.1675v1, simulation section, summary. **Opened** in part.
9. Moradi, Yazdi & Zilhão 2024, "Fluctuations and Correlations in Causal Set Theory", arXiv:2407.03395v2. **Abstract opened.**
10. Barton et al. 2019, arXiv:1909.08620v1, Sec. 7. **Opened** in part.
