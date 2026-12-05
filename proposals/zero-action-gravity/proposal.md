# Zero-action gravity: the metric has no action, and the loops of many light species supply all of it

- id: zero-action-gravity
- kind: framework
- status: speculative
- revision: 4 (g = 16 from attack 5; development results folded in; task 3148)

## The idea
Take the metric as a field with no action of its own: no Einstein term, no cosmological term, no curvature-squared terms. Matter fields are quantised on it with one covariant short-distance cutoff ℓ, and their loops generate every gravitational coupling. This is Sakharov's induced gravity [1, 11] as pregeometry gave it [12], with the volume element fixed, read as an expansion in the number of light species. The induced graviton propagator has no free parameter, and asking for no tachyon below the cutoff gives a condition on what exists below 1/ℓ. The minimally coupled Standard Model fails it; the framework survives only with about 70 hidden scalars or a large negative Higgs ξ.

## The framework
1. **What is fundamental.** Quantum matter fields Φ (spin 0, ½, 1) on a four-dimensional manifold, and a Lorentzian metric g with √−g = ω fixed. Assumed: the manifold, its dimension, locality, a covariant cutoff ℓ, one ξ per scalar. Not assumed: G, Λ, any gravitational action.
2. **The rule.** Z = ∫ Dg DΦ exp(i S_m[Φ, g]) over metrics with √−g = ω, S_m the matter action only. Matter is integrated first, each loop cut off in proper time at s ≥ ℓ² [1, Eq. 7], giving the induced action Γ[g]. The metric is then integrated in Γ[g] at one loop, over fluctuations that keep the volume element. With N light species the metric's loops are suppressed by about 1/N: the rule is a 1/N expansion, defined to this order only.
3. **How general relativity comes out.** Γ[g] contains ∫√−g (constant at fixed volume), ∫√−g R, ∫√−g C² and ∫√−g R² [1, Eqs. 18–23]. Derived at one loop; that a classical space-time dominates is **assumed, not computed**.
4. **Where quantum theory enters.** The metric is a quantum variable with an entirely induced propagator; physical states should satisfy T_μν − ¼g_μν T = 0. State space: **not constructed**. Time: **not done**.

## Assumptions
1. Quantum field theory in curved space-time and its heat-kernel expansion.
2. The cutoff stands for some Lorentz-invariant structure at ℓ, not given. The framework claims nothing at momenta |Q| ≥ 1/ℓ.
3. The 1/N expansion holds. g/N₁ is 0.22 for the 70-scalar content: not small.
4. All species lighter than 1/ℓ count; masses are neglected in the kernels.
5. All matter sits on one metric: Lorentz invariance and universal coupling are inputs.
6. The hidden scalars are free, minimally coupled, and were never in the Standard Model's heat bath.
7. Euclidean action −R/(16πG) + C²/(2f²). ħ = c = 1, l_P² = G.

## Mathematical structure
N_s real scalars (coupling ξ), N_w Weyl fermions, N_v gauge vectors; N₁ = N_s(1 − 6ξ) + N_w − 4N_v, N₂ = N_s + 3N_w + 12N_v [1, Table 1].

**Newton's constant.** Matter gives N₁/(12πℓ²) [2, Eq. 15]; the metric's own loop subtracts g/(12πℓ²). For rule 2, g = 16 whatever the gauge (attack 5, from the Einstein term of Γ[g]; a content-dependent correction of perhaps a few units is **not computed**). Published truncations of other rules give 14 to 46 [13, 16].

$$\frac{1}{G} = \frac{N_1 - g}{12\pi\ell^2},\qquad \ell = l_P\sqrt{\frac{N_1 - g}{12\pi}}$$

**The propagator.** With q = Q²ℓ², each species' induced C² kernel is F_i(0)L_i(q), from the form factors of [14, Eqs. 5.1–5.3]; L_i = ln(1/q) + κ_i + O(q), κ = 46/15 − γ, 12/5 − γ, 16/15 − γ. The spin-2 factor of [3, Eq. 3] becomes

$$D_2 = 1 - \frac{N_2 G Q^2}{120\pi}L(q),\qquad \text{real Euclidean poles where}\quad q\,L(q) = \frac{10(N_1 - g)}{N_2}$$

