# Vacuum birefringence: an observable on which two approaches differ

- id: birefringence-separator
- status: speculative

Answers the open question in task 757. This is a comparison of published results and not a new theory, so some template sections are short.

## The idea
Two surveyed approaches give different numbers for how the polarisation of light rotates on its way to us. A calculation in loop quantum gravity, using a "weave" state that is not parity symmetric, gives the two circular polarisations different speeds. Causal set theory gives them the same speed. Polarised gamma rays from distant bursts measure this difference extremely well.

## Assumptions
1. Dispersion relation E² = p² ± 2ξp³/M_Pl, with opposite signs for the two helicities [1].
2. Loop quantum gravity: the weave calculation of Gambini & Pullin, with a parity-violating state [2, Eqs. 7–11].
3. Causal sets: light propagates on a causal set sprinkled at random into Minkowski space [3, 4].
4. The bursts' photons were linearly polarised at emission, as measured on arrival.

## Mathematical structure
**Loop side.** [2, Eq. 11]: Ω± ≈ |k|(1 ∓ 2χ ℓ_P|k|), χ "of order one" and of either sign. Squaring, Ω² ≈ k²(1 ∓ 4χ ℓ_P k), so **ξ = 2χ** up to sign (computed, taking ℓ_P = 1/M_Pl).

**Rotation.** Linear polarisation turns by half the phase difference, θ = 2χ ℓ_P k² D (computed; flat space, no redshift, D the distance).

| Photon energy | D | θ/χ (rad) |
|---|---|---|
| 100 keV | 1 Gpc | 2.6 × 10¹⁴ |
| 100 keV | 3 Gpc | 7.7 × 10¹⁴ |
| 1 MeV | 1 Gpc | 2.6 × 10¹⁶ |

θ grows as k², so a band of energies is scrambled, and the net polarisation lost, unless θ varies by less than about one radian across it. At 100 keV and 1 Gpc that means χ ≲ 4 × 10⁻¹⁵, the same order as the published limits.

**Causal set side.** [3] proves that a discrete structure intrinsic to a sprinkling picks out no preferred frame, and says this excludes modified dispersion relations. [4] finds the usual dispersion relation in a scalar model of light, and says the speed of photons from distant sources is unaffected. So **ξ = 0**.

## The two numbers against the data

| | ξ |
|---|---|
| Loop quantum gravity, parity-violating weave, χ ~ 1 | about 2 |
| Causal sets | 0 |
| Measured limit, GRB polarisation [1] | \|ξ\| < O(10⁻¹⁵) |

The gap is about 2 × 10¹⁵ times the sensitivity. Newer tabulated limits reach about 10⁻¹⁶–10⁻¹⁷ for single bursts [5, Table 1]; I did not check that paper's normalisation of its parameter against [1]'s. The comparison is done with existing data: the limit becomes |χ| ≲ 5 × 10⁻¹⁶.

By contrast the arrival-time test is weak. The group speeds of the helicities differ from c by 4χℓ_P k, so a 1 TeV photon from 1 Gpc is shifted by about 34χ s (computed). That is the LHAASO route of the library's `lorentz-violation-photons`, good to |χ| of about 0.03.

## What it has been checked against
- `lorentz-violation-photons`: consistent with its remark that polarisation tests lie outside the entry. Computed here.
- Other entries: not applicable.

## How it differs from existing work
That birefringence limits exclude Gambini–Pullin at χ ~ 1 is not new: [1] and earlier papers constrain this form. New here, as far as I know, is only setting it beside the causal-set result as a separator for this scorecard. I did not search for an earlier side-by-side comparison.

## What it predicts
- A confirmed non-zero ξ at any level would contradict [3, 4].
- A zero result, the present one, contradicts χ ~ 1 and is the causal-set number. It does not confirm causal sets, since every Lorentz-invariant theory predicts it.

## What would kill it as a test
1. **No commitment from loop quantum gravity.** [2] says the term vanishes for parity-invariant weaves, or on average for random orientations, and calls the paper a condition on semiclassical states. The survey cell is `contested`. So the test excludes a *scenario*, not the approach. This is the main weakness.
2. A causal-set calculation for the real electromagnetic field that gives a dispersion. [6] hoped to find one but reports no number.
3. A different polarisation effect: [7] builds Lorentz-invariant random fluctuations of polarisation, motivated by causal sets, and tests it on the microwave background. It is stochastic, so it depolarises rather than rotating by a fixed angle, and would need separating from θ ∝ k².
4. The bursts' polarisation measurements turning out wrong: several have modest significance.

## Other observables I checked
- **Tensor-to-scalar ratio:** loop quantum cosmology 4.3 × 10⁻³, R² asymptotic safety 0.0033–0.0076, string fibre inflation 0.005–0.007 (values from the project's `tensor-modes` cells). They overlap, and each is that of the inflation model put in.
- **Dark energy:** causal sets' everpresent Λ fluctuates at order of the critical density; other approaches in the survey take a constant. Different in kind, but the causal-set side is a random process with no fixed number, and models are disputed (`causal-sets/cosmological-constant`, pending).
- **Gravitational-wave speed, graviton mass, short-range force, equivalence principle, ringdown:** no two approaches have published different numbers, by the survey cells.

So for the approaches *as theories*, I found no observable on which two are committed to different numbers. Birefringence is the nearest, between named calculations.

## Sources
1. Toma et al. 2012, "Strict Limit on CPT Violation from Polarization of γ-Ray Bursts", arXiv:1208.5288v2, abstract, Eq. 3 region. **Opened** in part.
2. Gambini & Pullin 1999, arXiv:gr-qc/9809038v1, Eqs. 7–11, discussion. **Opened.**
3. Bombelli, Henson & Sorkin 2006, arXiv:gr-qc/0605006v1. **Abstract opened.**
4. Dowker, Henson & Sorkin 2010, arXiv:1009.3058v2, closing pages. **Opened** in part.
5. Wei 2019, arXiv:1905.03413v1, abstract, Table 1. **Opened** in part.
6. Scargle & Simić 2009, arXiv:0912.3839. **Opened** in part.
7. Contaldi, Dowker & Philpott 2010, arXiv:1001.4545. **Abstract opened.**

Arithmetic: ℓ_P = 1.616 × 10⁻³⁵ m, ħc = 1.973 × 10⁻⁷ eV m, 1 Gpc = 3.086 × 10²⁵ m; θ/χ = 2ℓ_P(E/ħc)²D; Δt/χ = 4ℓ_P(E/ħc)D/c.
