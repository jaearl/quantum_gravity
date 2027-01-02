# Prompt tensor ringdown and a delayed return from a Kerr surface

- id: kerr-surface-return
- kind: note
- status: speculative

## The idea

Hold the exterior and merger excitation fixed and change only an inner boundary. How early could a distant observer detect the difference? A causal model can have a very different global resonance spectrum and still reproduce the early tensor 220 waveform. This is a control calculation for interpreting rotating quantum-gravity metrics. It is a worked check of published results [A, C, M], not a new result, and it says nothing that separates one approach to quantum gravity from another: the Planck length enters once, as the size of the gap, and only through a logarithm.

## Assumptions

Use a vacuum Kerr exterior, dimensionless spin 0.68, negligible cosmological redshift, mass 60–70 solar masses. Truncate it at a stationary surface of constant Boyer–Lindquist radius one Planck length from the would-be horizon. "One Planck length" is read in two ways, and both are carried: (a) proper length along an equatorial constant-time radial slice (our choice; [M, Eqs. 3, 4] and [A] use the rotation axis, which gives a gap smaller by (1+s)/2); (b) one Planck time of proper time before the horizon for equatorial infall from rest at infinity with zero angular momentum. The placement, any reflectivity and the absence of independently excited surface radiation are model assumptions. No rotating quantum-gravity solution or material stress tensor is derived. Compare retarded responses to the same disturbance near the exterior potential barrier.

## Mathematical structure

The unchanged vacuum exterior justifies linear spin-2 Kerr perturbation theory there. Use the Teukolsky radial equation in wave form, outgoing at infinity, with a causal inner reflection coefficient ℛ in the local corotating wave basis; [M, Eqs. 7, 8, 18] give the tortoise coordinate, wave equation and transfer function. In units of GM/c², with s = √(1−χ²), p = 1+s, m = 1−s, and L the Planck length:

- (a) integrating r dr/√((r−p)(r−m)) gives a coordinate gap d ≈ (L/M)²(p−m)/(4p²). At the pole the gap is smaller by the factor p/2.
- (b) the infall speed dr/dτ at the horizon is 2/p, so d ≈ (2/p)(L/M): linear in L, not quadratic.

The round trip between the surface and a reference radius r = 3 is twice the tortoise-coordinate difference. Its leading term is (2p/s) ln(1/d), where 2p/s = 2(1 + 1/s) is the usual spin correction [A]. Barrier phases and a frequency-dependent surface response can move the measured pulse peak.

```check
from math import sqrt, log, pi
chi = 0.68; s = sqrt(1 - chi**2); p, m = 1 + s, 1 - s
dx = lambda d: 3 - p - d + p/s*log((3 - p)/d) - m/s*log((3 - m)/(p - m + d))
def delays(mass):
    G = mass*4.92549e-6; lm = 1.616255e-35/(1476.625*mass)
    return [2*G*dx(d) for d in (lm**2*2*s/(4*p*p), lm**2*2*s/(8*p), lm*2/p)]   # (a), (a) at the pole, (b)
a60, a65, a70 = (delays(M)[0] for M in (60, 65, 70))
assert [round(x, 3) for x in (a60, a65, a70)] == [0.260, 0.281, 0.303]
b = [delays(M)[2] for M in (60, 65, 70)]
assert [round(x, 4) for x in b] == [0.1286, 0.1394, 0.1503]
assert abs(a65/b[1] - 2.019) < 1e-3 and abs(1/a65 - 3.553) < 1e-3 and abs(1/b[1] - 7.172) < 2e-3
assert abs(delays(65)[1] - a65 - 0.00021) < 2e-5                 # pole against equator
assert abs(delays(67.8)[0] - 0.2936) < 2e-4                      # [A, Eq. D7] has 0.29559
G = 65*4.92549e-6
f_thr = chi/p/(2*pi*G)                                           # m = 2 threshold, m Omega_H / 2 pi
f_220 = (1.5251 - 1.1568*(1 - chi)**0.1292)/(2*pi*G)             # fit: gr-qc/0512160, Table VIII (max error 1.85 %)
assert abs(f_thr - 195.0) < 0.1 and abs(f_220/f_thr - 1.34) < 0.01 and int(f_thr*a65) == 54
assert abs(1e5*G - 32.0) < 0.1 and abs(2*G*(p/s)*log(4) - 0.00210) < 1e-5
```

## What it predicts

| Mass (solar) | (a) static, s | (b) infalling, s |
|---|---|---|
| 60 | 0.260 | 0.129 |
| 65 | 0.281 | 0.139 |
| 70 | 0.303 | 0.150 |

The two readings differ by a factor 2.02, far more than any other input changes the answer. At 65 solar masses the cavity spacing is 3.55 Hz (a) or 7.17 Hz (b) if reflection phases vary slowly; this is a spacing between resonances, not a shift of the prompt 220. Before a reflected disturbance returns, the two retarded waveforms agree for identical exterior data in their common domain of dependence. The full spectrum needs the zeros of the transfer-function denominator. Delay alone fixes neither a complex 220 pole nor an echo amplitude.

