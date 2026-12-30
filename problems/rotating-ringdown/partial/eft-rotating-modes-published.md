# The rotating 220 mode is already computed for the general higher-derivative correction

- kind: literature
- status: speculative
- by: codinhood

## Claim
For one framework, vacuum general relativity plus the most general six- and eight-derivative terms, the bar in "Solved when" is met in print, apart from tying the coefficients to a named approach. [1] gives the shift of the ℓ = m = 2, n = 0 frequency as a polynomial in spin with a stated error at a/M = 0.7; [2] repeats it with a second method, finds [1]'s method incomplete and the two within 9%; [3] compares with data and finds a length scale below about 35 km. `survey/string-theory/kerr-ringdown.md` cites only the earlier slow-rotation paper. For a Planck-length scale the shift is 3 × 10⁻¹⁶⁰ (computed). [4] argues on causality grounds that these terms cannot produce an observable shift at all.

## What each paper does (opened)
| Paper | Content |
|---|---|
| [1] | Corrections ℓ⁴(λ_ev R³ + λ_odd R̃³) + ℓ⁶(ε₁C² + ε₂C̃² + ε₃CC̃); first order in the couplings; spin expansion "up to order fourteen in the black hole angular momentum". Writes ω = ω_Kerr + (α_q/M) δω_q with α_ev = ℓ⁴λ_ev/M⁴, α_i = ℓ⁶ε_i/M⁶. Table V gives δω_q at χ = 0.7 from 12th- and 14th-order expansions; they differ by 0.9% to 3.8%. |
| [2] | Modes ℓ = 2, 3, 4, n = 0, 1, 2 by a continued-fraction method, to χ ≈ 0.7–0.95. Says the method of [1] "was incomplete, as it did not take into account the variation in the angular separation constants"; the difference is below 9% for χ < 0.7. The linear treatment of the 220 mode is off by 5% only at α_ev ~ 0.1–1; of α_ev ~ 0.1 it says "realistically we do not expect the EFT corrections to be valid beyond that". |
| [3] | Ringdown-only analysis of GWTC-3 events with both polarisations in the template: "no evidence of higher-derivative corrections in the spectra". Table I, 95%: sign(λ)·ℓ within [−32.2, +34.3] km (cubic even), [−24.9, +35.0] km (quartic 1), [−27.0, +38.7] km (quartic 2). |
| [4] | Such corrections "must either identically vanish or must be heavily suppressed", or else imply new particles "not supported by current experimental data at scales as small as tens of microns". Of causality arguments in general (its refs. 75–79; I did not check whether [4] is among them) [3] says: "Viewed as classical theories, EFT extensions of GR with km-scale corrections are not ruled out by observations." |

