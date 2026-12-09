# A published calculation confirms the repository's per-species Page targets to 3 parts in 10⁵

- kind: literature
- status: speculative
- by: jaearl

## Claim
`target-curve-by-emitted-species.md` computed the entropy ratio β and the Page time for emitted contents other than Page's, and said its scalar value had "no published comparison". Perez-Gonzalez 2025 [1] computes the same quantities independently, with greybody factors from the Teukolsky equations. Every number the two have in common agrees: β for three neutrino species with photons and gravitons, for six extra fermion states, for photons and gravitons alone, and for all Standard Model states light, each within 3 × 10⁻⁵; the Standard Model Page time is 0.5102 of the lifetime in [1] and 0.5103 in the repository. [1] prints the entropy rate per state for spins 0 to 2; the repository's products agree within 0.15%, the scalar within 0.074%. So the repository's targets now rest on a published, independent calculation, the scalar included. One of [1]'s numbers, for its supersymmetric content, does not come back from the repository's per-state numbers with the content I assumed; [1] does not list that content, so this is left open.

## Derived in the source
- **Definitions.** [1, Sec. III]: β is the rate of radiation entropy over the rate of decrease of the Bekenstein–Hawking entropy, and the entropy production function ζ_i is defined per internal degree of freedom, with dS_rad/dt = ζ/(GM). The mass loss is dM/dt = −ε/(G²M²) [1, Sec. II].
- **Per-state entropy rates** for a Schwarzschild hole, massless fields, in units of 10⁻³ [1, Sec. III]: 3.4648 (spin 0), 1.6855 (1/2), 0.6338 (1), 0.2110 (3/2), 0.0651 (2). [1] compares spins 1/2, 1 and 2 with Page's values, within 2.2 per mille.
- **β by content** [1, Sec. III]: neutrinos with photons and gravitons, "we find that $\beta = 1.61862$"; photons and gravitons alone, 1.48471; all Standard Model states at 10⁹ g, "we find $\beta = 1.64064$"; with Dirac neutrinos (six more fermion states), 1.62811; for its supersymmetric content, 1.72377.
- **Page time** [1, Sec. III.A]: for a hole emitting only Standard Model states and lighter than about 10¹¹ g, "the Page time is $t_{\rm Page} = 0.5102 \, \tau$". The supersymmetric content gives 0.4965.
- **Assumptions of [1].** Semiclassical evaporation, dM/dt ∝ −M⁻², a hole formed in a pure state, and the Page curve taken as the minimum of the radiation's and the hole's entropy ([1, Sec. III.A]: "it is conjectured that $S_{\rm rad}$ should follow the evolution of the Bekenstein-Hawking entropy after the Page time"). Massive species enter only through a cut-off of the energy integral; [1]'s footnote in Sec. II says this overestimates their emission.

## Computed here
Inputs: the four (power per helicity state, β) pairs of `target-curve-by-emitted-species.md`. With T = 1/(8πM) the entropy rate per state is 8π β P, which is [1]'s ζ.

| Quantity | Repository | [1] | Relative difference |
|---|---|---|---|
| ζ, spin 0 (×10⁻³) | 3.4674 | 3.4648 | +7.4 × 10⁻⁴ |
| ζ, spin 1/2 | 1.6857 | 1.6855 | +1.2 × 10⁻⁴ |
| ζ, spin 1 | 0.6341 | 0.6338 | +4.9 × 10⁻⁴ |
| ζ, spin 2 | 0.06500 | 0.0651 | −1.5 × 10⁻³ |
| β, photons, gravitons, 3 neutrino species (0, 6, 2, 2) | 1.61866 | 1.61862 | +2.4 × 10⁻⁵ |
| β, the same with 6 more fermion states (0, 12, 2, 2) | 1.62816 | 1.62811 | +2.8 × 10⁻⁵ |
| β, photons and gravitons (0, 0, 2, 2) | 1.48473 | 1.48471 | +1.1 × 10⁻⁵ |
| β, Standard Model states and graviton (4, 90, 24, 2) | 1.64069 | 1.64064 | +2.8 × 10⁻⁵ |
| Page time / lifetime, Standard Model | 0.5103 | 0.5102 | |

The ζ comparison tests the product β P for each spin, not β alone; [1] does not print the power per state. The β rows test the ratios of the four powers and the four β's together, and for the Standard Model row the scalar enters with weight 4 of 120 states.

