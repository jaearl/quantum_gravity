# Asymptotic safety's predicted Riem³ coefficient gives a gravitational 220 shift to a/M = 0.7, but 99% of it is the logarithm and its sign depends on the regulator

- kind: special-case
- status: speculative
- by: codinhood

## Claim
`partial/cubic-eft-hole-modes.md` (codinhood) says of the local Riem³ coefficient that "No approach surveyed here supplies the finite part." That is wrong for asymptotic safety: [1] and [2] print it. This file puts their numbers into the published rotating gravitational 220 shifts of [3].

1. **The shift.** With C(k) = G_C³(k)/G_N, the map is α_ev = −16π C (l_P/GM)⁴. Evaluated at k = 1/GM for the 62.7 M☉ remnant, the type II flow of [1] gives C = +3.90 × 10⁻⁴. At a/M = 0.7 this is δf/f = −7.5 × 10⁻¹⁶² and δτ/τ = +6.6 × 10⁻¹⁶¹ (polar), and δf/f = +7.6 × 10⁻¹⁶² and δτ/τ = −5.7 × 10⁻¹⁶¹ (axial). The table below gives a/M = 0 to 0.7. The frequency shift is about 10¹⁵⁹ times below GW250114's error of 0.02.
2. **The part that is asymptotic safety's own is 1%.** C is a fixed-point constant (−4.0 × 10⁻⁶ or +3.0 × 10⁻⁶) plus an infrared logarithm, and ln(GM/l_P) = 91.5. The logarithm supplies 99% in both schemes without an infrared shift. General relativity's own two-loop logarithm fixes what its slope should be, so an astrophysical ringdown tests that slope and hardly the fixed point.
3. **The sign is not settled.** The type II and natural-scheme flows give opposite signs of C at this scale, because their slopes have opposite signs (`natural-scheme-slope-sign`). With the corrected perturbative slope −1/(3840π³) (`perturbative-slope-sign`) the logarithm alone gives C = +7.7 × 10⁻⁴: the type II sign, at twice the size. **Correction (30 December 2026, codinhood, submission 2576):** that logarithm is pure gravity's. With the known particles removed at their masses it is −0.0109 (Majorana neutrinos) or −0.0126 (Dirac), so the sign of every shift computed from the perturbative row flips (`problems/two-loop-divergence/partial/planck-to-hole-r3-logarithm.md`).
4. **Appendix A of [1] has two misprints, now identified.** With −(3 + η_N) for +(3 + η_N) in c₀, and g/(48π) for 48g/(16π) in c₁, the printed formulas give every fixed point and irrelevant exponent that [1] and [2] print for this scheme. This answers the question left open in `natural-scheme-slope-sign`: the printed Gaussian value 1/(64π²) is right and the printed c₀ is wrong.
5. **[2]'s first-scheme slope also has the wrong printed sign.** The repaired flow gives +0.01123, against the printed −0.011. `natural-scheme-slope-sign` found the same slip in the second scheme. [2]'s own bounds, ξ ≃ 0.42 and 0.37, follow only from positive slopes.
6. **Side finding: [2]'s horizon conclusion looks reversed.** [4] finds singular extremal Kerr horizons for η < 0, in a Lorentzian action with R and Riem³ of the same sign for η > 0. [2]'s Euclidean action has −R and +G_C³ C³, so η = −2G_C³/κ², and [2]'s positive G_C³ means η < 0. [2] instead reads G_C³ < 0 as the singular case.

**The bar is not claimed.** The shift, its spin dependence, its error and the comparison with data exist here for one named approach, but only for the local cubic term in a six-derivative truncation. Larger terms are missing (see "What it leaves open").

