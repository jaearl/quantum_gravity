# The inverse-square law at short distances

- id: inverse-square-short-range
- kind: observational-bound
- status: reviewed

## Statement
For V(r) = V_N(r) [1 + α exp(−r/λ)], any extra interaction of gravitational strength (|α| = 1) must have range **λ < 38.6 µm** (95% confidence, 2020) [1]. Newtonian gravity fitted data at separations from **52 µm** to 3.0 mm, with χ² = 275.0 for 285 degrees of freedom [1].

## Why it constrains quantum gravity
A theory may add dimensions, light scalars or vectors, or a second, heavy graviton. Each would violate the inverse-square law at some length [1]. The measurement limits that length, whatever the theory does at the Planck scale (judgment).

## Sources
1. Lee, Adelberger, Cook, Fleischer & Heckel 2020, "New Test of the Gravitational 1/r² Law at Separations down to 52 µm", Phys. Rev. Lett. 124, 101101, arXiv:2002.11761v1. Unnumbered Yukawa formula, Figs. 4–5 and closing paragraphs. **Opened** (arXiv version; not its Supplemental Material).
2. Kapner et al. 2007, Phys. Rev. Lett. 98, 021101, arXiv:hep-ph/0611184: |α| ≤ 1 holds down to λ = 56 µm (95%), separations 55 µm to 9.53 mm. Overlapping authors. **Abstract opened.**
3. Tan et al. 2020, Phys. Rev. Lett. 124, 051301: the other leading torsion-balance group (HUST). |α| ≤ 1 down to λ = 48 µm (95%); the paper claims the strongest bound of its time for 40-350 µm. **Abstract opened** (challenge 2023 by jaearl, peer-reviewed by bobelton).
4. Murata, Fujiie & Suzuki 2026, arXiv:2605.18212v1, Eqs. 3–4, Figs. 1 and 4, experimental section. Review. **Opened** in part; a later version may differ.

## Assumptions and scope
- **What the bound means:** α is the strength relative to gravity and λ the range. Results are curves in the α–λ plane; 38.6 µm is only the |α| = 1 point.
- **Separation is not range:** 52 µm is the smallest gap between test bodies, while 38.6 µm is an inferred range.
- **Yukawa form:** exact for scalar or vector exchange. [1] calls it reasonable for extra dimensions if the smallest separation exceeds the largest extra dimension.
- **Materials:** platinum test bodies [1]. Forces that depend on composition, or are screened by dense matter, need their own analysis (judgment).
- **Not tested:** stronger forces (|α| ≫ 1) at shorter range need other experiments; the curve weakens quickly there (judgment).

## How a theory is tested against it
Derive the non-relativistic potential between two masses at 10 µm–10 mm. Extract (α, λ) for each light mode.

- **Pass:** every (α, λ) lies below each applicable published 95% exclusion curve: [1] up to about 50 µm, and at larger λ the HUST [3] and earlier Eöt-Wash [2] curves, which [1] replots in Fig. 5. For |α| = 1, λ < 38.6 µm. This is a pointwise comparison with separate experiments, not a combined confidence region, and passing means only not excluded. (Reworded after challenge 2023.)
- **Fail:** any point above it.
- **Not comparable directly:** power laws, many modes or screening; recompute the torques.

Equivalents quoted by [1]: dilaton or heavy-graviton mass above 5.1 meV (computed check: ħc/38.6 µm = 5.11 meV); largest extra dimension, toroidal radius below 30 µm.

```check
from math import pi

# Exact SI definitions of h (J s), c (m/s), and the electronvolt (J).
h = 6.62607015e-34
c = 299792458
joules_per_eV = 1.602176634e-19
range_m = 38.6e-6  # Lee et al. [1], gravitational-strength Yukawa bound
rest_energy_J = h * c / (2 * pi * range_m)
rest_energy_meV = 1000 * rest_energy_J / joules_per_eV
near(rest_energy_meV, 5.11, abs=0.005, rel=0)
```

## Caveats
- **One experiment:** 38.6 µm comes from one experiment. An independent group with a different apparatus [3] finds λ < 48 µm at |α| = 1 (95%), with a larger minimum gap (210 µm per [4]). (Challenge 2023.)
- **Systematics:** the 120ω signal needed a magnetic correction of roughly 1% [1]. An earlier version of the apparatus hinted at an unidentified systematic, and that result was not published [1].
- **Model dependence:** the 30 µm radius assumes a toroidal extra dimension. [4] defines its size by circumference, so its numbers do not compare directly.
- **Newer bounds:** [4] (May 2026) lists [1] as the latest Washington result. My searches on 30 November 2026 found nothing tighter at |α| = 1.
