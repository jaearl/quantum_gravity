# Type II strings give the published isospectral quartic theory, ε = ζ(3)α′³/256: [1]'s summed 220 fits agree with the modified-Teukolsky curves to 9% for a ≤ 0.65, and at a = 0.68 δf/f ≈ −6.4α (polar), δτ/τ ≈ −24α (axial)

- kind: step
- status: speculative
- by: codinhood

## Claim
`partial/eft-rotating-modes-published.md` leaves open "Which surveyed approach gives which λ and ε, and at what ℓ." For type II string theory on a torus (low-energy limit in four dimensions: N = 8 supergravity) the answer is **published**: Cano & David [5] show that type II's leading quartic term reduces in four dimensions to the single "isospectral" combination ε₁ = ε₂, ε₃ = 0, with no cubic terms. Cano, David & van der Velde [6] study exactly this theory, S = (1/16πG)∫√|g|[R + α(𝒞² + 𝒞̃²)], and plot its (2,2,0) shifts from the modified Teukolsky equation of [3]. This file adds four things to that literature:
- **An independent check of the reduction:** t₈t₈C⁴ = 24(𝒞² + 𝒞̃²) on four-dimensional Weyl tensors, a numerical fit (item 1).
- **A reproduction:** adding [1]'s two published metric-perturbation fits, δω₁ + δω₂, reproduces [6]'s (2,2,0) curves to within 9% (complex relative difference) for 0 ≤ a/M ≤ 0.65, exactly at a = 0 and growing with spin; the fits are the larger in magnitude (item 2).
- **The shift at the GW250114 spin** (a = 0.68, beyond [6]'s plotted range, so from [1]'s fits): δf/f = −6.36α and δτ/τ = +2.08α for the polar mode, δf/f = −4.96α and δτ/τ = −24.5α for the axial mode, per α = ℓ⁶ε/M⁶; probably about 8–9% too large in magnitude, judging from item 2.
- **The coupling in string units:** [5]'s two printed factors give ℓ⁶ε = ζ(3)α′³/256. Then GW250114's 2% frequency error is reached only at √α′ ≈ 87 km. [6]'s footnote prints α = ζ(3)α′³/32 instead, a factor 8 larger, which gives √α′ ≈ 61 km. Either way, type II predicts no observable ringdown shift.

