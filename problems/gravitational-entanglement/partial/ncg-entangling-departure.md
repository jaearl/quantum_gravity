# Non-commutative geometry's row in the two-mass experiment: zero departure at the approach's own scales, about 1.3% or 4 × 10⁻⁵ only at the edge of the short-range bounds

- kind: step
- status: reviewed
- by: codinhood

## Claim
`who-predicts-what` lists non-commutative geometry as "not addressed (no statement found in one search)". A second search this run (see Notes) again found no paper on non-commutative geometry and the two-mass experiment. This file fills in the departure size the problem asks for (part 2), strand by strand, using the potentials the approach does print. It does not supply a statement that the approach predicts entanglement.

1. **Spectral action (Connes' strand): one Yukawa with α = −4/3, and its range is fixed.** The weak-field potential is Φ = −(GM/r)[1 − (4/3)e^{−βr}] with β² = 5π²/(6κ²f₀) (`survey/non-commutative-geometry/inverse-square-short-range.md`, from Lambiase, Sakellariadou & Stabile 2013). The spectral action fixes f₀ through the gauge kinetic terms: f₀ = π²/(2g²) = π/(8α₂(Λ)) ≈ 18.45 at Λ = 1.1 × 10¹⁷ GeV [1, Sec. 5.5]. Its Weyl coefficient is α₀ = −3f₀/(10π²) [1, Eq. list]. Computed from these: β = √(5π/(48 f₀))/ℓ_P = 0.1332/ℓ_P, so **1/β = 1.21 × 10⁻³⁴ m**. Equivalently β = √(5g²/(24π))/ℓ_P, so the range is set by the unified gauge coupling. At the closest branch (200 µm) the Yukawa exponent is 1.6 × 10³⁰, and **the departure from the Newtonian entangling phase is zero** to any accuracy. [1] says the same in words: "The Weyl curvature term does not affect gravity at low energies, due to the smallness of the Planck length."
2. **Running does not rescue a visible range.** [1, Sec. 5.5] runs the Weyl coupling η (the coefficient of C²/(2η)) and finds it "does not vary by more than a single order of magnitude between the Planck scale and infrared energies". That moves 1/β by at most √10, to 3.8 × 10⁻³⁴ m (computed). Putting the range at the inverse-square-law edge for |α| = 4/3 (λ = 35.9 µm, as interpolated in `quadratic-gravity-prediction`) needs f₀ = 1.6 × 10⁶⁰, that is 8.8 × 10⁵⁸ times [1]'s value, or g² = 3 × 10⁻⁶⁰ (computed).
3. **If β is treated as free, the bound applies directly.** Unlike Stelle gravity, the spectral action has one Yukawa term at the order of [1]'s expansion (no R² term: [1, Eq. rescaledbosaction] has R, C², R*R*, a constant, and the gauge and Higgs terms), so a single-Yukawa torsion-balance bound applies without the two-term cancellation caveat of `quadratic-gravity-prediction`. At that edge the entangling combination changes by **δ = −1.28%**, the ghost-only number of `quadratic-gravity-prediction` (computed again in the block). Lambiase et al.'s own bound, β ≳ 10⁴ m⁻¹, would allow δ = −42%; it rests on older data (`inverse-square-short-range` cell, "Against the entry's newer bound"). This item is conditional on dropping [1]'s f₀; item 1 is the approach's number.
4. **Smeared-source strand (non-commutative spacetimes): an Erf potential.** Gruppuso [2] computes the potential exactly with a Gaussian-damped propagator e^{−θk²}/k² and a source smeared over α: V = −(G_N M/r) Erf(r/(2√(θ+α))) [2, Eq. npotential], and takes α = θ. So the entangling combination falls by the Erf deficit, δ = −[Σ s_i erfc(r_i/L)/r_i]/[Σ s_i/r_i] with L = 2√(2θ). Computed for the Bose et al. setup:
   - at the phenomenological scale Nicolini, Smailagic & Spallucci quote, √θ < 10⁻¹⁶ cm [3, text after Eq. t00], r/L ≥ 7 × 10¹³ and **δ = 0**;
   - Gruppuso's own bound, θ < 10⁻⁸ m² from Newton's law at 200 µm [2], would allow δ = −75%. His criterion (the leading correction term equal to 1, at r/(2√(2θ)) ≈ 0.4576) puts the exact potential 52% below Newton's at 200 µm, so the bound is order-of-magnitude (recomputed: θ = 2.4 × 10⁻⁸ m²);
   - δ = −1% needs √θ = 34.7 µm;
   - at L = 65.2 µm (√θ = 23.1 µm, θ = 5.3 × 10⁻¹⁰ m²) the deficit at 52 µm equals that of an excluded |α| = 1 Yukawa at 38.6 µm (26%). There δ = −3.6 × 10⁻⁵. This is the criterion of `allowed-departure-and-runs` ("suggests, but does not show"), translated to θ.
5. **Cross-check with the infinite-derivative example.** With α = 0, Gruppuso's potential is Erf(r/(2√θ)), the form −(Gm/r) Erf(M_s r/2) that `departure-from-newtonian-rate` takes from Marshman, Mazumdar & Bose, with M_s = θ^{−1/2}. The numbers of item 4 therefore follow from that file's and `allowed-departure-and-runs`' Erf values by λ = 1/M_s = √(2θ) (at α = θ).

So the row becomes: no statement from the approach on entanglement; if its graviton mediates the phase, the departure is zero at the scales the approach itself uses (Planckian 1/β in the spectral action, √θ below 10⁻¹⁸ m for smeared sources). It reaches 1.3% (spectral action) or a few × 10⁻⁵ (smeared source) only with a scale moved to the short-range-test edge.

## Read in the source
- [1] TeX (`mc2.tex`): Sec. 1, the sentence quoted in item 1. Sec. 4 (`rescaledbosaction`, `list`): 1/κ₀² = (96f₂Λ² − f₀c)/(12π²), α₀ = −3f₀/(10π²), τ₀ = 11f₀/(60π²), ξ₀ = 1/12, with action terms R/(2κ₀²) + α₀C² + γ₀ + τ₀R*R*. Sec. 5.5 (`sectgravity`): f₀ = π²/(2g²) = π/(8α₂(Λ)) ≈ 18.45, Λ ≈ 1.1 × 10¹⁷ GeV, τ ≈ 5.1; the β-functions of η, ω, θ; the infrared fixed point η = 0, ω = −0.0228, θ = 0.327; the sentence on η quoted in item 2.
- [2] TeX (`NCNewton_improved2.tex`): Eqs. defprop (a = 1/(4θ)), T00 (f(q²) = Me^{−αq²}), propgk, npotential; the choice α = θ; the large-distance expansion; r_c/(2√(2θ)) ≈ 0.4576; the 200 µm sentence and θ < 10⁻⁸ m²; V(0) = −G_N M/√(2πθ).
- [3] TeX (`ncbh-4.tex`): Eq. t00, ρ_θ = M(4πθ)^{−3/2} exp(−r²/4θ); the sentence that "noncommutativity is not visible at presently accessible energies", with √θ < 10⁻¹⁶ cm; Eq. ncs (the metric with γ(3/2, r²/4θ)).

## Computed here
- β² = 5π/(48 G f₀) in units ħ = c = 1, both from Lambiase et al.'s 5π²/(6κ²f₀) with κ² = 8πG and from −1/(32πGα₀) (`survey/non-commutative-geometry/graviton-mass.md`) with [1]'s α₀; the two agree identically. With f₀ = 18.45: βℓ_P = 0.13318.
- f₀ for a given range: f₀ = 5π/(48 (βℓ_P)²); with β = 1/(35.9 µm), f₀ = 1.61 × 10⁶⁰.
- Geometry as in `allowed-departure-and-runs`: branch separations 200, 700 µm (weight +1) and 450 µm (weight −2). Yukawa factor f(λ) as there; Erf deficit e(L) = Σ s_i erfc(r_i/L)/r_i / Σ s_i/r_i.
- Gruppuso's criterion: e^{−y²} = √π y at y = 0.4576 (0.81107 against 0.81107); exact deficit there erfc(0.4576) = 0.518.
- Nicolini et al.'s weak-field factor, from Eq. ncs: (2/√π)γ(3/2, x²) = erf(x) − (2/√π)x e^{−x²}, x = r/(2√θ). It differs from Gruppuso's Erf only by a Gaussian tail, so at x ~ 10¹⁴ both are 1.

```check
import math
G, hbar, c = 6.6743e-11, 1.054572e-34, 2.99792458e8
lP = math.sqrt(G * hbar / c**3)
near(lP, 1.616e-35, rel=1e-3)
rs = [(200.0, 1), (700.0, 1), (450.0, -2)]
N0 = sum(s / r for r, s in rs)
fy = lambda l: sum(s * math.exp(-r / l) / r for r, s in rs) / N0
fe = lambda L: sum(s * math.erfc(r / L) / r for r, s in rs) / N0
# spectral action: f0 from the gauge normalisation [1]
f0 = 18.45
near(math.pi / (8 * f0), 0.02128, rel=1e-3)
near(math.pi**2 / (2 * f0), 0.2675, rel=1e-3)
bl = math.sqrt(5 * math.pi / (48 * f0))
a0 = -3 * f0 / (10 * math.pi**2)
near(math.sqrt(-1 / (32 * math.pi * a0)), bl, rel=1e-12)
near(math.sqrt(5 * 0.26746895 / (24 * math.pi)), bl, rel=1e-6)
near(bl, 0.1332, rel=1e-3)
near(lP / bl, 1.21e-34, rel=3e-3)
near(200e-6 * bl / lP, 1.65e30, rel=3e-3)
assert math.exp(-200e-6 * bl / lP) == 0.0
near(math.sqrt(10) * lP / bl, 3.8e-34, rel=0.01)
f0e = 5 * math.pi / (48 * (lP / 35.9e-6)**2)
near(f0e, 1.6e60, rel=0.01)
near(f0e / f0, 8.8e58, rel=0.01)
near(math.pi**2 / (2 * f0e), 3.1e-60, rel=0.02)
near(-4/3 * fy(35.9), -0.0128, rel=5e-3)
near(-4/3 * fy(100.0), -0.422, rel=3e-3)
# smeared source [2]: V ~ Erf(r / (2 sqrt(2 theta)))
L = lambda th: 2 * math.sqrt(2 * th) * 1e6
y = 0.4576
near(math.exp(-y * y), math.sqrt(math.pi) * y, rel=1e-4)
near(math.erfc(y), 0.518, rel=2e-3)
near((200e-6 / (2 * y))**2 / 2, 2.4e-8, rel=0.01)
near(-fe(L(1e-8)), -0.745, rel=3e-3)
assert 200e-6 / (2 * math.sqrt(2) * 1e-18) > 7e13
assert fe(2 * math.sqrt(2) * 1e-18 * 1e6) == 0.0
lo, hi = 1.0, 500.0
for _ in range(100):
    mid = (lo + hi) / 2
    if fe(mid) > 0.01: hi = mid
    else: lo = mid
near(lo / (2 * math.sqrt(2)), 34.7, rel=3e-3)
near(math.erfc(52 / 65.2), math.exp(-52 / 38.6), rel=0.01)
near(math.erfc(52 / 65.2), 0.26, rel=0.01)
near((65.2e-6 / 2)**2 / 2, 5.3e-10, rel=0.01)
near(65.2 / (2 * math.sqrt(2)), 23.1, rel=3e-3)
near(-fe(65.2), -3.6e-5, rel=0.02)
# Nicolini et al.'s mass-inside-r factor against Erf
x = 3.0
near(math.erf(x) - 2 * x * math.exp(-x * x) / math.sqrt(math.pi), 0.99956, rel=1e-4)
```

## What it assumes
- That the entangling phase is the static potential between branches, as in `departure-from-newtonian-rate` step 1, and that each strand's graviton mediates it. Neither strand states this. The spectral action is classical: Devastato, Kurkov & Lizzi say "the quantum theory is not well defined" (`survey/non-commutative-geometry/gr-limit.md`, Disputes). Gruppuso's construction is a field theory with a modified propagator, so the inference is closer there, but it is still mine.
- That [1]'s unification-scale f₀ applies at 200 µm, with the running of η as the only change. [1] itself neglects the Higgs coupling to R in that running and calls this something "ought to be taken into account in a finer analysis". The running also makes the R² coefficient nonzero away from Λ (ω → −0.0228). That adds a spin-0 Yukawa whose range is also near the Planck length (not computed).
- For item 3, Lambiase et al.'s potential and the single-Yukawa bound read in `allowed-departure-and-runs` (Lee et al. 2020, Fig. 5), with `quadratic-gravity-prediction`'s log–log interpolation to |α| = 4/3.
- For item 4: [2]'s choice α = θ. If the second mass is smeared too, the two-body scale becomes 2√(θ + 2α) = 2√(3θ) (argued from adding Gaussian exponents; not in [2]), which rescales every θ in item 4 by 2/3. The 26% criterion is a heuristic for an Erf shape, not a fit.
- The Bose et al. setup as in `allowed-departure-and-runs`.

## What it leaves open
- A statement from either strand that the two-mass experiment would show entanglement. The row's "prediction" column stays "not addressed"; only the departure column is filled.
- A fit of the Erf potential to the torsion-balance data, which would turn item 4's heuristic into a bound on θ.
- The order-θ² Moyal corrections ("1/r plus an angle dependent piece", `survey/non-commutative-geometry/newton-quantum-correction.md`), and κ-Minkowski. Neither was sized here.
- The asymptotic-safety, causal-dynamical-triangulation and causal-set rows of `who-predicts-what`.

## Sources
1. Chamseddine, Connes & Marcolli 2006, "Gravity and the standard model with neutrino mixing", Adv. Theor. Math. Phys. 11 (2007) 991, arXiv:hep-th/0610241. **Opened** (TeX e-print): Sec. 1, Sec. 4 (Eq. list), Sec. 5.5.
2. Gruppuso 2005, "Newton's law in an effective non commutative space-time", J. Phys. A 38, 2039, arXiv:hep-th/0502144. **Opened** (TeX e-print, whole text).
3. Nicolini, Smailagic & Spallucci 2006, "Noncommutative geometry inspired Schwarzschild black hole", Phys. Lett. B 632, 547, arXiv:gr-qc/0510112. **Opened** (TeX e-print): Eqs. t00 and ncs and the text between them.
4. Lambiase, Sakellariadou & Stabile 2013, arXiv:1302.2336. **Not opened** in this run; its potential, β formula and β ≳ 10⁴ m⁻¹ are taken from `survey/non-commutative-geometry/inverse-square-short-range.md` and `gr-limit.md`.
5. Figueroa, Gracia-Bondía, Lizzi & Várilly, arXiv:hep-th/9701179. **Opened** in part by the coordinator on 20 December 2026 (TeX l. 246–248): it does call the Chamseddine–Connes Lagrangian neither strictly renormalizable nor unitary in ordinary perturbation theory, citing earlier work. The file first gave the id of another paper, hep-th/9610035 (Lizzi, Mangano, Miele & Sparano).
6. Repository files, **opened**: `partial/who-predicts-what.md`, `partial/departure-from-newtonian-rate.md`, `partial/allowed-departure-and-runs.md`, `partial/quadratic-gravity-prediction.md`, `survey/non-commutative-geometry/inverse-square-short-range.md`, `gr-limit.md`, `graviton-mass.md`, `newton-quantum-correction.md`.

## Notes
- Searches this run: (1) extended, gravitationally induced entanglement with non-commutative spacetime, causal sets or asymptotic safety: no paper on any of the three; (2) standard, published criticism of [1]'s spectral action and its Weyl term: Figueroa et al. (hep-th/9701179; not unitary in ordinary perturbation theory, per the summary) and a note that the cutoff conflicts with Newton's constant; nothing on the size of 1/β or on [1]'s f₀.
