# One length: horizon entropy fixes how much Λ fluctuates in causal set theory

- id: one-length
- status: speculative

*Revision of 1 December 2026, after attacks jaearl-1 and jaearl-2. Changed: Sorkin 2005 cited, novelty narrowed; the maximal-element count is a bound; prediction 1 withdrawn; the fit is a seed average; the unknown per-element action is stated first.*

## The idea
Causal set theory builds space-time from discrete elements with a spacing ℓ. Counting elements near a horizon can give a black hole's entropy, and fluctuations in the number of elements can give a fluctuating cosmological constant. Sorkin argued in 2005 that one ℓ governs both, to order of magnitude [11]. I make the relation exact, under stated assumptions, and compare published numbers. The entropy count and the fitted fluctuation then differ by a factor of about 160. But the Λ model's authors leave each element's action unknown, so the mismatch can be read as a value for it.

## Assumptions
1. Elements are sprinkled at one per ℓ⁴, with Poisson fluctuations.
2. The same ℓ enters horizon counting and cosmology (as in [11]).
3. A horizon of area A has entropy S = σA/ℓ², with σ a pure number given by a count, and S = A/(4ℓ_p²). Here ℓ_p = √G and ħ = c = k_B = 1.
4. Λ and the four-volume V are conjugate and the state saturates the uncertainty relation, so ΔΛ/(8πG) = ½/ΔV, ΔV = ℓ²√V [1, Eqs. 3.5–3.6]. Λ's mean is zero.
5. V is the volume of the past light cone, "Model 1" [1, 2].
6. Each element contributes exactly ±½ to the action's fluctuation. The literature leaves this factor free: [8] gives it as "±σ with σ of order unity" and absorbs it into ℓ. (Its σ isn't mine.) I call the general factor μ; μ = 1 here.

## Mathematical structure
- From 3: **ℓ² = 4σ ℓ_p²**.
- From 4: ΔΛ = 4π(ℓ_p/ℓ)²/√V = 8πα/√V, with **α = ½(ℓ_p/ℓ)²** [1, Eqs. 3.6, 3.9, 3.13].
- Eliminating ℓ: **α σ = 1/8**; with unknown factors **α σ = μ/(8√v)**, v multiplying V.

## The numbers (computed from cited values)

| Horizon count | What it counts | ℓ/ℓ_p | σ | α predicted |
|---|---|---|---|---|
| Horizon molecules, Schwarzschild simulation [3, Eqs. 43–44] | entropy | 0.603 | 0.091 | **1.4** |
| Maximal elements, spherical, flat space [4, Eq. 26] | **upper bound** on entropy, if it equals A/4 | 6^(1/4) = 1.57 | 0.61 | 0.20 |

| What cosmology says | α | ℓ/ℓ_p | σ needed |
|---|---|---|---|
| Supernova fit, Model 1 [2, v2] | 0.0085 ± 0.0017 | 7.7 (7.0–8.6) | **15** (12–18) |
| Range quoted from Ahmed et al. [5, Sec. 2.1] | 0.01–0.02 | 7.1–5.0 | 13–6 |

**What the first row is.** It is a Bayesian average over random histories, with H₀ = 73.27 ± 1.27 and Ω_m0 = 0.58 ± 0.19, and not a measurement with a 20% error. Version 1 of [2] had a flat prior on α, 0.001–0.025 (attack jaearl-2); across it the factor against 1.4 runs from 55 to 1,400. That α must be small is the robust part.

**Normalisation check.** In matter domination the past light cone has H⁴V = (4π/3)·16·B(9,4) = 0.034, so the typical |Ω_Λ| = 8πα/(3H²√V) = 46α. At α = 0.0085 that is 0.39, against 1 − 0.58 = 0.42 in the same fit. An Ω_Λ of 0.7 needs 0.015, outside the first row.

**The mismatch.** The predicted α is 160 times the fitted one for molecule entropy, giving |Ω_Λ| of about 60. For the maximal-element count, the comparison is different: at the fitted ℓ the *bound* falls to 4% of A/4, so a black hole's entropy exceeds it by 24. Equivalently α = 0.0085 needs 85 nats per link at 0.173 links per patch [3].