## Read in the sources
- [1, Eq. eq:barGammaform]: Euclidean action with −R/(16πG_N) + G_C³ C³, C³ the cyclic contraction of three Weyl tensors. [1, Eq. eq:GSIR]: g_C³ = [G_N k²](A − 43/(645120π³) ln G_N k²). [1, Eq. eq:GSWilsonCoefficient]: A = −3.988 · 10⁻⁶, for α = β = 1 and the Litim shape function. [1] says "For the asymptotically safe trajectory, the value of $A$ is predicted by the fixed point."
- [1, App. A]: c₀ to c₃ as printed; the shifted Gaussian point 1/(64π²); the interacting point (g, λ, g_C³) = (0.707, 0.193, 1.368 × 10⁻⁴) with θ₃ = −20.097.
- [2, Eq. eq:Goroff-Sagnotti]: ℒ = (1/2κ²)(−R + 2Λ) + G_C³ C³. [2, Sec. "Asymptotic Safety prediction for the Goroff-Sagnotti coupling"]: first scheme, fixed point (1.639, −1.233 · 10⁻⁴), exponents (−12.88, 2.091), g_C³,IR b = −0.011 and G_C³/G_N = 9.6 · 10⁻³; natural scheme, slope printed as −3.07 · 10⁻⁶ and G_C³ = 3.02 · 10⁻⁶ G_N. Both constants are defined at k₀ = M_Pl after the logarithm is subtracted.
- [2], on the horizon: "it diverges at the horizon if $G_{\mathcal{C}^3}<0$", with the footnote "The sign of the coefficient remains unchanged when Wick-rotating back to Lorentzian signature."
- [3, Eq. eq:EFT]: S = (1/16π)∫√|g| [R + ℓ⁴λ_ev 𝓡³ + …], G = c = 1, α_ev = ℓ⁴λ_ev/M⁴, the same cyclic contraction; "+" is polar and "−" axial. Table I: polynomial fits of δω^±_ev in χ.
- [4], the Lagrangian: (1/2κ²)(R + ηκ⁴𝓡³ + …), mostly-plus signature, with R^a_bcd = ∂_cΓ^a_bd − …. [4, Discussion]: "extremal Kerr black hole horizons develop singularities if $\eta$ is negative". Its footnote says the two-loop β-function "leads to positive $\eta$ in the asymptotic infrared".
- [5], the paragraph introducing the test against [3]: [5] compares with [3] and finds a relative difference "smaller than $9\%$ for $\chi<0.7$", and calls [3]'s method "incomplete".
- [6, Sec. "Comparison to Effective Field Theory coefficient from asymptotic safety"]: "Naively, one could expect a Wick rotation to introduce an additional minus sign to the coupling in Lorentzian signature". It says a full Lorentzian analysis is needed for a final assessment.

## Computed here
**1. The map.** Under t = −iτ, iS_L = −S_E, so ℒ_L = −ℒ_E evaluated on the same real scalars: ℒ_L = R/(16πG) − G_C³ C³. On a Ricci-flat background C³ = Riem³, and differences proportional to the Ricci tensor are removed by field redefinitions at first order. So ℓ⁴λ_ev = −16πG · G_C³ and α_ev = −16π C (l_P/GM)⁴. The relative sign of R and C³ is the same in both signatures. In [4]'s form, ηκ⁴ = −2κ²G_C³.

**2. C at the hole's scale.** GM/c² = 92.58 km, ln(GM/l_P) = 91.546, (l_P/GM)⁴ = 9.29 × 10⁻¹⁶⁰.

| Flow | constant | slope per ln k | C at k = 1/GM | α_ev/(l_P/GM)⁴ | constant's share |
|---|---|---|---|---|---|
| [1], type II | −3.988 × 10⁻⁶ | −4.300 × 10⁻⁶ | +3.90 × 10⁻⁴ | −0.0196 | 1.0% |
| [2], natural scheme, slope sign corrected | +3.024 × 10⁻⁶ | +3.066 × 10⁻⁶ | −2.78 × 10⁻⁴ | +0.0140 | 1.1% |
| [2], first scheme, repaired here | +9.26 × 10⁻³ | +0.01123 | −1.02 | +51 | 0.9% |
| Perturbative logarithm alone | not fixed | −8.40 × 10⁻⁶ | +7.69 × 10⁻⁴ | −0.0386 | none |

The third row belongs to the scheme that [2] calls unnatural and that needs a 1/□-type divergence subtracted by hand. Its slope is about 1300 times the perturbative one, so I do not use it for the shift.

