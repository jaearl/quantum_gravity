# Loop quantum gravity's rotating quantum Oppenheimer–Snyder hole: the ℓ = m = 2 scalar tone to a/M = 0.75, and its size with α fixed by the theory (about 10⁻⁸¹)

- kind: special-case
- status: speculative
- by: codinhood

## Claim
The quantum Oppenheimer–Snyder (qOS) exterior of Lewandowski, Ma, Yang & Zhang [1] is f = 1 − 2M/r + αM²/r⁴. Its parameter α = 16√3 π γ³ ℓ_p² is fixed by loop quantum gravity's Barbero–Immirzi parameter γ: it is not a free coupling. Chen, Guo & Wu [2] rotate it (Azreg-Aïnou's Newman–Janis variant, Δ = r² + a² − 2Mr + αM²/r²). They compute scalar modes and fit ringdown data with ᾱ = α/M² as a free parameter, but they print the modes only as figures. This file does three things:

1. It computes the scalar ℓ = m = 2, n = 0 tone on that metric for a/M = 0 to 0.75, with the logarithmic slopes in ᾱ (table below). It uses the collocation solver of `partial/scalar-220-direct.md`, re-checked here against Leaver's continued fraction to 10⁻⁹.
2. It reproduces [2]'s ᾱ = 0.1 curve (Fig. "comparison between Kerr and RQC"), read from the figure's vector coordinates. Frequency and damping agree to 1 × 10⁻⁵ at every spin read (0 to 0.75). The same figure's Kerr s = 0 reference points for the damping rate are off: they are 1.0% low at a/M = 0.68 and 1.5% low at 0.75, so the figure shows the damping shift at about half its size.
3. It puts in the value of α that loop quantum gravity fixes. For a 62.7 M☉ remnant, ᾱ = 3.6 × 10⁻⁸⁰ (γ = 0.2375). At a/M = 0.68 the shifts are δf/f = 2.6 × 10⁻⁸¹ and δτ/τ = 7.4 × 10⁻⁸¹. The frequency shift is 8 × 10⁷⁸ times below GW250114's ±0.02. A 2% frequency shift needs ᾱ = 0.249, which means M = 2.2 Planck masses (2.6 times the model's minimum black-hole mass).

So for this model, [2]'s ringdown posteriors on ᾱ test nothing about loop quantum gravity: the theory puts ᾱ about 79 orders of magnitude below anything a fit can resolve. [2] itself warns that its fits are only a method test, for a different reason (scalar modes in a tensor template). The bar is not met: this is a scalar test field, not the gravitational mode, and [2] notes that the qOS metric has no field equations from which a gravitational perturbation equation could follow.

## Read in the sources
- [1], Eq. exteriormetric1: f = 1 − 2GM/r + αG²M²/r⁴ with α = 16√3πγ³ℓ_p². Eq. Min: there is no horizon for M < M_min = (4/(3√3))√α/G. Eq. Min1: M_min = 16γ√(πγ)/(3·3^{1/4}) ℓ_p/G, and "The minimal mass is of the order of the Planck mass." γ is "argued to be of order of $0.2$" (citing Meissner and Domagała–Lewandowski). The form holds for r ≥ r_b = (αGM/2)^{1/3}, inside the horizon for black-hole masses.
- [2], Sec. 2, Eqs. BL_coordinate and Delta_and_Sigma: the rotating metric with Δ = r² + a² − 2Mr + αM²/r². The same section gives the mass-function form m̃(r) = M − αM²/(2r³) and the bound ᾱ ≤ 27/16 at a = 0. Eq. "constrain on alpha and a" gives the extremal curve ᾱ(ā).
- [2], Sec. 4 (Bayesian analysis) and Fig. "comparison between Kerr and RQC": the black triangles are −ω⁻₂₂₀ of the rotating qOS hole at ᾱ = 0.1. The red circles are the Kerr s = 0 (2,2,0) mode "taking the $s = 0$ data from" Berti's ringdown tables. The prior on ᾱ is free, and ringdown data from GW150914, GW190521 and GW231123 are fitted with scalar modes in pyRing's s = −2 template.
- [2], Conclusions: the posteriors "should be interpreted as a methodological investigation rather than as physical constraints" on ᾱ. The difficulty with gravitational modes is that the metric of [1] "lacks an underlying fundamental theory, action, and explicit field equation".
- [2] gives no table of mode values. Its Appendix gives convergence (δω ≲ 2 × 10⁻⁵ for ω⁻₂₂₀) and fit residuals (2 × 10⁻⁵).

