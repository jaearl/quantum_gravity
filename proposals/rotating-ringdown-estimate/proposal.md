# The ringdown of a rotating quantum-corrected black hole

- id: rotating-ringdown-estimate
- status: speculative

*Revision of 6 December 2026 (task 3352): results [8, 9] added; Bonanno–Reuter rows relabelled; comparison with a derived theory added. Earlier revision: 1 December, after attacks jaearl-1 and jaearl-2.*

## The idea
Data give the main ringdown tone of a spinning black hole to about 2%. I estimate the tone's shift from the orbit of light around the hole. At the Planck scale it is far too small to see; with a free length, Kerr with slightly different mass and spin looks the same. A real calculation with spin is blocked by missing equations for the gravitational waves.

## Assumptions
1. Metric: Kerr with the mass replaced by m(r) (the Gürses–Gürsey form that a Newman–Janis construction gives). **Model, not derived.** The rotating Hayward metric [4] violates the weak energy condition and needs matter to source it; the construction produces pathologies outside general relativity [5].
2. m(r), lengths in units of M:
   - **BR:** m = M r³/(r³ + w(r + 9/2)), w = ω̃ l_P²/M² [1].
   - **Hayward:** m = M r³/(r³ + 2ML²).
3. Eikonal correspondence: ω ≈ mΩ_c − i(n + ½)λ, Ω_c and λ being the frequency and instability rate of the prograde equatorial light ring. For gravity it is a guess.
4. Remnant: 65 solar masses, a = 0.68M. G = c = 1.

## Mathematical structure
Equatorial plane: g_tt = −(1 − 2m/r), g_tφ = −2am/r, g_φφ = r² + a² + 2ma²/r, g_rr = r²/(r² − 2mr + a²). The light ring is the outer stationary point of the prograde null angular velocity Ω₊(r); λ² = V''/(2g_rr ṫ²) there, V the null radial potential.

**Check:** Schwarzschild gives r = 3, Ω = λ = 1/(3√3); Kerr a = 0.68 gives r = 2.05018, the closed form. By hand at zero spin: δΩ/Ω = 5w/18 (BR) and 2L²/27 (Hayward), matching the table.

**Results (computed; linear coefficients):**

| Spin | Model | δΩ/Ω per unit parameter | δτ/τ per unit parameter (±20%) |
|---|---|---|---|
| 0 | BR (w) | +0.28 | +0.41 |
| 0.68 | BR (w) | **+1.2** | +2.7 |
| 0 | Hayward (L²/M²) | +0.074 | +0.15 |
| 0.68 | Hayward (L²/M²) | **+0.36** | +0.96 |

**How good is the light ring?** Against the exact Kerr 220 mode at a = 0.68 (attack jaearl-2) it is off by 5.6% in frequency and 7.8% in damping rate; its spin derivatives are good to 1% and 16%.

**Against published test-field modes.** This script matches the fundamental ℓ = m = 1 scalar mode of the same rotating Hayward metric [6, Sec. 4.1] at a = 0.2, g = 0.7 to 0.04 points in frequency and 0.3 in damping rate (attack jaearl-1); [6]'s own eikonal table (Sec. 5, Table 6) gives the damping shift directly. [7] verifies, for a scalar test field at ℓ = 12 and to about 1%, that the real part of the eikonal frequencies of rotating Hayward holes reproduces the shadow radius; the damping part and gravitational modes are not tested there.

## Size at 65 solar masses
M = 5.9 × 10³⁹ Planck masses, 1/M² = 2.8 × 10⁻⁸⁰.

| Case | δf/f |
|---|---|
| BR, ω̃ = 1.3 (star-type) | 1.2 × 1.3 × 2.8 × 10⁻⁸⁰ ≈ **4 × 10⁻⁸⁰** |
| Hayward, L = l_P | 1 × 10⁻⁸⁰ |
| Loop model scaling M^(−2/3) (survey cell, coefficient unstated) | about 3 × 10⁻²⁷ |
| Data, GW250114 220 mode (library entry) | ± 0.02 |

ω̃ = 41/(10π) = 1.305 ([1] used 118/(15π)).

## Two published results that bear on this
**The BR column is a star's correction, not a hole's.** BR's m(r) is built to reproduce the 1/r³ quantum correction to Newton's potential at large r; ω̃ is its coefficient [1]. Calmet & El-Menoufi show that an eternal Schwarzschild hole stays an exact solution with the local and ln □ one-loop terms quadratic in curvature [8, Sec. 3, Eqs. 4–6, 12], and that the 1/r³ correction is the field outside a star [8, Eq. 33; Sec. 6]. So the BR rows are **kept but relabelled**: a star-type correction applied to a hole. Not withdrawn: the asymptotic-safety improvement is not the one-loop action, and [8] does not test it.

**The calculation called blocked has been done without spin, for a derived theory.** Cardoso, Kimura, Maselli & Senatore [9, Eqs. 1, 3, 18, 19] integrate the perturbation equations of general relativity plus quartic curvature terms, ε₁ = 1/(MΛ)⁶: for ℓ = 2 the fractional shifts of (Re ω, Im ω) per unit ε₁ are (0.45, −2.75), even, and (0.22, −0.64), odd. Against the Hayward row at zero spin, with L = 1/Λ:

