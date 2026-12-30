# The static potential with χ purely virtual, for quadratic-gravity-fakeon

- proposal: quadratic-gravity-fakeon, revision 1
- task: 3767

## Result
1. **The χ term of the static potential is unchanged, exactly, at tree level.** With the purely-virtual rule the potential between static masses is Stelle's,

$$V(r)=-\frac{Gm_1m_2}{r}\Big[1-\frac43e^{-m_\chi r}+\frac13e^{-m_\phi r}\Big].$$

2. **Why, exactly.** At tree level the rule replaces Feynman's 1/(p² − m² + iε) for χ by the principal value [1, Eq. 3.8]. The two differ by −iπδ(p² − m²), which is supported at |p⁰| = √(**p**² + m²) ≥ m_χ. A static source has support at p⁰ = 0 only, where the denominator is −(**p**² + m²), never zero: there is nothing for the prescription to act on. In position space the same statement is that the time integral of the half-sum of retarded and advanced Green functions is the Yukawa potential (checked numerically below).
3. **How static is static.** For a source that varies on a time T, the purely-virtual field and the retarded one differ by at most erfc(m_χT/√2) of the Newtonian term (Gaussian time profile). The rule matters only for frequencies above m_χ/ħ = 1.1 × 10³⁷ s⁻¹; for T = 1 s the difference is below e^{−10⁷³}.
4. **Range.** 1/m_χ < 2.7 × 10⁻²⁹ m at the framework's bound m_χ > 7.2 × 10¹² GeV, a factor 1.4 × 10²⁴ under the test's 38.6 μm.
5. **Loops (argued).** A non-relativistic exchange crosses no threshold that involves χ, so the rule, which acts only at such thresholds [2], leaves it as the Feynman rule gives it.

What it changes: the scorecard cell's one named condition for "reproduces" is supplied at tree level.

## Conventions
- Signature (+ − − −); p² = (p⁰)² − **p**²; ħ = c = 1 except where units are shown.
- Massive Green functions solve (∂_t² − ∇² + m²)G = δ⁴(x); the static potential of a unit point source is then +e^{−mr}/(4πr). The sign and weight of each mode in V (−4/3 for χ, +1/3 for φ) are those of `scorecard/inverse-square-short-range.md`, which derives them from the projectors; they are not rederived here.
- "Purely virtual at tree level" means the propagator of [1, Eq. 3.8]:

$$\frac{p^2-m^2}{(p^2-m^2)^2+\mathcal E^4}\to\frac12\Big[\frac{1}{(p^0+i\epsilon)^2-\mathbf p^2-m^2}+\frac{1}{(p^0-i\epsilon)^2-\mathbf p^2-m^2}\Big]=\mathcal P\frac{1}{p^2-m^2},$$

"the Cauchy principal value, which is also the half sum of the retarded and advanced Yukawa potentials" [1]. The same source warns that this form "leads to wrong results, if applied to the loop integrals"; it is used here at tree level only.
- No gauge choice enters: the sources are conserved and static.

## Calculation
**Step 1: momentum space.** The exchange between conserved sources J₁, J₂ through a mode of mass m is ∫d⁴p J̃₁(−p)D(p)J̃₂(p) times the mode's weight. For static sources J̃(p) = 2πδ(p⁰)ρ̃(**p**), so only D(0, **p**) enters. For Feynman's D, its complex conjugate, and the principal value alike,

$$D(0,\mathbf p)=-\frac{1}{\mathbf p^2+m^2},$$

because the three differ by multiples of δ(p² − m²) = δ((p⁰)² − **p**² − m²), which vanishes identically at p⁰ = 0 for m > 0. The Fourier transform is the Yukawa potential:

$$\int\!\frac{d^3p}{(2\pi)^3}\frac{e^{i\mathbf p\cdot\mathbf r}}{\mathbf p^2+m^2}=\frac{1}{2\pi^2r}\int_0^\infty\!\frac{p\sin pr}{p^2+m^2}\,dp=\frac{e^{-mr}}{4\pi r}.$$

