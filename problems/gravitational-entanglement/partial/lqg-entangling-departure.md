# Loop quantum gravity: the qOS effective metric changes the Bose et al. entangling phase by −3 × 10⁻¹⁰⁰; the AOS metric does not apply to the masses

- kind: step
- status: speculative
- by: codinhood

## Claim
This gives a size for the loop-quantum-gravity row of `who-predicts-what`, which so far records only the proponents' "expected to match" statement. It uses the two loop-quantum-gravity effective exterior metrics the repository has opened (`problems/newton-41/partial/lqg-effective-metrics-far-field.md`), reads each as the field of one mass felt by the other, and puts it into the Bose et al. setup (10⁻¹⁴ kg, centres 450 µm apart, superposition 250 µm, τ = 2.5 s; entangling combination φ_LR + φ_RL − φ_LL − φ_RR = 0.314 rad).

1. **Quantum Oppenheimer–Snyder (qOS) exterior [1], flat (k = 0) model.** Its only change to the Newtonian potential is +(α/2)G²M²m/(c²r⁴), α = 16√3πγ³ℓ_P² = 1.166 ℓ_P². The entangling combination changes by the fraction δ = −(α/2)(GM/c²) Σ±r⁻⁴/Σ±r⁻¹ = **−3.3 × 10⁻¹⁰⁰** (it weakens the phase). That is 9 × 10⁻⁶⁴ of the classical order-G² term in the same combination (3.9 × 10⁻³⁷). For these masses the metric has no horizon (M is 5.5 × 10⁻⁷ of the paper's minimum black-hole mass, M_min = 1.81 × 10⁻⁸ kg), but [1] defines it down to r_b = (αGM/2)^(1/3) = 1.0 × 10⁻³⁷ m, far inside the 200 µm closest branch.
2. **Ashtekar–Olmedo–Singh (AOS) exterior [2, 3].** It is outside its stated regime for these masses. [2] says its effective description holds "only if the mass $M$ of the black hole is large, i.e., $GM =: m \gg \lp$" and derives its quantum parameters under "$\delta_{b} \ll 1,\, \delta_{c} \ll 1$ and $m \gg \lp$". The Bose et al. mass has m = 4.6 × 10⁻⁷ ℓ_P, so [2]'s Eq. db-dc gives δ_b = 327 and ε = √(1 + γ²δ_b²) − 1 = 77, where the asymptotic form needs ε ≪ 1. So AOS gives no departure size here: not applicable, rather than zero.
3. **Argued, not derived: AOS cannot be the field of any laboratory body.** For masses where AOS is in regime, its asymptotic term gives a static observer an extra inward acceleration εc²/R (`lqg-effective-metrics-far-field`, item 4), and ε ∝ m^(−2/3). For a 1 kg mass (m = 4.6 × 10⁷ ℓ_P, δ_b = 7.0 × 10⁻³, ε = 1.4 × 10⁻⁶) that is 1.9 × 10¹⁸ times the Newtonian pull at 1 mm, and it exceeds Newton everywhere beyond R = r_S/(2ε) = 5 × 10⁻²² m. Torsion balances see Newton's law at these masses and distances, so if AOS were the exterior of an ordinary body it would be excluded by eighteen orders of magnitude. The paper itself only claims to describe black holes; this item shows that reading it as the static field of matter, as one must to use it for the row, fails.

So loop quantum gravity's row, from effective metrics: entanglement at the linearised rate (the proponents' statement), with a departure of −3 × 10⁻¹⁰⁰ from the flat qOS model, smaller than every other row on main, and no number from AOS.

## Read in the source
- [1] (TeX `gluing_LQC_BH_paper_arXiv2.tex`; a letter without numbered sections). Eq. exteriormetric1: −(1 − 2GM/r + αG²M²/r⁴)dt² + (…)⁻¹dr² + r²dΩ², "where we introduced  the parameter $\alpha=16\sqrt{3}\pi\gamma^3\ell_p^2 $". Eq. rb: the form holds for r ≥ r_b = (αGM/2)^(1/3). Eq. Min: no horizon for M < M_min = (4/(3√3))√α/G; Eq. Min1: M_min = (16γ√(πγ)/(3·3^(1/4))) ℓ_p/G, "of the order of the Planck mass". The metric "coincides with that derived in" Kelly, Santacruz & Wilson-Ewing (not opened). The exterior is glued to a collapsing ball of pressureless dust.
- [2] (TeX `prd-arxiv-v3.tex`), Sec. I: the regime statement quoted in the Claim; Sec. IV.A, before Eq. db-dc: the assumptions quoted in the Claim; Eq. db-dc: δ_b = (√Δ/(√(2π)γ²m))^(1/3), both parameters "go as $m^{-\f{1}{3}}$". Δ = 4√3πγℓ_P² and γ = 0.2375 as transcribed in `lqg-effective-metrics-far-field`.
- [3], Sec. IV.A: asymptotic form g_tt ≈ −(r/r_S)^(2ε)(1 − (r_S/r)^(1+ε)), 1 + ε = (1 + γ²δ_b²)^(1/2), as transcribed in `lqg-effective-metrics-far-field` (not reopened this run).