## Computed here
1. **Same equation as `scalar-220-direct`.** Δ = r² − 2r m(r) + a² with m(r) = M − αM²/(2r³) is [2]'s Δ exactly. So the massless Klein–Gordon equation separates as in that file, and its Chebyshev-collocation solver applies unchanged, with this m(r).
2. **Solver re-checked.** For Kerr ℓ = m = 2 at a = 0.4, 0.6 and 0.68, collocation and Leaver's continued fraction agree to 10⁻⁹. For example, at a = 0.68 Mω = 0.6475938613 − 0.0885176988i.
3. **Slopes (units M = 1).** f = Re ω, τ = 1/|Im ω|. The slopes are central differences at ᾱ = ±10⁻³.

| a/M | Kerr Mω | d ln f/dᾱ | d ln τ/dᾱ | ᾱ = 0.1: Mω | δf/f, δτ/τ at ᾱ = 0.1 |
|---|---|---|---|---|---|
| 0 | 0.483644 − 0.096759i | 0.01915 | 0.03884 | 0.484578 − 0.096373i | +0.19%, +0.40% |
| 0.2 | 0.517121 − 0.096382i | 0.02527 | 0.05251 | 0.518443 − 0.095860i | +0.26%, +0.55% |
| 0.4 | 0.559647 − 0.094931i | 0.03568 | 0.07982 | 0.561679 − 0.094142i | +0.36%, +0.84% |
| 0.6 | 0.617364 − 0.091245i | 0.05679 | 0.14766 | 0.620975 − 0.089816i | +0.58%, +1.59% |
| 0.68 | 0.647594 − 0.088518i | 0.07253 | 0.20753 | 0.652478 − 0.086539i | +0.75%, +2.29% |
| 0.7 | 0.656099 − 0.087649i | 0.07774 | 0.22889 | 0.661420 − 0.085477i | +0.81%, +2.54% |
| 0.75 | 0.679504 − 0.085026i | 0.09420 | 0.30135 | 0.686254 − 0.082206i | +0.99%, +3.43% |

Both the frequency and the damping time rise with ᾱ. The response grows by a factor of 3.8 (frequency) and 5.4 (damping time) between a = 0 and 0.68.

4. **Consistency with the Hayward column.** Hayward's m = r³/(r³ + 2L²) = 1 − 2L²/r³ + O(L⁴), so at first order the qOS hole is Hayward's with L² = ᾱ/4. The qOS slopes are the accepted Hayward slopes of `scalar-220-direct` divided by 4: 0.0766/4 = 0.01915, 0.2901/4 = 0.0725, 0.3109/4 = 0.0777, 0.3768/4 = 0.0942. The block recomputes both.
5. **[2]'s figure read back.** The marker glyphs in the PDF content streams of `re_compare_Kerr_and_RQC.pdf` and `im_compare_Kerr_and_RQC.pdf` sit at a = 0.00, 0.01, …, 0.95. y is mapped with the figure's own grid lines (0.2 per 47.677 pt for Re; −0.08 at 177.27 pt and 0.02 per 42.324 pt for Im). One glyph offset per panel is fixed by the Kerr point at a = 0, where the circles must equal 0.483644 and 0.096759 (Schwarzschild).

| a/M | [2] triangle Re, my ᾱ = 0.1 | [2] triangle −Im, mine | [2] Kerr circle −Im, Kerr (Leaver) |
|---|---|---|---|
| 0.4 | 0.56168, 0.56168 | 0.09415, 0.09414 | 0.09470, 0.09493 |
| 0.6 | 0.62097, 0.62098 | 0.08982, 0.08982 | 0.09066, 0.09125 |
| 0.68 | 0.65248, 0.65248 | 0.08655, 0.08654 | 0.08766, 0.08852 |
| 0.75 | 0.68626, 0.68625 | 0.08221, 0.08221 | 0.08376, 0.08503 |

[2]'s Kerr circles in the Re panel match Leaver to 10⁻⁵ at every spin. Only the Im panel's circles drift, reaching 1.5% low at 0.75. The triangles match my values with the same offset, so the offset is not the cause. The figure therefore shows the qOS damping shift at a/M = 0.68 as −0.00111 instead of −0.00198. I have not found the cause. It does not touch [2]'s pyRing fits, which use fitted qOS spectra and not these Kerr points.