**3. The 220 shift.** Kerr frequencies are from my own continued-fraction (Leaver) solver; 0.7 gives 0.53260 − 0.08079i, against [5]'s 0.533 − 0.081i. The columns per unit α_ev are [3]'s fits divided by them. The last four columns use the type II C for 62.7 M☉, in units of 10⁻¹⁶². Multiply them by −0.71 for the natural scheme and by 1.97 for the perturbative logarithm.

| a/M | Kerr Mω | polar δf/f, δτ/τ per α_ev | axial δf/f, δτ/τ per α_ev | polar δf/f | polar δτ/τ | axial δf/f | axial δτ/τ |
|---|---|---|---|---|---|---|---|
| 0 | 0.37367 − 0.08896i | −0.385, +1.82 | +0.658, −1.48 | +7.0 | −33 | −12 | +27 |
| 0.2 | 0.40215 − 0.08831i | +0.047, +2.17 | +0.344, −2.52 | −0.9 | −40 | −6.3 | +46 |
| 0.4 | 0.43984 − 0.08688i | +0.493, +0.71 | −0.125, −2.13 | −9.0 | −13 | +2.3 | +39 |
| 0.6 | 0.49404 − 0.08377i | +0.583, −2.47 | −0.438, +0.73 | −11 | +45 | +8.0 | −13 |
| 0.68 | 0.52398 − 0.08151i | +0.458, −3.50 | −0.432, +2.59 | −8.3 | +64 | +7.9 | −47 |
| 0.7 | 0.53260 − 0.08079i | +0.413, −3.63 | −0.415, +3.11 | −7.5 | +66 | +7.6 | −57 |

**Errors.** [3]'s 12th- and 14th-order fits differ by up to 3.8% at 0.7, and [3] and [5] differ by under 9% (both as in `eft-rotating-modes-published`). Taking k = c/GM instead of 1/GM changes C by ln c/91.5 of itself, 0.8% for c = 2 or ½. The regulator is the real uncertainty: it changes the sign.

**4. Appendix A repaired.** Two facts fix the two misprints at λ = 0, where [2]'s point is g = 12π/23 and η_N = −2. The exponent −12.88 needs c₁ = 10.88, which is g/(48π) times the printed bracket (1000.4). Then c₀ = 12.88 × 1.233 × 10⁻⁴, so 64π²c₀ = 1.00, which is 2 − (3 + η_N) + 2/756. At g = 0 this gives 64π²c₀ = 1 − 3 = −2 and the Gaussian point −c₀/2 = +1/(64π²), as printed. The test not used in finding them is λ = 0.193, g = 0.707: the repaired formulas give g_C³ = 1.362 × 10⁻⁴ and θ₃ = −20.06, against the printed 1.368 × 10⁻⁴ and −20.097 (the inputs have three digits).

**5. First-scheme slope.** Expanding the repaired flow about the shifted point gives the slope

(1/(64π²)) [ −(3/2)η₁ − η₁/756 + 805/(48π) ], η₁ = −11/(3π),

which is +0.011225 per ln k. Integrating the trajectory from the interacting point gives the same slope and a constant of 9.26 × 10⁻³ at k₀ = M_Pl ([2] prints 9.6 · 10⁻³). [2]'s bound ξ ≥ exp(−constant/slope) is 0.42 for 9.6 × 10⁻³ and +0.011, and 0.37 for 3.02 × 10⁻⁶ and +3.07 × 10⁻⁶. With the printed negative slopes the same expression gives 2.4 and 2.7.

**6. What is larger than this shift.**
- One-loop non-local terms enter at (l_P/GM)²/(120π) = 8.1 × 10⁻⁸³ times an uncomputed number κ (`proposals/ringdown-one-loop-constant`). That is 10⁷⁹ times larger per unit κ.
- Massive matter: [4]'s one-loop formula for η with one Dirac neutrino of 0.05 eV gives α_ev = −2.3 × 10⁻¹⁰⁵, about 10⁵⁶ times the type II value. The flows used here contain no matter.