with L the N₂-weighted mean. For the contents below, q L(q) increases on 0 < q ≤ 1 (a scan, not a theorem), so there is no pole below 1/ℓ exactly when

$$N_s(7.44 - 60\xi) + 4.19N_w - 48.8N_v > 10g = 160$$

The metric's own Weyl term adds 31 to 108 to the right-hand side if its kernel at q = 1 lies within the range of the matter kernels (attack 6; assumed, only its logarithm is known). Complex poles above the cutoff exist (attack 4); assumption 2 leaves them unclaimed.

| Content beyond SM+3ν (N_s = 4, N_w = 48, N_v = 12), g = 16 | N₁ − g | Left side − 160 | Verdict |
|---|---|---|---|
| none | −12 | −515 | G < 0 |
| 50 minimal scalars | 38 | −143 | tachyon below 1/ℓ |
| 70 minimal scalars | 58 | +5.5 | none below 1/ℓ; lost under attack 6's shift |
| 84 minimal scalars | 72 | +110 | none below 1/ℓ, shift included |

Alternatives: 124 Weyl fermions, or a Higgs ξ below about −2.15.

```check
import math
L_s, L_w, L_v = 2.55895, 1.93738, 0.73689        # L_i(1), from kernel_poles.py (full kernel)
a_s, a_w, a_v = 10 - L_s, 10 - 3 * L_w, -40 - 12 * L_v
near(a_s, 7.44, rel=0.002); near(a_w, 4.19, rel=0.02); near(a_v, -48.8, rel=0.002)
base = 4 * a_s + 48 * a_w + 12 * a_v             # SM + 3 right-handed neutrinos
g = 16
assert math.ceil((10 * g - base) / a_s) == 70 and math.ceil((10 * g - base) / a_w) == 124
near((base - 10 * g) / 240, -2.147, rel=0.002)   # Higgs xi with no new field
for n, margin in ((0, -515.3), (50, -143.3), (70, 5.5), (84, 109.7)):
    near(base + n * a_s - 10 * g, margin, rel=0.01)
assert math.ceil((10 * g + 31 - base) / a_s) == 74 and math.ceil((10 * g + 108 - base) / a_s) == 84
N1g, N2 = 4 + 70 + 48 - 48 - g, 74 + 3 * 48 + 12 * 12
assert (N1g, N2) == (58, 362)
near(16 / 74, 0.22, rel=0.03)                    # g / N1
near(math.sqrt(N1g / (12 * math.pi)), 1.24, rel=0.002)        # l / l_P
kbar = (74 * 46 / 15 + 144 * 12 / 5 + 144 * 16 / 15) / N2 - 0.5772156649
near(kbar, 1.429, rel=0.001)
near((N2 / 45 + 74 / 36) / math.pi, 3.21, rel=0.003)          # potential correction, all massless
near(math.sqrt(384 * math.pi ** 2 / N1g), 8.08, rel=0.002)    # kappa / l
near(N2 / (10 * N1g) * 1e-6 * (math.log(1e6) + kbar), 9.5e-6, rel=0.01)
near(math.sqrt(7.5 * N1g / (math.pi ** 4 * 182)), 0.157, rel=0.005)   # T* l
near(41 / (10 * math.pi), 1.305, rel=0.001); near((82 / 45 + 70 / 36) / math.pi, 1.20, rel=0.005)
assert (74 - 48 * 2 + 12 * 2, 4 - 48 * 2 + 12 * 2) == (2, -68)   # N_b - N_f, the R^3 weight
```

## What it has been checked against
Verdicts: `scorecard/README.md`. File names are in `development/`.

