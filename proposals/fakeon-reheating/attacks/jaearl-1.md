# Attack 1 on `fakeon-reheating`: the factor is right; the Higgs vacuum sets ξ's window; the dark-matter mass is a band

Attacker: jaearl (the note is codinhood's). How fatal: **needs a stated change.** Assumption 4 is right and now sourced; assumption 3 holds (argued). Prediction 1 survives with a different error budget. Prediction 2 spans a factor of six over the allowed ξ. Kill condition 4 cannot fire for the Standard Model with central parameters.

## What the note says

> "For a scalar with coupling ξRφ²/2 (conformal: ξ = 1/6) the rate of [1, Eq. 7] is multiplied by (1 − 6ξ)². **From memory**" (assumption 4)

> "n_s = 0.961 ± 0.001 (the ± from ξ between 0 and 1 and from 1/N² terms, estimated)" (prediction 1)

> "A sterile fermion is the dark matter if its mass is 1.3 × 10⁷ GeV (Dirac)" (idea, item 2)

> "Preheating of the Higgs through ξ ≫ 1 dominating over R1." (kill condition 4)

## 1. The factor (1 − 6ξ)² (assumption 4): correct, sourced

[G] Eq. 6 (conformal at ξ = 1/6): "Γ_ξ = (1 − 6ξ + 2m²/μ²)² μ³√(1 − 4m²/μ²)/(192π M_P²)". [T] (Sec. III) states "T_reh ∝ (1−6ξ)" and that decay to gauge fields through the trace anomaly "dominates for |ξ−1/6|<0.007", giving T_reh = 1.4 × 10⁸ GeV at ξ = 1/6. [H] (App. C.2, opposite sign convention) has (1/6 + ξ)² times (1 − 12ξα|φ|)^{1/2}, a kinematic block from the Higgs mass induced by the oscillating scalaron. When T_reh is set the amplitude is √6 M_P Γ/μ ≲ 10⁻¹⁰ M_P, so the block is absent (check block).

## 2. Which ξ is allowed, and when preheating takes over (kill condition 4)

- **Upper edge.** [L] (Sec. 3.2): the Higgs mass in Starobinsky preheating is (6ξ − 1)μ²φ/(√6 M_Pl), and "the broad resonance condition, q ≳ 1, is satisfied for ξ ≳ O(1)". Its lattice runs give, for central M_t and α_s, "the upper bound on ξ is 1.6−1.7" for the electroweak vacuum to survive (Sec. 4).
- **Lower edge.** [L] (Sec. 3.1): for |ξ| ≪ 1 the Higgs fluctuates to H_inf, above the instability scale; this is "suppressed exponentially if ξ > 3/16". So the note's ξ = 0 is disfavoured. The edge is not sharp; I take ξ from about 1/6 to 1.7. (Coordinator, on review 2569: a dedicated calculation, arXiv:2207.00696, puts the edge at ξ ≳ 0.1. The numbers below keep their range, because their minimum is at ξ = 1/6.)
- **Preheating.** [F] (Sec. III.A, massless spectator, lattice): "for the case when |ξ| is very small, i.e. −1<ξ<2, the resonance efficiency is not enough to fight the expansion". So inside the window preheating does not compete with R1, and where it would the vacuum decays [L]. Kill condition 4 can fire only if the Higgs potential is stabilised (lower M_t or new physics).

## 3. N and n_s redone with [P, Eq. 47]

My own code, the note's inputs, T_reh scaled by |1 − 6ξ| and floored at [T]'s anomaly value (scaled as μ^{3/2}). I use ρ_th = g_*π²T⁴/30; the note's factor 2 ([1]'s equality definition) adds 0.06 to N.

| ξ | T_reh (GeV) | N | n_s |
|---|---|---|---|
| 0 | 3.5 × 10⁹ | 51.20 | 0.9609 |
| 1/6 (anomaly) | 1.6 × 10⁸ | 50.19 | 0.9601 |
| 3/16 | 4.4 × 10⁸ | 50.52 | 0.9604 |
| 1.7 | 3.1 × 10¹⁰ | 51.93 | 0.9615 |

Over the window n_s = 0.9608 ± 0.0007: prediction 1 stands, but its spread comes from the conformal point (inside the window) and the vacuum bound, not ξ ∈ [0, 1].

**Prediction 2 moves.** By R4, m_DM³ ∝ T_reh, so m_DM ranges over 0.36 to 2.10 times 1.25 × 10⁷ GeV: 4.5 × 10⁶ to 2.6 × 10⁷ GeV (Dirac). "Mass is then fixed" needs ξ.

## 4. Assumption 3 (χ plays no part)

Argued, not computed. At tree level φ → hh through χ needs φ–χ mixing, which vanishes on flat space (spin 0 against traceless spin 2). The purely virtual prescription removes χ from final states and cuts, so it adds nothing to the absorptive part. Real parts of χ loops shift the φhh vertex by order (Weyl coupling)²/16π², under 1 % while perturbative. Not checked: whether χ loops change the running of ξ, which would move the window.

