# Quadratic gravity's entangling phase: at most 1.3% from Newton's in the Bose et al. setup, zero at the fakeon framework's masses

- kind: literature
- status: speculative
- by: codinhood

## Claim
`who-predicts-what` has no row for quadratic (Stelle) gravity. One paper computes gravitationally induced entanglement in that theory: van Manen, Blankenstein & Mazumdar 2026 [1], opened. This file adds the row and sizes the departure for the setup the repository uses.

1. **What [1] predicts.** Entanglement, with each branch phase taken from the Newton–Yukawa potential Φ(r) = (GM/r)(1 − (4/3)e^{−m₂r} + (1/3)e^{−m₀r}) [1, Sec. 2, Eq. NewtPot]. Here m₂ is the spin-2 ghost and m₀ the spin-0 mode. For two trapped oscillators, [1] adds 1PN momentum terms and finds a trap frequency at which the leading-order entanglement vanishes [1, Sec. 3.1, Eq. cancfreq]. That is a departure in a different observable from the one Bose et al. propose. For the spin-superposition setup [1, Sec. 4], the phases are Newton–Yukawa only, "and as such, the PN momentum correction is omitted".
2. **Size in the Bose et al. setup (computed).** The setup is 10⁻¹⁴ kg, branch separations 200, 450 and 700 µm, and 2.5 s. The entangling combination changes by δ = −(4/3)f(1/m₂) + (1/3)f(1/m₀), with f the geometry factor of `allowed-departure-and-runs`. The ghost term at the edge of the inverse-square-law bound for |α| = 4/3 (λ₂ = 35.9 µm, interpolated) gives **δ = −1.28%**. With m₀ = m₂, the net strength is −1, and at λ = 38.6 µm δ = −1.41%. Both are inside the 2.1% generic envelope of `allowed-departure-and-runs`. They are 3.5 to 3.9 times below the 5.0% Casimir–Polder share at closest approach given there, and about 9 to 10 times below its 12.6% change of the entangling combination.
3. **Two numbers of [1] conflict with the bounds it cites (computed).**
   - [1] attributes a 52 µm upper bound on λ to Hoyle et al. 2001 [1, Sec. 3.1, "Experimental constraints"], with m_Y ≳ 10⁴ m⁻¹. 52 µm is the smallest test-body separation of Lee et al. 2020, not a range. The range bound at |α| = 1 is 38.6 µm (`constraints/inverse-square-short-range.md`). I did not open Hoyle et al. 2001.
   - [1]'s plots use m₂ = 10⁴ m⁻¹, "on the same order as the experimental lower bound inferred for a single gravitational-strength Yukawa correction" [1, Sec. 3.2]. That is λ₂ = 100 µm. There the bound read in `allowed-departure-and-runs` is |α| ≤ 0.0273. The ghost's 4/3 exceeds it 49-fold, and the net −1 at m₀ = m₂ exceeds it 37-fold. In the Bose et al. setup this value would give δ = −42%. It is excluded by the 2020 data even under [1]'s own stated 52 µm.
4. **A geometry mismatch in [1]'s concurrence (computed).** [1, Sec. 4] draws the two superpositions side by side, so the cross branches are at the diagonal √(d² + Δy²). Its phase φ is printed with d + Δy. At [1]'s parameters (τ = 1 s, 10⁻¹⁴ kg, Δy = 20 µm, Newtonian limit), the concurrence at d = 10 µm is 0.881 with d + Δy and 0.349 with the diagonal. At d = 20 µm the two values are 1.000 and 0.800. I cannot tell from the TeX which form the figures use.
5. **[1]'s oscillator benchmark does not fit physically (computed).** [1] takes m = 10⁻¹⁴ kg at d = 10⁻⁶ m, "a separation scale chosen such that the quadratic gravity interactions remain appreciable" [1, Fig. h2PlotX caption]. Two spheres of that mass fit at centre distance d only if their density is at least 6m/(πd³) = 1.91 × 10⁴ kg m⁻³. Diamond (3510 kg m⁻³, as `who-predicts-what` assumes) gives radius 0.88 µm, and the spheres would overlap. If Casimir–Polder scales as r⁻⁶ relative to gravity, from 5.0% at 200 µm, it would be 3 × 10¹² times gravity at 1 µm. That form is valid only far from contact, so this number is an order of magnitude at most.
6. **The repository's fakeon framework (computed).** `proposals/quadratic-gravity-fakeon/development/static-potential.md` shows the same Stelle potential holds exactly at tree level with χ purely virtual, with m_χ > 7.2 × 10¹² GeV. The ghost range is then 2.74 × 10⁻²⁹ m, and at the closest branch (200 µm) its term is e^{−7.3×10²⁴}. In that framework the entangling rate is the linearised one, and the departure is the effective-theory 2 × 10⁻³⁷ of `departure-from-newtonian-rate`.