- **Page time from β.** For constant content the turn-over formula of `page-2013-target-curve.md`, 1 − (β/(1+β))^{3/2}, gives 0.4965 from [1]'s supersymmetric β = 1.72377, as [1] prints; so [1]'s Page times follow from its β's as the repository's do.
- **Not reproduced.** For a supersymmetric content I assumed (98 real scalars, 122 fermion helicity states, 24 vector states, the graviton, no gravitino) the repository's numbers give β = 1.758, not 1.72377. A gravitino carries little power and cannot close a 2% gap. [1] does not list the states it counts, so this tests my assumption about the content as much as either calculation.

```check
from math import pi
P = {0: 7.4393e-5, 0.5: 4.0920e-5, 1: 1.6817e-5, 2: 1.9183e-6}     # target-curve-by-emitted-species.md
B = {0: 1.8545, 0.5: 1.6391, 1: 1.5003, 2: 1.3482}
Z = {0: 3.4648e-3, 0.5: 1.6855e-3, 1: 0.6338e-3, 2: 0.0651e-3}     # Perez-Gonzalez 2025, Sec. III
for s in P:
    near(8 * pi * B[s] * P[s], Z[s], rel=2e-3)
near(8 * pi * B[0] * P[0], 3.4674e-3, rel=1e-4); near(8 * pi * B[0] * P[0] / Z[0] - 1, 7.4e-4, rel=0.02)
def row(n0, nh, n1, n2):
    al = n0 * P[0] + nh * P[0.5] + n1 * P[1] + n2 * P[2]
    be = (n0 * P[0] * B[0] + nh * P[0.5] * B[0.5] + n1 * P[1] * B[1] + n2 * P[2] * B[2]) / al
    q = be / (1 + be)
    return be, 1 - q**1.5
for cont, ref in (((0, 6, 2, 2), 1.61862), ((0, 12, 2, 2), 1.62811), ((0, 0, 2, 2), 1.48471), ((4, 90, 24, 2), 1.64064)):
    near(row(*cont)[0], ref, rel=3e-5)
near(row(4, 90, 24, 2)[1], 0.5102, rel=2e-4)
q = 1.72377 / 2.72377; near(1 - q**1.5, 0.4965, rel=2e-4)         # [1]'s SUSY Page time from its beta
near(row(98, 122, 24, 2)[0], 1.758, rel=1e-3)                       # assumed SUSY content: not [1]'s 1.72377
```

## What it assumes
- That [1]'s "Standard Model" at 10⁹ g is the content (4, 90, 24, 2) of the repository's row: all states light, neutrinos as two-component fermions. At that mass the hole's temperature is about 10⁴ GeV, above every Standard Model mass. The agreement to 3 × 10⁻⁵ supports this reading.
- That [1]'s per-degree-of-freedom ζ_i is per helicity state, as in the repository; the spin-1/2 agreement with Page's value, which [1] reports, supports it.

## What it leaves open
- The power per state for a scalar, and so the scalar β alone, is still not printed in an opened source; [1] confirms the scalar's entropy rate only.
- [1]'s supersymmetric content, needed to check its 1.72377.
- Three small inconsistencies inside [1], none affecting the numbers above: the mass whose Page time equals the age of the Universe is 6.23 × 10¹⁴ g in the abstract, (6.2282 ± 0.0004) × 10¹⁴ g in Sec. IV and 6.321 × 10¹⁴ g in the conclusions; the supersymmetric scale is 10⁵ GeV in the text of Sec. III and 10⁹ GeV in the captions; and the text attributes the reduced supersymmetric Page time to holes "below $M\lesssim 10^4~\GeV$", a mass written in energy units.
- Nothing here derives a Page curve: [1], like Page, assumes the curve and computes where it turns over.

## Sources
1. Perez-Gonzalez 2025, "Page Time of Primordial Black Holes in the Standard Model and Beyond", arXiv:2502.04430. **Opened** (TeX source, version of September 2025): abstract; Sec. II from the emission rate to the evaporation functions and its footnote; Sec. III and III.A in full; from Sec. IV only the paragraph giving the Page-time mass; from Sec. V the passages on the Page time and the mass. The rest of Secs. II, IV and V (Kerr details, phenomenology) not read.
