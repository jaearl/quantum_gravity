# Zero-action gravity: the metric has no action, and the loops of many light species supply all of it

- id: zero-action-gravity
- kind: framework
- status: speculative
- revision: 3 (g undetermined; reviews 589, 608)

## The idea
Take the metric as a field with no action of its own: no Einstein term, no cosmological term, no curvature-squared terms. Matter fields are quantised on it with one covariant short-distance cutoff ℓ, and their loops generate every gravitational coupling. This is Sakharov's induced gravity [1, 11] as pregeometry gave it [12], with the volume element fixed and the theory read as an expansion in the number of light species. The induced graviton propagator then has no free parameter, and asking for no tachyon below the cutoff gives a definite condition on what exists below 1/ℓ. The condition depends on the metric's own loop g, **not computed** for this rule. At every published benchmark for g the minimally coupled Standard Model fails it, and the framework survives only with dozens of hidden light species or a large negative Higgs ξ.

## The framework
1. **What is fundamental.** Quantum matter fields Φ (spin 0, ½, 1) on a four-dimensional manifold, and a Lorentzian metric g with √−g = ω fixed. Assumed: the manifold, its dimension, locality, a covariant cutoff ℓ, one ξ per scalar. Not assumed: G, Λ, any gravitational action.
2. **The rule.** Z = ∫ Dg DΦ exp(i S_m[Φ, g]) over metrics with √−g = ω, S_m the matter action only. Matter is integrated first, each loop cut off in proper time at s ≥ ℓ² [1, Eq. 7], giving the induced action Γ[g]. The metric is then integrated in Γ[g], at one loop, in the linear parametrisation and gauge α = 1 of [13]. With N light species the metric's loops are suppressed by about 1/N, so the rule is a 1/N expansion, defined to this order only.
3. **How general relativity comes out.** Γ[g] contains ∫√−g (constant at fixed volume), ∫√−g R (the Einstein–Hilbert term), ∫√−g C² and ∫√−g R² [1, Eqs. 18–23]. Derived at one loop; that a classical space-time dominates is **assumed, not computed**.
4. **Where quantum theory enters.** The metric is a quantum variable with an entirely induced propagator; physical states should satisfy T_μν − ¼g_μν T = 0. State space: **not constructed**. Time: **not done**.

## Assumptions
1. Quantum field theory in curved space-time and its heat-kernel expansion.
2. The cutoff stands for some Lorentz-invariant structure at ℓ, not given. The framework claims nothing at momenta |Q| ≥ 1/ℓ.
3. The 1/N expansion of rule 2 holds (N₁ well above g). g/N₁ is 0.19 and 0.30 in the table's last two rows: not small.
4. All species lighter than 1/ℓ count; masses are neglected.
5. Euclidean action −R/(16πG) + C²/(2f²), with G > 0 and f² > 0 for a stable theory. ħ = c = 1, l_P² = G.

## Mathematical structure
N_s real scalars (coupling ξ), N_w Weyl fermions, N_v gauge vectors. Per species the heat-kernel coefficients of R and C² are in the ratios 1 : 1 : −4 and 1 : 3 : 12 [1, Table 1]. Define N₁ = N_s(1 − 6ξ) + N_w − 4N_v and N₂ = N_s + 3N_w + 12N_v.

**Newton's constant.** Matter gives 1/G = N₁/(12πℓ²) per [2, Eq. 15]. The metric's own loop adds −g/(12πℓ²). For rule 2 g is undetermined. Published benchmarks: unimodular gravity, 20 with the cutoff on Δ_s [16, Eq. 51] and 14 on the bare Laplacian [16, text after Eq. 51], same matter weights; ordinary gravity, 46 on the full operator [13, Eqs. 17, 35] and 22 on the bare Laplacian [13, Eq. 46]. All are truncations. [16] uses an exponential parametrisation and Landau gauge, unlike rule 2; no matching is shown. So

**1/G = (N₁ − g)/(12πℓ²), ℓ = l_P √((N₁ − g)/12π).**