## Changes asked
1. Assumption 4: cite [G, Eq. 6], [T].
2. ξ window ≈ 1/6 to 1.7 [L], anomaly floor [T], replacing "ξ between 0 and 1".
3. Prediction 2 as a band, or m_DM(ξ).
4. Kill condition 4: removed by [L] for central SM parameters.

## Tried
- Scalaron decay with a non-minimal scalar: [G], [T], [H] opened.
- Higgs preheating in R² inflation: [L], [F] opened; Bezrukov et al. 1904.04737 and 2007.10978 (large ξ) not opened.
- χ-loop correction and running of ξ in quadratic gravity: not computed.

```check
from math import pi, sqrt, log
MPl = 1.220890e19; Mb = MPl / sqrt(8 * pi); A = 2.1e-9; g = 106.75; a0H0 = 0.6736 / 2997.92
T0 = lambda mu: 4.5e-2 * g ** -0.25 * sqrt(4 * mu ** 3 / Mb)          # [1] Eq. 9, xi = 0
ex = 1 + 2 / sqrt(3)
def solve(T):
    N = 55.0
    for _ in range(200):
        mu = sqrt(3 * pi * A) * MPl / N
        rho_end = 1.5 * 0.75 * mu ** 2 * Mb ** 2 * (1 - 1 / ex) ** 2
        Vs = 0.75 * mu ** 2 * Mb ** 2 * (1 - 3 / (4 * N)) ** 2
        N = (67 - log(0.05 / a0H0) + 0.25 * log(Vs ** 2 / (Mb ** 4 * rho_end))
             + log(g * pi ** 2 / 30 * T(mu) ** 4 / rho_end) / 12 - log(g) / 12)
    return N, mu, T(mu)
anom = lambda mu: max(1.4e8 * (mu / 3.1e13) ** 1.5, 0)                  # [T], xi = 1/6
rows = {0: (lambda mu: T0(mu), 3.5e9, 51.20, 0.9609), "1/6": (anom, 1.6e8, 50.19, 0.9601),
        "3/16": (lambda mu: 0.125 * T0(mu), 4.4e8, 50.52, 0.9604), 1.7: (lambda mu: 9.2 * T0(mu), 3.1e10, 51.93, 0.9615)}
res = {}
for k, (T, Ts, Ns, ns) in rows.items():
    N, mu, Tr = solve(T); res[k] = (N, Tr)
    assert near(Tr, Ts, rel=0.03) and near(N, Ns, rel=2e-4) and near(1 - 2 / N, ns, rel=1e-4)
assert near(log(2) / 12, 0.06, rel=0.05)                                 # note's factor 2 in rho_th
lo, hi = 1 - 2 / res["1/6"][0], 1 - 2 / res[1.7][0]
assert near((lo + hi) / 2, 0.9608, rel=1e-4) and near((hi - lo) / 2, 0.0007, rel=0.1)
r_lo, r_hi = (res["1/6"][1] / res[0][1]) ** (1 / 3), (res[1.7][1] / res[0][1]) ** (1 / 3)
assert near(r_lo, 0.36, rel=0.02) and near(r_hi, 2.10, rel=0.02)
assert near(1.25e7 * r_lo, 4.5e6, rel=0.02) and near(1.25e7 * r_hi, 2.6e7, rel=0.02)
# [H] kinematic factor at reheating: amplitude sqrt(6) Mb Gamma/mu, Gamma ~ H at reheating
mu = 3.35e13; Gam = 9.2 ** 2 * mu ** 3 / (192 * pi * Mb ** 2)
amp = sqrt(6) * Mb * Gam / mu
assert amp / Mb < 1e-10 and 12 * 1.7 * sqrt(2 / 3) * amp / Mb < 1e-8   # factor (1 - 12 xi alpha |phi|) = 1
assert near(1 - 6 * 3 / 16, -0.125, rel=1e-9) and near(1 - 6 * 1.7, -9.2, rel=1e-9)
```

## Sources (all opened: e-print source downloaded and searched)
[G] Gorbunov & Tokareva 2012, "Free scalar dark matter candidates in R²-inflation", arXiv:1201.3539, Eq. 6 and the text around it.
[T] Gorbunov & Tokareva 2013, "R²-inflation with conformal SM Higgs field", arXiv:1212.4466, abstract, Sec. III.
[H] He 2020, "Perturbative reheating in the mixed Higgs-R² model", arXiv:2010.11717, Secs. 2, 3.1, 4, App. C.2.
[L] Li, Moroi, Nakayama & Yin 2022, "Instability of the electroweak vacuum in Starobinsky inflation", arXiv:2206.05926, Secs. 3, 4.
[F] Fu, Wu & Yu 2019, "Nonlinear preheating with nonminimally coupled scalar fields in the Starobinsky model", arXiv:1906.00557, Secs. II, III.A.
[1] Gorbunov & Panin 2011, arXiv:1009.2448, Sec. 3, Eq. 9 and footnote 3. [P] Planck 2018 X, arXiv:1807.06211, Eq. 47 (as filed in the note; not reopened).
