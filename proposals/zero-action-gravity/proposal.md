# Zero-action gravity: the metric has no action, and matter loops at one length supply all of it

- id: zero-action-gravity
- kind: framework
- status: speculative

## The idea
Take the metric as a field with no action of its own: no Einstein term, no cosmological term, no curvature-squared terms. Matter fields are quantised on it with one covariant short-distance cutoff ℓ, and their loops generate every gravitational coupling. This is Sakharov's induced gravity [1, 11] with two added commitments. First, the curvature-squared couplings are also zero at ℓ, not ignored, which fixes the scale inside the graviton propagator's logarithm. Second, the metric's volume element is fixed, so the quartic vacuum term never enters the field equations. Newton's constant and the propagator then depend only on ℓ and on a count of particle species. With the Standard Model alone the count gives an unstable vacuum, so the framework either needs more light matter or is dead.

## The framework
1. **What is fundamental.** Quantum matter fields Φ (spin 0, ½, 1) on a four-dimensional manifold, and a Lorentzian metric g with fixed volume density, √−g = ω. Assumed: the manifold, its dimension, the metric as a variable, locality, minimal coupling of matter (with one number ξ per scalar), a covariant cutoff ℓ. Not assumed: G, Λ, any gravitational action.
2. **The rule.** Z = ∫ Dg DΦ exp(i S_m[Φ, g]) over metrics with √−g = ω, where S_m is the matter action only and each matter loop is cut off in proper time at s ≥ ℓ² [1, Eq. 7]. Varying g at fixed volume gives the operator constraint T_{μν} − ¼ g_{μν} T = 0 at the scale ℓ.
3. **How general relativity comes out.** Integrating out matter at one loop gives an action for g with terms ∫√−g, ∫√−g R, ∫√−g C² and ∫√−g R², with coefficients set by ℓ and the species [1, Eqs. 18–23]. The first is a constant at fixed volume. The second is the Einstein–Hilbert term. Derived at one loop in the sources; that a classical four-dimensional space-time dominates the integral over g is **assumed, not computed**.
4. **Where quantum theory enters.** Matter is an ordinary quantum field theory. The metric is a quantum variable, integrated over, whose propagator is entirely induced. Physical states should satisfy the trace-free constraint; the state space is **not constructed**. Time: **not done** (the fixed four-volume is a candidate clock).

## Assumptions
1. Standard quantum field theory in curved space-time and its heat-kernel expansion.
2. The proper-time cutoff stands for some Lorentz-invariant physical structure at ℓ. None is given.
3. One loop of matter dominates. The species counts below make this doubtful for the Einstein term (N₁ is small) and reasonable for the Weyl term (N₂ ≈ 300).
4. All species lighter than 1/ℓ count; masses are neglected.
5. Sign convention: Euclidean action −R/(16πG) + C²/(2f²), with G > 0 and f² > 0 for a stable theory.
6. ħ = c = 1; l_P² = G; m_P = 1/l_P.

## Mathematical structure
N_s real scalars with curvature coupling ξ, N_w Weyl fermions, N_v gauge vectors. Per species the heat-kernel coefficients of R and of C² are in the ratios 1 : 1 : −4 and 1 : 3 : 12 [1, Table 1]. Define

**N₁ = N_s(1 − 6ξ) + N_w − 4N_v, N₂ = N_s + 3N_w + 12N_v.**

**Newton's constant.** With no bare term, [2, Eq. 15] (1/G_ren = 1/G_bare + 1/(12πε²) per scalar, the same for a Weyl fermion, opposite sign for vectors) gives

**1/G = N₁/(12π ℓ²), so ℓ = l_P √(N₁/12π).**

Rederived for a scalar: Γ_E = −½∫_{ℓ²} ds/s (4πs)⁻² (a₀ + a₁s + a₂s²), a₁ = R/6, gives −R/(192π²ℓ²).

**The Weyl term.** The same integral gives −(N₂/3840π²) ln(1/(Q²ℓ²)) C² at momentum Q: the opposite sign to assumption 5 whenever Q < 1/ℓ. The relative sign of the induced R and C² terms is convention-independent (rederived; [1] says after Eq. 26 that a negative C² coupling is tachyonic).

**The propagator.** With matter loops resummed, the graviton propagator's scalar factor is [3, Eq. 1]