**The Weyl term.** At Euclidean momentum Q, with q = Q²ℓ², each species' induced C² kernel is F_i(0) L_i(q), L_i(q) = ∫_q^∞ dx F_i(x)/(x F_i(0)), with F_i the non-local form factors of [14, Eqs. 5.1–5.3] as combined in the second attack: the whole one-loop matter contribution to the propagator. L_i = ln(1/q) + κ_i + O(q), κ = 46/15 − γ, 12/5 − γ, 16/15 − γ (scalar, Weyl, vector). Tachyonic for every N₂ > 0.

**The propagator.** The spin-2 factor of [3, Eq. 3], with its logarithm replaced by the full kernel, is 1 − (N₂ G Q²/(120π)) L(q), L the N₂-weighted mean of the L_i; so poles at real Euclidean Q sit where

**q L(q) = 10(N₁ − g)/N₂.**

The N₂-weighted q L(q) increases on 0 < q ≤ 1 for every content in the table (computed; not for the vector alone, by 0.1%), so for such content there is no pole with Q < 1/ℓ exactly when 10(N₁ − g)/N₂ > L(1). With L_i(1) = 2.559, 1.937 and 0.737, this is

**N_s(7.44 − 60ξ) + 4.19 N_w − 48.8 N_v > 10 g.**

In the logarithmic approximation of [3], A = 10(N₁ − g)/(c²N₂), c² = exp(N₂-weighted mean of κ), c = 1.78 for the Standard Model; minimal coupling gives A < 0.83, below the π/2 of [3, Eq. 15]. The fourth attack finds complex poles above the cutoff for every content tried, which assumption 2 leaves unclaimed (kill condition 4).

**Numbers** (`kernel_poles.py`; real Euclidean poles only; g a benchmark; ξ = 0; SM+3ν = Standard Model with three right-handed neutrinos, N_s = 4, N_w = 48, N_v = 12):

| Content | N₁ − g | lowest real pole, Qℓ | verdict |
|---|---|---|---|
| Standard Model, g = 0 | 1 | 0.075 | tachyon |
| SM+3ν, g = 20 | −16 | – | G < 0 |
| SM+3ν + 50 scalars, g = 20 | 34 | 0.66 | tachyon |
| SM+3ν + 100 scalars, g = 20 | 84 | 1.35 | none below 1/ℓ |
| SM+3ν + 150 scalars, g = 46 | 108 | 1.45 | none below 1/ℓ |

Fewest additions beyond SM+3ν with no real pole below 1/ℓ: 48, 67, 75, 78 or 110 minimal scalars, or 85, 119, 133, 138 or 195 Weyl fermions, for g = 0, 14, 20, 22, 46.

```check
import math
L_s, L_w, L_v = 2.55895, 1.93738, 0.73689        # L_i(1), from kernel_poles.py (full kernel)
a_s, a_w, a_v = 10 - L_s, 10 - 3 * L_w, -40 - 12 * L_v
near(a_s, 7.44); near(a_w, 4.19, rel=0.02); near(a_v, -48.8)
base = 4 * a_s + 48 * a_w + 12 * a_v             # SM + 3 right-handed neutrinos
for g, ns, nw in ((0, 48, 85), (14, 67, 119), (20, 75, 133), (22, 78, 138), (46, 110, 195)):
    assert math.ceil((10 * g - base) / a_s) == ns and math.ceil((10 * g - base) / a_w) == nw
near(a_v / a_s, -6.6, rel=0.02)                  # scalars per gauge vector
kap = {"s": 46 / 15, "w": 12 / 5, "v": 16 / 15}
kbar = (4 * kap["s"] + 3 * 45 * kap["w"] + 12 * 12 * kap["v"]) / 283 - 0.5772156649
near(math.exp(kbar / 2), 1.78)                   # c, Standard Model
near(10 / math.exp(kap["s"] - 0.5772156649), 0.83)   # largest A, all-scalar content
near(math.sqrt(108 / (12 * math.pi)), 1.7, rel=0.02) # l / l_P, last table row
for q, Ql in ((0.0056, 0.075), (0.4396, 0.66), (1.8225, 1.35), (2.1031, 1.45)):
    near(math.sqrt(q), Ql, rel=0.02)             # pole positions from kernel_poles.py
for g, xi in ((0, -1.48), (14, -2.06), (20, -2.31), (22, -2.4), (46, -3.4)):   # Higgs xi with no new field
    near((4 * a_s + 48 * a_w + 12 * a_v - 10 * g) / 240, xi, rel=0.02)
```

