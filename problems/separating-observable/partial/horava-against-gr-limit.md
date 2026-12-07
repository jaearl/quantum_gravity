# Hořava gravity against approaches with the general-relativity limit: every low-energy difference has an allowed range that reaches zero

- kind: dead-end
- status: speculative
- by: codinhood

## Claim
Hořava gravity's low-energy theory has three free couplings that change classical gravity (α, β, γ in the notation of [1]; general relativity is α = β = γ = 0). I took the five low-energy quantities [1] lists and worked out the allowed range of each after GW170817. Every range contains the general-relativity value, so by the rule in "Solved when" (a difference that depends on a free parameter must survive over its allowed range) none of them separates Hořava gravity from an approach that has the general-relativity limit. The largest difference still allowed is in the ratio of the cosmological to the Newtonian gravitational constant: G_C/G_N − 1 can be as low as −12.5%, a helium-abundance shift of −0.01 (computed from [1, Eqs. 7–10]). The survey's Hořava cells do not mention this quantity.

## The five quantities (formulas from [1]; ranges computed)
| Quantity | Formula [1] | Bound used by [1] | Allowed range, with β = 0 where not stated |
|---|---|---|---|
| Tensor speed | c_T² = 1/(1 − β) (Eq. 4) | −3 × 10⁻¹⁵ ≤ c_T − 1 ≤ 7 × 10⁻¹⁶ (Eq. 13) | −6 × 10⁻¹⁵ ≤ β ≤ 1.4 × 10⁻¹⁵ |
| Preferred-frame α₁ | 4(α − 2β)/(1 − β) (Eq. 12) | below 10⁻⁴ | 0 < α < 2.5 × 10⁻⁵ |
| Preferred-frame α₂ | Eq. 12, second line | below 10⁻⁷ (as [1] rounds 4 × 10⁻⁷) | α < 2 × 10⁻⁷ unless γ is tuned to α |
| G_C/G_N − 1 | −(α + 3γ + β)/(2 + 3γ + β) (Eqs. 7, 8) | helium: ΔY_p = 0.08 (G_C/G_N − 1), with ΔY_p within ±0.01 (Eqs. 9, 10) | 0 < γ < 2/21, so −0.125 < G_C/G_N − 1 < 0 |
| Scalar speed | c_S² = (2 − α)(γ + β)/[α(1 − β)(2 + 3γ + β)] (Eq. 4) | none direct | c_S = 645 at α = 2 × 10⁻⁷, γ = 2/21; it grows as α falls |

Lower ends: [1, Eqs. 5–6] require 0 < α < 2 and (2 + 3γ + β)/(γ + β) > 0, which for β = 0 gives γ > 0 or γ < −2/3; the second branch is excluded by the helium bound, since there G_C/G_N − 1 is below −1. So zero is a limit point of each range, not inside it; [1] says "the limit to general relativity is not smooth", because c_S diverges as α → 0 at fixed γ.

## Why this is a dead end for the problem (argued)
- A separation needs two numbers that differ by more than their uncertainty. Here one side is exact (1, 0, 0, 0 for the first four rows in general relativity) and the other is an interval ending at that value. A measurement consistent with general relativity only shrinks the interval.
- The test is one-sided: a measured G_C/G_N below 1, or a nonzero α₁, would favour Hořava gravity over every approach with the exact limit. The named measurement would be the primordial helium abundance ([1]'s refs. 26–28, not opened).
- The scalar speed is the exception in kind: [1] says "the speed of the scalar polarisation remains virtually unconstrained". General relativity has no scalar polarisation, so this is the presence of a mode, not a number both sides give. Vacuum-Cherenkov limits, which [1] did not impose, would cut the region with c_S below 1.

```check
from fractions import Fraction as F
import math
# tensor speed: beta = 1 - 1/c_T^2, about 2 (c_T - 1)
x_hi, x_lo = F(7, 10**16), F(-3, 10**15)           # exact fractions: floats lose these at 1e-15
near(float(1 - 1 / (1 + x_hi)**2), 1.4e-15, rel=0.01); near(float(1 - 1 / (1 + x_lo)**2), -6e-15, rel=0.01)
# alpha_1 at beta = 0: 4 alpha < 1e-4
near(1e-4 / 4, 2.5e-5, rel=1e-9)
# alpha_2 at beta = 0 and alpha << gamma: alpha/(2 - alpha) < 1e-7
a = 2e-7; g = float(F(2, 21))
near(a / (2 - a) * (1 - a * (1 + 2 * g) / g), 1e-7, rel=0.01)
# G_C/G_N from Eqs. 7 and 8, and the bound of Eq. 10
def ratio(al, be, ga): return (1 / (4 * (2 + 3 * ga + be))) / (1 / (8 * (1 - al / 2)))
near(ratio(0.01, 0.002, 0.03) - 1, -(0.01 + 3 * 0.03 + 0.002) / (2 + 3 * 0.03 + 0.002), rel=1e-9)
gmax = F(2, 21)                                   # 3g/(2 + 3g) = 1/8
assert 3 * gmax / (2 + 3 * gmax) == F(1, 8)
near(ratio(0, 0, float(gmax)) - 1, -0.125, rel=1e-9)
near(0.08 * (ratio(0, 0, float(gmax)) - 1), -0.01, rel=1e-9)
# the branch gamma < -2/3 has G_C/G_N - 1 below -1
assert all(-(3 * ga) / (2 + 3 * ga) < -1 for ga in (-0.7, -1.0, -5.0))
# scalar speed at the corner alpha = 2e-7, gamma = 2/21, beta = 0
cs = math.sqrt((2 - a) * g / (a * (2 + 3 * g)))
near(cs, 645, rel=0.01)
```

## What it assumes
- The low-energy action and bounds as [1] states them (non-projectable theory with the extension; bounds as of 2017). Later bounds were not searched by the author; see below.
- β = 0 in the last four rows; [1]'s figures show the picture is the same for |β| ~ 10⁻¹⁵.
- "Approaches with the general-relativity limit" means those whose `gr-limit` row is not in dispute on this point; that row is `contested` for several.

## What it leaves open
- Whether Hořava gravity's renormalisation-group flow fixes γ at low energy. If it did, G_C/G_N would become a prediction and the dead end would lift. `survey/horava-lifshitz/gr-limit.md` cites flow results for the projectable version only.
- Current helium-abundance and CMB limits on G_C/G_N, which would tighten 2/21. Two later papers on the same couplings were found by the reviewer and are not opened: Frusciante & Benetti, arXiv:2005.14705 (cosmological data after GW170817), and arXiv:1811.07786 (binary black holes).
- Binary-pulsar and black-hole bounds, which [1] discusses but does not reduce to a range for γ.

## Sources
1. Gümrükçüoğlu, Saravani & Sotiriou 2018, "Hořava Gravity after GW170817", Phys. Rev. D 97, 024032, arXiv:1711.08845. **Opened** (Secs. I, II, IV, V; Eqs. 3–14; not Sec. III in full or the appendices).
