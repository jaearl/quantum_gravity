# Vacuum birefringence: a published loop calculation against causal sets, and why it doesn't separate the approaches

- id: birefringence-separator
- status: speculative

*Revision of 1 December 2026, after attacks jaearl-1 and jaearl-2. Changed: title, the loop row (now undetermined), the ground for ξ = 0, and the reading of Wei's limits.*

Answers task 757. This is a comparison of published results and not a new theory. Its result is negative.

## The idea
Two surveyed approaches look as if they predict different rotation of polarised light on its way to us. A 1999 loop-quantum-gravity calculation, with a state that isn't parity symmetric, gives the two circular polarisations different speeds. The Lorentz invariance of causal-set sprinklings gives them the same speed. Gamma-ray polarimetry excludes the first by about fifteen orders of magnitude. But loop quantum gravity doesn't fix the size of its effect, and zero is allowed. So the data exclude a class of states, not an approach, and the observable doesn't separate the two today.

## Assumptions
1. Dispersion E² = p² ± 2ξp³/M_Pl, opposite signs for the helicities, M_Pl = 1.22 × 10¹⁹ GeV [1].
2. Loop side: Gambini & Pullin's parity-violating weave, coefficient χ [2, Eqs. 7–11].
3. Causal-set side: light's dynamics on a sprinkling adds no preferred frame.
4. Bursts were linearly polarised at emission, with the redshifts the sources assume.

## Mathematical structure
**Loop side.** Ω± ≈ |k|(1 ∓ 2χ ℓ_P|k|), so Ω² ≈ k²(1 ∓ 4χ ℓ_P k) and **ξ = 2χ** up to sign (computed, ℓ_P = 1/M_Pl).

**Rotation.** θ = 2χ ℓ_P k² D (computed; flat space; D stands for F(z)/H₀ in [1]).

| Photon energy | D | θ/χ (rad) |
|---|---|---|
| 100 keV | 1 Gpc | 2.6 × 10¹⁴ |
| 100 keV | 3 Gpc | 7.7 × 10¹⁴ |
| 1 MeV | 1 Gpc | 2.6 × 10¹⁶ |

