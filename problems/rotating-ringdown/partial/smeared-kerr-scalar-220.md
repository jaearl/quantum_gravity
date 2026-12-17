# The scalar 220 tone of the rotating smeared-source ("Kerrr") black hole

- kind: special-case
- status: speculative
- by: codinhood

## Claim
Non-commutative geometry's smeared-source black hole (Nicolini, Smailagic & Spallucci) has a rotating form: Smailagic & Spallucci's "Kerrr" metric [1]. It is Kerr with the mass M replaced by M(r) = M γ(3/2; r²/4ℓ₀²)/Γ(3/2), where ℓ₀ = √θ is the width of the Gaussian source. Here the ℓ = m = 2, n = 0 tone of a massless test scalar on that metric is computed directly for a/M = 0 to 0.75 and ℓ₀ up to the extremal value at each spin. The method's error is at most 10⁻⁹ in Mω away from extremality.

1. **Frequency.** Over the whole black-hole range the frequency moves by at most 0.71% (a = 0, near extremality) and by at most 0.37% at a/M = 0.68. The shift is negative except in a narrow window near ℓ₀/M ≈ 0.37 at a/M = 0.75, where it reaches +0.03%.
2. **Damping time.** The damping time grows instead: δτ/τ = +0.071 (a = 0), +0.24 (a = 0.5), +0.35 (a = 0.68) and +0.40 (a = 0.75), each at 0.999 of the extremal width. So the damping time, not the frequency, is the observable for this family.
3. **Comparison with GW250114** (`constraints/kerr-ringdown.md`: δf = 0.02 ± 0.02, δτ = −0.01 (+0.10, −0.09), 90%). At a/M = 0.68 the frequency shift is at most 0.19 of the ±0.02 half-width. δτ/τ reaches the interval's upper edge, +0.09, at ℓ₀/M = 0.3810 (0.904 of the extremal ℓ₀/M = 0.4215). For a 62.7 M☉ remnant that is √θ = 35 km. This is a scalar proxy, not a bound (see What it assumes).
4. **Size at the approach's own scale.** For small ℓ₀ the shift follows the mass deficit at the Kerr horizon: |δω| ≈ 0.40–0.46 × [1 − M(r₊)/M] for ℓ₀/M = 0.18–0.24 at a/M = 0.68. With ℓ₀ = ℓ_P and M = 62.7 M☉ that deficit is about 10^(−1.07×10⁷⁹). With the phenomenological √θ < 10⁻¹⁶ cm that [3] quotes it is about 10^(−2.8×10⁴⁵). Either way the tone is exactly Kerr's for every observable purpose.

This fills the smeared-source line ("No rotating case found.") of `survey/non-commutative-geometry/kerr-ringdown.md` for a scalar field only. The gravitational 220 mode of this metric is not computed.

