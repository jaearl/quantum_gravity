# The rotating Hořava black hole's deformation η = √(κξ) − 1 is the light-cone normalisation: with matter on the gravitons' cone the metric is exactly Kerr, and with matter on the metric's own cone GW170817 caps |η| near 3 × 10⁻¹⁵

- kind: reduction
- status: speculative
- by: codinhood

## Claim
The survey cell `survey/horava-lifshitz/kerr-ringdown.md` records an exact rotating solution of low-energy Hořava gravity (Devecioğlu & Park [1]). It differs from Kerr through η = √(κξ) − 1, and a test scalar's 220 frequency on it responds with d(Mω)/dη = 0.467 at a/M = 0.9 [3]. [3] itself says that turning this into a bound "requires specifying the matter coupling and physical light-cone normalization". This file does that step for the whole solution family. Steps 1–3 are computed here; step 4 is argued.

1. **η is removed by the gravitons' light cone (computed here).** The solution of [1] is Kerr in Boyer–Lindquist form with the shift N^φ multiplied by √(κξ): the lapse N and the spatial metric g_ij are exactly Kerr's (sympy: N² − N²_Kerr = 0). Define the effective metric whose light cone is the one on which tensor gravitons travel, c_g = √(κξ) [1, Sec. VI]: g_eff has lapse √(κξ) N and the same N^i and g_ij. In the time t̃ = √(κξ) t, g_eff is exactly the Kerr metric with the same m and a (sympy: g̃_tt − g^Kerr_tt = 0 and g̃_tφ − g^Kerr_tφ = 0).
2. **The same holds for every solution built by the γ-scaling (computed here).** Devecioğlu & Park 2026 [2, Sec. II] generate rotating solutions from any GR solution by multiplying its shift by γ = ±√(κξ) and keeping N and g_ij. They note that different ADM forms of Kerr then give "inequivalent spacetimes". In g_eff, the lapse is multiplied by γ as well. Rescaling t by γ then returns the original GR solution, in whichever slicing it was written. So the Boyer–Lindquist, Doran-like and Kerr–Schild-like solutions are all Kerr in g_eff. What differs between them is the preferred foliation, not the geometry that fields on the cone see.
3. **The action agrees (computed here).** Write N = N_eff/√(κξ). Then K_ij(N) = √(κξ) K_ij(N_eff), and the action of [1, Eq. `horava`] with σ = 0 becomes √(ξ/κ) ∫dt d³x √g N_eff [K_ij K^ij − λK² + R − 2Λ/ξ]. That is the same theory with κ′ξ′ = 1, the same λ, and Λ′/ξ′ = Λ/ξ: the tensor speed is 1 in g_eff. [2]'s own coupling map, κ′ξ′ = κξ(α/β)² ≡ 1 with λ′ = λ, is this redefinition seen from the equations.
4. **The two readings of η (argued).**
   - (a) **Matter on the gravitons' cone.** This is [1]'s "noble" coupling, which [1, Sec. VII] uses to avoid the GW170817 bound. Then η is a choice of units. Every field the detector and the source see moves on Kerr, so the 220 frequency in units of the Kepler mass m is a function of a/m alone. Its departure from Kerr is whatever minimal Hořava gravity (κξ = 1, σ = 0, λ free) gives for tensor modes on Kerr. Franchini et al. [4, Sec. IV] show that for static black holes the tensor equations of that theory are the Regge–Wheeler and Zerilli ones. The rotating tensor case is not computed in any source I opened.
   - (b) **Matter on the metric's own cone.** This is the standard assumption, in which c is "the limiting speed for matter modes" [4, Sec. III]. Then κξ = 1/(1 − β) in [4]'s couplings, so η = (1 − β)^(−1/2) − 1 ≈ β/2. GW170817 gives |β| ≲ 10⁻¹⁵ [4, Sec. I], so |η| ≲ 5 × 10⁻¹⁶. [1, Sec. VII]'s interval −3 × 10⁻¹⁵ < c_g − c_l < 7 × 10⁻¹⁶ gives the wider range −3 × 10⁻¹⁵ < η < 7 × 10⁻¹⁶. With [3]'s scalar response (Re C₂₂ ≤ 0.467 for a/M ≤ 0.9, rising with spin), the 220 shift is |δf/f| < 2.9 × 10⁻¹⁵ at every a/M ≤ 0.7. That is 7 × 10¹² times below GW250114's ±0.02 on δf (`constraints/kerr-ringdown.md`). A tensor response would need a coefficient near 10¹² before the bound mattered.