- `gr-limit`, `graviton-mass`, `inverse-square-short-range`: G and the spin-2 pole derived at one loop about flat space.
- `graviton-spin2`: the soft-graviton factor is Weinberg's with the induced G, the same for scalar, Weyl and vector lines at leading order in 1/N; the pole's residue is exactly 1. Universal coupling is an input; emission from gravitons is not computed (`soft-factor.md`).
- `cosmological-constant`: the 1/ℓ⁴ term stays out of the field equations at one loop. Changes of vacuum energy gravitate as in general relativity, so the integration constant must be set to 55 digits, again at each loop order (`vacuum-term.md`).
- `kerr-ringdown`: Kerr is not exact. The exterior potential is corrected by 3.21 (l_P/r)² if all species are massless; the 220 shift is estimated at 10⁻⁸² to 10⁻⁸⁰, not computed (`kerr.md`).
- `newton-quantum-correction`: the matter part of the 1/r³ coefficient is (N₂/45 + N_s(1 − 6ξ)²/36)/π, the spin-0 part conditional on the scalar mode propagating. The graviton's 41/(10π): not computed (`kerr.md`).
- `two-loop-divergence`: matter loops induce a finite Riem³ term weighted by N_b − N_f (+2, or −68 for the Higgs option). The pure-gravity term is larger; the order-one term is not computed (`induced-r3.md`).
- `entropy-bounds`: a fluid count of a thermal gas reaches A/4G at T* ≈ 0.16/ℓ and peaks at 1.5 to 1.7 times A/4G, but only on light-sheets too short for the count to apply; the bound is guaranteed below T*/8. No bound derived (`light-sheet-entropy.md`).
- `bh-entropy`: from sources, induced A/4G is entanglement entropy [4, 5] up to contact terms [6–8]. Bulk entanglement alone gives 2.52 times A/4G; equality needs the contact terms and the metric's share with their signs (`proposals/sector-entropy-positivity`).
- `weinberg-witten`: argued, escape (b); attack 3 found it holds.
- `gw-speed`, `equivalence-principle`, `lorentz-violation-photons`: inputs (assumption 5).
- `one-loop-gravity`, `hawking-temperature`, `tensor-modes`, `bh-unitarity`: not checked; files under review are not relied on.

## Requirements it meets
From `requirements.md` (task 3082).

| # | Status | Where |
|---|---|---|
| 1 | partly | G fixed by content and ℓ |
| 2 | partly | spin-2 pole derived; classical space-time assumed |
| 3 | not met | one matter part computed |
| 4 | not met | hidden species required, underived |
| 5 | not met | flat background |
| 6 | not met | assumption 5 |
| 7 | not met | no state space |
| 8 | not addressed | |
| 9 | not met | observed content fails |
| 10 | not met | an input |
| 11 | not met | one order only |

## How it differs from existing approaches
- Pregeometry [12, Sec. II] is closest: matter loops induce 1/G and the curvature-squared coefficient on an auxiliary metric. Not found there: the fixed volume element, the propagator's poles, a condition on content.
- Tomboulis 1977 (cited in [15]) finds complex poles, but no content condition. [2] runs 1/G with species; [3] studies the poles for a free scale. Sakharov [11] ignores the curvature-squared terms [1, Sec. 4]; [9] notes the unimodular case.

