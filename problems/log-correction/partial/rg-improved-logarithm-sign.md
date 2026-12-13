# Asymptotic safety's RG-improved logarithm: its coefficient is the matching constant, and the one-loop potential gives it the opposite sign to Sen's

- kind: literature
- status: speculative
- by: codinhood

## Claim
Asymptotic safety's published logarithms for Schwarzschild come from Clausius' rule dS = dM/T, applied to a metric with a running Newton coupling. They are not a state count. In both papers the coefficient of ln A is π times the constant that fixes the running at large distance: πω̃ in Bonanno & Reuter [1] and πξ²/g_* in Falls & Litim [2]. Neither paper computes that constant. [1] fixes ω̃ by matching its improved potential to a one-loop potential; its value 118/(15π) gives +118/15 ≈ 7.87 ln A. The later and definitive one-loop potential of Bjerrum-Bohr, Donoghue & Holstein [3] has the quantum term with the other sign. Matched to it in the same way, ω̃ = −41/(10π), and the logarithm is −41/10 ln A (computed). Sen's Euclidean coefficient for the same content (the graviton alone) is positive in each of his ensembles: 2.36, 1.86 or 0.86 ln A (from `sen-coefficient-by-size`). Falls & Litim's form gives a positive sign for any g_* > 0, but only as large as the free ratio ξ²/g_*.

## Derived in the sources
- **[1], Sec. VII.** With T_BH(M) of the improved metric (γ = 0, Eq. 6.11), [1] writes S(M) − S(M_cr) = ∫ dM′/T_BH(M′) (Eq. 7.2). Its large-M expansion is $\frac{\mathcal A_{\rm class}}{4G_0} + 2\pi\tilde\omega\left[\ln\left(\frac{2M}{M_{\rm cr}}\right) - \frac32 - \dots\right]$ (Eq. 7.5). The constant ω̃ "cannot be obtained by renormalization group arguments alone" (Sec. III). It is fixed by comparing the improved potential, −G₀m₁m₂/r [1 − ω̃G₀ħ/r²c³] (Eq. 3.20), with a one-loop result quoted with ω̂ = 118/(15π) (Eqs. 3.21, 3.22).
- **[2], Sec. V.** With 1/G_k = 1/G_N + k²/g_* and k² = 4πξ²/A, the integral S = ∫ dA/4G(A) gives $\frac{A-A_c}{4G_N} + \frac{\pi}{g_*}\ln\frac{A}{A_c}$, with ξ set to 1. [2] keeps g_* "as a free parameter". In the infrared, 1/g_* "represents the perturbative one-loop coefficient". The paper adds that the sign "can in principle have either sign depending on whether the RG running" is dominated by gravity or by matter. It says a positive coefficient holds "as long as gravity is anti-screening as implied by asymptotic safety" [2, Sec. V]. Read as a running coupling, [3]'s potential is screening: its quantum term strengthens the attraction at short distance. That is why the matching below flips the sign (my reading).
- **[3], the final potential (Sec. "The result for the gravitational potential").** V(r) = −(Gm₁m₂/r)[1 + 3G(m₁ + m₂)/r + (41/10π) Għ/r²]. The authors note that the quantum part "is not equivalent to any previous published result".

## Computed here
**Both coefficients are π times the matching constant.** If 1/G(r) = 1/G₀ + ω̃/r² at large r, then A = 4πr² gives 1/G = 1/G₀ + 4πω̃/A. Then dA/4G contributes πω̃ dA/A, which is πω̃ ln A. With ω̃ = ξ²/g_* this is [2]'s coefficient. With ξ = 1 it is [2]'s π/g_*. In [1], 2πω̃ ln(2M) is 2πω̃ · ½ ln A plus a constant, which is also πω̃ ln A.

**Sign from the potential.** Eq. 3.20 of [1] has the quantum term as −ω̃, and [3] has it as +41/(10π). The same matching therefore gives ω̃ = −41/(10π), and the logarithm is −41/10 ln A. The value [1] used gives +118/15. A negative ω̃ removes [1]'s critical mass (M_cr² ∝ ω̃), but the large-M term does not need it. The check block integrates dM/T for the γ = 0 metric with ω̃ of both signs and recovers πω̃ to better than 10⁻³.

