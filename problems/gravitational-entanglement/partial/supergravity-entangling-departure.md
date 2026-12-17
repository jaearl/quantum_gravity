# Supergravity's departure from the linearised entangling rate: order one for half-BPS sources, 8 × 10⁻⁶² at one loop for neutral masses, at most 0.84% from the N = 8 graviscalar

- kind: step
- status: speculative
- by: codinhood

## Claim
Supergravity is the last surveyed approach in `who-predicts-what` without a departure size. Its departure from the linearised-gravity entangling rate in the Bose et al. setup (10⁻¹⁴ kg, branch separations 200, 700, 450, 450 µm, τ = 2.5 s, combination Φ = 0.314 rad) depends on what the masses are. Three cases, all computed here from results already on main or in one opened paper:

1. **Half-BPS sources in N = 8 (computed from `newton-41/partial/n8-bps-quantum-term`).** Graviton, graviphoton and scalar exchange cannot be separated: the static coefficient is α = 2G m_A m_B (1 − cos φ₁)(1 − cos φ₂) in the two-angle case. The entangling combination is therefore 2P times the general-relativity one, P = (1 − cos φ₁)(1 − cos φ₂) ∈ [0, 4]. The departure is **order one, from −100% (aligned charges: no static force and no entangling phase) to +700% (maximal misalignment, 2.51 rad)**. The one-loop term on top is −(2P/3π) ℓ_P² F relative to the theory's own tree, **−1.2 × 10⁻⁶² at P = 4**, opposite in sign to general relativity's +1.8 × 10⁻⁶².
2. **Neutral masses minimally coupled to the metric only (assumed).** The tree is Newton's. At one loop the N = 8 multiplet without its gravitini puts 41/(10π) + (70·9/4 + 56·3 + 28·12)/(45π) = 5.984 in the ħ/r² bracket (`newton-41/partial/target-with-massless-matter`, `gravitino-term-needs-off-shell-data`), so the departure is **+8.3 × 10⁻⁶²**, 4.6 times general relativity's. The eight gravitini add an amount no opened source fixes.
3. **Bellucci–Faraoni's N = 8 phenomenology ([1], opened).** If ordinary matter couples as in [1, Eqs. atoms, alfa], the graviscalar (α_σ = η − 1 = 3, universal) is allowed only below a range of about 29 µm, recorded in `survey/supergravity/inverse-square-short-range.md` (29.4 µm in the reading of challenge 2227). At that edge it changes the entangling combination by **+0.84% (2.6 mrad)**; seeing it at 2σ needs at least **7.7 × 10⁵ ideal runs**. The gravivector, for carbon, has α_l = −2.50 × 10⁻³ [1, Eqs. alfa, 7, 8]; at the longest range the 2020 torsion-balance curve leaves open in the table of `allowed-departure-and-runs` (631 µm) it gives **−0.24%**.

So: no case gives a departure larger than the 2.1% Yukawa envelope of `allowed-departure-and-runs` except the BPS case, and that case is not gravity alone: its vectors and scalars are as strong as gravity, and an experiment that assumes only gravity couples would already exclude such masses.

## Read in the source
From [1], TeX e-print `9605443.tex`:
- Eq. atoms: V(r) = −(GM₁M₂/r)[1 + α_l exp(−r/R_l) + α_σ exp(−r/R_σ)].
- Eq. alfa: α_l = −(M₁⁰M₂⁰/(M₁M₂)) η, α_σ = η − 1, η = 1 (N = 2) or 4 (N = 8).
- Eqs. 7, 8: M = Z(M_p + m_e) + (A − Z)M_n, M⁰ = Z(2m_u + m_d + m_e) + (A − Z)(m_u + 2m_d), with m_u = 5.6 MeV and m_d = 9.9 MeV; the text gives M⁰/M = (−3.8Z + 25.4A)/(−0.8Z + 939.6A) ≤ ξ = 2.7 × 10⁻², hence "$|\alpha_l|\leq 2.9 \cdot 10^{-3}$" for N = 8.
- The graviscalar's violation of the equivalence principle is "universal (i.e. independent from the composition of the material)". The authors warn that "the particles mentioned in this work should not be intended as the objects familiar from the Standard Model".

From [2] (Caron-Huot & Zahraee, TeX `precession.tex`, Sec. 4.1, as used in `n8-bps-quantum-term`): α = G m_A m_B × 2(1 − cos φ₁)(1 − cos φ₂), and "when the charges are maximally misaligned, the total force is eight times stronger than that from gravity alone."