## What it predicts
1. **A condition on what exists below 1/ℓ:** N_s(7.44 − 60ξ) + 4.19N_w − 48.8N_v > 160, which general relativity does not impose. Beyond SM+3ν: 70 hidden minimal scalars (74 to 84 with attack 6's shift), or a Higgs ξ below about −2.15.
2. **Where the hidden scalars sit.** Never thermalised (attack 7: at most about 10 thermalised species are allowed). In mass: above the inflationary Hubble rate and below 1/ℓ; or light, with low-scale inflation (`development/hidden-scalars.md`, **under review**).
3. **The Higgs option's price:** an inflationary Hubble rate below about 10⁸ GeV, or a stabilised potential; detected primordial tensor modes kill it (attack 7).
4. **Gravity changes at ℓ** = 1.24 l_P for the 70-scalar content.
5. **No free curvature-squared parameter.** The propagator deviates from 1/Q² by (N₂/(10(N₁ − g))) q (ln(1/q) + κ̄): 9.5 × 10⁻⁶ at Q = 10⁻³/ℓ. Newton's 1/r³ coefficient shifts by 0.085 to 1.20 against the graviton's 1.305. Unmeasurable.

## What would kill it
1. The metric's Weyl kernel at q = 1, once computed, requiring more hidden species than condition 6 allows.
2. The content-dependent correction to g (attack 5, item 3) being of the order of g itself, so that the condition predicts nothing.
3. A pole with |Q| < 1/ℓ for content meeting the condition, from any effect at this order.
4. No Lorentz-invariant structure reproducing the cutoff.
5. A regulator-independent definition of rule 2 in which the fixed volume element cannot be maintained, so that the 1/ℓ⁴ term gravitates. (That changes of vacuum energy gravitate is stated above, not a kill.)
6. A bound, below what prediction 1 needs, on the number of species that are lighter than the inflationary Hubble rate or were ever thermalised.
7. Primordial tensor modes detected near the present bound, together with evidence that the hidden scalars are light.
8. Gravity shown unable to entangle two masses.

## Answers to the attacks
- **Attacks 1–4:** answered in revision 3.
- **Attack 5: g = 16.** Accepted. Rule 2 names no gauge; the g = 20 rows are replaced; the uncomputed correction is kill condition 2.
- **Attack 6: the metric's Weyl term.** Accepted as a range, 31 to 108, under its stated assumption; kill condition 1 reworded.
- **Attack 7: data corner each option.** Accepted: predictions 2 and 3, kill condition 6.

## What changed in revision 4
- g = 16 replaces the benchmarks 14 to 46; table and thresholds recomputed.
- "The rest: not yet checked" is replaced by five development files' results, with caveats.
- The hidden scalars' thermal history and mass range are stated.
- Kill conditions 1, 2, 5 and 6 reworded; 7 added.
- Assumptions 5 and 6 are new.
- No verdict is raised here.

## Derived, argued, assumed
Derived here or in `development/`: the pole condition, the table, and the results listed above. From sources: coefficients, form factors. From attacks: g, the Weyl shift. Argued: the 1/N reading.

## Sources
1. Visser 2002, "Sakharov's induced gravity: a modern perspective", arXiv:gr-qc/0204062, Eqs. 7, 18–23, Table 1, Sec. 4. **Opened.**
2. Calmet, Hsu & Reeb 2008, arXiv:0803.1836, Eq. 15. **Opened** in part.
3. Calmet, Casadio, Kamenshchik & Teryaev 2017, arXiv:1708.01485, Eqs. 3–15. **Opened** (HTML).
4. Jacobson 1994, arXiv:gr-qc/9404039. **Abstract opened.**
5. Larsen & Wilczek 1995, arXiv:hep-th/9506066. **Abstract opened.**
6. Kabat 1995, arXiv:hep-th/9503016. **Abstract opened.**
7. Donnelly & Wall 2014, arXiv:1412.1895. **Abstract opened.**
8. Frolov & Fursaev 1997, arXiv:hep-th/9703178. **Abstract opened.**
9. Carballo-Rubio, Garay & García-Moreno 2022, arXiv:2207.08499, section on Sakharov's induced gravity. **Opened** in part.
10. Padilla & Saltas 2014, arXiv:1409.3573. **Abstract opened**; discussed in `development/vacuum-term.md`.
11. Sakharov 1967, Dokl. Akad. Nauk SSSR 177, 70. **Not opened**; as described in [1] and [9].
12. Terazawa 2012, arXiv:1202.1859, Sec. II. **Opened** (ar5iv).
13. Donà, Eichhorn & Percacci 2014, arXiv:1311.2898, Eqs. 17, 35, 46. **Opened** (HTML, v4).
14. Codello & Zanusso 2012, arXiv:1203.2034, Eqs. 5.1–5.3. **Opened** (ar5iv).
15. Modesto & Shapiro 2016, arXiv:1512.07600. **Not opened**; as quoted in attack 3.
16. Eichhorn 2015, arXiv:1501.05848, Eq. 51 and the sentence after it. **Opened** (ar5iv).
17. In this repository: `attacks/codinhood-1.md` to `-7.md`; `development/kerr.md`, `light-sheet-entropy.md`, `soft-factor.md`, `vacuum-term.md`, `induced-r3.md`; `requirements.md`; `scorecard/README.md`. Sources [1]–[16] were opened by revision 3's author, not reopened for this revision.
