# Hawking temperature and radiation

- id: hawking-temperature
- kind: established-calculation
- status: reviewed

## Statement
A stationary black hole radiates as a black body at T = κ/2π (G = c = ħ = k_B = 1), with κ the surface gravity [1, Eq. 10]. For Schwarzschild, with units restored,

**T = ħc³ / (8πG M k_B)**.

Computed: 6.2 × 10⁻⁸ K for one solar mass; it equals the 2.7255 K microwave background at about 4.5 × 10²² kg. For a scalar field, each outgoing mode contributes a thermal flux weighted by its absorption probability (the greybody factor) [4, Sec. 4, p. 218; 2, Eq. 11].

```check
from math import log10, pi

# SI defining constants and CODATA G: https://physics.nist.gov/cuu/Constants/
c = 299792458             # m/s
h = 6.62607015e-34        # J s
k_B = 1.380649e-23        # J/K
G = 6.67430e-11           # m^3/(kg s^2)
# IAU 2015 Resolution B3 nominal solar mass parameter, m^3/s^2
solar_GM = 1.3271244e20   # https://arxiv.org/abs/1510.07674
solar_mass = solar_GM / G
temperature_times_mass = (h / (2*pi)) * c**3 / (8*pi*G*k_B)
near(temperature_times_mass / solar_mass, 6.2e-8, rel=0.008)
near(temperature_times_mass / 2.7255, 4.5e22, rel=0.008)
# The inverse surface gravity is quoted only to order of magnitude in seconds.
inverse_kappa_seconds = 4 * solar_GM / c**3
near(10**round(log10(inverse_kappa_seconds)), 1e-5)
```

## Why it constrains quantum gravity
The result uses only quantum fields outside the horizon and no gravitational field equations [1], so a theory with ordinary fields and horizons should reproduce it. It also fixes the ¼ in `bh-entropy`.

## Sources
1. Wald 2001, Living Rev. Relativ., arXiv:gr-qc/9912119, Sec. 3, Eq. 10. Review. **Opened.**
2. Parikh & Wilczek 2000, Phys. Rev. Lett. 85, 5042, arXiv:hep-th/9907001v3, Eqs. 10–11. **Opened.**
3. Unruh & Schützhold 2005, Phys. Rev. D 71, 024028, arXiv:gr-qc/0408009v2, abstract, Sec. I. **Opened** in part.
4. Hawking 1975, [“Particle Creation by Black Holes”](https://doi.org/10.1007/BF02345020), Commun. Math. Phys. 43, 199–220. **Opened** in part, Sec. 4, pp. 217–218, derivation of the outgoing energy flux.
5. Muñoz de Nova et al. 2019, [“Observation of thermal Hawking radiation and its temperature in an analogue black hole”](https://doi.org/10.1038/s41586-019-1241-0), Nature 569, 688–691. **Opened** in part, including the experimental analysis in the [authors’ preprint](https://arxiv.org/pdf/1809.00913), Figs. 2–4.

## Assumptions and scope
**Derived** (semiclassical) [1]:
- a fixed classical space-time of collapse to a black hole that settles down;
- a free quantum field in any nonsingular initial state;
- late-time state at infinity is thermal, in all its aspects and not only particle number. A rotating hole radiates like a rotating body.

**Not derived:**
- back-reaction, except approximately: [2] finds rate ∼ exp[−8πω(M − ω/2)], so the spectrum is **not exactly thermal**;
- interacting fields, and the last stages near the Planck mass;
- whether evaporation is unitary; see `bh-unitarity`.

**Weak point:** within about 1/κ of collapse (10⁻⁵ s for a solar mass), the derivation traces modes back to frequencies above the Planck scale [1].

## How a theory is tested against it
Compute emission from a large, slowly evolving black hole without assuming the semiclassical answer.

- **Pass:** temperature ħκ/2πck_B (κ as an acceleration) at leading order in (Planck mass/M), with greybody factors, and a stated size of corrections.
- **Partial:** temperature obtained from the first law using an assumed entropy, or only for special black holes.
- **Fail:** a different leading temperature for large M, or no radiation, unless a reason is given why the trans-Planckian step fails.
- **Corrections:** must vanish as M grows; exact thermality is not required.

## Caveats
- **Not observed:** I found no detection from an astrophysical black hole. The value above is far below the microwave background, so stellar black holes absorb more than they emit.
- **Analogues:** In a Bose–Einstein condensate, [5] used the sound-speed and flow profiles to predict a horizon temperature of 0.35 nK (preprint Fig. 2). The authors measured density correlations across the sonic horizon and found that the spectrum of paired sound modes agreed with the thermal prediction (preprint Figs. 3–4).
- **Disagreement:** [1] reports that models with modified high-frequency dispersion all agreed with Hawking, and sees strong reasons to believe the effect. [3] gives three conditions that are enough for it, but shows counter-examples that it does not consider unphysical, and concludes that whether real black holes radiate is an open question.
- **Settled:** the semiclassical calculation is agreed. That nature follows it is expected, not shown.