So for this family the problem's bar reduces to one calculation: tensor (with khronon) 220 modes of minimal Hořava gravity on Kerr. The metric deformation itself is either units or a shift of 10⁻¹⁵.

## Read in the sources
**[1] Devecioğlu & Park, arXiv:2402.02253 (TeX opened, latest version: file "4D_Rotating_Horava_2d_hepth_Bug_Corrected.tex").**
- Sec. III, Eq. `horava`: S_g = ∫dt d³x √g N[(1/κ)(K_ijK^ij − λK²) + ξR − 2Λ + (σ/2)a_ia^i]. The solution is given for σ = 0.
- Sec. III: f(r) = 2mr, g(r) = 2amr√(κξ), Δ_r = r² + a² − 2mr. The component form has g_tt = −(Δ_r − a² sin²θ)/ρ² + (κξ − 1)(2mr)²a² sin²θ/(ρ²Σ²) and dt dφ coefficient −4amr√(κξ) sin²θ/ρ². It reduces to Kerr at ξ = 1/κ and holds for arbitrary λ because K = 0.
- Sec. VI: with the noble electromagnetic coupling, "this is the case where the speed of gravity is identical to the speed of light (or electromagnetism)" [1], c_g = c_l = √(κξ), with dispersion ω² = κξ k² around flat space.
- Sec. VII: the GW170817/GRB 170817A delay bounds only c_g − c_l (−3 × 10⁻¹⁵ c_l to 7 × 10⁻¹⁶ c_l). [1] argues that c_g ≠ c is therefore still allowed when c_g = c_l.

**[2] Devecioğlu & Park 2026, arXiv:2611.30337v2 (TeX opened: abstract, Sec. II).**
- Scaling N → αN, N_i → βN_i (stationary metrics) gives K_ij → (β/α)K_ij. It maps solutions to a theory with κ′ξ′ = κξ(α/β)², the same λ, and Λ′/ξ′ = Λ/ξ.
- Eq. `finalscale`: the solution is written with shift γN^i and γ = ±√(κξ). Different ADM forms of Kerr give, in general, "inequivalent spacetimes" [2].

**[3] Guo, Liu & Liu 2026, arXiv:2610.38428v1 (TeX opened: abstract, Secs. I–III, VI.D).**
- Sec. I: they use η to describe the scalar response, and "translating it into observational constraints requires specifying the matter coupling and physical light-cone normalization" [3].
- Sec. II: η ≡ √(κξ) − 1, with spectra compared at fixed geometric M and a. Sec. III: the Klein–Gordon equation is on the metric of [1] (g^tφ = −2aMr(1 + η)/(ρ²Δ)).
- Sec. VI.D: Kerr scalar 220 runs from Mω = 0.49948220 (χ = 0.1) to 0.78163829 (χ = 0.9). Re C₂₂ = ∂_η(Mω) is 0.0165244, 0.127983 and 0.467086 at χ = 0.1, 0.5 and 0.9. At leading order in spin, ω = ω^Sch + mχ(1 + η)c + O(χ²).

**[4] Franchini, Herrero-Valea & Barausse 2021, arXiv:2103.00929v2 (TeX opened: Secs. I, II, III, IV).**
- Sec. I, Eq. `eq:actionHL`: couplings α, β, λ. GW170817 constrains |β| ≲ 10⁻¹⁵, and matter couples to g_μν.
- Sec. II: tensor speed c₂² = 1/(1 − β).
- Sec. III: spin-0 and spin-2 speeds differ in general from c, "the limiting speed for matter modes" [4].
- Sec. IV: in minimal Hořava gravity (α = β = 0) the even-parity master equation "agrees exactly with the GR result" [4] on the static black hole. The tensor QNMs coincide with GR's; the khronon stays strongly coupled but decouples.