**Closing the gap** needs μ/√v of about 1/160 for molecules. From v alone V would be 26,000 times the light cone's volume.

If Λ also varies in space, the microwave background limits α further: below 10⁻⁵ [6], or 10⁻⁶ to 10⁻⁷ under two assumed closures, against the 10⁻² the same paper says acceleration needs [7, Sec. V] (normalisations unchecked).

## What it has been checked against
- `bh-entropy`: the ¼ is an input (3). Partial, as in the survey cell.
- `cosmological-constant`: **failed** for the relation with μ = v = 1 and Model 1.
- `entropy-bounds`: the maximal-element bound is violated for any ℓ above 1.57 ℓ_p.
- All others: not yet checked.

## How it differs from existing approaches
- [11], Sorkin 2005, uses one fundamental length for horizon entropy and the Λ fluctuation, and shows that the four- and higher-dimensional horizon counts agree under Kaluza–Klein reduction, a check his Eq. 5 passes (codinhood's source check, task 3899). It is order-of-magnitude, with no σ, α or 1/8 and no fit. So assumption 2 and the idea of fixing Λ's size by horizon counting are **his**.
- [1] reads α as a ratio of scales "with a grain of salt". [3] and [4] each fix ℓ and don't compare with Λ.
- What I claim as new is the exact relation and the number 160. My searches and the attacks' found no earlier statement; weak evidence.

## What it predicts
1. *Withdrawn:* that the two σ values conflict within the theory. One is an entropy and the other a bound, and at ℓ = 0.603 the bound is 6.7 times the entropy, so they agree.
2. Given molecule entropy and μ = v = 1, dark energy today would fluctuate by 160 times what Model 1 fits, so that combination is excluded. Equivalently, **μ/√v ≈ 1/160** is what a calculation of the per-element action must give.

## What would kill it
1. A calculation of μ, for instance from the variance of the causal set action: [9] reduces that variance to "a core set of integrals that need to be computed" but evaluates none, leaving Minkowski and FRW to future work [9, Conclusions and Outlook]. μ near 1/160 would turn the mismatch into agreement; another value would kill the model or the count.
2. A reason for horizons and volumes to see different lengths. The nonlocality scale doesn't do it: the attack estimates α at 10⁻⁴¹ or less, where 5–13 times ℓ is needed.
3. Λ and V not conjugate, which [1] says isn't proved, or the uncertainty unsaturated; a larger α worsens the mismatch. Or Λ's mean is not zero.
4. A different entropy count. [10] says other molecule definitions change the area coefficient by a factor of order one; that isn't 160.

## Derived, argued, assumed
Derived: ασ = μ/(8√v), the arithmetic. From sources: σ, ℓ, α, Sorkin's argument. Argued: closing factors. Not done: simulation, new fit.

## Sources
1. Das, Nasiri & Yazdi 2023, arXiv:2304.03819v2, Eqs. 3.5–3.16. **Opened** in part.
2. Das, Nasiri & Yazdi 2023, arXiv:2307.13743; the value is in **v2** (Eq. 11 there, as numbered in HTML). **Opened** in part; v1's fit as read in attack jaearl-2.
3. Homsak & Veroni 2024, arXiv:2404.11670. **Opened** in part.
4. Rideout & Zohren 2006, arXiv:gr-qc/0606065. **Opened** in part.
5. Zwane, Afshordi & Sorkin 2017, arXiv:1703.06265. **Opened** in part.
6. Barrow 2006, arXiv:gr-qc/0612128. **Opened** in part.
7. Zuntz 2007, arXiv:0711.2904. **Opened** in part.
8. Sorkin 2007, arXiv:0710.1675. **Opened** in part; quotation from attack jaearl-1.
9. Moradi, Yazdi & Zilhão 2024, arXiv:2407.03395v2. **Opened**: Secs. 1, 4, 5.4, 6 (task 3917).
10. Barton et al. 2019, arXiv:1909.08620. **Opened** in part.
11. Sorkin 2005, arXiv:gr-qc/0503057. **Opened** in part.
