# How large is quantum hair in the Hawking amplitudes?

- kind: literature
- status: speculative
- by: codinhood

## Claim
The quantum-hair framework's purity rule needs x ∼ e^{−S_BH/2} (`quantum-hair-purity-rule`). The one paper that puts quantum hair into the Hawking amplitudes, Calmet, Hsu & Sebastianutti 2023 [1], does not give it. Its explicit corrections (Secs. 2–3) come from the c₆ Riem³ metric. They depend only on the mass, the emitted energy and a universal Wilson coefficient. So they are the same for every interior state of a given mass and add nothing to δρ: they give x = 0. Its interior-dependent case (Sec. 4) gives no size. The only interior-dependent exterior hair computed, the dust-ball r⁻⁵ term of [2], has these properties:
1. It depends on the matter profile through mass-weighted moments Σ M_i R_i^{2k}, not on the energy eigenstate.
2. Near the horizon it is of order 1/S, not e^{−S/2}.
3. It does not move the horizon under [1]'s own Sec. 4 rule. Its g_tt part puts the zeros of g_tt and g^rr at different radii, so it cannot be fed into [1]'s geodesic construction as it stands.

Separately, [2]'s expanded g_tt prints 128π² where its exact result and [3] give 128π.

## Read in the sources
- [1] Sec. 2, Eqs. (fqs), (gqs): f = 1 − 2GM/r + 640πc₆G⁵M³/r⁷ and g = 1 − 2GM/r + 128πc₆G⁴M²(27 − 49GM/r)/r⁶, from the local operator c₆ G R³. The paper says of it: "As this is a local operator, its Wilson coefficient is not calculable from first principles in the approach". The Bogoliubov coefficients change only through 4MG → 4MG − 8πc₆/(M³G). The spectrum "at this stage is still that of a black body", with T = [1 + 2πc₆/(G²M⁴)]/(8πGM) (Eq. TH2).
- [1] Sec. 3: the Parikh–Wilczek rate is Γ ∼ exp[−8πEMG(1 − E/2M)(1 − 2πc₆/(G²M²(M − E)²))].
- [1] Sec. 4: a generic f^(q)(t,r), g^(q)(t,r) with r_H = r_S(1 − g^(q)(t, r_S)). The amplitudes are written as integrals over u(v), with no size and no evaluated case.
- [2] Sec. III, Eqs. (MetricCorr), (MetricCorr2): outside a uniform ball of radius R, δg_tt = (α + β + 3γ)(192πG²M/R³)[2R/r + ln((r − R)/(r + R))] and δg_rr = (α − γ)384πG²M/(r(r² − R²)), signature (+−−−). Nested balls add linearly. The expanded forms that follow print −128π²(α + β + 3γ)(l_p²/r²)(GM/r)(1 + 3R²/(5r²) + …). For the collapse it says only "it seems likely" that the r⁻⁵ term survives, and that "This presumably has an effect on Hawking radiation."
- [3] Table 1: α, β, γ in units of 1/(11520π²) are graviton (250, −244, 424), scalar at ξ = 0 (5, −2, 2), fermion (−5, 8, 7) and vector (−50, 176, −26). [3] Eq. (MetricCorrLim) gives δg_tt → −(α + β + 3γ)128πG²M/r³ for r ≫ R.
- [4] Sec. 6 cites [1] as showing that "these quantum corrections influence Hawking radiation amplitudes", and says the corrections are suppressed by S^{−k} and exp(−S).

## Computed here
Units: G = ħ = c = 1 and S = 4πM².
1. **[1]'s formulas re-derived (sympy).** g(r_H) = 0 gives r_H = 2M(1 − 5πc₆/M⁴), and f(r_H) = 0 at the same order, so the horizon is regular. The surface gravity κ = ½√(f′g′) gives d ln κ/dc₆ = 2π/M⁴, which is Eq. TH2. At r_H, √(g/f) = 1 + 27πc₆/M⁴ = 1 + 1728πc₆M²/r_H⁶, which is Eq. (rl). Their 2 Im S equals the factored exponent exactly. All of this is a function of (M, E, c₆) only. In entropy units the shift is 2πc₆/M⁴ = 32π³c₆/S² ≈ 992 c₆/S². It is identical for all states of mass M, so it gives no state-dependent δρ.
2. **[2]'s bracket expanded.** With y = R/r, (192πM/R³)[2y + ln((1 − y)/(1 + y))] = −(128πM/r³)h(y), so δg_tt = −128π(α + β + 3γ)M h(y)/r³, where h(y) = Σ_k 3y^{2k}/(2k + 3) = 1 + 3y²/5 + 3y⁴/7 + …. The prefactor is 128π, as in [3], not the 128π² that [2] prints (l_p² = ħG). For layers, the y^{2k} term carries Σ M_i R_i^{2k}/M.
3. **Size at r = 2M.** G²M/r³ = 1/(8M²) = π/(2S), so δg_tt(2M) = −64π²(α + β + 3γ)h(y)/S. For the graviton alone, (α + β + 3γ) = 1278/(11520π²), which gives −7.10 h(y)/S. The profile-dependent part is −7.10(h(y) − 1)/S, which is −4.26 y²/S for small y and −1.30/S at y = 0.5. h diverges only logarithmically as y → 1: h − 1 = 1.35 at 0.9 and 4.1 at 0.99, where [3] says the solution should not be trusted within a layer around R. Scalar, fermion and vector fields add 9, 24 and 48 (same units, all positive), so they raise the size but do not change the 1/S scaling. For a solar-mass hole S = 1.05 × 10⁷⁷.
4. **No horizon shift under [1]'s Sec. 4 rule.** With g_rr = 1/g₀ + H in (−+++) and H regular at r_S, g = g₀/(1 + g₀H) = g₀ − g₀²H + …. So g^(q) = −g₀²H has a double zero at r_S, and r_H = r_S(1 − g^(q)(r_S)) = r_S. The g_tt part f^(q)(r_S) = δg_tt(2M) ≠ 0 moves the zero of f to r_S(1 − f^(q)(r_S)) while g^rr still vanishes at r_S. A static metric needs f and g^rr to vanish together for a regular horizon. So [2]'s exterior is a star exterior, not a black-hole metric at this order, and [1] Sec. 4 cannot use it as it stands. The mismatch is about 7 h(y)/S of r_S.