All of this is published. [A] prints 0.29559 s for 67.8 solar masses and spin 0.68 [A, Eq. D7] and 0.2925 s [A, Eq. 6]; its own Eqs. 2–5 give 0.2917 s. Reading (a) gives 0.2936 s, within the spread of [A]'s values; the D7 value is about 1.3 % above [A]'s formula for all three of its events, which has not been traced (source check, task 3631), while Eq. 6 agrees with the formula to 0.3 % for all three, so Eq. 6 is the value to compare with (finding 7069, jaearl). [A] reported tentative evidence (2.5σ) for echoes at these delays; Ashton et al. 2016 (arXiv:1612.05625) criticised the method without a full analysis, and the reanalysis by Westerweck et al. 2018 (arXiv:1712.09966; p = 0.032 ± 0.016 for the same three events with the original priors, 0.144 with wider ones) found it consistent with noise. The logarithmic dependence is in [A, Sec. II] and [C, Eq. 37]; the gap formula is [M, Eq. 4] (on the axis), adapted to the equator; that the prompt ringdown is that of the black hole while late times see other poles is in [C, Sec. 4.2] and [M, Sec. III].

## What it has been checked against

- Zero reflectivity: the transfer-function correction vanishes.
- L → 2L in (a) shortens the delay by 2.10 ms at 65 solar masses; the pole instead of the equator lengthens it by 0.21 ms.
- Reference radius 2.5, 3, 4: 280.42, 281.45, 282.90 ms. Spin 0.63 to 0.73 at radius 3: 272.35 to 293.30 ms.
- Direct Simpson integration of the tortoise integrand in z = ln(r−p), 2048 panels, agrees with the closed form to 0.6 ns. Forming r = p + d in floating point would lose the surface.
- GWTC-4.0 [G] reports no evidence for post-merger echoes. That null result gives no bound on the gap without an excitation and reflection model; an arbitrarily weak reflection evades any search.

**Stability.** The corotating frequency is ω − mΩ_H. The m = 2 superradiant threshold mΩ_H/2π is 195 Hz at 65 solar masses. The 220 mode lies 34 % above it at this spin for every mass (ringdown fit, coefficients from memory, source not opened), so the prompt mode is outside the band. The cavity is not: in (a) about 54 m = 2 resonances lie below the threshold. For |ℛ| ≈ 1 these grow, since growth needs |ℛ ℛ_BH| > 1 [M, Sec. III.3, Eqs. 37, 38]; [M] quotes a growth time of order 10⁵ M or longer at χ = 0.5, which is 32 s here. So a perfectly reflecting surface at this spin is not a stationary endpoint, and the model is restricted to |ℛ ℛ_BH| < 1 in the band. [M, Sec. V] adds that |ℛ| = 1 objects are also excluded by the absence of the stochastic background their instability would produce (LIGO O1; Barausse et al. 2018, not opened here). The growth time at χ = 0.68 was not computed here; [C, Sec. 4.4.1, Eq. 77] gives an estimate at χ = 0.7, about 2 × 10³ to 1 × 10⁴ s at 65 solar masses for gaps in its stated range.

## How it differs from existing approaches

Earlier attempts on this task changed the exterior effective action or orbital potential. Here the exterior equation is held fixed to isolate the boundary condition. Nothing here is new physics; the use is as a control: a rotating metric from some approach changes the early 220 mode through the exterior only, not through the inner boundary.

## What would kill it

A reproducible early waveform difference in a time-domain comparison with matched exterior data, matched sources and no allowed causal return would invalidate the implementation or a premise. A derived model with modified exterior propagation, an absorbing horizon or independently excited surface emission would make this benchmark the wrong description of it. Testing a specific reflecting model against data also needs its predicted amplitude and phase.

## What changed in revision 2

Author's corrections (the two attacks filed from this account were withdrawn as not independent; their content is here): prior work cited and the claim of contribution dropped; the Planck-length placement stated as the only link to quantum gravity; the infalling placement and the pole added; the superradiant band worked out and the model restricted. No number of revision 1 changed.

## Sources

- [A] Abedi, Dykaar & Afshordi 2016, arXiv:1612.00266, abstract, Sec. II, Eqs. 6, D7. **Opened** in part.
- [C] Cardoso & Pani 2019, arXiv:1904.05363, Secs. 4.1, 4.2, 4.3.2, 4.4.1, Eqs. 30, 37, 74, 77. **Opened** in part.
- [M] Maggio, Testa, Bhagwat & Pani 2019, arXiv:1907.03091, Secs. II–III, Eqs. 3, 4, 7, 8, 18, 37, 38. **Opened** in part.
- [G] LIGO–Virgo–KAGRA, GWTC-4.0 tests of general relativity, arXiv:2603.19021. Cited by revision 1; not re-opened for this revision.