**Cosmological term.** The 1/ℓ⁴ term [1, Eq. 18] drops out at fixed √−g; Λ is an integration constant.

## What it has been checked against
- `gr-limit`: partial; G derived at one loop, γ and β not computed.
- `graviton-spin2`: no real pole below 1/ℓ only for content meeting the condition, whose g is undetermined; fails for the minimal Standard Model.
- `weinberg-witten`: argued, escape (b); the third attack found it holds.
- `cosmological-constant`: not passed [9, 10].
- `bh-entropy`: partial, from sources: induced A/4G is the fields' entanglement entropy [4, 5], up to contact terms [6, 8] read as edge modes [7]; the metric's −g is not covered.
- `newton-quantum-correction`, `one-loop-gravity`: not computed.
- `inverse-square-short-range`, `graviton-mass`, `gw-speed`, `equivalence-principle`, `lorentz-violation-photons`: argued; no new long-range field, and Lorentz invariance and universal coupling are **inputs**. The hidden species must be invisible to collider and cosmological searches: **not checked**.
- The rest: not yet checked.

Requirements in `synthesis/` (branch `task/959`): answers 1 and 4; partly 2 and 7; assumes 6; fails 3, 5, 8, 9 (observed content), 10, 11 (the cutoff is not a theory).

## How it differs from existing approaches
- Pregeometry [12, Sec. II] is the closest earlier work: an auxiliary metric, and matter loops inducing 1/G and the curvature-squared coefficient from the cutoff and the field count. Not found there: the fixed volume element, the propagator's poles, any condition on content.
- Tomboulis 1977 (cited in [15]; not opened) resums N species in the propagator and finds complex poles, but no content condition.
- [2] runs 1/G with species; [3] studies the poles for a free scale. Here the scale is computed.
- Sakharov [11] ignores the curvature-squared terms [1, Sec. 4]; [1, Sec. 6] and [8] impose finiteness sum rules. [9] notes the unimodular case.
- Five searches found nothing new: weak evidence for novelty.

## What it predicts
1. **A condition on what exists below 1/ℓ:** N_s(7.44 − 60ξ) + 4.19N_w − 48.8N_v > 10g, which general relativity does not impose. Conditional on g, which task 1050 is to give for rule 2. Beyond SM+3ν it needs 67 to 110 hidden minimal scalars for g = 14 to 46 (75 at g = 20), or, with no new field, a Higgs curvature coupling ξ < −2.06 to −3.4 (−2.31 at g = 20; −1.48 for g = 0). Each new light gauge vector costs about 6.6 scalars.
2. **Gravity changes at ℓ = l_P √((N₁ − g)/12π)**, 1.7 l_P for the last table row.
3. **No free curvature-squared parameter.** The propagator's deviation from 1/Q² at Q ≪ 1/ℓ is (N₂Q²/(120π m_P²))(ln(1/(Q²ℓ²)) + κ̄), κ̄ the N₂-weighted mean of the κ_i, fixed by the content; unmeasurably small.

## What would kill it
1. The metric's own contribution to the Weyl term putting a pole below 1/ℓ for every content meeting the condition (not computed; the induced R² sector has the healthy sign, fourth attack).
2. g, computed one-loop for the unimodular rule with its proper-time cutoff, varying by order one with gauge or parametrisation, so that the content condition predicts nothing (as `log-neutral-spectrum` died). The published benchmarks, 14 to 46, are a warning.
3. A pole with |Q| < 1/ℓ for content meeting the condition, from any effect at this order.
4. No Lorentz-invariant structure reproducing the cutoff.
5. The 1/ℓ⁴ term gravitating after all [10].
6. A bound on the number of light species, from cosmology or black holes, below what prediction 1 needs.
7. Gravity shown unable to entangle two masses.