```check
import math
from fractions import Fraction
def near(v, t, rel=1e-9):
    return abs(v - t) <= rel * abs(t)
# [3] Table 1 combinations, units 1/(11520 pi^2)
grav = 250 - 244 + 3*424
assert grav == 1278
assert (5 - 2 + 3*2, -5 + 8 + 3*7, -50 + 176 - 3*26) == (9, 24, 48)
assert 250 - 424 < 0                       # alpha - gamma < 0 for the graviton
# delta g_tt(2M) coefficient: 64 pi^2 * 1278/(11520 pi^2)
assert near(64*grav/11520, 7.1)
assert near(Fraction(64*grav, 11520)*Fraction(3, 5), Fraction(213, 50))  # 4.26 y^2/S
# h(y) = -(3/(2y^3))(2y + ln((1-y)/(1+y))) = sum 3 y^(2k)/(2k+3)
def h(y): return -1.5/y**3*(2*y + math.log((1 - y)/(1 + y)))
for y in (0.1, 0.5, 0.9):
    s = sum(3*y**(2*k)/(2*k + 3) for k in range(400))
    assert near(h(y), s, rel=1e-8)
assert near(h(0.5) - 1, 0.18335, rel=1e-4)
assert near(h(0.9) - 1, 1.3548, rel=1e-4)
# prefactor: (192 pi/R^3) * (2/3) R^3 = 128 pi, not 128 pi^2
assert near(192*math.pi*2/3, 128*math.pi)
# G^2 M / (2GM)^3 = pi/(2S) with S = 4 pi M^2 (G = 1): take M = 3
M = 3.0
assert near(M/(2*M)**3, math.pi/(2*4*math.pi*M**2))
# c6 shift in entropy units: 2 pi c6/M^4 = 32 pi^3 c6/S^2
S = 4*math.pi*M**2
assert near(2*math.pi/M**4, 32*math.pi**3/S**2)
# [1] Eq. (rl): 1728 pi M^2 / r_H^6 at r_H = 2M equals 27 pi / M^4
assert near(1728*math.pi*M**2/(2*M)**6, 27*math.pi/M**4)
# [1] Sec. 3: 2 Im S equals the factored exponent (E = 0.3, M = 3, c6 = 0.7)
E, c = 0.3, 0.7
ImS = -2*math.pi*E*(E - 2*M) + 8*math.pi**2*c*(1/(2*M**2) - 1/(2*(E - M)**2))
fac = 8*math.pi*E*M*(1 - E/(2*M))*(1 - 2*math.pi*c/(M**2*(M - E)**2))
assert near(2*ImS, fac, rel=1e-12)
# g^(q) = -g0^2 H: double zero at the horizon
g0, H = 1e-4, 0.37
assert abs(1/(1/g0 + H) - g0) < 2*g0**2*H
# solar-mass entropy 4 pi (M/m_P)^2
assert near(4*math.pi*(1.989e30/2.176434e-8)**2, 1.0495e77, rel=1e-3)
```

## What it assumes
- [2]'s static-star exterior is the hair that a collapsed hole keeps. [2] says only that this "seems likely".
- Units ħ = 1 with l_p² = G. Graviton-only coefficients from [3] Table 1, in the unique-effective-action values [3] adopts. [3] notes that Feynman-gauge values differ.
- Linear order in α, β, γ and in c₆, as in [1]–[3].

## What it leaves open
- Argued, not derived: hair of size 1/S that depends on a few mass moments cannot tell apart the ∼ e^{S} microstates that share M and those moments. So by itself it cannot supply the non-sparse x ∼ e^{−S/2} that Page's curve needs. A derivation would need the graviton-state dependence ψ_g(E) of [2] Sec. II, which no paper opened computes.
- The black-hole metric with nonlocal hair: [2]'s exterior has mismatched zeros of g_tt and g^rr at O(1/S). A consistent collapse solution, or the time-dependent u(v) of [1] Sec. 4, would be needed before any amplitude can be evaluated.
- The problem's bar is not met: no S_R(t) follows from any of this.

## Sources
1. X. Calmet, S. D. H. Hsu & M. Sebastianutti, "Quantum gravitational corrections to particle creation by black holes", Phys. Lett. B 841 (2023) 137820, arXiv:2303.00310. **Opened** (arXiv TeX, all sections).
2. X. Calmet, R. Casadio, S. D. H. Hsu & F. Kuipers, "Quantum hair from gravity", Phys. Rev. Lett. 128 (2022) 111301, arXiv:2110.09386. **Opened** (arXiv TeX, Secs. I–IV).
3. X. Calmet, R. Casadio & F. Kuipers, "Quantum gravitational corrections to a star metric and the black hole limit", Phys. Rev. D 100 (2019) 086010, arXiv:1909.13277. **Opened** (arXiv TeX: Table 1, Eq. MetricCorrLim, near-surface divergences).
4. X. Calmet & S. D. H. Hsu, "Black hole information, replica wormholes, and macroscopic entanglement", arXiv:2412.07807. **Opened** (arXiv TeX, Sec. 6).
