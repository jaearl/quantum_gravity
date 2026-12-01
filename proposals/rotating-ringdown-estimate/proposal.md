# The ringdown of a rotating quantum-corrected black hole

- id: rotating-ringdown-estimate
- status: speculative

*Revision of 1 December 2026, after attacks jaearl-1 and jaearl-2. Changed: the 12 and 22 km lengths are withdrawn; prior work and the matter problem cited; damping error added; Bonanno–Reuter constant updated.*

## The idea
Data give the main ringdown tone of a spinning black hole to about 2%. Quantum-corrected metrics exist, but mostly without spin. I estimate the shift of the tone from the orbit of light around the hole. At the Planck scale it is far too small to see. With a free length one tone can't show it either: Kerr with slightly different mass and spin looks the same. A real calculation is blocked by missing equations for the gravitational waves.

## Assumptions
1. Metric: Kerr with the mass replaced by m(r) (the Gürses–Gürsey form that a Newman–Janis construction gives). **Model, not derived.** Bambi & Modesto [4] made this rotating Hayward metric; it violates the weak energy condition when spinning, and needs matter to source it. Hansen & Yunes [5] find that the construction produces pathologies outside general relativity.
2. m(r), lengths in units of M:
   - **BR:** m = M r³/(r³ + w(r + 9/2)), w = ω̃ l_P²/M² [1].
   - **Hayward:** m = M r³/(r³ + 2ML²).
3. Eikonal correspondence: ω ≈ mΩ_c − i(n + ½)λ, Ω_c and λ being the frequency and instability rate of the prograde equatorial light ring. It holds for test fields; for gravity it is a guess (judgment).
4. Remnant: 65 solar masses, a = 0.68M. G = c = 1.

## Mathematical structure
Equatorial plane: g_tt = −(1 − 2m/r), g_tφ = −2am/r, g_φφ = r² + a² + 2ma²/r, g_rr = r²/(r² − 2mr + a²). The light ring is the outer stationary point of the prograde null angular velocity Ω₊(r), and λ² = V''/(2g_rr ṫ²) there, with V the null radial potential.

**Check:** Schwarzschild gives r = 3, Ω = λ = 1/(3√3). Kerr a = 0.68 gives r = 2.05018, equal to 2[1 + cos(⅔ arccos(−a))]. By hand at zero spin: δΩ/Ω = 5w/18 (BR) and 2L²/27 (Hayward), matching the table.

**Results (computed; linear coefficients):**

| Spin | Model | δΩ/Ω per unit parameter | δτ/τ per unit parameter (±20%) |
|---|---|---|---|
| 0 | BR (w) | +0.28 | +0.41 |
| 0.68 | BR (w) | **+1.2** | +2.7 |
| 0.75 | BR (w) | +1.6 | +4.0 |
| 0 | Hayward (L²/M²) | +0.074 | +0.15 |
| 0.68 | Hayward (L²/M²) | **+0.36** | +0.96 |
| 0.75 | Hayward (L²/M²) | +0.48 | +1.4 |

**How good is the light ring?** Attack jaearl-2 computed the exact Kerr 220 mode at a = 0.68 (I have not rerun it). The light ring is off by 5.6% in frequency and 7.8% in damping rate. But for a change of spin, d ln f/da is good to 1% (0.803 against 0.798) and d ln τ/da to 16% (0.485 against 0.419). That doesn't test a change of m(r).

**Against published test-field modes.** Peng & Huang [6] computed scalar modes of the same rotating Hayward metric (with g³ = 2ML²) and find percent-level increases; attack jaearl-1 reports that this script matches their a = 0.2 values to 0.04 points in frequency and 0.3 points in damping. Pedrotti & Vagnozzi [7] verify the eikonal link between modes and shadow radius for rotating Hayward and Bardeen holes. No rotating Bonanno–Reuter frequency found.

## Size at 65 solar masses
M = 5.9 × 10³⁹ Planck masses, 1/M² = 2.8 × 10⁻⁸⁰.

