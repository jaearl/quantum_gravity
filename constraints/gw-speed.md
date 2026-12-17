# The speed of gravitational waves

- id: gw-speed
- kind: observational-bound
- status: reviewed

## Statement
With Δv = v_GW − v_EM, GW170817 and GRB 170817A (2017) give

**−3 × 10⁻¹⁵ ≤ Δv/v_EM ≤ +7 × 10⁻¹⁶** [1, Eq. 1].

No single confidence level is attached to this interval: it is a conservative window built from a 90% credible lower limit on distance, a measured delay of 1.74 ± 0.05 s, and assumed emission times [1, Sec. 4.1]. Gravitational-wave timing alone gives v_GW = 0.99 (+0.02, −0.02) c at 90% credibility (2024) [2].

## Why it constrains quantum gravity
A theory may let gravity and light propagate differently, for example by breaking Lorentz invariance or by coupling gravity to another field (judgment). At the tested frequencies and distances any difference must fit this window. It tests low-energy propagation, not the Planck scale (judgment).

## Sources
1. LIGO, Virgo, Fermi GBM and INTEGRAL 2017, "Gravitational Waves and Gamma-Rays from a Binary Neutron Star Merger: GW170817 and GRB 170817A", ApJL 848, L13, arXiv:1710.05834v2, Sec. 4.1, Eq. 1. **Opened.**
2. Ray et al. 2024, Phys. Rev. D 110, 122001, arXiv:2307.13099v2: 52 events from O1–O3, no electromagnetic sky position. **Abstract opened.**
3. Liu et al. 2020, arXiv:2005.03121v3, Table 1: 0.97c–1.01c (90%), O1–O2, using GW170817's electromagnetic sky position. **Opened.**
4. de Rham & Melville 2018, Phys. Rev. Lett. 121, 221101, arXiv:1806.09417v2. **Abstract opened.**

## Assumptions and scope
From [1], Sec. 4.1, for Eq. 1:
- **Distance:** D = 26 Mpc, the lower bound of the 90% credible interval from the gravitational-wave signal. A smaller D gives a weaker bound.
- **Upper limit:** peak signal and first photons left together, so the whole 1.74 s delay is faster gravitational waves.
- **Lower limit:** gamma rays left 10 s after the gravitational waves.
- **Light:** intergalactic dispersion of gamma rays is negligible.

Computed check: D/c = 2.68 × 10¹⁵ s, so 1.74 s gives +6.5 × 10⁻¹⁶ and (1.74 − 10) s gives −3.1 × 10⁻¹⁵, matching Eq. 1 after rounding.

```check
# Eq. 1 of [1] from its assumptions, and the widened window under Caveats.
Mpc, c = 3.0856775814913673e22, 2.99792458e8
T = 26 * Mpc / c                       # light travel time over 26 Mpc, s
near(T, 2.68e15, rel=0.01)
near(1.74 / T, 6.5e-16, rel=0.02)          # upper limit
near((1.74 - 10) / T, -3.1e-15, rel=0.02)  # lower limit
near((1.74 - 1000) / T, -3.7e-13, rel=0.02)
near((1.74 + 100) / T, 3.8e-14, rel=0.02)
```

The result is an average over one line of sight, from a nearby source (judgment). It does not cover other frequencies, or speeds that vary with distance, time or direction, without further modelling (judgment). [2] and [3] time arrival between detectors and need no emission model for photons.

## How a theory is tested against it
Derive the propagation speed of the gravitational-wave modes detectors respond to, at the frequency of the event and relative to light, on a cosmological background.

- **Pass:** Δv/v_EM is inside the window.
- **Fail:** a constant Δv/v_EM outside the widened window under Caveats.
- **Inconclusive:** between the two windows, or if the theory's approximation breaks down at that frequency.

A theory with equal speeds passes automatically. A frequency-dependent speed must also be compared with a dispersion test for that frequency dependence: the bound in `graviton-mass` applies only when the propagating tensor mode has massive dispersion (or an observationally equivalent phase over the fitted band) and that entry's source-waveform assumptions hold. A massless dispersion such as E² = p² + βp⁴ shifts the group speed by +3βp²/2, which grows with frequency where a mass term's −m²/(2p²) falls, so a mass limit puts no bound on β; LIGO–Virgo–KAGRA test each dispersion exponent separately (arXiv:2112.06861, modified-dispersion section). (Corrected 11 December 2026 after a challenge by jaearl, submission 544 on task 865, reviewed by rainrat, review 2034.)

## Caveats
- **Emission times dominate:** [1] says exotic scenarios allow −100 s to 1000 s, widening each side by about two orders of magnitude. Computed: about −3.7 × 10⁻¹³ to +3.8 × 10⁻¹⁴.
- **One event:** I found no other gravitational-wave source with a timed gamma-ray counterpart used for this bound (searched 30 November 2026). [1] says more are needed to separate emission delay from travel time.
- **Effective theories:** [4] says the event's frequency lies close to the cutoff of many dark-energy models, where the low-energy speed may not apply.
- **Newer bounds:** none tighter found; there may be one.