## Answers to the attacks
- **First attack: A > 1/e is not stability.** Accepted; the condition is now no pole below 1/ℓ.
- **Second attack: c is computable and is not 1.** Accepted; the computed c and full kernel are used, its Standard Model tachyons reproduced.
- **Third attack: pregeometry; the metric loop makes G negative.** Accepted: pregeometry cited, novelty narrowed, the metric loop in 1/G and in rule 2; its scheme dependence is kill condition 2.
- **Fourth attack: a content with no pole below the cutoff exists; poles above it.** Accepted; its condition is the one above, its ξ route is in prediction 1.
- **Reviews 589, 608.** Accepted: monotonicity is a scan of the table's mixtures, not a theorem; expansion parameter stated; [14] opened; 20 is one benchmark, 14 added; g for rule 2 undetermined.

## Derived, argued, assumed
Derived here: the pole condition and its linear form, L_i(1), κ_i, the table. From sources: coefficients, form factors, g. Argued: the 1/N reading.

## Sources
1. Visser 2002, "Sakharov's induced gravity: a modern perspective", arXiv:gr-qc/0204062, Eqs. 7, 18–23, 26, Table 1, Secs. 4 and 6. **Opened.**
2. Calmet, Hsu & Reeb 2008, arXiv:0803.1836, Eqs. 5, 15–18. **Opened** in part.
3. Calmet, Casadio, Kamenshchik & Teryaev 2017, "Graviton propagator, renormalization scale and black-hole like states", arXiv:1708.01485, Eqs. 3–15. **Opened** (HTML).
4. Jacobson 1994, arXiv:gr-qc/9404039. **Abstract opened.**
5. Larsen & Wilczek 1995, arXiv:hep-th/9506066. **Abstract opened.**
6. Kabat 1995, arXiv:hep-th/9503016. **Abstract opened.**
7. Donnelly & Wall 2014, arXiv:1412.1895. **Abstract opened.**
8. Frolov & Fursaev 1997, arXiv:hep-th/9703178. **Abstract opened.**
9. Carballo-Rubio, Garay & García-Moreno 2022, "Unimodular Gravity vs General Relativity: A status report", arXiv:2207.08499, section on Sakharov's induced gravity. **Opened** in part.
10. Padilla & Saltas 2014, arXiv:1409.3573. **Abstract opened.**
11. Sakharov 1967, Dokl. Akad. Nauk SSSR 177, 70. **Not opened**; as described in [1] and [9].
12. Terazawa 2012, "Environment-dependent fundamental physical constants in the theory of general inconstancy", arXiv:1202.1859, Sec. II. **Opened** (ar5iv).
13. Donà, Eichhorn & Percacci 2014, "Matter matters in asymptotically safe quantum gravity", arXiv:1311.2898, Eqs. 7, 10, 17–19, 35, 46. **Opened** (HTML, v4).
14. Codello & Zanusso 2012, "On the non-local heat kernel expansion", arXiv:1203.2034, Eqs. 5.1–5.3. **Opened** (ar5iv): Eq. 5.2 gives f_Ric and f_Ω as used; Eq. 5.3 defines f = ∫₀¹dξ e^{−xξ(1−ξ)}, whose closed form is the erfi expression in `kernel_poles.py`.
15. Modesto & Shapiro 2016, arXiv:1512.07600. **Not opened by me**; as quoted in the third attack.
16. Eichhorn 2015, "The Renormalization Group flow of unimodular f(R) gravity", arXiv:1501.05848, Eqs. 11, 51 and Sec. V. **Opened** (ar5iv): the sentence after Eq. 51 replaces 20 by 14 for a regulator on Δ = −D̄²; Eq. 52 is a different condition (G > 0 at the fixed point); the thresholds above are this proposal's, not bounds from this paper.