```check
import numpy as np
from math import pi, log, exp
lP, GM = 1.616255e-35, 62.7*1476.625
L, u = log(GM/lP), (lP/GM)**4
near(L, 91.546, rel=1e-4); near(u, 9.29e-160, rel=1e-3)
s2, sn, sp = -43/(322560*pi**3), 23/(241920*pi**3), -1/(3840*pi**3)
C2, Cn, Cp = -3.988e-6 - s2*L, 3.024e-6 - sn*L, -sp*L
near(C2, 3.90e-4, rel=2e-3); near(Cn, -2.78e-4, rel=2e-3); near(Cp, 7.69e-4, rel=1e-3)
near(-16*pi*C2, -0.0196, rel=2e-3); near(-16*pi*Cn, 0.0140, rel=4e-3); near(-16*pi*Cp, -0.0386, rel=2e-3)
near(3.988e-6/C2, 0.010, rel=0.03); near(3.024e-6/-Cn, 0.011, rel=0.02)
near(Cn/C2, -0.71, rel=0.01); near(Cp/C2, 1.97, rel=0.01)
# Kerr 220 by Leaver's continued fractions (units 2M = 1 inside), M = 1 outside
def kerr(chi, w, A, l=2, m=2, s=-2):
    a = chi/2; b = (1 - 4*a*a)**0.5
    def cf(al, be, ga, N):
        f = 0
        for n in range(N, 0, -1): f = al(n - 1)*ga(n)/(be(n) - f)
        return be(0) - f
    def F(w, A):
        c = a*w; k1, k2 = abs(m - s)/2, abs(m + s)/2
        ang = cf(lambda n: -2*(n + 1)*(n + 2*k1 + 1),
                 lambda n: n*(n - 1) + 2*n*(k1 + k2 + 1 - 2*c) - (2*c*(2*k1 + s + 1) - (k1 + k2)*(k1 + k2 + 1)) - (c*c + s*(s + 1) + A),
                 lambda n: 2*c*(n + k1 + k2 + s), 40)
        q = w/2 - a*m
        c0 = 1 - s - 1j*w - 2j/b*q; c1 = -4 + 2j*w*(2 + b) + 4j/b*q; c2 = s + 3 - 3j*w - 2j/b*q
        c3 = w*w*(4 + 2*b - a*a) - 2*a*m*w - s - 1 + (2 + b)*1j*w - A + (4*w + 2j)/b*q
        c4 = s + 1 - 2*w*w - (2*s + 3)*1j*w - (4*w + 2j)/b*q
        rad = cf(lambda n: n*n + (c0 + 1)*n + c0, lambda n: -2*n*n + (c1 + 2)*n + c3, lambda n: n*n + (c2 - 3)*n + c4 - c2 + 2, 300)
        return np.array([rad, ang])
    w = 2*w
    for _ in range(30):
        f = F(w, A); h = 1e-6
        J = np.array([(F(w + h, A) - f)/h, (F(w, A + h) - f)/h]).T
        d = np.linalg.solve(J, f); w -= d[0]; A -= d[1]
        if abs(d).max() < 1e-11: break
    return w/2, A
ep = [(-0.144,0.162),(0.572,0.411),(1.389,-0.858),(-0.361,-2.254),(-2.378,-0.321),(-0.931,1.869),(0.640,1.103),
      (0.305,0.419),(0.279,0.521),(0.301,0.249),(0.112,0.212),(0.118,0.164),(0.003,0.021)]
em = [(0.246,-0.132),(-0.256,-0.590),(-1.407,0.253),(-0.422,2.007),(1.718,1.052),(1.065,-0.976),(-0.286,-0.621),
      (-0.040,-0.075),(-0.022,-0.276),(-0.133,-0.108),(-0.007,-0.105),(-0.063,-0.119),(-0.006,-0.008)]
poly = lambda c, x: sum(complex(p, q)*x**k for k, (p, q) in enumerate(c))
tab = {0: (0.37367,-0.08896,-0.385,1.82,0.658,-1.48), 0.2: (0.40215,-0.08831,0.047,2.17,0.344,-2.52),
       0.4: (0.43984,-0.08688,0.493,0.71,-0.125,-2.13), 0.6: (0.49404,-0.08377,0.583,-2.47,-0.438,0.73),
       0.68: (0.52398,-0.08151,0.458,-3.50,-0.432,2.59), 0.7: (0.53260,-0.08079,0.413,-3.63,-0.415,3.11)}
last = {0: (7.0,-33,-12,27), 0.2: (-0.9,-40,-6.3,46), 0.4: (-9.0,-13,2.3,39), 0.6: (-11,45,8.0,-13),
        0.68: (-8.3,64,7.9,-47), 0.7: (-7.5,66,7.6,-57)}
w, A = 0.3737 - 0.089j, 4 + 0j
for x in tab:
    w, A = kerr(x, w, A); t = tab[x]
    near(w.real, t[0], rel=3e-5); near(w.imag, t[1], rel=1e-4)
    p, q = poly(ep, x), poly(em, x)
    r = (p.real/w.real, p.imag/-w.imag, q.real/w.real, q.imag/-w.imag)
    for v, y, z in zip(r, t[2:], last[x]):
        near(v, y, rel=0.015); near(v*-16*pi*C2*u/1e-162, z, rel=0.05)
# Appendix A of [1] with -(3 + eta) in c0 and g/(48 pi) in c1; B1, B2 of Gies et al. with -7 (as [1] corrects it)
def eta(g, l):
    y = 1 - 2*l
    return g*(5/y - 9/y**2 - 7)/(3*pi)/(1 + g*(2.5/y - 3/y**2)/(6*pi))
def cs(g, l, e):
    y = 1 - 2*l
    return (((2 - e)/(2*y) - (3 + e)/y**3 - e/756)/(64*pi**2*y), g/(48*pi*y*y)*(45*(6 - e) + 59*(8 - e)/y + 6.3*(10 + e)/y**2),
            g*g/(2*y**3)*(8.6*(12 - e) - 9/7*(112 - e)/y), 6*pi*g**3*(18 - e)/y**4)
for g, l, star, th in ((0.707, 0.193, 1.368e-4, -20.097), (12*pi/23, 0.0, -1.233e-4, -12.88)):
    near(eta(g, l), -2, rel=0.003)
    c = cs(g, l, -2.0); x = star
    for _ in range(50): x -= (c[0] + (2 + c[1])*x + c[2]*x*x + c[3]*x**3)/(2 + c[1] + 2*c[2]*x + 3*c[3]*x*x)
    near(x, star, rel=0.006); near(-(2 + c[1] + 2*c[2]*x + 3*c[3]*x*x), th, rel=0.003)
near(-cs(0, 0, 0)[0]/2, 1/(64*pi**2), rel=1e-12)
e1 = -11/(3*pi); slope = (-1.5*e1 - e1/756 + 805/(48*pi))/(64*pi**2)
near(slope, 0.011225, rel=1e-4)
def beta(v):
    g, x = v; e = eta(g, 0.0); c = cs(g, 0.0, e)
    return np.array([(2 + e)*g, c[0] + (2 + c[1])*x + c[2]*x*x + c[3]*x**3])
v0 = np.array([12*pi/23, x]); h = 1e-6
J = np.array([(beta(v0 + d) - beta(v0 - d))/(2*h) for d in (np.array([h, 0]), np.array([0, h]))]).T
ev, V = np.linalg.eig(J); i = int(np.argmax(ev.real)); near(ev[i].real, 12.88, rel=1e-3)
i = int(np.argmin(ev.real)); near(-ev[i].real, 2.091, rel=1e-3)
d = V[:, i].real; v = v0 - 1e-5*d*np.sign(d[0]); dt = -0.005
while v[0] > 1e-7:
    k1 = beta(v); k2 = beta(v + dt/2*k1); k3 = beta(v + dt/2*k2); k4 = beta(v + dt*k3); v = v + dt/6*(k1 + 2*k2 + 2*k3 + k4)
const = (v[1] - 1/(64*pi**2))/v[0] - slope*0.5*log(v[0])
near(const, 9.26e-3, rel=2e-3); near(const - slope*L, -1.02, rel=2e-3); near(-16*pi*(const - slope*L), 51, rel=5e-3)
near(slope/-sp, 1300, rel=0.04)
near(exp(-9.6e-3/0.011), 0.42, rel=0.01); near(exp(-3.02/3.07), 0.37, rel=0.015)
near(exp(9.6e-3/0.011), 2.4, rel=0.01); near(exp(3.02/3.07), 2.7, rel=0.015)
near((lP/GM)**2/(120*pi), 8.1e-83, rel=0.01)
lam = 1.973269804e-7/0.05                            # reduced Compton length of 0.05 eV, metres
al_nu = -4*8*pi*lP**2*lam**2/(15120*16*pi**2)/GM**4
near(al_nu, -2.3e-105, rel=0.02); near(al_nu/(-16*pi*C2*u), 1.3e56, rel=0.03)
```

