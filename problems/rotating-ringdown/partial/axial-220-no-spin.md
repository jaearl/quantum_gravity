# The axial gravitational 220 tone on the two model metrics without spin: 11–13% larger shifts than the scalar, and the light ring 15% low

- kind: special-case
- status: speculative
- by: codinhood

## Claim
`partial/scalar-220-direct.md` computed the ℓ = m = 2 mode of a test scalar on the rotating Hayward and Bonanno–Reuter model metrics; the problem README lists it as "Not the gravitational mode". This file computes the gravitational (axial) ℓ = 2, n = 0 mode on the same two metrics without spin, from the axial master equation used in the literature for the Hayward metric [1, Eq. 5], with a spectral solver that reproduces that paper's time-domain values to 1–2 × 10⁻⁵ (table below). Results:

1. **Gravitational shifts are larger than scalar ones by a constant factor.** The fractional frequency shift of the axial mode is 1.132 times the scalar one for Hayward and 1.111 times for Bonanno–Reuter, and this ratio stays within 1.108–1.133 from the smallest deformation to near the extremal one (table). For the damping rate the ratio is 1.03–1.06.
2. **The light-ring estimate is 15% low for the gravitational frequency shift without spin** (Hayward 0.0741 against 0.0867; Bonanno–Reuter 0.2778 against 0.3177), where for the scalar it was 3% low. At ℓ = 3 the axial/scalar ratio falls to 1.05–1.06, as it must approach 1 at large ℓ.
3. **Deformation needed for a 2% frequency shift without spin** (the GW250114 220 bound is δf = 0.02 ± 0.02, `constraints/kerr-ringdown.md`): p = 0.231 (Hayward) and 0.063 (Bonanno–Reuter) for the axial mode, against 0.261 and 0.070 from the scalar.

What this leaves for the bar: the rotating gravitational mode. No separable equation is known for these metrics with spin; an estimate that multiplies the scalar slopes of `scalar-220-direct.md` at a/M = 0.68 by the ratios above gives 0.328 (Hayward) and 1.069 (Bonanno–Reuter), i.e. p ≈ 0.061 and 0.019 for a 2% shift. That step assumes the ratio does not change with spin; it is an assumption, not a result.

## Setup
- Metric: f(r) = 1 − 2m(r)/r with M = 1 and the mass functions of `scalar-220-direct.md`: Hayward m = r³/(r³ + 2p), p = L²/M²; Bonanno–Reuter m = r³/(r³ + p(r + 9/2)), p = ω̃. [1]'s γ is 2p for Hayward (its Eq. 3, f = 1 − 2r²/(r³ + γ) at M = 1).
- Axial potential [1, Eq. 5]: V = f(2f/r² − f′/r + (ℓ + 2)(ℓ − 1)/r²), which for f = 1 − 2m/r is f(ℓ(ℓ + 1)/r² − 6m/r³ + 2m′/r²) (algebra; checked numerically in the block). Scalar: V = f(ℓ(ℓ + 1)/r² + f′/r).
- [1] states the assumption behind Eq. 5: "Under the simplifying assumption that fluctuations along the anisotropy direction do not contribute in the axial sector, one can treat the dynamics of axial perturbations in close analogy with the standard Regge–Wheeler formalism." It also says such simplifications "may omit possible corrections to the complete gravitational spectrum".
- Solver (mine): ψ = (r − r₊)^(−iω/f′(r₊)) e^(iωr) r^(iω(2 + 1/f′(r₊))) u(x), x = r₊/r, u expanded in 48 Chebyshev polynomials on Gauss points, Newton iteration on the determinant. Same method as `scalar-220-direct.md` at a = 0.
- The light-ring slopes (0.07407, 0.14815; 0.27778, 0.40741) are taken from the table in `scalar-220-direct.md` (its `ring` dictionary).

## Checks against published values
| Case | This file | Published |
|---|---|---|
| Schwarzschild, axial ℓ = 2 | 0.373672 − 0.088962i | 0.373669 − 0.088972i [1, Table 1, WKB-8] |
| Schwarzschild, axial ℓ = 3 | 0.599443 − 0.092703i | 0.599443 − 0.092703i [1, Table 2] |
| Hayward γ = 0.1, ℓ = 2 | 0.375315 − 0.088224i | 0.375316 − 0.088223i [1, Table 5, Prony] |
| Hayward γ = 1.18, ℓ = 2 | 0.396217 − 0.074197i | 0.396224 − 0.074198i [1, Table 5, Prony] |
| Hayward γ = 0.1, ℓ = 3 | 0.601869 − 0.091974i | 0.601869 − 0.091974i [1, Table 2] |
| Scalar slopes, Hayward and Bonanno–Reuter | 0.0766, 0.1554; 0.2859, 0.4263 | the same, `scalar-220-direct.md` |