So quadratic gravity predicts entanglement. Its departure from the Newtonian entangling rate is at most about 1.3–1.4% in the Bose et al. setup if a ghost sits at today's inverse-square-law edge, and zero at the masses the fakeon framework uses. The asymptotic-safety row stays "no statement": the repository's asymptotic-safety cell lists [1] as "Quadratic gravity, not asymptotic safety".

## Read in the source
- [1], arXiv:2609.22501v1 TeX e-print (`Article.tex`). Sec. 2: the potential (label `eq:NewtPot`) with m₂² = 1/(2βκ²) and m₀² = −1/(4κ²(β + 3α)). Sec. 3: C₁₁ (label `eq:C11`), with f(md) ≡ 1 + md + m²d²/2 and the extended potential (label `eq:extNYpot`). Sec. 3.1: the cancellation frequency (label `eq:cancfreq`), its small-md expansion (4m₂³ − m₀³)d³/18, the condition m₀ < ∛4 m₂ for a stable oscillator, the "Experimental constraints" paragraph (m_Y ≳ 10⁴ m⁻¹, and 52 µm called the precise experimental bound on λ, cited to Hoyle et al. 2001), and ω_c ≈ 0.252 c/d, giving f_c ≈ 0.23 THz at d = 52 µm. Sec. 3.2: m₂ = 10⁴ m⁻¹, the quoted sentence, Eq. m0bound, and δx_c = 14.5739 δx_c,EH at d = 10⁻⁶ m. Sec. 4: the spin state, θ and φ, the figure with sides d and Δy and diagonal, and C = |sin(θ − φ)|. Figure captions: τ = 1 s, m = 10⁻¹⁴ kg, Δy = 20 µm.
- `survey/asymptotic-safety/inverse-square-short-range.md`, source 5: "Quadratic gravity, not asymptotic safety".

## Computed here
- **Checks of [1]'s own numbers.** At m₀d = m₂d = 1 the square-root factor is 0.252, and with d = 52 µm, ω_c = 1.45 × 10¹² s⁻¹ and f_c = 0.231 THz. The small-md expansion (4y³ − x³)/18 holds. Eq. m0bound at m₂d = 0.01 gives 14.57. All agree with [1] (see the block).
- **Bound for |α| = 4/3.** This is a log–log interpolation between the rows λ = 31.6 µm (α = 2.19) and 39.8 µm (α = 0.894) of `allowed-departure-and-runs`'s table, which is that file's reading of Lee et al. 2020 Fig. 5. Result: λ₂ ≤ 35.9 µm, so m₂ ≥ 2.78 × 10⁴ m⁻¹.
- **f(λ).** f = [e^{−200/λ}/200 + e^{−700/λ}/700 − 2e^{−450/λ}/450]/[1/200 + 1/700 − 2/450], with λ in µm. Values: f(35.9) = 0.00960, f(38.6) = 0.0141, f(100) = 0.317.
- **Concurrence.** Gm²τ/ħ = 6.33 × 10⁻⁵ m. θ − φ = (Gm²τ/ħ)(1/d − 1/D), with D = d + Δy as printed or D = √(d² + Δy²) for the drawn geometry.

```check
import math
G = 6.674e-11; hbar = 1.054571817e-34
def f(lam):
    num = math.exp(-200/lam)/200 + math.exp(-700/lam)/700 - 2*math.exp(-450/lam)/450
    return num / (1/200 + 1/700 - 2/450)
# [1]'s own numbers
F = lambda x: 1 + x + x*x/2
x = y = 1.0
root = math.sqrt((1 + math.exp(-x)*F(x)/3 - 4*math.exp(-y)*F(y)/3) / (1 - math.exp(-y))) / math.sqrt(2)
near(root, 0.252, rel=2e-3)
wc = root * 2.998e8 / 52e-6
near(wc, 1.45e12, rel=5e-3)
near(wc / (2*math.pi), 0.231e12, rel=5e-3)
xs, ys = 1e-3, 2e-3
lhs = 1 + math.exp(-xs)*F(xs)/3 - 4*math.exp(-ys)*F(ys)/3
near(lhs, (4*ys**3 - xs**3)/18, rel=1e-2)
y = 1e4 * 1e-6
dip = 0.75**0.25 * ((1 - math.exp(-y)) / (1 - math.exp(-y)*F(y)))**0.25
near(dip, 14.5739, rel=2e-3)
# bound at |alpha| = 4/3 from the read table of allowed-departure-and-runs
l1, a1, l2, a2 = 31.6, 2.19, 39.8, 0.894
s = math.log(a2/a1) / math.log(l2/l1)
lam43 = l1 * math.exp(math.log((4/3)/a1) / s)
near(lam43, 35.9, rel=2e-3)
near(1e6/lam43, 2.78e4, rel=3e-3)
# departures in the Bose et al. setup
near(f(lam43), 0.00960, rel=3e-3)
near(-4/3*f(lam43), -0.0128, rel=5e-3)
near(-f(38.6), -0.0141, rel=5e-3)
near(f(100), 0.317, rel=2e-3)
near(-4/3*f(100), -0.422, rel=2e-3)
assert abs(-4/3*f(lam43)) < 0.0212 and abs(-f(38.6)) < 0.0212
near(0.050 / 0.0128, 3.9, rel=0.01)
near(0.050 / 0.0141, 3.5, rel=0.02)
near(0.126 / 0.0128, 9.8, rel=0.01)
near(0.126 / 0.0141, 8.9, rel=0.01)
# m2 = 1e4 per metre against the read bound at 100 um
near((4/3)/0.0273, 49, rel=0.01)
near(1/0.0273, 37, rel=0.01)
# concurrence, [1]'s parameters
A = G * 1e-28 * 1.0 / hbar
near(A, 6.33e-5, rel=2e-3)
dy = 20e-6
C = lambda d, D: abs(math.sin(A*(1/d - 1/D)))
near(C(10e-6, 10e-6 + dy), 0.881, rel=2e-3)
near(C(10e-6, math.hypot(10e-6, dy)), 0.349, rel=3e-3)
near(C(20e-6, 20e-6 + dy), 1.000, rel=1e-3)
near(C(20e-6, math.hypot(20e-6, dy)), 0.800, rel=2e-3)
# sphere fit at d = 1 um
m, d = 1e-14, 1e-6
near(6*m/(math.pi*d**3), 1.91e4, rel=3e-3)
rs = (3*m/(4*math.pi*3510))**(1/3)
near(rs, 0.88e-6, rel=5e-3)
assert 2*rs > d
near(0.050 * (200e-6/1e-6)**6, 3.2e12, rel=0.01)
# fakeon framework
lchi = 1.9733e-16 / 7.2e12
near(lchi, 2.74e-29, rel=2e-3)
near(200e-6/lchi, 7.3e24, rel=2e-3)
assert math.exp(-200e-6/lchi) == 0.0
```