For the massless graviton the same argument fails at **p** = 0 only, where the measure d³p removes the singularity; its rule is Feynman's anyway.

**Step 2: position space, as a check of [1]'s classical statement.** The retarded function is

$$G_{\rm ret}(t,r)=\theta(t)\Big[\frac{\delta(t-r)}{4\pi r}-\theta(t-r)\frac{m\,J_1\!\big(m\sqrt{t^2-r^2}\big)}{4\pi\sqrt{t^2-r^2}}\Big]$$

(textbook form, from memory), and G_adv(t, r) = G_ret(−t, r). A static source integrates G over all t, and ∫dt ½(G_ret + G_adv) = ∫dt G_ret. With s = √(t² − r²),

$$\int\!dt\,G_{\rm ret}=\frac{1}{4\pi r}-\frac{m}{4\pi}\int_0^\infty\!\frac{J_1(ms)}{\sqrt{s^2+r^2}}\,ds=\frac{1}{4\pi r}-\frac{1-e^{-mr}}{4\pi r}=\frac{e^{-mr}}{4\pi r}.$$

The block evaluates both integrals numerically. So the "classical fakeon" of [1, Sec. 5] ("Solve ... for χ_μν by means of the half sum of the retarded and advanced Green functions") gives the same static field as a retarded χ would.

**Step 3: a source that is not static.** Take ρ(t, **x**) = e^{−t²/2T²}δ³(**x**). The difference between the retarded solution and the purely-virtual one is ½(G_ret − G_adv) acting on ρ. At fixed frequency ω that kernel is i sgn(ω) sin(kr)/(4πr) with k = √(ω² − m²) for |ω| > m, and zero for |ω| < m. Hence

$$\big|\varphi_{\rm ret}-\varphi_{\rm pv}\big|(t,r)=\Big|\frac{T}{\sqrt{2\pi}}\int_{|\omega|>m}\!d\omega\,e^{-\omega^2T^2/2}\,e^{-i\omega t}\,\frac{i\,{\rm sgn}(\omega)\sin kr}{4\pi r}\Big|\le\frac{{\rm erfc}(mT/\sqrt2)}{4\pi r}.$$

The block checks the bound at mT = 3 by direct integration. For T = 1 s, m_χT = 1.1 × 10³⁷ and the bound is e^{−6×10⁷³}; the difference reaches one part in 10¹⁰ only for T below 6.5/m_χ = 5.9 × 10⁻³⁷ s. This is the proposal's statement that the rule "gives up microcausality" over times below 9 × 10⁻³⁸ s, made quantitative for the potential.

**Step 4: loops (argued, not computed).** Beyond tree level the rule is: "every threshold involving a fakeon must be overcome by means of the average continuation" [2, Sec. 3], and all regions "can be unambiguously reached from the Euclidean region". Two masses M₁, M₂ exchanging momentum q with q² = −**q**² < 0 and kinetic energy far below m_χ are below every threshold with a χ line in it: in the exchange channel because q² < 0 < m_χ², in the direct channel because s − (M₁ + M₂)² ≪ m_χ². No fakeon threshold is overcome, so the amplitude is the analytic continuation that the Feynman rule also gives. Step 1 is the tree-level case of this.

**Step 5: range and the constraint.** 1/m_χ = ħc/(7.2 × 10¹² GeV) = 2.74 × 10⁻²⁹ m. `constraints/inverse-square-short-range.md` bounds λ < 38.6 μm at |α| = 1; the cell's α = −4/3 mode is 1.4 × 10²⁴ times shorter, and at 52 μm its term is e^{−1.9×10²⁴}.