6. **Size with α fixed.** Take M☉ = 9.1365 × 10³⁷ Planck masses and M = 62.7 M☉ = 5.729 × 10³⁹ (the GW250114-like remnant used in `partial/dcs-gravitational-220-published.md`). Then α/ℓ_p² = 16√3π γ³ = 1.1663 (γ = 0.2375) and ᾱ = 3.55 × 10⁻⁸⁰. For γ from 0.2 to 0.274, ᾱ runs from 2.1 to 5.5 × 10⁻⁸⁰. At a/M = 0.68 this gives δf/f = 2.6 × 10⁻⁸¹ and δτ/τ = 7.4 × 10⁻⁸¹, against δf = 0.02 ± 0.02 (`constraints/kerr-ringdown.md`).
7. **Where it would be visible.** A +2% frequency shift at a/M = 0.68 needs ᾱ = 0.2487 (exact solve; δτ/τ is then +6.7%). That is inside the horizon bound ᾱ ≤ 0.758 at this spin ([2]'s extremal curve) and corresponds to M = √(α/ᾱ) = 2.17 Planck masses. [1]'s M_min is 0.831 Planck masses (γ = 0.2375); the formula in Eq. Min equals Eq. Min1, and [2]'s 27/16 is the same bound.

```check
import numpy as np
def ang(c, l, mm, n=14):
    ls = np.arange(abs(mm), abs(mm) + n)
    al = np.sqrt((ls[1:]**2 - mm * mm) / (4.0 * ls[1:]**2 - 1.0))
    C = np.diag(al, 1) + np.diag(al, -1)
    H = np.diag(ls * (ls + 1.0)) - c * c * (C @ C)
    ev = np.linalg.eigvals(H); i = list(ls).index(l)
    return ev[np.argmin(abs(ev - (l * (l + 1.0) - c * c * (C @ C)[i, i])))]
def mass(name, p):
    if name == 'qos':                                       # m = 1 - abar/(2 r^3), p = abar = alpha/M^2
        return (lambda r: 1 - p / (2 * r**3)), (lambda r: 1.5 * p / r**4)
    return (lambda r: r**3 / (r**3 + 2 * p)), (lambda r: 6 * p * r**2 / (r**3 + 2 * p)**2)   # Hayward, p = L^2
def mode(name, p, a, w, l=2, mm=2, N=40):
    m, dm = mass(name, p)
    D = lambda r: r * r - 2 * r * m(r) + a * a
    dD = lambda r: 2 * r - 2 * m(r) - 2 * r * dm(r)
    rp = 1 + np.sqrt(1 - a * a)
    for _ in range(60): rp = rp - D(rp) / dD(rp)
    th = (2 * np.arange(N) + 1) * np.pi / (2 * N); y = np.cos(th); x = (y + 1) / 2; r = rp / x
    k = np.arange(N)[None, :]
    T = np.cos(k * th[:, None]); T1 = k * np.sin(k * th[:, None]) / np.sin(th[:, None])
    T2 = (y[:, None] * T1 - k * k * T) / (1 - y[:, None]**2); T1 = 2 * T1; T2 = 4 * T2
    xr = -x * x / rp; xrr = 2 * x**3 / rp**2
    def M(w, A):
        s = ((rp * rp + a * a) * w - a * mm) / dD(rp); al = 2j * w - 1 + 1j * s
        q = 1j * w + al / r - 1j * s / (r - rp); dq = -al / r**2 + 1j * s / (r - rp)**2
        K = (r * r + a * a) * w - a * mm
        e2 = D(r) * xr * xr; e1 = D(r) * (xrr + 2 * q * xr) + dD(r) * xr
        e0 = D(r) * (dq + q * q) + dD(r) * q + K * K / D(r) - (A + a * a * w * w - 2 * a * mm * w)
        return ((e2 / r**2)[:, None] * T2 + (e1 / r**2)[:, None] * T1 + (e0 / r**2)[:, None] * T)
    for _ in range(40):
        A = ang(a * w, l, mm); h = 1e-6
        dM = (M(w + h, A) - M(w - h, A)) / (2 * h)
        step = 1 / np.trace(np.linalg.solve(M(w, A), dM))
        w = w - step
        if abs(step) < 1e-11: break
    return w
def leaver(a, w, mm=2, l=2):                                # Leaver 1985, Kerr, s = 0, units 2M = 1
    def F(w):
        W = 2 * w; aa = a / 2; b = np.sqrt(1 - 4 * aa * aa + 0j); kk = W / 2 - aa * mm; A = ang(a * w, l, mm)
        c0 = 1 - 1j * W - (2j / b) * kk; c1 = -4 + 2j * W * (2 + b) + (4j / b) * kk; c2 = 3 - 3j * W - (2j / b) * kk
        c3 = W * W * (4 + 2 * b - aa * aa) - 2 * aa * mm * W - 1 + (2 + b) * 1j * W - A + ((4 * W + 2j) / b) * kk
        c4 = 1 - 2 * W * W - 3j * W - ((4 * W + 2j) / b) * kk
        f = 0
        for n in range(2000, 0, -1):
            f = (n * n + (c2 - 3) * n + c4 - c2 + 2) / ((-2 * n * n + (c1 + 2) * n + c3) - (n * n + (c0 + 1) * n + c0) * f)
        return c3 - c0 * f
    wa, wb = w, w * (1 + 1e-5); fa, fb = F(wa), F(wb)
    for _ in range(50):
        wc = wb - fb * (wb - wa) / (fb - fa); wa, fa, wb = wb, fb, wc; fb = F(wb)
        if abs(wb - wa) < 1e-13: break
    return wb
start = {0.0: 0.4836 - 0.0968j, 0.4: 0.5596 - 0.0949j, 0.6: 0.6174 - 0.0912j, 0.68: 0.6476 - 0.0885j, 0.75: 0.6795 - 0.0850j}
# 1. collocation against Leaver for Kerr
kerr = {}
for a in (0.0, 0.4, 0.6, 0.68, 0.75):
    kerr[a] = mode('qos', 0.0, a, start[a]); assert abs(kerr[a] - leaver(a, start[a])) < 1e-8
near(kerr[0.68].real, 0.6475938613, rel=1e-9); near(kerr[0.68].imag, -0.0885176988, rel=1e-8)
# 2. slopes in abar, and the first-order equivalence with Hayward at L^2 = abar/4
def slopes(name, a, d=1e-3):
    k0 = kerr[a]; dw = (mode(name, d, a, k0) - mode(name, -d, a, k0)) / (2 * d)
    return dw.real / k0.real, -dw.imag / k0.imag
table = {0.0: (0.01915, 0.03884), 0.4: (0.03568, 0.07982), 0.6: (0.05679, 0.14766), 0.68: (0.07253, 0.20753), 0.75: (0.09420, 0.30135)}
for a, (cf, ct) in table.items():
    f, t = slopes('qos', a); near(f, cf, rel=1e-3); near(t, ct, rel=1e-3)
    fh, th_ = slopes('hayward', a); near(f, fh / 4, rel=2e-3); near(t, th_ / 4, rel=2e-3)
near(0.2901 / 4, 0.07253, rel=2e-3); near(0.0766 / 4, 0.01915, rel=2e-3)   # accepted Hayward table
# 3. abar = 0.1 against [2]'s figure (values read from the vector glyph positions)
fig = {0.4: (0.56168, 0.09415), 0.6: (0.62097, 0.08982), 0.68: (0.65248, 0.08655), 0.75: (0.68626, 0.08221)}
figkerr_im = {0.4: 0.09470, 0.6: 0.09066, 0.68: 0.08766, 0.75: 0.08376}
for a, (re_, im_) in fig.items():
    w1 = mode('qos', 0.1, a, kerr[a])
    assert abs(w1.real - re_) < 2e-5 and abs(-w1.imag - im_) < 2e-5
near(100 * (1 - figkerr_im[0.68] / -kerr[0.68].imag), 0.97, rel=0.02); near(100 * (1 - figkerr_im[0.75] / -kerr[0.75].imag), 1.49, rel=0.02)
near(-figkerr_im[0.68] + 0.08655, -0.00111, rel=0.02); near(-0.0885177 + 0.08654, -0.00198, rel=0.01)
# 4. the abar needed for +2% in f at a = 0.68, and the horizon bound there
g = lambda p: mode('qos', p, 0.68, kerr[0.68]).real / kerr[0.68].real - 1.02
pa, pb = 0.2, 0.3; fa, fb = g(pa), g(pb)
for _ in range(30):
    pc = pb - fb * (pb - pa) / (fb - fa); pa, fa, pb = pb, fb, pc; fb = g(pb)
    if abs(pb - pa) < 1e-9: break
near(pb, 0.2487, rel=1e-3)
w2 = mode('qos', pb, 0.68, kerr[0.68]); near(100 * (kerr[0.68].imag / w2.imag - 1), 6.73, rel=1e-2)
ext = lambda a: (np.sqrt(9 - 8 * a * a) + 3)**2 * (-4 * a * a + np.sqrt(9 - 8 * a * a) + 3) / 128
near(ext(0.0), 27 / 16, rel=1e-12); near(ext(0.68), 0.7584, rel=1e-3); assert pb < ext(0.68)
# 5. loop quantum gravity's value of abar for a 62.7 solar-mass remnant
Msun = 1.98847e30 / 2.176434e-8
al = 16 * np.sqrt(3) * np.pi * 0.2375**3; near(al, 1.1663, rel=1e-4)
ab = al / (62.7 * Msun)**2; near(ab, 3.554e-80, rel=1e-3)
near(table[0.68][0] * ab, 2.58e-81, rel=1e-2); near(table[0.68][1] * ab, 7.38e-81, rel=1e-2)
near(0.02 / (table[0.68][0] * ab), 7.8e78, rel=1e-2)
for gam, lo in ((0.2, 2.12e-80), (0.274, 5.46e-80)):
    near(16 * np.sqrt(3) * np.pi * gam**3 / (62.7 * Msun)**2, lo, rel=1e-2)
Mmin = 4 / (3 * np.sqrt(3)) * np.sqrt(al); near(Mmin, 16 * 0.2375 * np.sqrt(np.pi * 0.2375) / (3 * 3**0.25), rel=1e-12)
near(Mmin, 0.8314, rel=1e-3); near(np.sqrt(16 * al / 27), Mmin, rel=1e-12)
M2 = np.sqrt(al / pb); near(M2, 2.166, rel=1e-3); near(M2 / Mmin, 2.6, rel=0.01)
```

## What it assumes
- The rotating metric is [2]'s Newman–Janis (Azreg-Aïnou) rotation of [1]. That construction is not derived from loop quantum gravity, and other constructions exist (survey cell `loop-quantum-gravity/kerr-ringdown`, Disputes).
- A minimally coupled massless scalar. The ringdown is a tensor signal, and [2] notes that the metric has no field equations from which a tensor perturbation equation would follow.
- γ ≈ 0.2 to 0.274. The figure ≈ 0.2 comes from [1]'s citation of black-hole entropy counting. The conclusion holds for any γ below 10²⁵: since ᾱ ∝ γ³, a 2% shift for this remnant needs γ ≈ 4.5 × 10²⁵.
- That [1]'s exterior applies to a remnant formed in a merger, not only to homogeneous dust collapse. [1] derives it for the flat Oppenheimer–Snyder ball and for a bubble in a flat dust universe, and reports that it also solves the effective equations of a spherically symmetric loop-quantum-gravity model [1, closing discussion, v3].
- That the figure markers are centred the same way in each panel (one offset per panel). At a = 0 the Re triangles sit 0.00093 above the circles, as computed.

## What it leaves open
- The gravitational (s = −2 or axial and polar) 220 mode of any rotating qOS hole. That needs a matter model or field equations that [1] does not supply.
- Whether the shift stays ∝ ᾱ times an O(0.1 to 1) coefficient for the tensor mode. This is argued from the scalar and from the Hayward axial ratio in `axial-220-no-spin` (1.13 times the scalar); it is not computed here.
- Why [2]'s Kerr reference points in the damping panel drift. A reader with [2]'s data files could check.
- Loop-quantum-gravity models whose parameter is not fixed in Planck units (the self-dual metric's polymeric parameter, survey cell [2]). There the data could matter.

## Sources
1. J. Lewandowski, Y. Ma, J. Yang & C. Zhang, "Quantum Oppenheimer-Snyder and Swiss Cheese models", Phys. Rev. Lett. 130, 101501 (2023), arXiv:2210.02253. **Opened** (TeX: Eqs. exteriormetric1, rb, Min, Min1 and the surrounding paragraph).
2. J.-N. Chen, Z.-K. Guo & L.-B. Wu, "The quasinormal modes of the rotating quantum corrected black holes", arXiv:2510.27320 (v2). **Opened** (TeX: Secs. 2 and 4, Conclusions, Appendix accuracy tables; figure PDFs `re_compare_Kerr_and_RQC.pdf` and `im_compare_Kerr_and_RQC.pdf` read from their content streams). Preprint.
3. E. W. Leaver, Proc. R. Soc. A 402, 285 (1985). **Not opened**; the recurrence is the one already checked in `partial/scalar-220-direct.md`.
4. F. Fazzini, V. Husain & E. Wilson-Ewing, "Shell-crossings and shock formation during gravitational collapse in effective loop quantum gravity", arXiv:2312.02032. **Not opened** (search result only): inhomogeneous dust near Oppenheimer–Snyder forms shell crossings. It concerns the interior, not the exterior metric used here.