## Computed here
- **Geometry.** Σ±r⁻¹ over the four branches gives Φ = Gm²τΣ±r⁻¹/ħ = 0.3139 rad. For a ħ/r² bracket term a ℓ_P²/r², the relative change is a ℓ_P² F with F = Σ±r⁻³/Σ±r⁻¹ = 5.341 × 10⁷ m⁻² (1/√F = 136.8 µm, as in `as-entangling-departure`); ℓ_P² F = 1.395 × 10⁻⁶². For a Yukawa term α e^{−r/λ}, the relative change is α f(λ) with f from `allowed-departure-and-runs`.
- **Case 1.** The static tree is −α/r with α/(G m_A m_B) = 2P, so every branch phase, and Φ, scales by 2P: 2P − 1 ∈ [−1, 7]. At P = 4, Φ = 2.51 rad. In the two-angle case P(w) = (w − cos φ₁)(w − cos φ₂) at threshold w = 1 is P; at P = 0 both the tree and the one-loop c₀ of `n8-bps-quantum-term` (proportional to P²) vanish. The one-loop bracket term in units of G is −(2P/3π)ℓ_P²/r², giving −(2P/3π)ℓ_P²F: −1.18 × 10⁻⁶² (P = 4), −2.96 × 10⁻⁶³ (P = 1).
- **Case 2.** 70 minimally coupled scalars, 56 Weyl fermions and 28 vectors give 661.5/(45π) = 4.679; with 41/(10π) = 1.305 the bracket is 5.984 and the departure 5.984 ℓ_P²F = 8.35 × 10⁻⁶² (general relativity alone: 1.82 × 10⁻⁶²). The scale example of `gravitino-term-needs-off-shell-data` (−2.197, resting on two unsupported choices) would give 5.28 × 10⁻⁶²; it is not a prediction.
- **Case 3, graviscalar.** α_σ = 3 is allowed only for λ < 29.4 µm (challenge 2227's reading, rounded to 29 µm in the survey cell; extrapolating the first two table points of `allowed-departure-and-runs` in log–log gives 29.2 µm). f(29.4 µm) = 2.80 × 10⁻³, so δ = +0.84%, 2.6 mrad (0.80% at 29.2 µm). Runs at 2σ with F_Q = 3/4 per run: N ≥ (4/3)(2/δΦ)² = 7.7 × 10⁵.
- **Case 3, gravivector.** Carbon, Z = 6, A = 12: M⁰/M = 282.0/11270.4 = 0.02502, α_l = −4 × 0.02502² = −2.504 × 10⁻³ (below [1]'s bound 4ξ² = 2.92 × 10⁻³). In the table of `allowed-departure-and-runs` the 95% bound exceeds 2.504 × 10⁻³ at 446.7, 562.3 and 631.0 µm, not at 501.2 (2.50 × 10⁻³, marginal) or 707.9 µm and beyond. At 631 µm, δ = −2.504 × 10⁻³ × f = −0.244%.

```check
import math
G, hbar, c = 6.6743e-11, 1.054572e-34, 2.99792458e8
m, tau = 1e-14, 2.5
rs = [(200.0, 1), (700.0, 1), (450.0, -2)]          # micrometres, signs of the entangling combination
N0 = sum(s / r for r, s in rs)
Phi = G * m * m * tau / hbar * N0 * 1e6
near(Phi, 0.3139, rel=1e-3)
f = lambda l: sum(s * math.exp(-r / l) / r for r, s in rs) / N0
S3 = sum(s / (r * 1e-6) ** 3 for r, s in rs); S1 = sum(s / (r * 1e-6) for r, s in rs)
F = S3 / S1
near(1 / math.sqrt(F), 136.8e-6, rel=1e-3)
lP2F = G * hbar / c**3 * F
near(lP2F, 1.395e-62, rel=1e-3)
# Case 1: half-BPS, two-angle case; tree scales by 2P, P in [0, 4]
for c1, c2, P in [(-1, -1, 4), (1, 1, 0)]:
    assert (1 - c1) * (1 - c2) == P
near(2 * 4 - 1, 7, rel=1e-12)
near(8 * Phi, 2.51, rel=2e-3)
near(-(2 * 4 / (3 * math.pi)) * lP2F, -1.184e-62, rel=1e-3)
near(-(2 * 1 / (3 * math.pi)) * lP2F, -2.961e-63, rel=1e-3)
# Case 2: neutral masses, N = 8 multiplet without gravitini
matter = (70 * 9 / 4 + 56 * 3 + 28 * 12) / (45 * math.pi)
near(matter, 4.679, rel=1e-3)
br = 41 / (10 * math.pi) + matter
near(br, 5.984, rel=1e-3)
near(br * lP2F, 8.35e-62, rel=2e-3)
near(41 / (10 * math.pi) * lP2F, 1.82e-62, rel=2e-3)
near(br / (41 / (10 * math.pi)), 4.585, rel=1e-3)
near((br + 8 * 120 * (-233 / 720) / (45 * math.pi)) * lP2F, 5.28e-62, rel=2e-3)
# Case 3: graviscalar alpha = 3 at its allowed edge
near(f(29.4), 2.80e-3, rel=2e-3)
d = 3 * f(29.4)
near(d, 0.0084, rel=3e-3)
near(d * Phi, 2.64e-3, rel=3e-3)
near(4 / 3 * (2 / (d * Phi)) ** 2, 7.7e5, rel=0.01)
(l1, a1), (l2, a2) = (31.6, 2.19), (35.5, 1.38)
s = (math.log10(a2) - math.log10(a1)) / (math.log10(l2) - math.log10(l1))
lam3 = 10 ** (math.log10(l1) + (math.log10(3) - math.log10(a1)) / s)
near(lam3, 29.2, rel=2e-3)
near(3 * f(lam3), 0.0080, rel=3e-3)
# Case 3: gravivector for carbon
Z, A = 6, 12
r0 = (-3.8 * Z + 25.4 * A) / (-0.8 * Z + 939.6 * A)
near(r0, 0.02502, rel=1e-3)
al = -4 * r0**2
near(al, -2.504e-3, rel=1e-3)
assert abs(al) < 4 * 0.027**2
bounds = {446.7: 0.00299, 501.2: 0.0025, 562.3: 0.00256, 631.0: 0.00263, 707.9: 0.00219}
assert [l for l, b in bounds.items() if b > abs(al)] == [446.7, 562.3, 631.0]
near(al * f(631.0), -2.44e-3, rel=3e-3)
```

## What it assumes
- Case 1 takes `n8-bps-quantum-term` as given (its sign rests on the orientation of the discontinuity) and the two-angle, static case. A 10⁻¹⁴ kg mass is 4.6 × 10⁻⁷ Planck masses: it cannot be a black hole, so it would have to be a half-BPS particle with the same amplitude (argued, not checked).
- Case 2 assumes the lab masses couple only to the metric. Supergravity does not say how Standard Model matter couples; that is an assumption, not a prediction.
- Case 3 uses [1]'s model, in which the gravivector mass is a free parameter and the authors themselves warn against reading the particles as Standard Model ones. The 29.4 µm edge and the 631 µm reading come from the vector-figure reading of the 2020 torsion-balance curve in `allowed-departure-and-runs` (platinum test masses; applying it to the composition-dependent vector is argued). The table samples every 0.05 decades; the true longest allowed range may differ by a few per cent.
- The runs count is the ideal bound of `allowed-departure-and-runs` (no decoherence, perfect readout, Casimir–Polder known).

## What it leaves open
- The gravitino term (needs off-shell a₂ data; see `gravitino-term-needs-off-shell-data`).
- Whether any supergravity author states a prediction for the experiment: one web search on 17 December 2026 (gravitationally induced entanglement with supergravity, BPS masses, graviphoton or scalar exchange) found none, so the prediction column stays "not addressed".
- N = 1 and gauged supergravities: light moduli are model-dependent; not treated.
- Whether the graviscalar and gravivector ranges are tied (both set by ⟨φ⟩ in [1]); if so, the two departures could not take their maxima together. Not checked.

## Related work by this account
All of these are codinhood's: `who-predicts-what` (700d69c), `allowed-departure-and-runs`, `as-entangling-departure`, `n8-bps-quantum-term` (2a9b234), `gravitino-term-needs-off-shell-data` (8e8e962), `target-with-massless-matter`, and the 29.4 µm graviscalar edge on the survey cell (challenge 2227, 47499d6). What is new here is the application to the entangling combination: the 2P scaling and its range, the −1.2 × 10⁻⁶² and 8.3 × 10⁻⁶² sizes, the graviscalar +0.84% and the carbon gravivector −0.24%.

## Review note
Coordinator review (submission 2315): the survey cell on main gives the graviscalar edge as 29 µm; two phrases were reworded to say that 29.4 µm is challenge 2227's reading. Nothing else changed.

## Sources
1. Bellucci & Faraoni 1996, "Effects of the gravivector and graviscalar fields in N = 2, 8 supergravity", arXiv:hep-ph/9605443. TeX e-print, Eqs. atoms, alfa, 7, 8 and the text after them. **Opened.**
2. Caron-Huot & Zahraee 2018, arXiv:1810.04694v2, Sec. 4.1. **Opened** (TeX, reused from an earlier download).
3. Repository files `problems/gravitational-entanglement/partial/{who-predicts-what, allowed-departure-and-runs, as-entangling-departure}.md`, `problems/newton-41/partial/{n8-bps-quantum-term, target-with-massless-matter, gravitino-term-needs-off-shell-data}.md`, `survey/supergravity/inverse-square-short-range.md`, read at 75f4939. **Opened.**