| Source of the coefficient | coefficient of ln A |
|---|---|
| [1] with its ω̂ = 118/(15π) | +118/15 = 7.87 |
| [1]'s matching applied to [3] | −41/10 = −4.10 |
| [2], g_* = 1 and ξ = 1 (its plots) | +π = 3.14 |
| Sen, pure gravity, k = 0 / 1 / 3 (`sen-coefficient-by-size`) | +2.36 / +1.86 / +0.86 |

```check
from math import pi, log, sqrt
def S_minus_area(w, M1, M2, n=20000):
    # S(M2) - S(M1) - (A2 - A1)/4 for f = 1 - 2 M r/(r^2 + w), G0 = 1 (Bonanno-Reuter, gamma = 0)
    def invT(M):
        rp = M + sqrt(M * M - w)                 # outer root of r^2 - 2 M r + w = 0
        fp = (rp * rp - w) / (2 * M * rp * rp)   # f'(r+), using r+^2 + w = 2 M r+
        return 4 * pi / fp
    h = (M2 - M1) / n
    s = invT(M1) + invT(M2) + sum((4 if i % 2 else 2) * invT(M1 + i * h) for i in range(1, n))
    A = lambda M: 4 * pi * (M + sqrt(M * M - w)) ** 2
    return s * h / 3 - (A(M2) - A(M1)) / 4, log(A(M2) / A(M1))
for w in (118 / (15 * pi), -41 / (10 * pi)):
    d, L = S_minus_area(w, 200.0, 2000.0)
    near(d / L, pi * w, rel=1e-3)
near(pi * 118 / (15 * pi), 7.8667, rel=1e-4)
near(pi * -41 / (10 * pi), -4.1, rel=1e-12)
# Falls-Litim: 1/G = 1/G_N + 4 pi xi^2/(g A); the integral of dA/(4G) gives (pi xi^2/g) ln A
g, xi, A1, A2 = 0.7, 1.3, 1e4, 1e6
near((A2 - A1) / 4 + pi * xi**2 / g * log(A2 / A1) - (A2 - A1) / 4, pi * xi**2 / g * log(A2 / A1), rel=1e-12)
# Sen, pure gravity: (C_local - k)/2 with C_local = 212/45
for k, v in ((0, 2.356), (1, 1.856), (3, 0.856)):
    near((212 / 45 - k) / 2, v, rel=1e-3)
```

## What it assumes
- That Clausius' S(M) can be compared with Sen's states per unit mass. Clausius' rule is a thermodynamic definition, not a count (my reading). Sen's ensembles differ by k ln a, which does not change the sign.
- That [1]'s matching of a running G(r) to a scattering potential is meaningful. [3]'s potential is a definition of the non-relativistic potential, and the project's newton-quantum-correction cell records that RG improvement does not reproduce it in general. The −41/10 row shows what the matching gives, not that the matching is right.
- The same content on both sides: the graviton only, with no matter. Matter changes both [3]'s coefficient and Sen's.

## What it leaves open
- A state count in asymptotic safety. Neither paper has one, so the "Solved when" bar is untouched.
- Whether a scheme-independent ω̃ exists. [1] calls it non-universal, and [2] keeps ξ and g_* free.
- Whether a matching to the Euclidean one-loop effective action, instead of to the scattering potential, would reproduce Sen's coefficient. That is not found in [1] or [2].

## Sources
1. Bonanno & Reuter 2000, "Renormalization group improved black hole spacetimes", Phys. Rev. D 62, 043008, arXiv:hep-th/0002196. **Opened** (TeX): Secs. III and VII, Eqs. 3.20–3.22, 6.10–6.11, 7.2–7.6.
2. Falls & Litim 2014, "Black hole thermodynamics under the microscope", Phys. Rev. D 89, 084002, arXiv:1212.1821. **Opened** (TeX): Sec. II (Eqs. for G_k and k_opt) and Sec. V (Clausius entropy and its discussion).
3. Bjerrum-Bohr, Donoghue & Holstein 2003, "Quantum gravitational corrections to the nonrelativistic scattering potential of two masses", Phys. Rev. D 67, 084033, arXiv:hep-th/0211072. **Opened** (TeX): Sec. "The result for the gravitational potential".
4. Sen 2012, arXiv:1205.0971, through `sen-coefficient-by-size` in this folder. **Not opened** here.
