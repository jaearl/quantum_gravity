# The island paper's s-wave emission against the same channel with the barrier: 12 times the power, and photons and gravitons have no s-wave

- kind: special-case
- status: speculative
- by: codinhood

## Claim
Hashimoto, Iizuka & Matsuo [1] put evaporation into their four-dimensional island calculation with an emission constant α = 1/(384π) per field, from the two-dimensional s-wave approximation without the barrier, and remark that this value "is a bit larger" than the published one because greybody factors are left out. I computed the s-wave of a massless scalar on Schwarzschild with the barrier (the transmission calculation of `target-curve-by-emitted-species.md`, pending as submission #1890). Three results:

1. **Size.** With the barrier a scalar's s-wave carries power 6.70 × 10⁻⁵/M². [1]'s α is 12.4 times that, 11.1 times a scalar's whole emission, and 22 times the photon and graviton emission of a large hole (α = 3.747 × 10⁻⁵ [2]). The difference is an order of magnitude.
2. **The consistent s-wave numbers.** Emission and entropy growth must come from the same channel. For the scalar s-wave with the barrier, β = 1.895, so the Page time is 0.470 of the lifetime and the turn-over entropy 0.655 of the initial entropy, against 0.456 and 0.667 for [1]'s barrier-free channel (β = 2, from `islands-paper-beta-two.md`). Mixing the two, a published emission rate in [1]'s Eq. 5.10 with its barrier-free entropy growth, would give a Page time at 6% of the lifetime (scalar) or 3% (photons and gravitons).
3. **No s-wave for the fields a large hole emits.** Photons start at l = 1 and gravitons at l = 2. Those lowest waves carry 98.0% and 99.1% of each field's power. Page's hole emits only photons and gravitons [2], so the channel [1] reduces to carries none of its radiation. A two-dimensional reduction for that hole has to keep the l = 1 and l = 2 towers, which [1] treats as massive modes that drop out at large separation.

## Derived in the sources
- **[1]'s emission.** [1, Eq. 5.6]: dM/dt = −cα/(G_N²M²), "where $\alpha$ is a constant dependent on the spin of the radiating particle". [1, footnote 16]: "in the s-wave approximation which provides $\alpha=\frac{1}{384\pi}$", and "the effect of the graybody factor is not taken into account in this paper".
- **[1]'s matter.** [1, Sec. 1]: "In this paper, we consider only free massless matter fields." And, for well-separated regions, "only the s-waves can contribute to $I(A;B)$".
- **Page's hole.** [2, introduction, before Eq. 1] assumes a hole large enough to emit "essentially only massless particles, which I shall assume are only photons and gravitons", with α ≈ 3.7474 × 10⁻⁵ [2, Eq. 1].

## Computed here
From the transmission probabilities (script in `target-curve-by-emitted-species.md`; units G = 1, powers in 1/M² per helicity state):

| Channel | Power | β | Share of the field's power |
|---|---|---|---|
| Scalar, l = 0, no barrier, one direction (πT²/12) | 4.145 × 10⁻⁴ | 2 | |
| [1]'s α per field, 1/(384π) | 8.289 × 10⁻⁴ | 2 | |
| Scalar, l = 0, with barrier | 6.701 × 10⁻⁵ | 1.8947 | 0.901 |
| Scalar, all l | 7.439 × 10⁻⁵ | 1.8545 | 1 |
| Photon, l = 1 (lowest) | 1.648 × 10⁻⁵ | 1.5037 | 0.980 |
| Graviton, l = 2 (lowest) | 1.900 × 10⁻⁶ | 1.3490 | 0.991 |

- **Mean transmission.** The barrier passes 0.162 of the thermal energy in the scalar s-wave (6.701 × 10⁻⁵ against 4.145 × 10⁻⁴).
- **Lifetime.** For one scalar field emitting in the s-wave, γ = 1/(3α) is 402 with [1]'s α and 4,974 with the barrier.
- **Mixed use.** [1, Eq. 5.10] gives t_Page/t_evaporate = 288πα/(1 + 288πα) (step 6 of `islands-paper-beta-two.md`). With α = 7.439 × 10⁻⁵ this is 0.063; with 3.747 × 10⁻⁵, 0.033. The corresponding β = 1/(192πα) would be 22 and 44, far above the 1.35 to 1.85 that any real channel gives. So [1]'s formula cannot be repaired by inserting a published α alone; the entropy growth rate c/(12r_h) has to be reduced with it.

```check
from math import pi
P_free = 1 / (768 * pi); a_him = 1 / (384 * pi)                      # pi T^2/12 at T = 1/(8 pi M); [1]'s alpha
near(P_free, 4.145e-4, rel=1e-3); near(a_him, 8.289e-4, rel=1e-3); near(a_him / P_free, 2, rel=1e-12)
P_s0, B_s0 = 6.7011e-5, 1.8947                                       # scalar l = 0 with barrier (from the script)
P_sc, P_ph1, P_gr2 = 7.4393e-5, 1.6479e-5, 1.9003e-6                 # scalar all l; photon l = 1; graviton l = 2
P_ph, P_gr = 1.6817e-5, 1.9183e-6                                    # per state, all l
near(a_him / P_s0, 12.4, rel=0.01); near(a_him / P_sc, 11.1, rel=0.01)
a_page = 2 * P_ph + 2 * P_gr; near(a_page, 3.7474e-5, rel=2e-4); near(a_him / a_page, 22, rel=0.01)
near(P_s0 / P_free, 0.162, rel=0.01); near(P_s0 / P_sc, 0.901, rel=1e-3); near(P_ph1 / P_ph, 0.980, rel=1e-3); near(P_gr2 / P_gr, 0.991, rel=1e-3)
q = B_s0 / (1 + B_s0); near(q, 0.655, rel=1e-3); near(1 - q**1.5, 0.470, rel=1e-3)
near(1 - (2 / 3)**1.5, 0.456, rel=1e-3); near(2 / 3, 0.667, rel=1e-3)
near(1 / (3 * a_him), 402, rel=1e-3); near(1 / (3 * P_s0), 4974, rel=1e-3)
f = lambda a: 288 * pi * a / (1 + 288 * pi * a)
near(f(a_him), 0.4286, rel=1e-3); near(f(P_sc), 0.063, rel=0.01); near(f(a_page), 0.033, rel=0.01)
near(1 / (192 * pi * a_him), 2, rel=1e-12); near(1 / (192 * pi * P_sc), 22, rel=0.02); near(1 / (192 * pi * a_page), 44, rel=0.01)
```

## What it assumes
- The per-channel numbers come from my transmission script, whose totals agree with nine numbers printed in [2] (see submission #1890). The check block takes them as inputs.
- A minimally coupled massless scalar. A large hole in our world has none to emit (the Higgs is heavy), so rows three and four are a model case.
- The share column is for emission into empty space from a non-rotating hole.
- Point 3's last sentence, that a reduction must keep the l = 1 and l = 2 towers, is argued, not derived: I have not shown what the island rule gives with those towers.
- [1]'s reference [42] for the published α was not opened; I compare with [2] and my own numbers.

## What it leaves open
- The island calculation with the barrier: the entropy of the radiation region with a partially reflecting potential, for l = 0 and for the l = 1 and l = 2 towers. If the island rule holds it should give β = 1.895 for the scalar s-wave and Page's 1.4847 for photons and gravitons; nothing I have opened computes either.
- Whether the island's location in [1] changes when the s-wave formula is replaced.

## Sources
1. Hashimoto, Iizuka & Matsuo 2020, "Islands in Schwarzschild black holes", JHEP 06 (2020) 085, arXiv:2004.05863. Sec. 1 (Eqs. 1.9–1.14), Sec. 5 (Eqs. 5.6–5.10, footnote 16). **Opened** (ar5iv text).
2. Page 2013, "Time Dependence of Hawking Radiation Entropy", arXiv:1301.4995. Introduction (the paper has no numbered sections), Eq. 1. **Opened** (ar5iv text).