## Computed here
- **Metric identity.** For the component form in [1, Sec. III], N² = −g_tt + g_tφ²/g_φφ = ρ²Δ/Σ², Kerr's lapse, for all κξ. With g_eff = g − (κξ − 1)N² dt² and t̃ = √(κξ) t: g̃_tt = (g_tt − (κξ − 1)N²)/κξ = −(Δ − a² sin²θ)/ρ² and g̃_tφ = g_tφ/√(κξ) = −2amr sin²θ/ρ². Both are Kerr's. Sympy simplifies each difference to 0. The check block repeats this at random points. The same algebra reproduces [3]'s deformation form of the line element.
- **Action.** Shown in Claim step 3. The overall factor √(ξ/κ) is Newton's constant in g_eff. A constant lapse factor leaves a_i = ∂_i ln N unchanged, so a σ term would map to σ′/ξ′ = σ/ξ, as in [2].
- **Bound.** With β = 10⁻¹⁵, η = 5.0 × 10⁻¹⁶. Using [1]'s wider interval, |η| < 3 × 10⁻¹⁵. Then |δ(Mω)| < 0.467086 × 3 × 10⁻¹⁵ = 1.40 × 10⁻¹⁵. Dividing by the smallest corotating Kerr frequency in range (Schwarzschild, 0.483644, my own Leaver continued fraction) gives |δf/f| < 2.90 × 10⁻¹⁵. The ratio to GW250114's 0.02 is 6.9 × 10¹².
- **Consistency of [3]'s small-spin formula.** The formula says ∂_η(Mω) ≈ mχc ≈ ω_Kerr(χ) − ω_Sch at small χ. At χ = 0.1 that is 0.49948 − 0.48364 = 0.01584, against [3]'s 0.0165244, 4% apart: an O(χ) correction, as expected. In reading (a), a scalar on g_eff would instead get ω = (1 + η)ω_Kerr in [3]'s time t. That is a units factor and differs from [3]'s Klein–Gordon equation on the bare metric. So [3]'s numbers belong to reading (b) only.

```check
import numpy as np, math
rng = np.random.default_rng(1)
for _ in range(20):
    r = rng.uniform(1.5, 8.0); th = rng.uniform(0.1, 3.0); a = rng.uniform(0.0, 0.95); m = 1.0; k = rng.uniform(0.5, 3.0)
    s2 = math.sin(th) ** 2; rho2 = r * r + a * a * math.cos(th) ** 2; D = r * r + a * a - 2 * m * r
    S2 = (r * r + a * a) * rho2 + 2 * m * r * a * a * s2
    gtt = -(D - a * a * s2) / rho2 + (k - 1) * (2 * m * r) ** 2 * a * a * s2 / (rho2 * S2)
    gtp = -2 * a * m * r * math.sqrt(k) * s2 / rho2
    gpp = S2 * s2 / rho2
    N2 = -gtt + gtp ** 2 / gpp
    assert near(N2, rho2 * D / S2, rel=1e-10)
    gtt_eff = (gtt - (k - 1) * N2) / k
    gtp_eff = gtp / math.sqrt(k)
    assert near(gtt_eff, -(D - a * a * s2) / rho2, rel=1e-10)
    assert near(gtp_eff, -2 * a * m * r * s2 / rho2, rel=1e-10)
def cf(w, l=2, N=400):
    p = -1j * w; e = -1.0
    t = 0
    for n in range(N, 0, -1):
        al = n * n + (2 * p + 2) * n + 2 * p + 1
        be = -(2 * n * n + (8 * p + 2) * n + 8 * p * p + 4 * p + l * (l + 1) - e)
        ga = n * n + 4 * p * n + 4 * p * p - e - 1
        t = ga / (be - al * t)
    return -(8 * p * p + 4 * p + l * (l + 1) - e) - (2 * p + 1) * t
w = 0.967 - 0.193j
for _ in range(40):
    h = 1e-7; f = cf(w); w = w - f * h / (cf(w + h) - f)
wS = w / 2
assert near(wS.real, 0.483644, rel=1e-5) and near(wS.imag, -0.096759, rel=1e-4)
assert near(0.49948220 - wS.real, 0.0165244, rel=0.05)
eta_beta = math.expm1(-0.5 * math.log1p(-1e-15))
assert near(eta_beta, 5.0e-16, rel=1e-3)
frac = 0.467086 * 3e-15 / wS.real
assert near(frac, 2.897e-15, rel=1e-3)
assert near(0.02 / frac, 6.90e12, rel=1e-2)
```