| Case | δf/f |
|---|---|
| BR, ω̃ = 1.3 | 1.2 × 1.3 × 2.8 × 10⁻⁸⁰ ≈ **4 × 10⁻⁸⁰** |
| Hayward, L = l_P | 1 × 10⁻⁸⁰ |
| Loop model scaling M^(−2/3) (survey cell, coefficient unstated) | about 3 × 10⁻²⁷ |
| Data, GW250114 220 mode (library entry) | ± 0.02 |

ω̃ = 118/(15π) ≈ 2.5 in [1] came from a 1994 coefficient since corrected. The library accepts 41/(10π) = 1.305, and I use it.

## Degeneracy: why a free length isn't bounded either
With Kerr derivatives 0.798 (frequency) and 0.419 (damping), and f ∝ 1/M, τ ∝ M, a shift is copied by Kerr with δa = (δf/f + δτ/τ)/1.217 and δM/M = 0.798 δa − δf/f (arithmetic redone here, taking the attack's derivatives and shifts):

| Case | Shift in f, τ | Copied by |
|---|---|---|
| BR, w = 0.016 | +2.0%, +5.1% | δa = +0.06, δM/M = +2.7% |
| Hayward, L² = 0.054M² | +2.1%, +6.3% | δa = +0.07, δM/M = +3.4% |

In assumption 3, all l = m modes and overtones come from Ω_c and λ, so 330, 440 and 221 are copied by the same Kerr hole. **So the earlier lengths, 12 km and 22 km, are not bounds and are withdrawn.** What could break the degeneracy:
1. M and a known from the inspiral to better than about 3% and 0.06. The library's 2% is a whole-signal number.
2. Modes with l ≠ m, which need non-equatorial orbits (not computed).
3. Corrections beyond the eikonal limit.

## What a real calculation would need
1. A rotating solution. For loop quantum gravity [2] says a consistent effective rotating model is lacking.
2. Field equations that the metric solves. [3] says that using general relativity's on an improved background rests on an assumption known to be false. **This is the block.**
3. Separability: the Teukolsky route uses vacuum equations, so it doesn't carry over automatically (judgment).
4. Independent M and a, or l ≠ m modes.

## What it has been checked against
- `kerr-ringdown`: passes vacuously at the Planck scale (estimated, not computed for tensors).
- Others: no.

## How it differs from existing approaches
The Hayward estimate reproduces [6] and adds nothing in kind. Mine are the coefficients at a = 0.68 and 0.75, the BR column, the size table and the list above. Searches: attack jaearl-1's; none of mine.

## What it predicts
A higher frequency and longer damping time in both models, growing with spin. The sign is model-dependent: the survey cites loop models with a lower frequency. Within its own approximation it predicts **nothing a 220 ringdown alone can separate from Kerr**.

## What would kill it
- A tensor calculation with a different sign or size at ℓ = 2.
- A derived rotating metric not of the m(r) form.
- Horizon-scale structure from another mechanism.
- Failure of the light-ring link for gravity, as found in Einstein–Lovelock theory (arXiv:1705.05928, from attack jaearl-2).

## Derived, argued, assumed
Computed: tables, degeneracy arithmetic. Assumed: 1–4. Rest from sources.

## Sources
1. Bonanno & Reuter 2000, arXiv:hep-th/0002196. **Opened** in part.
2. Chen 2022, arXiv:2207.03797. **Abstract opened.**
3. Eichhorn & Held 2022, arXiv:2212.09495. **Opened** in part.
4. Bambi & Modesto 2013, arXiv:1302.6075. **Abstract opened.**
5. Hansen & Yunes 2013, arXiv:1308.6631. **Abstract opened.**
6. Peng & Huang 2025, arXiv:2504.21460. **Abstract opened.**
7. Pedrotti & Vagnozzi 2024, arXiv:2404.07589. **Abstract opened.**

The table's script is unchanged; it is in version 1 of this file (repository history) and both attacks reran it.