## Computed here
1. **Setup.** r ∈ {200, 700, 450, 450} µm with signs {+, +, −, −}: Σ±r⁻¹ = 1984 m⁻¹, phase 0.3139 rad (as in `causal-set-entangling-departure`). Σ±r⁻⁴/Σ±r⁻¹ = 2.925 × 10¹¹ m⁻³.
2. **qOS.** With N = 1 − 2GM/(c²r) + α(GM/c²)²/r⁴, the potential of a slow mass m is m c²(N − 1)/2 = −GMm/r + (α/2)G²M²m/(c²r⁴). Relative to Newton at one r: −(α/2)(GM/c²)/r³. GM/c² = 7.43 × 10⁻⁴² m for 10⁻¹⁴ kg; α = 3.05 × 10⁻⁷⁰ m². δ = −(α/2)(GM/c²) × 2.925 × 10¹¹ = −3.31 × 10⁻¹⁰⁰. For equal masses the A-in-B and B-in-A readings agree.
3. **Classical comparison.** The order-G² term 3G(m₁+m₂)/(c²r) of `departure-from-newtonian-rate` gives 3.85 × 10⁻³⁷ in this combination (that file's 2.2 × 10⁻³⁷ is for one distance). Ratio 8.6 × 10⁻⁶⁴.
4. **qOS scales.** M_min = 1.809 × 10⁻⁸ kg (0.83 Planck masses; both forms of [1] agree); M/M_min = 5.5 × 10⁻⁷; r_b = 1.04 × 10⁻³⁷ m.
5. **AOS at 10⁻¹⁴ kg.** m = M/m_P = 4.59 × 10⁻⁷; √Δ/(√(2π)γ²) = 16.08; δ_b = 327.1; ε = 76.7.
6. **AOS at 1 kg.** δ_b = 7.05 × 10⁻³, ε = 1.40 × 10⁻⁶. Static-observer acceleration ratio 2εR/r_S = 1.89 × 10¹⁸ at R = 1 mm; crossover R = r_S/(2ε) = 5.3 × 10⁻²² m. First order in ε holds there: 2ε ln(R/r_S) = 1.54 × 10⁻⁴.

```check
import math
G, hbar, c = 6.6743e-11, 1.054572e-34, 2.997925e8
lP = math.sqrt(G * hbar / c**3)
mP = math.sqrt(hbar * c / G)
gam = 0.2375
a = 16 * math.sqrt(3) * math.pi * gam**3        # alpha / lP^2, [1] Eq. exteriormetric1
near(a, 1.166, rel=1e-3)
alpha = a * lP**2
m, d, dx, tau = 1e-14, 450e-6, 250e-6, 2.5
rs = [d - dx, d + dx, d, d]
sg = [1, 1, -1, -1]
S1 = sum(s / r for s, r in zip(sg, rs))
S4 = sum(s / r**4 for s, r in zip(sg, rs))
near(G * m * m * tau / hbar * S1, 0.3139, rel=1e-3)
near(S4 / S1, 2.925e11, rel=1e-3)
GM = G * m / c**2
near(GM, 7.43e-42, rel=1e-3)
delta = -(alpha / 2) * GM * S4 / S1
near(delta, -3.31e-100, rel=0.01)
S2 = sum(s / r**2 for s, r in zip(sg, rs))
cl = 3 * G * 2 * m / c**2 * S2 / S1
near(cl, 3.85e-37, rel=0.01)
near(-delta / cl, 8.6e-64, rel=0.01)
Mmin = 16 * gam * math.sqrt(math.pi * gam) / (3 * 3**0.25) * mP   # [1] Eq. Min1
near(Mmin, 4 / (3 * math.sqrt(3)) * math.sqrt(a) * mP, rel=1e-9)  # [1] Eq. Min
near(Mmin, 1.809e-8, rel=1e-3)
near(Mmin / mP, 0.831, rel=1e-3)
near(m / Mmin, 5.5e-7, rel=0.01)
near((alpha * GM / 2)**(1 / 3), 1.04e-37, rel=0.01)
Delta = 4 * math.sqrt(3) * math.pi * gam        # area gap / lP^2
k = math.sqrt(Delta) / (math.sqrt(2 * math.pi) * gam**2)
near(k, 16.08, rel=1e-3)
def aos(M):
    db = (k / (M / mP))**(1 / 3)                # [2] Eq. db-dc
    return db, math.sqrt(1 + gam**2 * db**2) - 1
near(m / mP, 4.595e-7, rel=1e-3)
db, e = aos(m)
near(db, 327.1, rel=1e-3)
near(e, 76.7, rel=1e-3)
assert db > 1 and e > 1
db1, e1 = aos(1.0)
near(db1, 7.05e-3, rel=1e-3)
near(e1, 1.40e-6, rel=1e-2)
rS = 2 * G * 1.0 / c**2
near(2 * e1 * 1e-3 / rS, 1.89e18, rel=0.01)
near(rS / (2 * e1), 5.3e-22, rel=0.01)
near(2 * e1 * math.log(1e-3 / rS), 1.54e-4, rel=0.01)
```

## What it assumes
- **One-body metric as two-body potential (assumed).** The field of mass A is taken from a one-body effective metric and B is a slow test mass in it. At order G² this is not unique even classically (`departure-from-newtonian-rate`, "A Potential Ambiguity"); the qOS term is 63 orders below that ambiguity, so the conclusion is unaffected.
- **Collapse exteriors for static bodies (assumed).** [1] derives its metric outside a collapsing dust ball; [2] treats an eternal black hole. Neither paper says its metric is the field of a static microsphere. The qOS number is a reading of [1], not a prediction stated in it.
- **γ = 0.2375**, as both papers use. δ scales as γ³.
- **No graviton.** Both metrics come from spherically symmetric sectors with no propagating gravitons, so they cannot say whether the field is quantum; the entanglement entry rests on the proponents' statement in `who-predicts-what`, not on these metrics.
- Bose et al. geometry as in `who-predicts-what`; Casimir–Polder and phases during splitting are ignored.

## What it leaves open
- A loop-quantum-gravity calculation of the entangling rate itself (spin foams with two matter sources). None found.
- Other effective metrics (Modesto's self-dual black hole, newer covariant polymer models), and Cafaro & Lewandowski's semiclassical Birkhoff analysis (arXiv:2403.01910, found by the search, not opened), which reports a two-parameter family of time-independent exteriors: whether any member has a term that reaches torsion-balance or Bose et al. sizes.
- Whether item 3 is already in the literature (the comment of Bouhmadi-López et al., arXiv:1902.07874, on AOS asymptotics, not opened).
- Bojowald's comment (arXiv:1906.04650, found by the search, not opened) argues that the AOS model violates general covariance and so does not determine space-time properties; if right, the AOS row is empty for a second reason.

## Sources
1. Lewandowski, Ma, Yang & Zhang 2023, "Quantum Oppenheimer-Snyder and Swiss Cheese models", arXiv:2210.02253v3. **Opened** (TeX): Eqs. exteriormetric, exteriormetric1, rb, Min, Min1 and the paragraphs around them; closing summary.
2. Ashtekar, Olmedo & Singh 2018, "Quantum Extension of the Kruskal Space-time", arXiv:1806.02406v3. **Opened** (TeX): Sec. I (regime statement), Sec. IV.A before and at Eq. db-dc.
3. Ashtekar & Olmedo 2020, "Properties of a recent quantum extension of the Kruskal geometry", arXiv:2005.02309. Opened in an earlier run (see `lqg-effective-metrics-far-field`); **not reopened** this run.
4. Bojowald 2019, a comment on the AOS papers, arXiv:1906.04650. **Not opened** (search result summary only).
5. Cafaro & Lewandowski 2024, "Status of Birkhoff's theorem in polymerized semiclassical regime of Loop Quantum Gravity", arXiv:2403.01910. **Not opened** (search result summary only).
6. Repository, on main: `problems/newton-41/partial/lqg-effective-metrics-far-field.md` (the two metrics, Δ, γ, the εc²/R acceleration), `problems/gravitational-entanglement/partial/causal-set-entangling-departure.md` (setup, Σ±r⁻¹), `departure-from-newtonian-rate.md` (classical term), `who-predicts-what.md` (row).
