# Prompt tensor ringdown and a delayed return from a Kerr surface

- id: kerr-surface-return
- kind: note
- status: speculative

## The idea

Hold the exterior and merger excitation fixed and change only an inner boundary. How early could a distant observer detect the difference? A causal model can have a very different global resonance spectrum and still reproduce the early tensor 220 waveform. This is a control calculation for interpreting rotating quantum-gravity metrics.

## Assumptions

Use a vacuum Kerr exterior, dimensionless spin 0.68, negligible cosmological redshift, mass 60–70 solar masses. Truncate it at a stationary surface of constant Boyer–Lindquist radius one Planck length from the would-be horizon, measured along an equatorial constant-time radial slice. This placement, any reflectivity and the absence of independently excited surface radiation are model assumptions. No rotating quantum-gravity solution or material stress tensor is derived. Compare retarded responses to the same disturbance near the exterior potential barrier.

## Mathematical structure

The unchanged vacuum Einstein exterior justifies linear spin-2 Kerr perturbation theory there. Use the gravitational Teukolsky radial equation in wave form, outgoing at infinity, with a causal inner reflection coefficient in the local corotating wave basis. Maggio et al., Eqs. (7), (8) and (18), give the tortoise coordinate, wave equation and transfer function. In units of GM/c², set p=1+sqrt(1−χ²), m=1−sqrt(1−χ²). Integrating the equatorial proper-distance element r dr/sqrt((r−p)(r−m)) gives a coordinate gap d ≈ (L/M)²(p−m)/(4p²). Use r=3 as a reference scattering radius. Exact integration of the tortoise coordinate between the two specified radii then gives the round-trip travel estimate below. Barrier scattering phases and a frequency-dependent surface response can change the measured pulse peak.

```check
from math import sqrt, log
s = sqrt(1-0.68**2)
p, m = 1+s, 1-s
for mass in (60,65,70):
    d = (1.616255e-35/(1476.625*mass))**2*(p-m)/(4*p*p)
    b = 3-p
    dx = b-d + (p/s)*log(b/d) - (m/s)*log((3-m)/(p-m+d))
    delay = 2*mass*4.92549e-6*dx
    print(mass, delay, 1/delay)
```

## What it predicts

The round-trip times are 0.260, 0.281 and 0.303 seconds. At 65 solar masses the corresponding approximate cavity spacing is 3.55 Hz if the reflection phases vary slowly; this is a spacing between resonances, not a 3.55 Hz shift of the prompt 220. Before a reflected disturbance returns, the two retarded waveforms agree for identical exterior data in their common domain of dependence (zero prompt frequency difference in that controlled comparison). The full spectrum instead requires the zeros of the transfer-function denominator. Delay alone fixes neither a complex 220 pole nor the amplitude of an echo.

## What it has been checked against

With zero reflectivity the transfer-function correction vanishes. Replacing the proper gap L by 2L multiplies d by four and reduces the leading delay by 2(GM/c³)(p/s)log(4), about 2.10 ms at 65 solar masses. The catalog echo search in GWTC-4.0, arXiv:2603.19021, is an observational comparator. Detectability requires a specified reflectivity, incident waveform, and injection recovery in detector noise. An arbitrarily weak reflection can evade a search; a prompt Kerr frequency measurement alone cannot set an amplitude-independent surface bound.

### Numerical and observational checks

I also integrated the differential equation directly. With z=log(r−p), its integrand is [(p+exp z)²+χ²]/[p−m+exp z]. Composite Simpson integration with 2048 panels between log d and log(r_barrier−p) agrees with the analytic 65-solar-mass travel time to within 0.6 ns in all six cases tested. The gap is much smaller than floating-point resolution at r=p, so evaluating r_surface−p by first forming r_surface=p+d would lose the surface location.

At 65 solar masses and χ=0.68, taking the reference radius to be 2.5, 3 or 4 GM/c² gives 280.42, 281.45 and 282.90 ms. At radius 3, changing χ from 0.63 to 0.73 changes the answer from 272.35 to 293.30 ms. These are sensitivity checks on the model inputs. Their spread is much larger than the numerical integration error.

GWTC-4.0 reports no evidence for post-merger echoes in the analyzed events. Its null result cannot be converted into a universal bound on the proper gap without an excitation and reflection model. There is a second consistency check on such a model: the corotating frequency is k=ω−mΩ_H. At this mass and spin the m=2 superradiant threshold mΩ_H/(2π) is about 195 Hz. A surface model extending into this band must check the round-trip gain. A net gain exceeding unity at a cavity resonance can give an instability (Maggio et al., Sec. III). A delay estimate alone cannot establish stability.

## How it differs from existing approaches

Earlier attempts on this task changed the exterior effective action or orbital potential. Here the perturbation equation outside the surface is held fixed to isolate the boundary condition. The transfer-function method is published; the contribution is the reproducible scale and explicit distinction between prompt and global frequencies for this task's mass range.

## What would kill it

A reproducible early waveform difference in a time-domain comparison with matched exterior initial data, matched sources, and no allowed causal return would invalidate the implementation or one of these premises. A derived model with modified exterior propagation, an absorbing horizon, or independently excited surface emission would invalidate this benchmark as its description. Testing a specific reflecting model against data additionally requires its predicted amplitude and phase.

Sources: Maggio et al., https://arxiv.org/pdf/1907.03091 (Secs. II–III); LVK, https://arxiv.org/abs/2603.19021 .