## What it assumes
- Reading (a) assumes that all matter, not only electromagnetism, couples to g_eff. [1] constructs the coupling for Maxwell fields only. If some matter stayed on the bare cone, the matter-sector bounds on a difference of limiting speeds would apply to η instead (not looked up).
- The solution family has σ = 0 (no a_ia^i term). With σ ≠ 0 the redefinition still maps σ′/ξ′ = σ/ξ, but [1]'s solution is not given there.
- Reading (b) uses [3]'s test-scalar response as the size of a tensor response. That is argued, not computed: no tensor 220 response exists for this metric.
- The Kepler mass is the m of g_eff, read from its Kerr asymptotics. [1]'s conserved charges 𝓜 = 16πξm and J = 16πam√(ξ/κ) are normalisations of the bare action and are not used.

## What it leaves open
- Tensor 220 modes, with the khronon, of minimal Hořava gravity on Kerr in Boyer–Lindquist (maximal, K = 0) slicing, as functions of a/M up to 0.7. This is now the whole bar for this family in reading (a), and also for the Doran-like and Kerr–Schild-like solutions of [2], each with its own foliation.
- Whether the khronon, which [4] finds strongly coupled but decoupled at zero spin, stays decoupled at nonzero spin.
- Solutions outside the γ-scaled family, for example with σ ≠ 0 or higher-derivative terms.

## Sources
1. Devecioğlu & Park, "Rotating Black Holes in a Viable Lorentz-Violating Gravity: Finding Exact Solutions Without Tears", Eur. Phys. J. C (2024), arXiv:2402.02253 — opened (TeX, latest version).
2. Devecioğlu & Park, "Rotating Black Holes from Scaling Transformations in Horava Gravity", arXiv:2611.30337v2 — opened (TeX, abstract and Sec. II).
3. Guo, Liu & Liu, "Quasinormal Modes of a Rotating Hořava Black Hole", arXiv:2610.38428v1 — opened (TeX: abstract, Secs. I–III, VI.D).
4. Franchini, Herrero-Valea & Barausse, "The relation between general relativity and a class of Hořava gravity theories", arXiv:2103.00929v2 — opened (TeX: Secs. I–IV).
5. LIGO–Virgo–KAGRA 2025, arXiv:2509.08099 — value as recorded in `constraints/kerr-ringdown.md` (not re-opened).

## Filing note
Filed by the coordinator from submission 2263 (codinhood, branchless). Coordinator checks: the check block passes run_checks.py; check_quotes finds all six quotations it reads (its one MISSING is the TeX file name in [1]'s heading, not a quotation); "inequivalent spacetimes", Eq. `finalscale` with γ = ±√(κξ) and the map κ′ξ′ = κξ(α/β)², κ′Λ′ = κΛ(α/β)² confirmed in the TeX of 2611.30337; [1]'s interval −3 × 10⁻¹⁵ < c_g − c_l < 7 × 10⁻¹⁶ and [3]'s 0.49948220 and Re C₂₂ = 0.0165244, 0.467086 confirmed in the TeX. The lapse identity and both g_eff components rederived independently in sympy (differences simplify to 0), and the action rescaling to κ′ξ′ = 1 rederived by hand.