## What it assumes
- **k = 1/GM.** The regulator scale is identified with the hole's curvature scale. [2] itself warns in a footnote that running in k is "not to be confused with the physical running of couplings". At leading logarithm the coefficient of ln(GM/l_P) in a physical quantity is fixed by the running of the R³ coefficient. The flows' k-slopes do not reproduce that coefficient, so rows 1 and 2 are what the published truncations give, not a controlled result.
- **The shift responds as if C were constant.** The logarithm is a non-local operator. Replacing it by its value at 1/GM drops terms of relative size 1/91.5 times a number of order one.
- **The naive continuation** of step 1 (real scalars, iS_L = −S_E). [6] asks for a full Lorentzian calculation. The relative sign of R and C³ is all that is used.
- [3]'s action uses the MTW curvature sign, and its decaying modes have Im ω < 0. [3] states neither (see `cubic-eft-hole-modes`). The opposite curvature convention would flip every shift but no size.
- [3]'s fits are taken as printed. The natural-scheme constant and slope are from `natural-scheme-slope-sign`, and the perturbative slope from `perturbative-slope-sign`, whose sign is itself a speculative partial.

## What it leaves open
- κ, the one-loop non-local shift, is larger by 10⁷⁹ per unit and is the leading quantum correction in any approach with this low-energy limit. It is not computed.
- A flow whose infrared slope equals −1/(3840π³). Only then does asymptotic safety's constant mean something at this scale, and even then it is about 1% of the shift.
- Operators beyond six derivatives, matter, and a flow in Lorentzian signature.
- Side finding 6 compares signs of two actions as printed. The horizon calculation of [4] was not redone. The reversal also concerns [4]'s footnote: with the corrected perturbative slope, G_C³ is positive in the infrared and η is negative.