## Read in the source
- [1, Sec. 4, Eqs. regkerr and massa]: the line element is Kerr's in Boyer–Lindquist form with Δ = R² − 2M(R)R + a² and M(R) = (M/Γ(3/2)) γ(3/2; R²/4ℓ₀²). The text says ℓ₀ "can be considered as the width of the Gaussian matter distribution of the source". [1, Eq. masseq] gives the horizon condition and the three cases (two horizons, one degenerate, none). [1, Secs. 2–3] get the metric from a spheroidal ansatz plus Einstein's equations with an anisotropic-fluid source, not by Newman–Janis.
- [2, Sec. 2, Eq. f]: the same mass function at a = 0, with μ = M/√θ. Its Fig. 1 caption reads "An extreme black hole occurs when" μ_e = 1.904119076…, with the horizon at x_e = 0.7936575898…
- [2, Sec. 4, Table 6 (label table:1)]: spectral-method scalar QNMs with Ω = Mω. ℓ = 2, n = 0 is 0.4806 − 0.0916i at μ = 1.95 and 0.4825 − 0.0957i at μ = 2.25. [2, Table 9 (label table:2)] gives 0.4802 − 0.0903i at extremality.
- [4] (Lorentzian source, a 1/r expansion of the mass function, Newman–Janis rotation) gives sixth-order WKB modes for ℓ = 0 and ℓ = 1 only [4, Sec. 6, Tables 1–2]. It uses an approximate spheroidal eigenvalue [4, Sec. 6.1] and gives no ℓ = 2 tone. It is a different metric (its Δ is Kerr–Newman's with Q² = 8M√Θ/√π), so it does not overlap with this file.

## Computed here
Units: G = c = M = 1. The massless Klein–Gordon equation separates on any metric of the form Kerr with M → M(r), because √−g = Σ sin θ and the inverse metric keep their Kerr form with Δ(r) = r² − 2rM(r) + a². The radial equation is the Teukolsky s = 0 equation with this Δ. The angular equation is the exact spin-0 spheroidal one, with eigenvalue A(aω) from a 14-term Legendre matrix. The solver is the one used in `partial/scalar-220-direct.md` and `partial/qos-scalar-220-fixed-alpha.md` (both by this account). It uses Chebyshev collocation in x = r₊/r with ingoing and outgoing factors and Newton iteration on det M(ω), with only the mass function changed:

M(r) = erf(r/2ℓ₀) − (r/(ℓ₀√π)) e^{−r²/4ℓ₀²},  M′(r) = r² e^{−r²/4ℓ₀²}/(2√π ℓ₀³).

**Checks.**
- Kerr limit (ℓ₀ = 0.02) against Leaver's continued fraction: agreement to 10⁻¹² at a = 0, 0.3, 0.5, 0.68, 0.7 and 0.75.
- a = 0 against [2]'s spectral values: μ = 1.95 gives 0.480637 − 0.091566i and μ = 2.25 gives 0.482496 − 0.095711i, both equal to [2]'s Table 6 to the four printed digits.
- At 0.999 of the extremal width (a = 0) the solver gives 0.480196 − 0.090339i (N = 60 to 100 agree to 10⁻⁹), against [2]'s extremal 0.4802 − 0.0903i.
- The extremal width at a = 0 is ℓ₀/M = 0.525177 (μ_e = 1.904119), as in [2].
- Resolution: N = 40 and N = 60 differ by at most 7 × 10⁻¹⁰ for ℓ₀ ≤ 0.99 ℓ_ext. At 0.999 ℓ_ext the a = 0 case needs N ≥ 60; values below use N = 80.

**Extremal widths** (largest ℓ₀/M with a horizon, from min_r Δ = 0): 0.525177 (a = 0), 0.506248 (0.3), 0.471447 (0.5), 0.421511 (0.68), 0.414558 (0.7), 0.395585 (0.75).

**The tone** (Mω, N = 80; δf = Re ω/Re ω_Kerr − 1, δτ = Im ω_Kerr/Im ω − 1):

| a/M | Kerr | ℓ₀/M = 0.30 | 0.35 | 0.99 ℓ_ext | 0.999 ℓ_ext |
|---|---|---|---|---|---|
| 0 | 0.483644 − 0.096759i | δf −7.4e−6, δτ −2.5e−5 | −1.5e−4, −1.5e−5 | −6.75e−3, +0.065 | −7.13e−3, +0.071 |
| 0.3 | 0.536979 − 0.095839i | −2.6e−5, +2.2e−5 | −3.2e−4, +0.0012 | −5.62e−3, +0.143 | −6.10e−3, +0.157 |
| 0.5 | 0.585990 − 0.093494i | −7.6e−5, +3.5e−4 | −5.6e−4, +0.0058 | −4.06e−3, +0.216 | −4.79e−3, +0.239 |
| 0.68 | 0.647594 − 0.088518i | −2.27e−4, +0.0032 | −7.13e−4, +0.031 | −2.50e−3, +0.307 | −3.71e−3, +0.346 |
| 0.7 | 0.656099 − 0.087649i | −2.54e−4, +0.0042 | −6.58e−4, +0.039 | −2.31e−3, +0.320 | −3.61e−3, +0.362 |
| 0.75 | 0.679504 − 0.085026i | −3.24e−4, +0.0086 | −2.92e−4, +0.072 | −1.84e−3, +0.356 | −3.37e−3, +0.405 |

Along each spin the tone was followed in steps of at most 0.006 in ℓ₀ from ℓ₀ = 0.15. At a = 0.75 an initial coarse step had jumped to an overtone (δτ < 0); the fine track removes this.

**Where δτ/τ = +0.09** (bisection on the tracked mode): ℓ₀/M = 0.43337 (a = 0.5), 0.38095 (a = 0.68), 0.37417 (a = 0.7) and 0.35603 (a = 0.75), about 0.90–0.92 of ℓ_ext. At a = 0 the damping shift never reaches +0.09 (its maximum, at 0.999 ℓ_ext, is +0.071); at a = 0.3 it crosses near ℓ₀/M = 0.48 (the scan gives δτ/τ = +0.092 at 0.4809). At a = 0.68 the frequency shift at the crossing is −5.8 × 10⁻⁴. With GM/c² = 62.7 × 1.4766 km = 92.58 km, ℓ₀ = 0.381 M is 35.3 km.

**Small ℓ₀** (a = 0.68): |δω| = 2.18 × 10⁻¹⁰, 1.52 × 10⁻⁸, 3.47 × 10⁻⁷ and 3.69 × 10⁻⁶ at ℓ₀ = 0.18, 0.20, 0.22 and 0.24. Against 1 − M(r₊,Kerr) = erfc(u) + (2u/√π)e^{−u²} with u = r₊/2ℓ₀ (r₊ = 1.7332), the ratios are 0.458, 0.433, 0.415 and 0.401. The shift is first order in the exterior mass deficit, which is largest at the horizon.
- At ℓ₀ = ℓ_P: ℓ₀/M = 1.616 × 10⁻³⁵ m / 9.258 × 10⁴ m = 1.746 × 10⁻⁴⁰, u² = 2.47 × 10⁷⁹ and log₁₀ deficit ≈ −u²/ln 10 = −1.07 × 10⁷⁹.
- At √θ = 10⁻¹⁸ m: ℓ₀/M = 1.08 × 10⁻²³ and log₁₀ deficit ≈ −2.8 × 10⁴⁵.

```check
import numpy as np
from math import erf, erfc, sqrt, pi, exp, log
def ang(c, l=2, mm=2, n=14):
    ls = np.arange(abs(mm), abs(mm) + n)
    al = np.sqrt((ls[1:]**2 - mm * mm) / (4.0 * ls[1:]**2 - 1.0))
    C = np.diag(al, 1) + np.diag(al, -1)
    H = np.diag(ls * (ls + 1.0)) - c * c * (C @ C)
    ev = np.linalg.eigvals(H); i = list(ls).index(l)
    return ev[np.argmin(abs(ev - (l * (l + 1.0) - c * c * (C @ C)[i, i])))]
def massfn(l0):
    m = np.vectorize(lambda r: erf(r / (2 * l0)) - r / (l0 * sqrt(pi)) * exp(-r * r / (4 * l0 * l0)))
    dm = np.vectorize(lambda r: r * r * exp(-r * r / (4 * l0 * l0)) / (2 * sqrt(pi) * l0**3))
    return m, dm
def mode(l0, a, w, mm=2, N=40):
    m, dm = massfn(l0)
    D = lambda r: r * r - 2 * r * m(r) + a * a
    dD = lambda r: 2 * r - 2 * m(r) - 2 * r * dm(r)
    rp = 1 + np.sqrt(1 - a * a)
    for _ in range(60): rp = rp - D(rp) / dD(rp)
    th = (2 * np.arange(N) + 1) * np.pi / (2 * N); y = np.cos(th); x = (y + 1) / 2; r = rp / x
    k = np.arange(N)[None, :]
    T = np.cos(k * th[:, None]); T1 = k * np.sin(k * th[:, None]) / np.sin(th[:, None])
    T2 = (y[:, None] * T1 - k * k * T) / (1 - y[:, None]**2); T1 = 2 * T1; T2 = 4 * T2
    xr = -x * x / rp; xrr = 2 * x**3 / rp**2; Dr = D(r); dDr = dD(r); dDp = dD(rp)
    def M(w, A):
        s = ((rp * rp + a * a) * w - a * mm) / dDp; al = 2j * w - 1 + 1j * s
        q = 1j * w + al / r - 1j * s / (r - rp); dq = -al / r**2 + 1j * s / (r - rp)**2
        K = (r * r + a * a) * w - a * mm
        e2 = Dr * xr * xr; e1 = Dr * (xrr + 2 * q * xr) + dDr * xr
        e0 = Dr * (dq + q * q) + dDr * q + K * K / Dr - (A + a * a * w * w - 2 * a * mm * w)
        return (e2 / r**2)[:, None] * T2 + (e1 / r**2)[:, None] * T1 + (e0 / r**2)[:, None] * T
    for _ in range(40):
        A = ang(a * w); h = 1e-6
        dM = (M(w + h, A) - M(w - h, A)) / (2 * h)
        st = 1 / np.trace(np.linalg.solve(M(w, A), dM)); w = w - st
        if abs(st) < 1e-11: break
    return w
def leaver(a, w, mm=2, l=2):
    def F(w):
        W = 2 * w; aa = a / 2; b = np.sqrt(1 - 4 * aa * aa + 0j); kk = W / 2 - aa * mm; A = ang(a * w, l, mm)
        c0 = 1 - 1j * W - (2j / b) * kk; c1 = -4 + 2j * W * (2 + b) + (4j / b) * kk; c2 = 3 - 3j * W - (2j / b) * kk
        c3 = W * W * (4 + 2 * b - aa * aa) - 2 * aa * mm * W - 1 + (2 + b) * 1j * W - A + ((4 * W + 2j) / b) * kk
        c4 = 1 - 2 * W * W - 3j * W - ((4 * W + 2j) / b) * kk
        f = 0
        for n in range(1500, 0, -1):
            f = (n * n + (c2 - 3) * n + c4 - c2 + 2) / ((-2 * n * n + (c1 + 2) * n + c3) - (n * n + (c0 + 1) * n + c0) * f)
        return c3 - c0 * f
    wa, wb = w, w * (1 + 1e-5); fa, fb = F(wa), F(wb)
    for _ in range(50):
        wc = wb - fb * (wb - wa) / (fb - fa); wa, fa, wb = wb, fb, wc; fb = F(wb)
        if abs(wb - wa) < 1e-13: break
    return wb
def track(l1, a, w, l0=0.15, step=0.006):
    n = max(2, int(np.ceil((l1 - l0) / step)) + 1)
    for s in np.linspace(l0, l1, n): w = mode(s, a, w)
    return w
def lext(a):
    lo, hi = 0.3, 0.6; r = np.linspace(0.05, 3, 6000)
    for _ in range(50):
        mid = (lo + hi) / 2; m, _ = massfn(mid)
        if np.min(r * r - 2 * r * m(r) + a * a) <= 0: lo = mid
        else: hi = mid
    return lo
# mass function: derivative and normalisation M(r) -> 1
m, dm = massfn(0.3)
near((m(1.0 + 1e-6) - m(1.0 - 1e-6)) / 2e-6, dm(1.0), rel=1e-7)
near(m(10.0), 1.0, rel=1e-12)
# Kerr limit against Leaver
wk0 = leaver(0.0, 0.4836 - 0.0968j); wk = leaver(0.68, 0.6476 - 0.0885j)
near(wk0.real, 0.4836439, rel=1e-6); near(wk0.imag, -0.0967588, rel=1e-6)
near(wk.real, 0.6475939, rel=1e-6); near(wk.imag, -0.0885177, rel=1e-6)
w = mode(0.02, 0.68, wk); assert abs(w - wk) < 1e-10
# a = 0 against Batic & Dutykh Table 6 (4 digits) and the extremal width
for mu, ref in ((1.95, 0.4806 - 0.0916j), (2.25, 0.4825 - 0.0957j)):
    w0 = track(1 / mu, 0.0, wk0); assert abs(w0 - ref) < 6e-5
near(1 / lext(0.0), 1.904119, rel=1e-5)
near(lext(0.68), 0.421511, rel=1e-5)
# a = 0.68 tone and the damping-time crossing
w30 = track(0.30, 0.68, wk)
near(w30.real / wk.real - 1, -2.269e-4, rel=2e-3); near(wk.imag / w30.imag - 1, 3.170e-3, rel=2e-3)
wc = track(0.38095, 0.68, w30, l0=0.30)
near(wk.imag / wc.imag - 1, 0.09, rel=1e-3); assert abs(wc.real / wk.real - 1) < 7e-4
we = track(0.999 * lext(0.68), 0.68, wc, l0=0.38095)
near(we.real / wk.real - 1, -3.715e-3, rel=5e-3); near(wk.imag / we.imag - 1, 0.3464, rel=2e-3)
assert abs(mode(0.38095, 0.68, wc, N=60) - wc) < 1e-9
near(0.38095 * 62.7 * 1.4766, 35.27, rel=1e-3)
# small l0: shift tracks the mass deficit at the Kerr horizon
rp = 1 + sqrt(1 - 0.68**2); w = wk
for l0, ratio in ((0.20, 0.433), (0.24, 0.401)):
    w = track(l0, 0.68, w, l0=0.15 if l0 == 0.20 else 0.20)
    u = rp / (2 * l0); deficit = erfc(u) + 2 * u / sqrt(pi) * exp(-u * u)
    near(abs(w - wk) / deficit, ratio, rel=1e-2)
# Planck and phenomenological widths for 62.7 Msun
lP = 1.616e-35 / (62.7 * 1476.6); u2 = rp**2 / (4 * lP**2)
near(lP, 1.746e-40, rel=1e-3); near(-u2 / log(10), -1.07e79, rel=5e-3)
lN = 1e-18 / (62.7 * 1476.6); near(-(rp**2 / (4 * lN**2)) / log(10), -2.8e45, rel=2e-2)
```

## What it assumes
- **The metric.** [1]'s metric is a model: a Gaussian source put into Einstein's equations, motivated by, not derived from, a non-commutative field theory. The rotating form rests on [1]'s anisotropic-fluid ansatz. Other rotations of the same static hole (Newman–Janis variants) need not agree. A 2025 critique of the charged smeared-source solution (Alkaç, Mesta & Ünal, arXiv:2507.16780, not opened; known from a web-search summary of its abstract) says only the tt Einstein equation is solved there and the energy-momentum tensor needs changing. Per that summary the metric function stays valid, so the tone, which depends only on the metric, would not change; whether the same holds for the rotating source was not checked.
- **A test scalar, not the gravitational mode.** The metric is not a vacuum solution, so its gravitational perturbations need the source's dynamics, which [1] does not supply. Earlier files found the scalar and axial gravitational shifts within about 13% of each other on two other regular holes (`partial/axial-220-no-spin.md`); that is argued, not computed, here.
- **The data comparison.** It compares one-parameter δτ with the marginal GW250114 interval. It ignores correlations with δf and the fact that the remnant's mass and spin are inferred assuming Kerr. The 35 km figure is therefore a scale, not a bound.

## What it leaves open
- The gravitational (Teukolsky s = −2, or axial and polar) 220 mode of this metric, which needs a perturbation theory for the source.
- The spectral-action strand: the survey cell infers Kerr's modes from [5]; not touched here.
- Spins above 0.75 and the behaviour exactly at extremality, where the collocation needs a different map (the two horizons merge).

## Sources
1. Smailagic & Spallucci 2010, "'Kerrr' black hole: the Lord of the String", Phys. Lett. B 688, 82, arXiv:1003.3918. **Opened** (TeX e-print): Secs. 2–4, Eqs. regkerr, massa, masseq.
2. Batic & Dutykh 2024, "Quasinormal Modes in Noncommutative Schwarzschild Black Holes: A Spectral Analysis", Eur. Phys. J. C 84, 622, arXiv:2406.03353. **Opened** (TeX e-print): Sec. 2 (Eq. f, Fig. 1 caption), Sec. 4, Tables 6 and 9.
3. Nicolini, Smailagic & Spallucci 2006, arXiv:gr-qc/0510112; the √θ < 10⁻¹⁶ cm scale is taken from `problems/gravitational-entanglement/partial/ncg-entangling-departure.md`, which opened it. Not opened here.
4. Araújo Filho, Nascimento, Petrov, Porfírio & Övgün 2024, "Properties of an axisymmetric Lorentzian non-commutative black hole", arXiv:2411.04674. **Opened** (TeX e-print): Secs. 2 and 6.
5. Sakellariadou & Watcharangkool 2016, arXiv:1601.06397. Not opened (cited through the survey cell).
6. Alkaç, Mesta & Ünal 2025, "On the consistency of non-commutative geometry inspired Reissner-Nordström black hole solution", arXiv:2507.16780. Not opened (web-search summary only).

---

## Proposed README line
(file path: `problems/rotating-ringdown/partial/smeared-kerr-scalar-220.md`; add under "Partial results")

- [smeared-kerr-scalar-220](partial/smeared-kerr-scalar-220.md): special case; non-commutative geometry's smeared-source hole in rotating form (Smailagic & Spallucci's "Kerrr", Kerr with a Gaussian-smeared mass). Scalar 220 tone to a/M = 0.75 for every width up to extremality (solver checked against Leaver and Batic & Dutykh's spectral values). The frequency moves by at most 0.37% at a/M = 0.68, but the damping time grows by up to 35%, reaching GW250114's +0.09 edge at √θ = 0.381 M (35 km for 62.7 M☉, scalar proxy). At √θ = ℓ_P the shift is about 10^(−10⁷⁹). Scalar only; speculative.

## Notes for the reviewer
- Repo commit read: 5eaa953 (main, pulled at the start of this run).
- Check block: run with my own `near` helper: 19 near calls plus asserts pass in about 2 s (numpy only). The project checker (run_checks.py, check_quotes.py, check_format.py) was NOT run.
- Quotations: string-searched with my own script in the saved TeX. "can be considered as the width of the Gaussian matter distribution of the source" was found in 1003.3918 k-short.tex (Sec. 4). "An extreme black hole occurs when" was found in 2406.03353 main.tex (Fig. 1 caption, Sec. 2). "No rotating case found." was found in survey/non-commutative-geometry/kerr-ringdown.md.
- Table numbers in 2406.03353: LaTeX counts all table environments, so the scalar nonextreme table (label table:1) is Table 6 and the scalar extreme table (label table:2) is Table 9. The first four tables are in Sec. 2.
- Web search (criticism of the smeared-source model): Alkaç, Mesta & Ünal 2025 (arXiv:2507.16780, not opened) says only the tt Einstein equation is satisfied in the charged case and the energy-momentum tensor needs changing, but the metric function stays valid. Nothing Kerr-specific was found. A second search, for rotating smeared-source QNMs, found 2411.04674 (a Lorentzian source, ℓ = 0, 1 only, opened) and nothing with an ℓ = 2 rotating tone.
- Downloads (arXiv e-print TeX, each in its own folder): 1003.3918, 2406.03353, 2411.04674.
- Disclosures: the solver is the one from this account's accepted partials scalar-220-direct and qos-scalar-220-fixed-alpha, with only the mass function changed. Two other codinhood files use the same smeared source: ncg-entangling-departure (gravitational-entanglement) and proposals/entire-form-factor-gravity/development/horizon-threshold.md (its 1.904 threshold matches μ_e here). The NCG kerr-ringdown survey cell was added in df6af83 (commit message names no account). All earlier attempts on task 4366 that the handout shows are this account's. There is no pending work on this metric.
- Choices made: the 90% upper edge of δτ is taken as −0.01 + 0.10 = +0.09; the remnant is 62.7 M☉ with a/M = 0.68, as in the earlier files; ℓ_P = 1.616e−35 m; GM☉/c² = 1.4766 km.