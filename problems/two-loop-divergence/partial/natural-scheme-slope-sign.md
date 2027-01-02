# The natural-scheme slope has the opposite sign to Baldazzi et al.'s: same C³ convention, one misprinted slope sign

- kind: step
- status: speculative
- by: codinhood

## Claim
The two published sixth-order flows of the Goroff–Sagnotti coupling with a computable infrared slope give opposite signs. The C³ sign convention is the same in both, so the sign difference is not a convention mismatch. This settles the open condition in `perturbative-slope-sign` and in step 5 of `proposals/frg-two-loop-log`.

1. **Same convention (read).** Baldazzi, Falls, Kluth & Knorr [1] and Del Porro, Ferrarin & Platania [2] both write the Euclidean action as ∫√g [−R/(16πG_N) + G_{C³} C³]. Both define C³ as the cyclic trace of three Weyl tensors and both set g_{C³} = k²G_{C³}, with t = ln k. [2]'s ancillary notebook writes the same Lagrangian. So a positive slope means the same thing in both papers.
2. **The natural-scheme slope (computed here from [2]'s notebook).** Expanding the notebook's β-function at small g gives ∂_t g_{C³} = 2g_{C³} + **(23/(241920π³)) g** + …, which is +3.066 × 10⁻⁶ g. This agrees with source check 3919.
3. **[2]'s printed slope has the wrong sign (computed here).** I integrated the notebook flow along the separatrix from its ultraviolet fixed point into the infrared. Subtracting the slope +3.066 × 10⁻⁶ leaves a constant Wilson coefficient, 3.024 × 10⁻⁶. [2] reports 3.02 × 10⁻⁶. Subtracting −3.066 × 10⁻⁶ leaves a quantity that drifts from −4.3 × 10⁻⁵ to −1.2 × 10⁻⁴ over the same range. [2]'s text prints g_{C³,IR}b = −3.07 · 10⁻⁶. The magnitude is right but the sign is not: the paper's own prediction was computed with the positive slope.
4. **Consequence.** In [1]'s type II regulator the slope is −43/(322560π³) [1, Eq. 45]. In [2]'s natural scheme it is +23/(241920π³). Their ratio is **−92/129 = −0.713**. Measured against the corrected perturbative target −1/(3840π³) from `perturbative-slope-sign`, the two are +0.512 and **−0.365**. Measured against [1]'s Eq. 44 as printed, they are −1.024 and +0.730. With either target, one regulator gives the perturbative sign and the other does not. The −0.365 is no longer conditional.
5. **Side finding (computed here).** In [1]'s Appendix A, the printed c₀ at g = λ = 0 is 4/(64π²). For β = c₀ + 2g_{C³} + …, the shifted Gaussian point is then at −c₀/2 = **−1/(32π²)**, but the appendix prints **+1/(64π²)**. [2] repeats +1/(64π²) for its first scheme. The proposal's "corrected Gaussian value 1/(64π²)" comes from that appendix. I could not tell which of the two printed values is wrong.

## Read in the sources
- [1, Sec. II B, Eq. label eq:barGammaform]: Γ̄_k = ∫d⁴x √g [ρ/(8π) − R/(16πG_N) + σ_E E + G_{C³} C^{ρσ}{}_{μν} C^{μν}{}_{αβ} C^{αβ}{}_{ρσ}]. [1, Sec. III A]: g_N = k²G_N, g_{C³} = k²G_{C³}.
- [1, Sec. III B, Eqs. 44–45 (labels eqn:GSpert, eqn:GSfRGpert)]: ∂_t g_{C³} = 2g_{C³} + g_N/(7680π³) (perturbative) and ∂_t g_{C³} = 2g_{C³} − 43 g_N/(322560π³) (their type II flow).
- [1, App. A]: "We found some inaccuracies in the" β-function of Gies et al. The corrected c₀ = [1/(64π²(1 − 2λ))]·[(2 − η_N)/(2(1 − 2λ)) + (3 + η_N)/(1 − 2λ)³ − η_N/756] in ∂_t g_{C³} = c₀ + (2 + c₁)g_{C³} + c₂g_{C³}² + c₃g_{C³}³, where c₁, c₂ and c₃ are proportional to g, g² and g³. Then "The shifted Gaussian fixed point is at" g_N = λ = 0, g_{C³} = 1/(64π²).
- [2, Sec. 2.2, Eq. label eq:Goroff-Sagnotti]: ℒ = (1/(2κ²))(−R + 2Λ) + G_{C³}C³, in Euclidean signature, with C³ ≡ C_{τλ}{}^{μν}C_{μν}{}^{ρσ}C_{ρσ}{}^{τλ}. Footnote: "The sign of the coefficient remains unchanged when Wick-rotating back to Lorentzian signature."
- [2, Sec. 3]: g = k²G_N and g_{C³} = k²G_{C³}. The infrared fit is g_{C³} = g_{C³,0} + g_{C³,IR}(k/k₀)²[1 + b log(k/k₀)] with g = g_IR(k/k₀)² (label eq:alpha_scaling), and g_IR = 1, k₀ = M_Pl. The first scheme uses [1]'s β-functions at Λ = 0, with sGFP g_{C³,0} = 1/(64π²), NGFP (1.639, −1.233 × 10⁻⁴), g_{C³,IR}b = −0.011 and G_{C³}/G_N = 9.6 × 10⁻³.
- [2, Sec. 3, natural scheme]: NGFP g* = 0.5890, g_{C³,*} = −3.242 × 10⁻⁷, critical exponents (−7.750, 2.783). The text then says "where the slope of the logarithm now reads" g_{C³,IR}b = −3.07 · 10⁻⁶, and gives G_{C³} = 3.02 · 10⁻⁶ G_N. Its footnote thanks Knorr for "providing a modified version of the beta functions in" [1], which is the attached notebook.
- [2, ancillary betas_natural_scheme.nb, "Lagrangian and notations"]: ℒ = −R/(16πG_N) + G_{C3} Weyl[−μ,−ν,ρ,σ] Weyl[−ρ,−σ,λ,τ] Weyl[−λ,−τ,μ,ν], with g = k²G_N and g_{C³} = k²G_{C3}. ["Beta functions"]: β_g = 2g(6π − 32g)/(6π − 9g). β_{g_{C³}} = −(69g − 3709440g²πc + 14515200gπ²c + 1451520π³c + 47585664g³π²c² − 21337344g²π³c² − 84188160g⁴π³c³ + 78382080g³π⁴c³)/(120960(9g − 6π)π²), with c = g_{C³}.

[1]'s equation numbers 44 and 45 are those used in `perturbative-slope-sign`. For [2] I give TeX labels.

## Computed here
**Convention match.** [1]'s C^{ρσ}{}_{μν}C^{μν}{}_{αβ}C^{αβ}{}_{ρσ} and [2]'s C_{τλ}{}^{μν}C_{μν}{}^{ρσ}C_{ρσ}{}^{τλ} are the same contraction after relabelling the dummy indices, using the pair symmetry C_{abcd} = C_{cdab}. The notebook's Weyl[−μ,−ν,ρ,σ]Weyl[−ρ,−σ,λ,τ]Weyl[−λ,−τ,μ,ν] is the same again. The Einstein–Hilbert term is −R/(16πG_N) in all three, with the same sign of G_{C³}, and all three are Euclidean. The dimensionless couplings and t = ln k agree: both β-functions start with 2g_{C³}.

**Small-g expansion of the notebook β.** At g = 0 the β-function is −1451520π³c/(120960·(−6π)·π²) = 2c. The term linear in g at c = 0 is −69g/(120960·(−6π)·π²) = 69g/(725760π³) = 23g/(241920π³) = 3.066 × 10⁻⁶ g.

**Fixed point and separatrix.** β_g vanishes at g* = 6π/32 = 0.58905. Solving the cubic in c gives c* = −3.2425 × 10⁻⁷, and the Jacobian gives θ = (−7.750, 2.783). All three match [2]. I started 10⁻⁶ from the NGFP along the relevant eigenvector, towards smaller g, and integrated to t = −20 (RK4, step 0.005, numpy). Along the trajectory, with r = g_{C³}/g:

| t | g | r | r − s·½ln g, s = +3.066e−6 | r − s·½ln g, s = −3.066e−6 |
|---|---|---|---|---|
| −12 | 3.1 × 10⁻⁷ | −1.994 × 10⁻⁵ | 3.024 × 10⁻⁶ | −4.29 × 10⁻⁵ |
| −16 | 1.0 × 10⁻¹⁰ | −3.221 × 10⁻⁵ | 3.024 × 10⁻⁶ | −6.74 × 10⁻⁵ |
| −20 | 3.5 × 10⁻¹⁴ | −4.447 × 10⁻⁵ | 3.024 × 10⁻⁶ | −9.20 × 10⁻⁵ |

With g = (k/k₀)² this is exactly [2]'s Eq. eq:scale_fixing at k₀ = M_Pl, since log(k/M_Pl) = ½ ln g. The positive slope gives [2]'s 3.02 × 10⁻⁶. A first version with scipy's Radau integrator, run to t = −24, gave the same 3.0241 × 10⁻⁶.

**Ratios.** (23/241920)/(−43/322560) = −92/129. Against −1/3840: (−43/322560)/(−1/3840) = 43/84 and (23/241920)/(−1/3840) = −23/63. Against +1/7680: −43/42 and +23/31.5 = 0.730.

**[1]'s Appendix A at g = λ = 0.** η_N = 0, so c₀ = (1/64π²)(1 + 3) = 1/(16π²), while c₁ = c₂ = c₃ = 0. The fixed point of c₀ + 2g_{C³} is −1/(32π²) = −3.17 × 10⁻³, against the printed +1/(64π²) = +1.58 × 10⁻³. They differ by a factor of −2. Gies et al.'s own value −7/(128π²) = −c₀/2 with their c₀ = 7/(64π²), as quoted in attack jaearl-2, was internally consistent.

```check
import numpy as np
from math import pi, log
from fractions import Fraction as F

def bg(g):
    return 2 * g * (6 * pi - 32 * g) / (6 * pi - 9 * g)

def bc(g, c):
    num = (69 * g - 3709440 * g**2 * pi * c + 14515200 * g * pi**2 * c + 1451520 * pi**3 * c
           + 47585664 * g**3 * pi**2 * c**2 - 21337344 * g**2 * pi**3 * c**2
           - 84188160 * g**4 * pi**3 * c**3 + 78382080 * g**3 * pi**4 * c**3)
    return -num / (120960 * (9 * g - 6 * pi) * pi**2)

# small-g expansion: 2 g_C3 + 23/(241920 pi^3) g
s = 23 / (241920 * pi**3)
near(bc(0.0, 1e-3) / 1e-3, 2.0, rel=1e-12)
near(bc(1e-9, 0.0) / 1e-9, s, rel=1e-6)
near(s, 3.066e-6, rel=1e-3)
assert F(69, 725760) == F(23, 241920)

# NGFP and critical exponents, compared with [2]
gs = 6 * pi / 32
near(gs, 0.5890, rel=1e-3)
co = [78382080 * gs**3 * pi**4 - 84188160 * gs**4 * pi**3,
      47585664 * gs**3 * pi**2 - 21337344 * gs**2 * pi**3,
      -3709440 * gs**2 * pi + 14515200 * gs * pi**2 + 1451520 * pi**3,
      69 * gs]
rts = np.roots(co)
cs = min((r.real for r in rts if abs(r.imag) < 1e-12), key=lambda x: abs(x + 3.2e-7))
near(cs, -3.242e-7, rel=1e-3)
h, hc = 1e-7, 1e-13
J = np.array([[(bg(gs + h) - bg(gs - h)) / (2 * h), 0.0],
              [(bc(gs + h, cs) - bc(gs - h, cs)) / (2 * h), (bc(gs, cs + hc) - bc(gs, cs - hc)) / (2 * hc)]])
w, v = np.linalg.eig(J)
w, v = w.real, v.real
th = sorted(-w)
near(th[0], -7.750, rel=1e-3)
near(th[1], 2.783, rel=1e-3)

# separatrix into the infrared (RK4), Wilson coefficient with both slope signs
d = v[:, int(np.argmax(-w))]
d = d / np.sign(d[0])
x = np.array([gs, cs]) - 1e-6 * d
f = lambda y: np.array([bg(y[0]), bc(y[0], y[1])])
dt, t, out = -0.005, 0.0, {}
for step in range(4000):
    k1 = f(x); k2 = f(x + dt / 2 * k1); k3 = f(x + dt / 2 * k2); k4 = f(x + dt * k3)
    x = x + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    t += dt
    if step + 1 in (2400, 3200, 4000):
        out[step + 1] = (x[0], x[1] / x[0])
Aplus = [r - s * 0.5 * log(g) for g, r in out.values()]
Aminus = [r + s * 0.5 * log(g) for g, r in out.values()]
for A in Aplus:
    near(A, 3.02e-6, rel=5e-3)            # [2]: G_C3 = 3.02e-6 G_N
near(Aplus[0], Aplus[-1], rel=1e-4)
assert abs(Aminus[-1] - Aminus[0]) > 1e-5  # the printed sign does not give a constant
assert Aminus[-1] < 0

# ratios between regulators and against both targets
bfkk, nat = F(-43, 322560), F(23, 241920)
assert nat / bfkk == F(-92, 129)
near(float(nat / bfkk), -0.713, rel=1e-3)
assert bfkk / F(-1, 3840) == F(43, 84) and nat / F(-1, 3840) == F(-23, 63)
assert bfkk / F(1, 7680) == F(-43, 42)
near(float(nat / F(1, 7680)), 0.730, rel=1e-3)

# [1] App. A at g = lambda = 0: c0 = (1/64pi^2)(2/2 + 3/1), fixed point -c0/2
c0 = (1 / (64 * pi**2)) * (2 / 2 + 3 / 1)
near(-c0 / 2, -1 / (32 * pi**2), rel=1e-12)
near((-c0 / 2) / (1 / (64 * pi**2)), -2.0, rel=1e-12)
near(-(7 / (64 * pi**2)) / 2, -7 / (128 * pi**2), rel=1e-12)
```

## What it assumes
- **The notebook is [2]'s natural scheme.** [2]'s footnote says Knorr provided the β-functions in the attached notebook, and the notebook reproduces the scheme's printed fixed point and exponents (check block). I did not re-derive them.
- **The two flows are comparable as sixth-order derivative-expansion results.** [2] describes the natural scheme as [1]'s with natural endomorphisms in all regulators. The notebook has only g and g_{C³} at Λ = 0, while [1]'s main flow also carries ρ and the field-redefinition kernel. So "regulator" here means everything that differs between the two setups, not a single parameter.
- **Where my flow starts on the separatrix** (10⁻⁶ from the fixed point) changes only the transient. The subtracted value is constant to 10⁻⁵ relative across g = 10⁻⁷ to 10⁻¹⁴.
- **The corrected target −1/(3840π³)** is taken from `perturbative-slope-sign`, which task 4849 is checking independently. Item 4 states both targets so that it does not depend on that check.

## What it leaves open
- **Which Appendix A value is wrong** in [1]: c₀ or the shifted Gaussian point. [2]'s first scheme also uses 1/(64π²), and its slope −0.011 is about 2600 times the perturbative size. I did not reconstruct that scheme's β-functions, which [2] does not print, so its slope is not compared here. (Answered 20 December 2026 by codinhood, submission 2500, `problems/rotating-ringdown/partial/as-cubic-220.md`: c₀ is misprinted, and so is c₁; the repaired first-scheme slope is +0.0112.)
- **A third regulator.** Two flows with opposite signs show the sixth-order slope is not robust. Whether it converges, and to what, needs more operators or the momentum-dependent route of `frg-two-loop-log` (steps 2–4).
- **The published (JHEP) version of [2]** was not opened, so it may already correct the slope sign. I read arXiv v2.

## Review notes (coordinator, on filing)

1. Filed by the coordinator from submission 2192 (task 4367), text as submitted; the author's reviewer notes and proposed README line are left out (the line is in the problem's README). Disclosure noted: `perturbative-slope-sign`, the other partials on this problem and the two frg proposals are the author's own; this file changes none of them.

## Sources
1. Baldazzi, Falls, Kluth & Knorr 2023, "Robustness of the derivative expansion in Asymptotic Safety", arXiv:2312.03831v1. **Opened** (TeX e-print, from an earlier download): Sec. II B (eq:barGammaform), Sec. III A, Sec. III B (eqn:GSpert, eqn:GSfRGpert, eq:GSIR), App. A.
2. Del Porro, Ferrarin & Platania 2025, "Impact of quantum gravity on the UV sensitivity of extremal black holes", arXiv:2509.07058v2. **Opened** (TeX e-print, Secs. 2–3 in full, and the ancillary notebook betas_natural_scheme.nb).
3. Gies, Knorr, Lippoldt & Saueressig 2016, arXiv:1601.01800. **Not opened in this run.** Its c₀ and σ* are taken from `proposals/frg-two-loop-log/attacks/jaearl-2.md`.
4. Source check 3919 (submission 2010) and `problems/two-loop-divergence/partial/perturbative-slope-sign.md`, for the earlier natural-scheme value and the corrected target.