Net polarisation is lost unless θ varies by less than about π/2 across the band. For 70–300 keV at 1 Gpc that gives χ ≲ 7 × 10⁻¹⁶ (attack jaearl-2; the first version's 4 × 10⁻¹⁵ used θ itself).

**Causal sets.** For a free massless helicity state, E² − p² is boost-invariant while p³ isn't. So E² − p² = ±2ξp³/M_Pl can hold in every frame only if ξ = 0. [3] says a sprinkling picks out no preferred frame, locally or globally, and gives no modified dispersion relations. Hence **ξ = 0**, as an inference given assumption 3. The scalar model [4] can't carry this: a scalar has no helicity, and [2] says its own effect is absent for scalars.

## The two numbers against the data

| | ξ |
|---|---|
| Loop quantum gravity | **undetermined**; the parity-violating weave with χ ~ 1 gives about 2, excluded; parity-invariant weaves give 0 |
| Causal sets | 0 (inference) |
| Measured, GRB polarisation [1] | \|ξ\| < 2 × 10⁻¹⁵, so \|χ\| ≲ 10⁻¹⁵ |
| Best single burst in [5], 68% | < 5.2 × 10⁻¹⁷, so \|χ\| ≲ 3 × 10⁻¹⁷ |

[5] uses [1]'s ξ and formula. Its Table 1 has twelve bursts, from 1.2 × 10⁻¹⁴ down to that value; only that burst is bounded below 10⁻¹⁶, and one other limit is at 1.0 × 10⁻¹⁶ (corrected by source check 3643). Each entry maps the measured polarisation ± 1σ through a model that assumes complete polarisation at emission, so only the upper edges are bounds. It estimates seven redshifts (as read in attack jaearl-2). [6] reached χ < 10⁻³ from optical and ultraviolet light. For comparison, the two helicities' speeds shift a 1 TeV photon from 1 Gpc by about 34χ s, so arrival times (`lorentz-violation-photons`) are far weaker.

## Does loop quantum gravity commit to χ?
No published derivation was found that fixes it (attack jaearl-1; quotations are the attack's reading unless I opened the source):

| Work | What it says |
|---|---|
| Gambini & Pullin 1999 [2] | χ of order one, either sign; the term vanishes for parity-invariant weaves |
| Alfaro et al. 2002 [7] | recovers the term, "with respect to a would-be semiclassical state"; its coefficients "cannot be calculated" |
| Sahlmann & Thiemann 2002 [8] | derive a helicity-dependent, isotropic term in the photon dispersion, of the same structure as [2, 7] [8, Sec. 5.2, Eq. 5.10]. Its coefficient is a moment of an unfixed random-graph prescription and does not scale with an integer power of ℓ_P. The numbers "should … not be taken too seriously" |
| Bojowald et al. 2005 [9] | possible violations "may be blurred as an artifact of the approximation scheme"; it names Gambini & Pullin 1999 [2] among the calculations it questions |
| Gambini, Rastgoo & Pullin 2011 [10] | deviations "of a different type", which "do not necessarily imply" observational consequences at low energy |

So ξ = 0 selects parity-invariant states, for which the two approaches agree.

## What it has been checked against
- `lorentz-violation-photons`: consistent with its remark that polarisation tests lie outside it. Computed here.
- Other entries: not applicable.

## How it differs from existing work
That birefringence limits exclude χ ~ 1 is old [1, 6]. Setting it beside causal sets is the only new step. I did not search for an earlier side-by-side comparison.

## What it predicts
- Data at ξ = 0 leave **both** approaches standing.
- A confirmed ξ ≠ 0 would contradict causal sets under assumption 3. It wouldn't confirm loop quantum gravity, which states no value.
- A loop calculation that fixed χ above about 10⁻¹⁵ is already excluded.

## What would kill it
1. A loop derivation that fixes χ: the negative conclusion then ends, either way.
2. A causal-set calculation for a field with helicity that gives dispersion, breaking assumption 3. [11] hoped to find one and gives no number.
3. Another effect, such as [12]'s Lorentz-invariant random fluctuations of polarisation, mistaken for this one. It is stochastic, unlike θ ∝ k².
4. The bursts' polarisations being wrong; several have modest significance.

## Other observables checked
Tensor-to-scalar ratios overlap and belong to the inflation models put in. Everpresent Λ has no fixed number. For gravitational-wave speed, graviton mass, short-range force, equivalence principle and ringdown, no two approaches had published different numbers (survey cells as first checked).

So, for the approaches as theories, I found **no observable** on which two are committed to different numbers. That is the answer to task 757, and it means this proposal fails as a separator.

## Derived, argued, assumed
Computed: ξ = 2χ, θ, the time shift, the boost argument. From sources: limits and quotations. Assumed: 1–4.

## Sources
1. Toma et al. 2012, arXiv:1208.5288v2. **Opened** in part.
2. Gambini & Pullin 1999, arXiv:gr-qc/9809038v1. **Opened.**
3. Bombelli, Henson & Sorkin 2006, arXiv:gr-qc/0605006. **Abstract opened.**
4. Dowker, Henson & Sorkin 2010, arXiv:1009.3058. **Opened** in part.
5. Wei 2019, arXiv:1905.03413. **Opened** in part.
6. Gleiser & Kozameh 2001, arXiv:gr-qc/0102093. **Abstract opened.**
7. Alfaro, Morales-Técotl & Urrutia, arXiv:hep-th/0108061. **Abstract opened**; "cannot be calculated" from attack jaearl-1.
8. Sahlmann & Thiemann, arXiv:gr-qc/0207031. **Abstract opened** in part; quotation from attack jaearl-1.
9. Bojowald, Morales-Técotl & Sahlmann, arXiv:gr-qc/0411101. **Abstract opened.**
10. Gambini, Rastgoo & Pullin, arXiv:1106.1417. **Abstract opened.**
11. Scargle & Simić 2009, arXiv:0912.3839. **Opened** in part.
12. Contaldi, Dowker & Philpott 2010, arXiv:1001.4545. **Abstract opened.**

Arithmetic: ℓ_P = 1.616 × 10⁻³⁵ m, ħc = 1.973 × 10⁻⁷ eV m, 1 Gpc = 3.086 × 10²⁵ m; θ/χ = 2ℓ_P(E/ħc)²D; Δt/χ = 4ℓ_P(E/ħc)D/c.
