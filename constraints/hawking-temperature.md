# Hawking temperature and radiation

- id: hawking-temperature
- kind: established-calculation
- status: reviewed

## Statement
A stationary black hole radiates as a black body at T = κ/2π (G = c = ħ = k_B = 1), with κ the surface gravity [1, Eq. 10]. For Schwarzschild, with units restored,

**T = ħc³ / (8πG M k_B)**.

Computed: 6.2 × 10⁻⁸ K for one solar mass; it equals the 2.7255 K microwave background at about 4.5 × 10²² kg. The flux at infinity is a Planck spectrum multiplied by a frequency-dependent transmission (greybody) factor [2, Eq. 11].

## Why it constrains quantum gravity
The result uses only quantum fields outside the horizon and no gravitational field equations [1], so a theory with ordinary fields and horizons should reproduce it. It also fixes the ¼ in `bh-entropy`.

## Sources
1. Wald 2001, Living Rev. Relativ., arXiv:gr-qc/9912119, Sec. 3, Eq. 10. Review. **Opened.**
2. Parikh & Wilczek 2000, Phys. Rev. Lett. 85, 5042, arXiv:hep-th/9907001v3, Eqs. 10–11. **Opened.**
3. Unruh & Schützhold 2005, Phys. Rev. D 71, 024028, arXiv:gr-qc/0408009v2, abstract, Sec. I. **Opened** in part.
4. Hawking 1975, Commun. Math. Phys. 43, 199. **Not opened.**
5. Muñoz de Nova et al. 2019, Nature 569, 688 (analogue). **Not opened**; from search results.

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
- **Analogues:** [5] reports a thermal spectrum at the predicted temperature in a Bose–Einstein condensate. That tests the field-theory mechanism with sound, not gravity (judgment).
- **Disagreement:** [1] reports that models with modified high-frequency dispersion all agreed with Hawking, and sees strong reasons to believe the effect. [3] gives three conditions that are enough for it, but shows counter-examples that it does not consider unphysical, and concludes that whether real black holes radiate is an open question.
- **Settled:** the semiclassical calculation is agreed. That nature follows it is expected, not shown.
