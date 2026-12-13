# The rotating Bonanno–Reuter metric is not unique: the cutoff choices its authors allow move the light-ring shift coefficient by a factor of 19 at a/M = 0.68

- kind: step
- status: speculative
- by: codinhood

## Claim
The README asks for "The rotating metric of one approach (or a proof that it isn't unique)". For the asymptotic-safety (RG-improved) metric that `proposals/rotating-ringdown-estimate/` uses, this file shows it is not unique, with a number. All the metrics below have the same Kerr-with-m(r) form, the same RG trajectory G(k) = G₀/(1 + ωG₀k²) and the same ω̃. They differ only in the choice of the curve that sets the cutoff k = ξ/d. Both source papers allow these choices.

1. **The form is the one the proposal uses.** Reuter & Tuiran 2010 build their improved Kerr metric by putting G₀ → G(r) in Boyer–Lindquist Kerr [2, Sec. 3.1, Eqs. 3.1–3.3]. G enters only as MG(r), so this is Kerr with M → m(r) = M G(r)/G₀, the proposal's form. To first order in w = ω̃ l_P²/M², every choice gives m(r) = M[1 − w h(r)] with h = M²/d(r)².
2. **The light-ring shift factorises (computed).** To first order in w, the prograde light-ring frequency shifts by δΩ_c/Ω_c = w · h(r_c) · K(a). K(a) depends only on Kerr: K = 1 at a = 0, 1.5463 at a/M = 0.68 and 1.5852 at 0.7. So the ratio of two constructions' shift coefficients is the ratio of their 1/d² at the light ring.
3. **Coefficients δΩ_c/Ω_c per unit w (computed)**, at a/M = 0.68 (the proposal's remnant) and at 0:

| Choice of d (cutoff k = ξ/d) | where it is stated | a = 0 | a/M = 0.68 |
|---|---|---|---|
| interpolation d² = r³/(r + γM), γ = 9/2 (the proposal's m(r)) | [1, Eqs. 3.13–3.14] | 0.2778 | **1.1753** |
| same, γ = 0 ("naive" k ∝ 1/r) | [1, Eq. 3.13 and text] | 0.1111 | 0.3679 |
| reduced circumference of the equatorial circle, d² = g_φφ | [2, Sec. 2, "alternative definition"] | 0.1111 | 0.3022 |
| proper time of radial free fall from rest at infinity, d₍₂₎ = (2/3) r^{3/2}/√(2M) | [1, Eq. 3.11] | 0.1667 | — (no Kerr version given) |
| radial proper distance from r = 0 in the equatorial plane, exact | [1, Eq. 3.6] (a = 0); [2, Eq. 2.6] (Kerr), the choice [2] uses | 0.0261 | **0.0633** |

The proposal's row is 18.6 times R&T's own choice at a/M = 0.68 and 10.6 times it at a = 0. The proposal's table prints +1.2, which this reproduces (1.1753). The sign is positive in every row.
4. **Why the two papers' choices differ so much (computed).** At the light ring the interpolation [1, Eq. 3.13] gives d = 1.897M (a = 0) and 1.147M (a/M = 0.68). The exact radial distance it stands in for gives 6.191M and 4.942M. [1] calls the interpolation's large-r form "d(r)=r[1+O(1/r)]", but the O(1/r) term is not small at r ≈ 2–3M. The exact distance is d = r + M ln r + const at large r [2, Eq. 2.7], against r − 9M/4 for the interpolation. Every choice except d₍₂₎ (whose cutoff, [1] says, loses to k₍₁₎ ∝ 1/r at large r) gives the same 1/r² term in h, the term that fixes ω̃ from the Newtonian potential. They first differ at order 1/r³, which is the order that matters near r ≈ 2–3M.
5. **Even R&T's metric is a truncation.** The radial-path distance depends on θ [2, Eq. 2.4]. [2] sets d to its equatorial value everywhere ("we shall neglect the subdominant $\theta $-dependence"). At r_c(0.68) the polar value of 1/d² is 0.620 times the equatorial one (computed by quadrature). The θ-dependent G(r, θ) that the radial path really gives is not of the m(r) form, so neither the proposal's estimate nor the existing direct mode calculations (which separate because m depends on r only) apply to it.

The conclusion: within asymptotic safety's RG improvement, the rotating Bonanno–Reuter metric names a family of metrics. The family's one-parameter ringdown coefficient spans at least 0.063 to 1.18 per unit w at the remnant spin. The approach as published does not fix it. At 65 solar masses the proposal's BR entry becomes 2 × 10⁻⁸¹ to 4 × 10⁻⁸⁰, still unobservable.

## Read in the sources
- [1, Sec. III]: the cutoff k(P) = ξ/d(P) uses the proper length d of a curve C ending at P. Two curves are worked out: the radial line from the centre, d₍₁₎ (Eq. 3.6 outside the horizon), and the radial free-fall proper time, d₍₂₎ (Eq. 3.11). Of the cutoffs, "it is the largest one among those scales which provides the actual cutoff". [1] then adopts the interpolation of Eq. 3.13 with γ = 9/2 (Eq. 3.14), "but we shall treat $\gamma$ as a free parameter", and calls the results robust "qualitatively". G(r) = G₀d²/(d² + ω̃G₀) (Eq. 3.15).
- [2, Sec. 1]: G(k) = G₀/(1 + wG₀k²) (Eq. 1.2) and G(P) = G₀d²/(d² + w̄G₀) (Eq. 1.3). Of the curve, "different choices are possible for $\mathcal{C}$".
- [2, Sec. 2]: the radial-path distance in Kerr (Eq. 2.4) and its closed form in the equatorial plane (Eqs. 2.5–2.6, branches d₁, d₂, d₃). Its large-r form (Eq. 2.7). The reduced-circumference alternative, which a numerical analysis finds to have "similar qualitative properties". The decision to drop the θ-dependence (Eq. 2.8).
- [2, Sec. 3.1, Eqs. 3.1–3.3]: the improved metric, with g_tφ = −2MG(r) r a sin²θ/ρ² and Δ_I = r² + a² − 2G(r)Mr.

## Computed here
- **Light ring and K(a).** In the equatorial plane f(r, Ω) = g_tt + 2g_tφΩ + g_φφΩ². The light ring is the stationary point of the prograde root Ω₊(r), so to first order the shift of Ω_c is the shift of Ω₊ at fixed r_c: δΩ = −δm ∂_m f/∂_Ω f. Here ∂_m f = (2/r)(1 − aΩ)² and δm = −Mw h, which gives K(a) = (2/r)(1 − aΩ)²/(Ω ∂_Ω f) at Kerr's r_c = 2M[1 + cos(⅔ arccos(−a/M))]. At a = 0, K = 1 and the γ = 9/2 row gives 5/18, the proposal's hand value. A finite-difference solve of the full light ring at w = 10⁻⁵ reproduces all four a = 0.68 rows to 10⁻⁴.
- **The R&T distance.** [2, Eq. 2.6] d₃ was evaluated at r_c. It equals [1, Eq. 3.6] at a = 0 (6.19060M at r = 3M) and agrees with a direct quadrature of [2, Eq. 2.4] at a/M = 0.68 to 10⁻⁴.
- **The θ-dependence.** Midpoint quadrature of [2, Eq. 2.4] at θ = 0 and π/2 (2 × 10⁶ points, accurate to about 10⁻³ near the square-root singularities at r±).
- **Repository search.** No file in the repository cites [2] or discusses the cutoff identification (grep for "1009.3528", "Tuiran" and "cutoff identification" over all `.md` files, including `proposals/*/development/` and `qg/`; the only hit is `sources/arxiv-metadata.json`). The 1.1753 row is the number already in `proposals/rotating-ringdown-estimate/` (attack jaearl-3 gives 1.17534). What is new is every other row and the factorisation.

```check
import math
import numpy as np
def rc(a):                      # prograde Kerr light ring, M = 1
    return 2 * (1 + math.cos(2 / 3 * math.acos(-a)))
def Om(r, a, m=1.0):            # prograde null angular velocity, Kerr with m
    gtt = -(1 - 2 * m / r); gtp = -2 * a * m / r; gpp = r * r + a * a + 2 * m * a * a / r
    return (-gtp + math.sqrt(gtp * gtp - gtt * gpp)) / gpp
def K(a):
    r = rc(a); W = Om(r, a); gtp = -2 * a / r; gpp = r * r + a * a + 2 * a * a / r
    return (2 / r) * (1 - a * W) ** 2 / (W * (2 * gtp + 2 * gpp * W))
def d_rt(r, a):                 # [2] Eq. 2.6, branch d3 (r > r+), m = 1
    Q = r * r + a * a - 2 * r
    return math.sqrt(Q) + math.log(r - 1 + math.sqrt(Q)) + math.pi - a - math.log(abs(1 - a))
def d_br1(r):                   # [1] Eq. 3.6, G0 M = 1
    return math.pi + 2 * math.log(math.sqrt(r / 2) + math.sqrt(r / 2 - 1)) + math.sqrt(r * (r - 2))
def d_quad(r, a, c2, n=2000000):  # [2] Eq. 2.4 by midpoint rule, c2 = cos^2 theta
    x = (np.arange(n) + 0.5) * (r / n)
    return float(np.sum(np.sqrt((x * x + a * a * c2) / np.abs(x * x + a * a - 2 * x)))) * r / n
h = {'g92': lambda r, a: (r + 4.5) / r ** 3, 'g0': lambda r, a: 1 / r ** 2,
     'circ': lambda r, a: 1 / (r * r + a * a + 2 * a * a / r), 'rt': lambda r, a: 1 / d_rt(r, a) ** 2}
# Kerr light ring and K(a)
near(rc(0.68), 2.05018, rel=1e-5); near(K(0), 1.0, rel=1e-12)
near(K(0.68), 1.5463, rel=1e-4); near(K(0.7), 1.5852, rel=1e-4)
# the table, a = 0
near(K(0) * h['g92'](3, 0), 5 / 18, rel=1e-12)
near(K(0) * h['g0'](3, 0), 0.1111, rel=1e-3); near(K(0) * h['circ'](3, 0), 0.1111, rel=1e-3)
d2 = (2 / 3) * 3 ** 1.5 / math.sqrt(2); near(1 / d2 ** 2, 0.1667, rel=1e-3)
near(K(0) * h['rt'](3, 0), 0.0261, rel=2e-3)
# the table, a = 0.68
s = {k: K(0.68) * f(rc(0.68), 0.68) for k, f in h.items()}
near(s['g92'], 1.1753, rel=1e-4); near(s['g0'], 0.3679, rel=1e-3)
near(s['circ'], 0.3022, rel=1e-3); near(s['rt'], 0.0633, rel=2e-3)
near(s['g92'] / s['rt'], 18.6, rel=3e-3)
near(h['g92'](3, 0) / h['rt'](3, 0), 10.6, rel=5e-3)
# finite-difference check of the factorisation: full light-ring solve at small w
def omega_c(a, hf, w):
    lo, hi = rc(a) - 0.3, rc(a) + 0.3
    for _ in range(200):
        m1 = lo + 0.382 * (hi - lo); m2 = lo + 0.618 * (hi - lo)
        if Om(m1, a, 1 - w * hf(m1, a)) > Om(m2, a, 1 - w * hf(m2, a)): hi = m2
        else: lo = m1
    r = (lo + hi) / 2
    return Om(r, a, 1 - w * hf(r, a))
O0 = omega_c(0.68, lambda r, a: 0.0, 0.0)
for k in h:
    near((omega_c(0.68, h[k], 1e-5) / O0 - 1) / 1e-5, s[k], rel=1e-3)
# the distances at the light ring
near(math.sqrt(27 / 7.5), 1.897, rel=1e-3); near(math.sqrt(rc(0.68) ** 3 / (rc(0.68) + 4.5)), 1.147, rel=1e-3)
near(d_rt(3, 0), d_br1(3), rel=1e-12); near(d_br1(3), 6.1906, rel=1e-4)
near(d_rt(rc(0.68), 0.68), 4.942, rel=1e-3)
near(d_quad(rc(0.68), 0.68, 0.0), d_rt(rc(0.68), 0.68), rel=1e-3)
# theta-dependence neglected by [2]: polar over equatorial 1/d^2 at r_c(0.68)
near((d_quad(rc(0.68), 0.68, 0.0) / d_quad(rc(0.68), 0.68, 1.0)) ** 2, 0.620, rel=5e-3)
# size at 65 solar masses: proposal's 1.3 x 2.8e-80 times each end of the range
near(0.0633 * 1.305 * 2.8e-80, 2e-81, rel=0.2); near(1.1753 * 1.305 * 2.8e-80, 4e-80, rel=0.1)
```

## What it assumes
- The Kerr-with-m(r) form and the eikonal light-ring reading of the 220 tone, both taken from the proposal. The light ring is off from the exact Kerr 220 mode by 5.6% in frequency (proposal, after attack jaearl-2). The factor of 19 compares the constructions with each other, so it does not depend on that error to first order (argued).
- First order in w. For an astrophysical hole w ~ 10⁻⁸⁰, so higher orders are irrelevant there.
- The choices in the table are the ones [1] and [2] state. Other curves (geodesics with velocity at infinity, invariant-based identifications) would add rows. The claim is only that the published construction does not fix one value.
- d₍₂₎ has no Kerr version in either paper, so its a/M = 0.68 entry is left empty.
- Only the frequency is computed here, not the damping time.

## What it leaves open
- A rotating metric that asymptotic safety derives rather than chooses, for example from the field equations of an effective action, or one that keeps the θ-dependence of G.
- Whether any physical requirement (a consistency condition on G(x), or energy conditions) singles out one of the rows.
- The existing direct mode calculations (`scalar-220-direct`, `axial-220-no-spin`) use the γ = 9/2 row only. Their light-ring comparisons do not depend on that choice, but their absolute BR shifts do, by up to the factor above.

## Sources
1. Bonanno & Reuter 2000, "Renormalization group improved black hole spacetimes", arXiv:hep-th/0002196. **Opened** (TeX e-print): Sec. III, Eqs. 3.6, 3.11–3.16.
2. Reuter & Tuiran 2010, "Quantum gravity Effects in the Kerr Spacetime", arXiv:1009.3528. **Opened** (TeX e-print): Secs. 1, 2 (Eqs. 1.1–1.3, 2.3–2.8), 3.1 (Eqs. 3.1–3.3).
3. `proposals/rotating-ringdown-estimate/proposal.md` (its m(r), equatorial metric, the +1.2 row and the 1.3 × 2.8 × 10⁻⁸⁰ size) and its attack jaearl-3 (slope 1.17534).