G⁻¹(p²) = 2p²[1 − (N₂ p²/(120π m_P²)) ln(−p²/μ²)],

μ being the scale at which the local C² coupling vanishes. Here that is the cutoff: μ = c/ℓ, with c a pure number of order one fixed by the regulator (**not computed**; c = 1 below). Its non-zero poles obey z ln z = −A, z = −p²/μ² [3, Eqs. 4–6], and here

**A = 120π m_P²/(N₂μ²) = 10 N₁/(c² N₂).**

For A < 1/e there are two real solutions, both tachyons [3, after Eq. 9]. So the vacuum is stable against this mode only if

**N₁/N₂ > c²/(10e) = 0.0368 c².**

**Numbers** (`numbers.py` in this folder; c = 1, ξ = 0):

| Content | N₁ | N₂ | ℓ/l_P | A | Result |
|---|---|---|---|---|---|
| Standard Model (4, 45, 12) | 1 | 283 | 0.163 | 0.035 | tachyon at Q = 0.52 m_P |
| with 3 right-handed neutrinos | 4 | 292 | 0.326 | 0.137 | tachyon at Q = 0.64 m_P |
| the same, Higgs ξ = 1/6 | 0 | 292 | – | – | no gravity induced |
| the same with 8 more Weyl fermions | 12 | 316 | 0.564 | 0.380 | none; first poles complex, \|Q\| = 0.61/ℓ |

Seven more real scalars also work. The tachyons vanish for c below 0.31 (first row) or 0.61 (second).

**Cosmological term.** Loops give a term proportional to (n_b − n_f)/ℓ⁴ times ∫√−g [1, Eq. 18; 2]. At fixed √−g it is a constant and drops out of the trace-free equations; Λ returns as a constant of integration, not predicted.

## What it has been checked against
- `gr-limit`: partial. The Einstein term and G are derived at one loop; dominance of a classical space-time, γ and β are not computed.
- `graviton-spin2`: argued. The pole at p² = 0 of [3] is massless; **failed on ghosts** for Standard Model content (the tachyon above).
- `weinberg-witten`: argued, escape (b). The metric is a fundamental gauge field, and the trace-free stress tensor vanishes on physical states, so it carries no graviton momentum.
- `cosmological-constant`: not passed. Λ is an integration constant. [9, abstract] finds it technically natural in unimodular gravity; [10] argues nothing is gained.
- `bh-entropy`: partial, from sources. If all of G is induced, A/4G is the entanglement entropy of the same fields [4, 5]. For vectors and ξ ≠ 0 scalars a contact term spoils the identity [6, 8]; [7] reads the vector term as edge modes.
- `newton-quantum-correction`, `one-loop-gravity`: not computed. The metric is quantum, so I expect the usual graviton term plus matter terms.
- `inverse-square-short-range`, `graviton-mass`, `gw-speed`, `equivalence-principle`, `lorentz-violation-photons`: no new field is added, so no light mode beyond the graviton is expected; Lorentz invariance and universal coupling are **inputs**. Argued.
- `two-loop-divergence`, `hawking-temperature`, `bh-unitarity`, `entropy-bounds`, `kerr-ringdown`, `tensor-modes`: not yet checked.

Against the eleven requirements gathered from `synthesis/` (file on branch `task/959`, not yet accepted): it answers 1 (G computed from ℓ and the species; Λ and ξ declared inputs) and 4 (no extra field; the induced massive poles sit at 0.6/ℓ or are tachyons). It partly answers 2 and 7. It does not meet 3, 5, 8, 9 (the observed content fails), 10 (coupling put in), 11 (the cutoff is not a theory), and assumes 6.