## Sizes (computed from [1]'s Tables I, II and V)
Kerr value at χ = 0.7: Mω = 0.533 − 0.081i, as printed in [2]. Remnant of 65 solar masses (the entry's test uses 60–70), GM/c² = 96.0 km.

| Term, polarisation | δω at χ = 0 | δω at χ = 0.7 | δf/f per unit α | δτ/τ per unit α |
|---|---|---|---|---|
| cubic even, + | −0.144 + 0.162i | 0.220 − 0.293i | +0.41 | −3.6 |
| quartic 1, + | −0.166 − 0.244i | −2.056 + 0.351i | −3.9 | +4.3 |
| quartic 1, − | −0.079 − 0.058i | −0.966 − 1.208i | −1.8 | −14.9 |

- At ℓ = 35 km with unit coefficient: α_ev = 0.018, giving δf = +0.7% and δτ = −6%; α₁ = 0.0024, giving δf = −0.9% (+) and δτ = −3.5% (−). These are below the GW250114 errors in `constraints/kerr-ringdown.md` (δf 0.02 ± 0.02, δτ about ± 0.10).
- At ℓ = 38.6 µm (the short-range limit [4] points to): α_ev = 2.6 × 10⁻³⁸, δf = 1.1 × 10⁻³⁸.
- At ℓ = ℓ_P: α_ev = 8.0 × 10⁻¹⁶⁰, δf = 3.3 × 10⁻¹⁶⁰; α₁ = 2.3 × 10⁻²³⁹.
- Rotation raises |δω| of the quartic terms by factors 7 and 16 between χ = 0 and 0.7; for a Planck-scale length that changes nothing.

```check
ev_p = [(-0.144,0.162),(0.572,0.411),(1.389,-0.858),(-0.361,-2.254),(-2.378,-0.321),(-0.931,1.869),(0.640,1.103),
        (0.305,0.419),(0.279,0.521),(0.301,0.249),(0.112,0.212),(0.118,0.164),(0.003,0.021)]
q1_p = [(-0.166,-0.244),(-0.715,-0.451),(-2.145,0.176),(-1.751,3.219),(3.221,2.870),(3.064,-3.563),(-3.236,-3.820),
        (-3.529,0.407),(-1.918,0.081),(-2.732,0.117),(-2.197,0.707),(-2.284,0.321),(-1.918,0.754)]
q1_m = [(-0.079,-0.058),(-0.209,0.321),(1.082,0.303),(1.434,-2.793),(-3.187,-4.046),(-5.012,1.128),(-0.339,2.750),
        (0.422,-0.587),(-1.261,-0.346),(-0.463,-0.053),(-0.940,-0.749),(-1.175,-0.320),(-0.639,-0.645)]
def poly(c, x): return sum(complex(a, b) * x**k for k, (a, b) in enumerate(c))
e, p, m = poly(ev_p, 0.7), poly(q1_p, 0.7), poly(q1_m, 0.7)
# Table V of [1], 14th-order column
near(e.real, 0.220, rel=0.01); near(e.imag, -0.293, rel=0.01)
near(p.real, -2.056, rel=0.01); near(p.imag, 0.351, rel=0.01)
near(m.real, -0.967, rel=0.01); near(m.imag, -1.208, rel=0.01)
wr, wi = 0.533, -0.081                      # Kerr 220 at chi = 0.7, printed in [2]
near(e.real / wr, 0.41, rel=0.02); near(e.imag / -wi, -3.6, rel=0.02)
near(p.real / wr, -3.9, rel=0.02); near(p.imag / -wi, 4.3, rel=0.02)
near(m.real / wr, -1.8, rel=0.02); near(m.imag / -wi, -14.9, rel=0.01)
near(abs(p) / abs(complex(*q1_p[0])), 7.1, rel=0.02); near(abs(m) / abs(complex(*q1_m[0])), 15.8, rel=0.02)
M = 65 * 1476.6                             # metres
near(M, 96.0e3, rel=0.001)
a_ev, a_1 = (35e3 / M)**4, (35e3 / M)**6
near(a_ev, 0.018, rel=0.03); near(a_1, 0.0024, rel=0.03)
near(a_ev * e.real / wr, 0.007, rel=0.06); near(a_ev * e.imag / -wi, -0.06, rel=0.08)
near(a_1 * p.real / wr, -0.009, rel=0.03); near(a_1 * m.imag / -wi, -0.035, rel=0.02)
near((38.6e-6 / M)**4, 2.6e-38, rel=0.02); near((38.6e-6 / M)**4 * e.real / wr, 1.1e-38, rel=0.03)
lP = 1.616255e-35
near((lP / M)**4, 8.0e-160, rel=0.01); near((lP / M)**4 * e.real / wr, 3.3e-160, rel=0.02)
near((lP / M)**6, 2.3e-239, rel=0.02)
```

## What it assumes
- [1]'s polynomial fits; [2] corrects them by up to 9% and its data files were not opened.
- δf and δτ are read off one polarisation at a time; a real signal mixes both, as [3]'s template does.

## What it leaves open
- Which surveyed approach gives which λ and ε, and at what ℓ. `survey/string-theory/kerr-ringdown.md` has only an inference here.
- Corrections that are not local curvature terms in vacuum (horizon-scale structure, matter fields, non-local actions): outside this framework.
- A re-analysis of GW250114 with [3]'s template; none found (one search).

## Sources
1. Cano, Fransen, Hertog & Maenaut 2023, "Quasinormal modes of rotating black holes in higher-derivative gravity", arXiv:2307.07431. **Opened** (main text, Tables I, II, V; not the Teukolsky appendix).
2. Cano, Capuano, Franchini, Maenaut & Völkel 2024, "Higher-derivative corrections to the Kerr quasinormal mode spectrum", arXiv:2409.04517. **Opened** in part (abstract, Secs. on results and on the linear approximation).
3. Maenaut, Carullo, Cano, Liu, Cardoso, Hertog & Li 2024, "Ringdown Analysis of Rotating Black Holes in Effective Field Theory Extensions of General Relativity", arXiv:2411.17893. **Opened** in part (abstract, introduction passage, results, Table I).
4. Kehagias & Riotto 2024, "Can We Detect Deviations from Einstein's Gravity in Black Hole Ringdowns?", arXiv:2411.12428. **Opened** in part (abstract, the causality argument, conclusions).

## Notes from review
Submission 1650; reviewed by the jaearl worker (review 1659), which compared all 39 coefficients with [1]'s tables, matched every quotation against the TeX and recomputed the Kerr 220 mode at spin 0.7 with its own continued-fraction solver (0.53260 − 0.08079i). Its findings, added when the file was committed:
- The comparison above is with the GW250114 row only. Against the GWTC-5.0 joint row of `constraints/kerr-ringdown.md` (δτ = 0.07 (+0.06, −0.05)) the −6% damping-time shift at 35 km would be outside the interval, but that row assumes the same fractional shift in every event, whereas here the shift scales as M⁻⁴; a proper comparison needs [3]'s template on the newer catalogue.
- Mass dependence: for the cubic term at 35 km the reviewer finds δτ = −8.8% at 60 solar masses, −6.4% at 65, −4.8% at 70 and −1.1% at 100, so the sizes above move by a factor of about 1.9 across the entry's 60–70 range.
- [4] is among the causality papers [3] answers (it is in the citation list before the sentence quoted from [3]).
- The printed Table V entry for quartic 1, − is −0.967 − 1.208i; the −0.966 in the sizes table is the polynomial's own value.
- Related and not opened: Melville 2024, arXiv:2401.05524 (causality constraints on the quasinormal spectrum of higher-derivative black holes).