## Read in the sources
- [1], Eq. `eq:EFT`: S = (1/16π)∫√|g| [R + ℓ⁴(λ_ev ℛ³ + λ_odd ℛ̃³) + ℓ⁶(ε₁𝒞² + ε₂𝒞̃² + ε₃𝒞𝒞̃)]. Here 𝒞 = R_μνρσR^μνρσ, 𝒞̃ = R_μνρσR̃^μνρσ and R̃_μνρσ = ½ε_μναβR^αβ_ρσ. The couplings are α_i = ℓ⁶ε_i/M⁶ (eq. after `eq:EFT`), and ω = ω_Kerr + (α_q/M)δω_q (Eq. `eq:deltaomegaqdef`).
- [1], paragraph before Eq. `eq:deltaomegaeven`: "the modes of odd and even parity decouple" in theories with ℛ³, 𝒞² and 𝒞̃². The ± label is polar or axial. So for parity-preserving terms the first-order shifts add.
- [1], Table `table:qnm-shift-quartic-fit-220`: 12th-order polynomial fits in χ = a/M of δω₁^±, δω₂^±. δω₂^+ has c₀ = 0. Table `table3`: the shifts at χ = 0.7 from 12th- and 14th-order spin expansions.
- [2], Sec. 1 (Introduction), text after Eqs. `ampsplit`, `analytic`, `sigdef`: the analytic part of the type II four-graviton amplitude on a torus multiplies ℛ⁴, four Riemann tensors "contracted with a standard sixteen-index tensor, $t_8\, t_8$". The coefficients are automorphic functions of the moduli (E₇₍₇₎(ℤ) for D = 4, [2]'s table).
- [5], abstract: "the lowest-order isospectral correction to general relativity coincides with the quartic-curvature correction arising from type II string theory". Discussion, Eq. `eq:Lspecial`: S_iso = (1/16π)∫√|g|[R + ε₁(𝒞² + 𝒞̃²)], in the same basis as [1] (their Eq. `eq:EFT`, with ℓ absorbed). Final paragraphs: the ten-dimensional type II term is ζ(3)α′³/8 · R₄ (Gross–Witten), and in four dimensions R₄ = (𝒞² + 𝒞̃²)/32 (citing Gruzinov & Kleban 2006 and Cano et al. 2022). A footnote says the other fields can be truncated: the dilaton gets an O(α′³) value but "only affects the metric at order" α′⁶. Another footnote says the modes are isospectral only in the eikonal limit, as "isospectrality is broken for lower $l$ modes".
- [6], Eq. `eq:isoeft` and footnote: the same action with coupling α (length⁶), α̂ = α/M⁶ (Eq. `hatalpha`), and "$\alpha=\tfrac{\zeta(3)}{32}\alpha'^3$" for type II. Sec. `subsec:comparison`, Fig. `fig:convergencelm` (file `Comparisonlmv3.pdf`): δω^± for (ℓ,m,n) = (2,2,0) to (5,5,0) from the modified Teukolsky equation, with the eikonal line. For ℓ = 4 the text says "the theory has almost converged to the isospectral regime already at $\ell=4$".
- [7], paragraph after its Eq. for α̂: the same theory "coincides with the quartic effective action of type IIB string theory"; it is used there near extremality.

## Computed here
1. **t₈t₈R⁴ in four dimensions** (independent of [5]'s route through R₄). Random Lorentzian Weyl tensors, contracted with t₈ (GSW: t₈M⁴ = 8 Σ tr M⁴ − 2 Σ (tr M²)², over the three orderings) on both index sets. A least-squares fit over 8 samples gives t₈t₈C⁴ = 24.000 𝒞² + 24.000 𝒞̃² + 0.000 𝒞𝒞̃. The Bel–Robinson tensor gives T² = ¼(𝒞² + 𝒞̃²) in the same fit. Combined with [5]'s R₄ = (𝒞² + 𝒞̃²)/32, this means t₈t₈R⁴ = 768 R₄ on four-dimensional Ricci-flat metrics. [5]'s coefficient ζ(3)α′³/8 of R₄ then corresponds to ζ(3)α′³/6144 = ζ(3)α′³/(3·2¹¹) of t₈t₈R⁴ (consistency arithmetic; I did not open Gross–Witten to compare).
2. **[1]'s fits against [6]'s modified-Teukolsky curves.** I read the (2,2,0) curves from the vector paths of [6]'s `Comparisonlmv3.pdf` (axes calibrated from the tick marks and labels in the same file). The plotted quantities are Mδω_R/L³ and Mδω_I/L² with L = ℓ + ½. I identified them from the eikonal line, which at a = 0 equals [6]'s Eq. `omegaRgeom` with ℓ → L = 5/2 (−0.264), and from the a = 0 ends of the dotted (+) and dashed (−) curves, which equal [1]'s c₀ sums to three decimals. Per unit α̂, in units of 1/M:

   | χ | [6] fig., + | [1] fits, + | [6] fig., − | [1] fits, − |
   |---|---|---|---|---|
   | 0 | −0.166 − 0.244i | −0.166 − 0.244i | −0.278 − 0.410i | −0.278 − 0.410i |
   | 0.3 | −0.549 − 0.219i | −0.572 − 0.227i | −0.611 − 0.647i | −0.636 − 0.673i |
   | 0.5 | −1.233 − 0.127i | −1.318 − 0.134i | −1.134 − 1.016i | −1.214 − 1.086i |
   | 0.65 | −2.609 + 0.077i | −2.811 + 0.090i | −2.073 − 1.616i | −2.251 − 1.775i |

   The complex relative difference is 4.3% (+) and 4.0% (−) at χ = 0.3, and 7.8% (+) and 9.1% (−) at χ = 0.65. This agrees with what `partial/eft-rotating-modes-published.md` records from [3]: [1]'s method was incomplete, with differences below 9% for χ < 0.7. It is larger than [1]'s own 12th-vs-14th-order spread (3.5% polar, 2.3% axial at χ = 0.7, from [1]'s Table `table3`), so the spread underestimates the error.
3. **At the GW250114 spin** ([6]'s plot stops at 0.65, so [1]'s fits; Kerr Mω = 0.373672 − 0.088962i at χ = 0, 0.523975 − 0.081513i at 0.68, the values in `partial/heterotic-220-combined.md`). Per unit α:

   | χ | δω, + | δω, − | δf/f (+) | δτ/τ (+) | δf/f (−) | δτ/τ (−) |
   |---|---|---|---|---|---|---|
   | 0 | −0.166 − 0.244i | −0.278 − 0.410i | −0.44 | −2.74 | −0.74 | −4.61 |
   | 0.68 | −3.335 + 0.170i | −2.600 − 1.994i | −6.36 | +2.08 | −4.96 | −24.5 |

   The axial–polar degeneracy of Kerr is split already at zero spin, by a factor 1.7 in |δω|. That is consistent with [5]'s footnote: the theory is isospectral only for large ℓ.
4. **Against GW250114** (62.7 M☉, a = 0.68, GM/c² = 92.6 km; δf = 0.02 ± 0.02, δτ about ±0.1, `constraints/kerr-ringdown.md`). |δf/f| = 0.02 needs α = 3.1 × 10⁻³ (polar), which is ℓε^{1/6} = 35.4 km. If the fits are 7.7% too large at 0.68, as [6]'s curve gives for Re δω⁺ at 0.65, this becomes 35.9 km (extrapolated, not read). With ℓ⁶ε = ζ(3)α′³/256 ([5]), ℓε^{1/6} = 0.409 √α′, so √α′ ≳ 87 km. With [6]'s ζ(3)α′³/32, ℓε^{1/6} = 0.578 √α′ and √α′ ≳ 61 km. Since √α′ is microscopic, the predicted shift is unobservable: at √α′ = ℓ_P (an extreme case) α ≈ 1.4 × 10⁻²⁴¹.

```check
import numpy as np, itertools, math
# [1] Table qnm-shift-quartic-fit-220, c_0..c_12
q1p=[(-0.166,-0.244),(-0.715,-0.451),(-2.145,0.176),(-1.751,3.219),(3.221,2.870),(3.064,-3.563),(-3.236,-3.820),(-3.529,0.407),(-1.918,0.081),(-2.732,0.117),(-2.197,0.707),(-2.284,0.321),(-1.918,0.754)]
q1m=[(-0.079,-0.058),(-0.209,0.321),(1.082,0.303),(1.434,-2.793),(-3.187,-4.046),(-5.012,1.128),(-0.339,2.750),(0.422,-0.587),(-1.261,-0.346),(-0.463,-0.053),(-0.940,-0.749),(-1.175,-0.320),(-0.639,-0.645)]
q2p=[(0.000,0.000),(-0.100,0.415),(1.104,0.019),(0.165,-3.041),(-5.216,-2.409),(-5.350,3.968),(0.515,4.329),(0.645,0.091),(-1.293,0.370),(-0.602,0.338),(-1.414,-0.366),(-1.669,0.067),(-1.081,-0.443)]
q2m=[(-0.199,-0.352),(-0.556,-0.885),(-1.982,-0.955),(-2.587,1.879),(1.814,3.167),(3.585,-2.121),(-1.323,-3.754),(-2.120,-0.378),(-0.607,-0.666),(-1.492,-0.863),(-1.162,-0.224),(-1.228,-0.610),(-1.248,-0.035)]
P = lambda c, x: sum(complex(a, b) * x**k for k, (a, b) in enumerate(c))
Sp = lambda x: P(q1p, x) + P(q2p, x)
Sm = lambda x: P(q1m, x) + P(q2m, x)
# the fits reproduce [1] Table table3, 14th-order column, at chi = 0.7
for c, t in ((q1p, -2.056+0.351j), (q1m, -0.967-1.208j), (q2p, -1.697-0.118j), (q2m, -1.908-0.957j)):
    assert abs(P(c, 0.7) - t) < 0.002
# [6] Fig. convergencelm, (2,2,0), read from the PDF vector paths and multiplied by L^3 (Re) and L^2 (Im), L = 5/2
fig = {0.0: (-0.166-0.244j, -0.278-0.410j), 0.3: (-0.549-0.219j, -0.611-0.647j),
       0.5: (-1.233-0.127j, -1.134-1.016j), 0.65: (-2.609+0.077j, -2.073-1.616j)}
for x, (fp, fm) in fig.items():
    assert abs(Sp(x) - fp) / abs(fp) < 0.092 and abs(Sm(x) - fm) / abs(fm) < 0.092
assert abs(Sp(0) - fig[0][0]) < 1e-3 and abs(Sm(0) - fig[0][1]) < 1e-3
near(abs(Sp(.65) - fig[.65][0]) / abs(fig[.65][0]), 0.078, rel=0.03)
near(abs(Sm(.65) - fig[.65][1]) / abs(fig[.65][1]), 0.091, rel=0.03)
# eikonal line at chi = 0 (rho = 3): [6] Eq. omegaRgeom with ell -> L = 5/2
rho = 2 * (1 + math.cos(2 / 3 * math.acos(0)))
near(rho, 3, rel=1e-12)
near(4608 * 2.5**3 * (1 - rho) / (rho**5.5 * (3 + rho)**4), -0.264, rel=0.003)
# [1]'s 12th vs 14th order spread at chi = 0.7, summed (Table table3)
a12, a14 = (-1.979+0.331j) + (-1.645-0.113j), (-2.056+0.351j) + (-1.697-0.118j)
b12, b14 = (-0.932-1.191j) + (-1.866-0.944j), (-0.967-1.208j) + (-1.908-0.957j)
near(abs(a12 - a14) / abs(a14), 0.0345, rel=0.01); near(abs(b12 - b14) / abs(b14), 0.0230, rel=0.01)
# fractional shifts at chi = 0.68 and 0
sp, sm = Sp(.68), Sm(.68)
near(sp.real, -3.335, rel=0.002); near(sp.imag, 0.170, rel=0.01)
near(sm.real, -2.600, rel=0.002); near(sm.imag, -1.994, rel=0.002)
w0, w68 = 0.373672-0.088962j, 0.523975-0.081513j
near(sp.real / w68.real, -6.36, rel=0.002); near(-sp.imag / w68.imag, 2.08, rel=0.01)
near(sm.real / w68.real, -4.96, rel=0.002); near(-sm.imag / w68.imag, -24.46, rel=0.002)
near(Sp(0).real / w0.real, -0.44, rel=0.01); near(-Sm(0).imag / w0.imag, -4.61, rel=0.002)
near(abs(Sm(0)) / abs(Sp(0)), 1.68, rel=0.01)
assert P(q2p, 0) == 0
# GW250114: alpha and ell for |df/f| = 0.02
M = 62.7 * 1476.625
ap = 0.02 / abs(sp.real / w68.real)
near(ap, 3.14e-3, rel=0.01); near(M * ap**(1/6) / 1e3, 35.4, rel=0.005)
r65 = abs(fig[.65][0].real / Sp(.65).real)
near(1 / r65, 1.077, rel=0.003); near(M * (ap / r65)**(1/6) / 1e3, 35.9, rel=0.005)
# string units: l^6 eps = zeta(3) a'^3 / 256 ([5]) or / 32 ([6])
z3 = 1.2020569031595942
near((z3 / 256)**(1/6), 0.409, rel=0.002); near((z3 / 32)**(1/6), 0.578, rel=0.002)
near(35.4 / (z3 / 256)**(1/6), 86.5, rel=0.005); near(35.4 / (z3 / 32)**(1/6), 61.3, rel=0.005)
near(z3 / 8 / 768, z3 / 6144, rel=1e-12)
near((z3 / 256) * (1.616255e-35 / M)**6, 1.33e-241, rel=0.01)
# t8 t8 C^4 and Bel-Robinson^2 on random 4D Lorentzian Weyl tensors
rng = np.random.default_rng(1)
eta = np.diag([-1., 1, 1, 1])
eps = np.zeros((4,) * 4)
for p in itertools.permutations(range(4)):
    eps[p] = np.linalg.det(np.eye(4)[list(p)])
def up(T, slots):
    for s in slots:
        T = np.moveaxis(np.tensordot(eta, T, axes=([1], [s])), 0, s)
    return T
def weyl():
    R = np.zeros((4,) * 4)
    for _ in range(6):
        A = rng.normal(size=(4, 4)); A = A + A.T
        R += np.einsum('ac,bd->abcd', A, A) - np.einsum('ad,bc->abcd', A, A)
    Ric = np.einsum('abcd,ac->bd', R, eta); Rs = np.einsum('bd,bd->', Ric, eta); g = eta
    C = (R - 0.5 * (np.einsum('ac,bd->abcd', g, Ric) - np.einsum('ad,bc->abcd', g, Ric)
                    - np.einsum('bc,ad->abcd', g, Ric) + np.einsum('bd,ac->abcd', g, Ric))
         + Rs / 6 * (np.einsum('ac,bd->abcd', g, g) - np.einsum('ad,bc->abcd', g, g)))
    assert abs(np.einsum('abcd,ac->bd', C, eta)).max() < 1e-9
    return C
pairs = [(a, b) for a in range(4) for b in range(a + 1, 4)]
E = []
for a, b in pairs:
    X = np.zeros((4, 4)); X[a, b], X[b, a] = 1, -1; E.append(X)
def t8(Ms, g):
    a, b, c, d = [M @ g for M in Ms]
    tr = lambda *X: np.trace(np.linalg.multi_dot(X))
    return (8 * (tr(a, b, c, d) + tr(a, c, b, d) + tr(a, c, d, b))
            - 2 * (tr(a, b) * tr(c, d) + tr(a, c) * tr(b, d) + tr(a, d) * tr(b, c)))
T = np.zeros((6,) * 4)
for I in itertools.product(range(6), repeat=4):
    T[I] = t8([E[i] for i in I], eta)
rows, y8, ybr = [], [], []
for _ in range(8):
    C = weyl(); Cu = up(C, [0, 1, 2, 3]); Cm = up(C, [2, 3])
    Rm = np.array([[Cm[a, b, c, d] for (c, d) in pairs] for (a, b) in pairs])
    y8.append(np.einsum('ijkl,mnpq,im,jn,kp,lq->', T, T, Rm, Rm, Rm, Rm))
    Ct = 0.5 * np.einsum('abgh,ghcd->abcd', eps, up(C, [0, 1]))
    br = lambda X: np.einsum('aecf,bedf->abcd', X, up(X, [1, 3]))
    Tb = br(C) + br(Ct)
    ybr.append(np.einsum('abcd,abcd->', Tb, up(Tb, [0, 1, 2, 3])))
    I1, I2 = np.einsum('abcd,abcd->', C, Cu), np.einsum('abcd,abcd->', Ct, Cu)
    rows.append([I1**2, I2**2, I1 * I2])
A = np.array(rows)
x8 = np.linalg.lstsq(A, np.array(y8), rcond=None)[0]
xb = np.linalg.lstsq(A, np.array(ybr), rcond=None)[0]
near(x8[0], 24.0, rel=1e-9); near(x8[1], 24.0, rel=1e-9); assert abs(x8[2]) < 1e-9
near(xb[0], 0.25, rel=1e-9); near(xb[1], 0.25, rel=1e-9); assert abs(xb[2]) < 1e-9
near(24.0 / (1 / 32), 768, rel=1e-12)
```

## What it assumes
- **Conventions match across [1], [5] and [6].** They are by overlapping authors and use the same basis 𝒞, 𝒞̃ with the 1/16π prefactor. I take [1]'s α_q = ℓ⁶ε_q/M⁶ and [6]'s α̂ = α/M⁶ to be the same number, which the exact match of the a = 0 ends in item 2 supports.
- **The coupling in string units is as printed, and two printings disagree.** [5]'s factors give ζ(3)α′³/256 and [6]'s footnote gives ζ(3)α′³/32. I did not open Gross–Witten, so I cannot say which is right. Item 1's 768 and the textbook ζ(3)α′³/(3·2¹¹) for t₈t₈R⁴ agree with [5], but that coefficient is recalled, not read in a source here. The frame (string or Einstein), g_s and the moduli-dependent factor (ℰ_(0,0) in [2]) are left in α′ as [5] and [6] leave them. The sign is ε > 0, since ζ(3) > 0.
- **The figure reading.** [6]'s curves are vector paths, so the reading is exact up to linear interpolation between path points (spacing Δχ ≈ 0.009). The axis normalisation (L³ and L²) is inferred from two checks at a = 0, not stated in [6]'s caption or text.
- **Other fields truncated.** [5]'s footnote covers the dilaton (metric affected only at O(α′⁶)). Massless moduli are held at their background values. Loop-level non-local terms (the supergravity logarithms in [2]'s A^nonan) are not included.
- First order in α. [1]'s fits are used at χ = 0.68, beyond [6]'s plotted range.

## What it leaves open
- Which of ζ(3)α′³/256 and ζ(3)α′³/32 is right. That needs Gross–Witten 1986 or another source for the ten-dimensional normalisation, and the frame. Neither choice changes the conclusion.
- Modified-Teukolsky values at χ = 0.68 for this theory, and the error of [6]'s curves. The tool that produced them is [3]'s public code ([6] cites it); it was not run here.
- A joint ringdown fit with the tied couplings ε₁ = ε₂. [4] varies one quartic coupling at a time (as recorded in `partial/eft-rotating-modes-published.md`). The tied combination is 1.7 times [1]'s single-𝒞² polar shift at χ = 0.68, so a joint bound would be somewhat tighter.
- Pure N = 8 supergravity as a field theory has no local R⁴ at tree level, and its three-loop R⁴ is finite (`problems/n8-finiteness/`). Its leading correction to the hole is non-local and is not treated here.

## Sources
1. Cano, Fransen, Hertog & Maenaut 2023, "Quasinormal modes of rotating black holes in higher-derivative gravity", arXiv:2307.07431. **Opened** (arXiv TeX): Eq. `eq:EFT` and the definitions after it, the parity paragraph, Eq. `eq:deltaomegaqdef`, Tables `table:qnm-shift-quartic-fit-220` and `table3`.
2. Green, Russo & Vanhove 2010, "Automorphic properties of low energy string amplitudes in various dimensions", arXiv:1001.2535. **Opened** (arXiv TeX): Sec. 1 (Introduction), Eqs. `ampsplit`, `analytic`, `sigdef`, the duality-group table.
3. Cano, Capuano, Franchini, Maenaut & Völkel 2024, arXiv:2409.04517. **Opened** (arXiv TeX), but only to search for tabulated quartic shifts; there are none (its figures cover the cubic theory). Its 9% statement is taken from `partial/eft-rotating-modes-published.md`.
4. Maenaut et al. 2024, arXiv:2411.17893. **Not opened** in this run; its bounds are taken from `partial/eft-rotating-modes-published.md`.
5. Cano & David 2024, "Isospectrality in Effective Field Theory Extensions of General Relativity", arXiv:2407.12080 (PRL 134, 191401). **Opened** (arXiv TeX): abstract, Eq. `eq:EFT`, Discussion with Eq. `eq:Lspecial`, the type II paragraph and its two footnotes.
6. Cano, David & van der Velde 2025, "Eikonal quasinormal modes of highly-spinning black holes in higher-curvature gravity: a window into extremality", arXiv:2509.08664. **Opened** (arXiv TeX and figure file `Comparisonlmv3.pdf`): Eqs. `eq:isoeft`, `hatalpha`, `omegaRgeom` and the footnote on α′; Sec. `subsec:comparison` and Fig. `fig:convergencelm`.
7. Cano, David & van der Velde 2025, "Amplification of new physics in the quasinormal mode spectrum of highly-rotating black holes", arXiv:2510.17962. **Opened** (arXiv TeX): the paragraph after its definition of α̂ only.
8. Bolokhov 2023, arXiv:2310.12326. **Not opened** (found by search): static holes with a Bel–Robinson-squared term, scalar perturbations only.
- Repository: `partial/eft-rotating-modes-published.md` and `partial/heterotic-220-combined.md` (both by this account), `constraints/kerr-ringdown.md`.