| | frequency | damping time | 2% in frequency needs | at L = l_P |
|---|---|---|---|---|
| Hayward, light ring | +0.074 (L/M)² | +0.15 (L/M)² | L = 0.52M | 2 × 10⁻⁸¹ |
| [9], even ℓ = 2 | +0.45 (L/M)⁶ | +2.75 (L/M)⁶ | L = 0.60M | 10⁻²³⁹ |

Signs agree, and the lengths that matter are the same, of order M. Two things differ in kind: the power (6, not 2), and even and odd modes shifting differently, which no m(r) metric in the eikonal limit shows and a shifted Kerr cannot copy.

```check
hay_f, hay_t = 0.074, 0.15                      # this file's table, zero spin, per (L/M)^2
car_f, car_i = 0.45, -2.75                      # Cardoso et al. Eq. 19, even l = 2, per epsilon_1 = (L/M)^6
L_h = (0.02 / hay_f) ** 0.5
L_c = (0.02 / car_f) ** (1 / 6)
assert abs(L_h - 0.52) < 0.005 and abs(L_c - 0.595) < 0.005
x = 2.8e-80                                     # (l_P/M)^2 at 65 solar masses
assert abs(hay_f * x / 2.1e-81 - 1) < 0.02 and 0.5e-239 < car_f * x ** 3 < 2e-239
assert -car_i > 0 and hay_t > 0                 # damping rate falls, so damping time rises, in both
assert abs(-car_i * 0.02 / car_f - 0.122) < 0.001 and abs(hay_t * L_h ** 2 - 0.041) < 0.001   # damping-time shift at a 2% frequency shift
assert abs(0.45 / 0.22 - 2.05) < 0.01           # even and odd differ by a factor two: isospectrality broken
assert abs(41 / (10 * 3.141592653589793) - 1.305) < 1e-3
```

## Degeneracy: why a free length isn't bounded either
With Kerr derivatives 0.798 (frequency) and 0.419 (damping), f ∝ 1/M and τ ∝ M, a shift is copied by Kerr with δa = (δf/f + δτ/τ)/1.217 and δM/M = 0.798 δa − δf/f:

| Case | Shift in f, τ | Copied by |
|---|---|---|
| BR, w = 0.016 | +2.0%, +5.1% | δa = +0.06, δM/M = +2.7% |
| Hayward, L² = 0.054M² | +2.1%, +6.3% | δa = +0.07, δM/M = +3.4% |

The l = m modes and overtones are copied too. **The earlier lengths, 12 km and 22 km, stay withdrawn.** What could break the degeneracy: M and a known from the inspiral to better than about 3% and 0.06; modes with l ≠ m (not computed); corrections beyond the eikonal limit, such as the parity splitting of [9].

## What a real calculation would need
A rotating solution (for loop quantum gravity [2] says a consistent effective one is lacking); field equations that the metric solves ([3]: using general relativity's on an improved background rests on an assumption known to be false; **this is the block**, and [9] shows the calculation when the equations exist); and independent M and a, or l ≠ m modes.

## What it has been checked against
`kerr-ringdown` only: passes vacuously at the Planck scale (estimated, not computed for tensors).

## How it differs from existing approaches
The Hayward estimate reproduces [6]'s ℓ = 1 percentages at a = 0.2 and its Lyapunov exponent shift (Table 1); [9] is the derived, non-rotating counterpart. Mine are the coefficients at a = 0.68, the BR rows and the size table. Searches: attack jaearl-1's, and those made for `zero-action-gravity`'s `ringdown-220.md`.

## What it predicts
A higher frequency and longer damping time in both models, growing with spin; the sign is model-dependent. Within its own approximation, **nothing a 220 ringdown alone can separate from Kerr**.

## What would kill it
- A tensor calculation with a different sign or size at ℓ = 2.
- A derived rotating metric not of the m(r) form.
- Failure of the light-ring link for gravity, as in Einstein–Lovelock theory (arXiv:1705.05928, from attack jaearl-2).

## Sources
1. Bonanno & Reuter 2000, arXiv:hep-th/0002196. **Opened** in part.
2. Chen 2022, arXiv:2207.03797. **Abstract opened.**
3. Eichhorn & Held 2022, arXiv:2212.09495. **Opened** in part.
4. Bambi & Modesto 2013, arXiv:1302.6075. **Abstract opened.**
5. Hansen & Yunes 2013, arXiv:1308.6631. **Abstract opened.**
6. Peng & Huang 2025, arXiv:2504.21460. **Opened (TeX):** Sec. 4.1, Tables 1, 5, 6 (via attack jaearl-1 and source check 3918).
7. Pedrotti & Vagnozzi 2024, arXiv:2404.07589. **Abstract opened.**
8. Calmet & El-Menoufi 2017, "Quantum corrections to Schwarzschild black hole", arXiv:1704.00261. **Opened** (ar5iv): Secs. 3, 5, 6; Eqs. 4–6, 12, 33.
9. Cardoso, Kimura, Maselli & Senatore 2018, "Black holes in an effective field theory extension of general relativity", arXiv:1808.08962. **Opened** (ar5iv): Eqs. 1, 3, 18–20.

The table's script is unchanged (version 1 of this file; both attacks reran it). The check block was run in my own script, not the project checker. Disclosure: I wrote `zero-action-gravity`'s `ringdown-220.md`, which uses [8] and [9].