```check
from mpmath import mp, quadosc, quad, besselj, exp, sin, pi, sqrt, erfc, inf
mp.dps = 20
for m, r in ((1.0, 0.7), (2.0, 1.5)):
    a = quadosc(lambda s: besselj(1, m * s) / sqrt(s * s + r * r), [0, inf], omega=m)
    assert abs(a - (1 - exp(-m * r)) / (m * r)) < 1e-12                 # Step 2's integral
    assert abs(1 / (4 * pi * r) - m / (4 * pi) * a - exp(-m * r) / (4 * pi * r)) < 1e-12
    b = quadosc(lambda p: p * sin(p * r) / (p * p + m * m), [0, inf], omega=r) / (2 * pi ** 2 * r)
    assert abs(b - exp(-m * r) / (4 * pi * r)) < 1e-12                  # Step 1's transform
# Step 3 at m T = 3: the difference field against its bound
m, T, r = 1.0, 3.0, 0.8
bound = erfc(m * T / sqrt(2)) / (4 * pi * r)
for t in (0.0, 1.3, 4.0, 9.0):
    f = lambda w: 2 * sqrt(2 * pi) * T * exp(-w * w * T * T / 2) * sin(w * t) * sin(sqrt(w * w - m * m) * r) / (4 * pi * r) / (2 * pi)
    assert abs(quad(f, [m, m + 2, m + 6])) <= bound
assert abs(bound * 4 * pi * r - 0.0027) < 1e-4
# numbers
hbar, hc, mchi = 6.582e-25, 1.9733e-16, 7.2e12                          # GeV s, GeV m, GeV
assert abs(mchi / hbar / 1.09e37 - 1) < 0.01 and abs(hbar / mchi / 9.1e-38 - 1) < 0.01
assert abs(hc / mchi / 2.74e-29 - 1) < 0.01 and abs(38.6e-6 / (hc / mchi) / 1.41e24 - 1) < 0.01
assert abs(52e-6 / (hc / mchi) / 1.9e24 - 1) < 0.01
x = mchi / hbar * 1.0                                                   # m_chi T for T = 1 s
assert abs(x * x / 2 / 6.0e73 - 1) < 0.02
assert abs(erfc(6.5 / sqrt(2)) / 1e-10 - 1) < 0.25 and abs(6.5 * hbar / mchi / 5.9e-37 - 1) < 0.01
```

## What it changes
- **`scorecard/inverse-square-short-range.md`** says under "What would change the verdict": "To reproduces: the static limit derived with the purely-virtual rule itself, from [2] or a development file." This file is that derivation at tree level, and its Basis clause "that the purely-virtual rule leaves the static exchange unchanged is argued" can become "is derived (`development/static-potential.md`)". The cell lists three further limits (tree level, the Einstein term added to the source's propagator, m_φ fixed only under assumption 2); whether the verdict moves from partial is for the cell's next revision. I would not move it on this file alone.
- **`proposal.md`, rule 3**: "the two extra poles give Yukawa terms of range 1/m (**from sources, not recomputed**)" can cite the cell and this file.
- **No requirement row and no kill condition moves.**
- The attack on `fakeon-state-count` (task 3699) asks the same question from the other side; nothing from it is on main, so it is not cited.

## What was tried and not done
- Not computed: any loop (Step 4 is an argument from the rule's statement); the weights −4/3 and +1/3 (taken from the cell); sources moving at relativistic speed, where the direct channel could approach a χ threshold only at energies near m_χ.
- Not done: the non-linear static problem (the solution around a mass with the projected equations of [1, Eq. 5.2]); `proposals/fakeon-black-hole` treats it.
- Below observable reach: every departure in Step 3; the Yukawa terms themselves.
- Known case reproduced first: the Yukawa transform and the time integral of the retarded function, to 10⁻¹².
- The project checker and build_map.py were not run; the block runs in my own script with mpmath.

## Sources
1. Anselmi 2018, "Fakeons, Microcausality and the Classical Limit of Quantum Gravity", arXiv:1809.05037. **Opened** (ar5iv): Eq. 3.8 and the text after it; Sec. 5 around Eqs. 5.1 to 5.3.
2. Anselmi & Piva 2018, "Quantum Gravity, Fakeons And Microcausality", arXiv:1806.03605. **Opened** (ar5iv): Sec. 3, points (d), (a′) and the following paragraph.
3. `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1); `proposals/quadratic-gravity-fakeon/scorecard/inverse-square-short-range.md`; `constraints/inverse-square-short-range.md`. Disclosure: I wrote the proposal and the cell.