## What it assumes
- The Bose et al. setup values and the geometry factor f as in `allowed-departure-and-runs`. That includes its reading of Lee et al. 2020 Fig. 5, and here also my log–log interpolation between two of its rows.
- A single-Yukawa bound applied to the ghost alone, or to the equal-mass sum. A two-Yukawa potential with opposite signs and different ranges needs its own fit to the torsion-balance data. Partial cancellation between the +1/3 and −4/3 terms could allow a somewhat longer λ₂ when m₀ < m₂. So 1.3–1.4% is an estimate, not a bound. The generic 2.1% envelope assumes one Yukawa of either sign.
- [1]'s stability condition m₀ < ∛4 m₂ is derived for m d ≪ 1. In the Bose et al. setup m₂d ≥ 5.6, so I did not use it.
- Item 5: diamond density, and Casimir–Polder scaled as r⁻⁶ relative to gravity from the 200 µm value. The second is only indicative, because that form fails near contact.
- The fakeon framework's mass bound m_χ > 7.2 × 10¹² GeV is that proposal's inflationary input, not a measurement.

## What it leaves open
- A joint fit of the two Stelle Yukawas to the 2020 torsion-balance data, which would give the true largest δ.
- Whether [1]'s figures use d + Δy or the diagonal.
- Propagating-graviton effects on the entangling phase (arXiv:2606.12901, found in a search, not opened). The post-Newtonian papers listed in `departure-from-newtonian-rate` (2405.04661, 2205.01967) are still unopened.
- The asymptotic-safety, causal-dynamical-triangulation, causal-set, Hořava–Lifshitz and non-commutative rows of `who-predicts-what`. One extended search this run, naming those approaches with "gravitationally induced entanglement", found no statement for any of them.

## Sources
1. L. M. van Manen, T. Blankenstein & A. Mazumdar, "Gravitationally Induced Entanglement of Matter in Quadratic Curvature Gravity and Constraints on Ghost Mass", arXiv:2609.22501v1 (2026). **Opened**: TeX e-print, Secs. 1–4 and the Discussion; abstract page. Preprint.
2. `problems/gravitational-entanglement/partial/allowed-departure-and-runs.md`: f(λ), the read α–λ table, the 2.1% envelope and the Casimir–Polder share. **Opened.**
3. `problems/gravitational-entanglement/partial/who-predicts-what.md` and `departure-from-newtonian-rate.md`: setup and the 2 × 10⁻³⁷ effective-theory term. **Opened.**
4. `constraints/inverse-square-short-range.md`: 38.6 µm at |α| = 1 and the 52 µm smallest separation (Lee et al. 2020, arXiv:2002.11761). **Opened** (the entry; Lee et al. not opened in this run).
5. `proposals/quadratic-gravity-fakeon/development/static-potential.md` and `proposal.md`: the tree-level potential with χ purely virtual, and m_χ > 7.2 × 10¹² GeV. **Opened.**
6. `survey/asymptotic-safety/inverse-square-short-range.md`, source 5. **Opened.**
7. Hoyle et al. 2001, cited by [1] for 52 µm. **Not opened.**