## How it differs from existing approaches
- Sakharov [11], as presented in [1, Sec. 4]: tree-level constants zero, cutoff near the Planck scale, and "quietly agree to ignore Λ, K₂ and K₄". I do not ignore them. [1, Sec. 6] and [8] instead demand finiteness through sum rules on the spectrum; I keep the cutoff.
- [2] gives the running 1/G(μ) = 1/G(0) − Nμ²/(12π) with a non-zero value at the strong-coupling scale. [3] studies the poles for a free μ and finds the tachyons for A < 1/e. Neither ties μ to the scale where 1/G is generated, which is what gives A = 10N₁/(c²N₂).
- [9, section on Sakharov's induced gravity] notes that Sakharov's proposal applies equally to a conformal structure, the unimodular case. I found no paper combining it with zero curvature-squared couplings.
- Searches, 2 December 2026: two web searches (induced gravity with unimodular constraint and Weyl-squared tachyon; the resummed propagator's species counts). The stability condition was not found; two searches are weak evidence.
- In this project: no earlier framework. `log-neutral-spectrum` (dead) also drew a condition on particle content from a one-loop coefficient and was broken because the constant depended on an unforced choice. The number c plays that role here; see the first kill condition.

## What it predicts
1. **Gravity changes at ℓ = l_P √(N₁/12π)**, below the Planck length for any content near the Standard Model's (0.16 to 0.56 l_P above). General relativity has no such length. Unmeasurably small.
2. **The graviton propagator has no free curvature-squared parameter.** Its relative deviation from 1/p² at Euclidean momentum Q is (N₂Q²/(120π m_P²)) ln(c²/(Q²ℓ²)); at 10 TeV with Standard Model content, about 4 × 10⁻²⁹ (computed). In general relativity as an effective theory the logarithm's scale is a free constant.
3. **A condition on what exists below 1/ℓ:** N₁ > 0 and N₁/N₂ > 0.0368c². The Standard Model fails it for c = 1. With three right-handed neutrinos, G > 0 also needs the Higgs ξ < 1/6.

## What would kill it
1. A calculation of c for the proper-time cutoff, or for any covariant regulator, with A < 1/e for the known particles and no further light matter: the vacuum then decays in about a Planck time. If c varies by order one between covariant regulators, the condition predicts nothing, as with `log-neutral-spectrum`.
2. The sign of the induced Einstein term. [1, Eq. 21 with Table 1] gives minimal scalars the opposite overall sign to [2, Eq. 15] and to my rederivation. If [1] is right, G > 0 needs N₁ < 0, the Weyl term has the stable sign and the tachyon becomes a massive spin-2 ghost: a different theory.
3. The metric's own loops shifting 1/G by an amount comparable to N₁/(12πℓ²), which is likely for N₁ of 1 to 12.
4. No Lorentz-invariant physical structure reproducing the cutoff.
5. Unimodular and ordinary gravity being the same quantum theory [10], in the sense that the 1/ℓ⁴ term still gravitates: Λ is then of Planck size.
6. A measured Higgs curvature coupling ξ ≥ 1/6 with only three right-handed neutrinos added.
7. An experiment showing gravity cannot entangle two masses: the metric here is quantum.

## Derived, argued, assumed
Derived here: the scalar heat-kernel signs, A = 10N₁/(c²N₂), the table. From sources: coefficients, propagator, poles, entropy statements.

## Sources
1. Visser 2002, "Sakharov's induced gravity: a modern perspective", arXiv:gr-qc/0204062, Eqs. 7, 18–23, 26, Table 1, Secs. 4 and 6. **Opened.**
2. Calmet, Hsu & Reeb 2008, arXiv:0803.1836, Eqs. 5, 15–18 and the cosmological-constant relation after them. **Opened** in part.
3. Calmet, Casadio, Kamenshchik & Teryaev 2017, arXiv:1708.01485, Eqs. 1, 4–9. **Opened** in part.
4. Jacobson 1994, arXiv:gr-qc/9404039. **Abstract opened.**
5. Larsen & Wilczek 1995, arXiv:hep-th/9506066. **Abstract opened.**
6. Kabat 1995, arXiv:hep-th/9503016. **Abstract opened.**
7. Donnelly & Wall 2014, arXiv:1412.1895. **Abstract opened.**
8. Frolov & Fursaev 1997, arXiv:hep-th/9703178. **Abstract opened.**
9. Carballo-Rubio, Garay & García-Moreno 2022, "Unimodular Gravity vs General Relativity: A status report", arXiv:2207.08499, section "Sakharov's induced gravity". Abstract and that section **opened**.
10. Padilla & Saltas 2014, arXiv:1409.3573. **Abstract opened.**
11. Sakharov 1967, Dokl. Akad. Nauk SSSR 177, 70. **Not opened**; as described in [1] and [9].