## Computed here
Logarithmic slopes d ln Re ω/dp and −d ln |Im ω|/dp at p = 0 (central difference, step 10⁻³):

| Metric, ℓ | axial (Re, Im) | scalar (Re, Im) | light ring (Re, Im) | axial/scalar, Re |
|---|---|---|---|---|
| Hayward, 2 | 0.0867, 0.1603 | 0.0766, 0.1554 | 0.0741, 0.1481 | 1.132 |
| Bonanno–Reuter, 2 | 0.3177, 0.4345 | 0.2859, 0.4263 | 0.2778, 0.4074 | 1.111 |
| Hayward, 3 | 0.0796, 0.1519 | 0.0752, 0.1523 | | 1.058 |
| Bonanno–Reuter, 3 | 0.2958, 0.4136 | 0.2816, 0.4182 | | 1.050 |

Finite deformations, ℓ = 2 (frequency shift in %; axial then scalar):

| Hayward p | 0.02 | 0.1 | 0.3 | 0.5 | Bonanno–Reuter p | 0.005 | 0.05 | 0.15 | 0.2 |
|---|---|---|---|---|---|---|---|---|---|
| axial | 0.174 | 0.893 | 2.849 | 5.029 | axial | 0.160 | 1.670 | 5.590 | 7.844 |
| scalar | 0.154 | 0.788 | 2.515 | 4.456 | scalar | 0.144 | 1.501 | 5.020 | 7.077 |