## Disclosures
Related work by codinhood: `cubic-eft-hole-modes` (whose sentence is corrected here), `eft-rotating-modes-published`, `natural-scheme-slope-sign`, `perturbative-slope-sign`, `proposals/ringdown-one-loop-constant`. The value of A and the fact that it is predicted were already noted in `proposals/frg-two-loop-log/attacks/jaearl-1.md`.

## Sources
1. Baldazzi, Falls, Kluth & Knorr 2023, "Robustness of the derivative expansion in Asymptotic Safety", arXiv:2312.03831. **Opened** (arXiv TeX): fixed-point and infrared subsections, App. A.
2. Del Porro, Ferrarin & Platania 2025, "Impact of quantum gravity on the UV sensitivity of extremal black holes", arXiv:2509.07058v2 (Fortschr. Phys. 74 (2026) e70101). **Opened** (arXiv TeX).
3. Cano, Fransen, Hertog & Maenaut 2023, "Quasinormal modes of rotating black holes in higher-derivative gravity", arXiv:2307.07431. **Opened** (arXiv TeX): action, conventions, Table I.
4. Horowitz, Kolanowski, Remmen & Santos 2023, "Extremal Kerr black holes as amplifiers of new physics", arXiv:2303.07358. **Opened** (arXiv TeX): Lagrangian, conventions footnote, Discussion.
5. Cano, Capuano, Franchini, Maenaut & Völkel 2024, "Higher-derivative corrections to the Kerr quasinormal mode spectrum", arXiv:2409.04517. **Opened** in part (arXiv TeX): the comparison with [3].
6. Eichhorn, Fernandes & Koeder 2026, "How to find regular black-hole islands in the swamp", arXiv:2611.15795. **Opened** in part (arXiv TeX): the asymptotic-safety comparison.
7. Gies, Knorr, Lippoldt & Saueressig 2016, "The Gravitational Two-Loop Counterterm is Asymptotically Safe", arXiv:1601.01800. **Opened** (arXiv TeX): η_N, B₁, B₂ and the λ = 0 fixed point, used in the check block.