Extremal values (no horizon beyond): p = 16/27 = 0.593 (Hayward; [1]'s γ ≲ 32/27) and 0.204 (Bonanno–Reuter).

```check
import numpy as np
def mass(name, p):
    if name == 'hayward':
        return (lambda r: r**3 / (r**3 + 2 * p)), (lambda r: 6 * p * r**2 / (r**3 + 2 * p)**2), (lambda r: (12*p*r*(r**3+2*p) - 36*p*r**4) / (r**3+2*p)**3)
    q = lambda r: r**3 + p * (r + 4.5)
    m = lambda r: r**3 / q(r)
    dm = lambda r: (3 * r**2 * q(r) - r**3 * (3 * r**2 + p)) / q(r)**2
    h = 1e-5
    return m, dm, (lambda r: (dm(r + h) - dm(r - h)) / (2 * h))
def qnm(name, p, w, s=2, l=2, N=48):
    m, dm, ddm = mass(name, p)
    f = lambda r: 1 - 2 * m(r) / r
    fp = lambda r: 2 * m(r) / r**2 - 2 * dm(r) / r
    rp = 2.0
    for _ in range(80): rp -= f(rp) / fp(rp)
    k = fp(rp)
    th = (2 * np.arange(N) + 1) * np.pi / (2 * N); y = np.cos(th); x = (y + 1) / 2; r = rp / x
    K = np.arange(N)[None, :]
    T = np.cos(K * th[:, None]); T1 = K * np.sin(K * th[:, None]) / np.sin(th[:, None])
    T2 = (y[:, None] * T1 - K * K * T) / (1 - y[:, None]**2); T1 = 2 * T1; T2 = 4 * T2   # d/dx
    xr = -x * x / rp; xrr = 2 * x**3 / rp**2
    F, Fp = f(r), fp(r)
    if s == 2: V = F * (l * (l + 1) / r**2 - 6 * m(r) / r**3 + 2 * dm(r) / r**2)
    elif s == 0: V = F * (l * (l + 1) / r**2 + Fp / r)
    def Mat(w):
        q = -1j * w / (k * (r - rp)) + 1j * w + (2j * w + 1j * w / k) / r
        dq = 1j * w / (k * (r - rp)**2) - (2j * w + 1j * w / k) / r**2
        e2 = F * xr * xr
        e1 = F * xrr + (2 * F * q + Fp) * xr
        e0 = F * (dq + q * q) + Fp * q + (w * w - V) / F
        return e2[:, None] * T2 + e1[:, None] * T1 + e0[:, None] * T
    for _ in range(60):
        h = 1e-6; dM = (Mat(w + h) - Mat(w - h)) / (2 * h)
        st = 1 / np.trace(np.linalg.solve(Mat(w), dM)); w = w - st
        if abs(st) < 1e-12: break
    return w

d = 1e-3
def slopes(name, s, w0, l=2):
    k0 = qnm(name, 0, w0, s=s, l=l); a = qnm(name, d, k0, s=s, l=l); b = qnm(name, -d, k0, s=s, l=l); dw = (a - b) / (2 * d)
    return k0, dw.real / k0.real, -dw.imag / k0.imag
k2, hr, hi = slopes('hayward', 2, 0.3737 - 0.089j); k0, sr, si = slopes('hayward', 0, 0.4836 - 0.0968j)
near(k2.real, 0.373669, rel=2e-5); near(k2.imag, -0.088972, rel=2e-4); near(k0.real, 0.483644, rel=2e-6)
near(hr, 0.0867, rel=2e-3); near(hi, 0.1603, rel=2e-3); near(sr, 0.0766, rel=2e-3); near(si, 0.1554, rel=2e-3)
_, br_, bi_ = slopes('br', 2, k2); _, bs_, bsi = slopes('br', 0, k0)
near(br_, 0.3177, rel=2e-3); near(bi_, 0.4345, rel=2e-3); near(bs_, 0.2859, rel=2e-3); near(bsi, 0.4263, rel=2e-3)
near(hr / sr, 1.132, rel=3e-3); near(br_ / bs_, 1.111, rel=3e-3)
near(0.07407 / hr, 0.854, rel=3e-3); near(0.27778 / br_, 0.874, rel=3e-3)        # light ring is 15% / 13% low
k3, h3, _ = slopes('hayward', 2, 0.5994 - 0.0927j, l=3); _, s3, _ = slopes('hayward', 0, 0.6754 - 0.0965j, l=3)
near(k3.real, 0.599443, rel=2e-6); near(h3 / s3, 1.058, rel=3e-3)
# against [1], Hayward gamma = 2p, by continuation in p
w = k2
for g in np.linspace(0.01, 0.1, 10): w = qnm('hayward', g / 2, w)
near(w.real, 0.375316, rel=1e-5); near(w.imag, -0.088223, rel=1e-4)
for g in np.linspace(0.2, 1.18, 15): w = qnm('hayward', g / 2, w)
near(w.real, 0.396224, rel=3e-5); near(w.imag, -0.074198, rel=1e-4)
# the two forms of the axial potential agree
m, dm, _ = mass('br', 0.1); r = np.linspace(2.0, 30, 50); f = 1 - 2 * m(r) / r; fp = 2 * m(r) / r**2 - 2 * dm(r) / r
assert np.allclose(f * (2 * f / r**2 - fp / r + 4 / r**2), f * (6 / r**2 - 6 * m(r) / r**3 + 2 * dm(r) / r**2))
# deformation for a 2% shift, linear, and the spin estimate (assumption: ratio unchanged with spin)
near(0.02 / hr, 0.231, rel=5e-3); near(0.02 / br_, 0.063, rel=5e-3); near(0.02 / sr, 0.261, rel=5e-3); near(0.02 / bs_, 0.070, rel=0.01)
near(0.2901 * hr / sr, 0.328, rel=5e-3); near(0.9622 * br_ / bs_, 1.069, rel=5e-3); near(0.02 / 1.069, 0.0187, rel=0.01)
near(16 / 27, 0.593, rel=1e-3)
```

## What it assumes
- [1]'s axial master equation: the effective matter's perturbations are assumed not to enter the axial sector. It is not derived from either approach's own equations. Polar modes are not computed; for these metrics they need not equal the axial ones.
- The Bonanno–Reuter metric is used with the same axial equation; [1] treats only Hayward. I found no published axial table for Bonanno–Reuter to compare with; Batic, Dutykh & Scardigli 2026 [2] compute its gravitational modes (abstract only read here).
- No spin. The a/M = 0.68 numbers in the Claim are an estimate that carries the a = 0 axial/scalar ratio over to spin.

## What it leaves open
- The rotating gravitational mode on these metrics, which the bar asks for. The ratio is constant in p at a = 0; whether it is constant in spin is untested.
- Polar modes and isospectrality.
- A comparison with [2]'s Bonanno–Reuter values once its tables are read.

## Sources
1. Bolokhov & Skvortsova 2025, "Gravitational quasinormal modes of the Hayward spacetime", arXiv:2508.19989v1. **Opened** (arXiv HTML): Secs. II–III (Eqs. 1–5 and the assumption paragraph), Tables 1, 2 and 5.
2. Batic, Dutykh & Scardigli 2026, arXiv:2607.10199. **Abstract opened.**
3. A companion derivation of the same axial equation, arXiv:2508.19178. **Not opened** beyond its title page; found by the same web search.

## Review notes (coordinator, on filing)
1. Filed from submission 2082 (no branch). The check block passes the project runner. In the TeX of arXiv:2508.19989 the published values the block compares with (0.373669, 0.599443, 0.601869, 0.375316 − 0.088223i, 0.396224 − 0.074198i) are all present, and both quotations are found in its Sec. 3. check_quotes reports the phrase "Not the gravitational mode" as MISSING because it quotes this problem's README, not the paper; it is in the README.
2. The constant axial/scalar ratio is shown only at a = 0; the a/M = 0.68 figures in the Claim rest on the stated assumption that it carries over to spin.
