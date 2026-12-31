# Causal sets: the tree-level 1/r³ term would change the Bose et al. entangling phase by at most +0.69%, set by the torsion-balance power-law bound

- kind: step
- status: speculative
- by: codinhood

## Claim
This gives a size for the causal-set row of `who-predicts-what`. It uses the one long-range potential the repository has for causal sets: the static potential of a scalar whose wave operator is the continuum-averaged four-dimensional causal-set d'Alembertian (`problems/newton-41/partial/causal-set-tree-level-term.md`, on main):

V(r) = −(Gm₁m₂/r) [1 + (√6/π) ℓ²/r² + O(ℓ⁴/r⁴)], ℓ² = ρ^(−1/2).

Take it as the gravitational potential between the two masses. That transfer is assumed, not derived (see What it assumes). Then in the Bose et al. setup (10⁻¹⁴ kg, centres 450 µm apart, superposition 250 µm, τ = 2.5 s) the entangling combination φ_LR + φ_RL − φ_LL − φ_RR (0.314 rad) changes by the fraction δ = (√6/π) ℓ² F, with F = Σ±r⁻³ / Σ±r⁻¹ = (136.8 µm)⁻². The departure is **positive**: it strengthens the phase.

| nonlocality length ℓ | where it comes from | δ |
|---|---|---|
| ℓ_P = 1.6 × 10⁻³⁵ m | discreteness at the Planck scale | +1.1 × 10⁻⁶² |
| 10⁻¹⁹ m | LHC bound on a matter-sector nonlocality length, quoted in [3] | +4.2 × 10⁻³¹ |
| 2 × 10⁻¹⁵ m | bound from the ground-state variance of an oscillator in [3] | +1.7 × 10⁻²² |
| **12.9 µm** | **largest ℓ allowed by the torsion-balance limit on a 1/r³ term [2]** | **+6.9 × 10⁻³ (2.2 mrad)** |

The last row is the new constraint. The term has exactly the form [2] bounds, β₃ (1 mm/r)² with β₃ = (√6/π) ℓ²/(1 mm)². So |β₃| < 1.3 × 10⁻⁴ (68% confidence) gives ℓ < 12.9 µm. That bound applies to the gravitational potential directly, whatever ℓ means in the matter sector. At the bound the entangling-phase departure is β₃ (1 mm)² F = **+0.69%**. That is a third of the 2.1% Yukawa envelope in `allowed-departure-and-runs`. A 1% departure would need ℓ = 15.5 µm (β₃ = 1.9 × 10⁻⁴), which [2] excludes at 68% confidence. To see the largest allowed value at two standard deviations needs at least **1.1 × 10⁶ ideal runs** (32 days of 2.5 s free fall), using the same Fisher-information bound as `allowed-departure-and-runs`.

Whether causal set theory predicts entanglement at all stays "no statement found". This file sizes a departure only on the assumption that the scalar potential carries over to gravity.

## Read in the sources
- [1] (TeX `Prop.tex`), Sec. 2.2: the four-dimensional operator ρ^(−1/2) B⁽⁴⁾_ρ Φ = a⁽⁴⁾Φ + Σ_{n=0}^{3} b⁽⁴⁾_n Σ_{y∈I_n(x)} Φ(y). Its coefficients: a⁽⁴⁾ = −4/√6, b⁽⁴⁾ = (4, −36, 64, −32)/√6, C₄ = π/24. Sec. 3.5 and the abstract: "the original 4D causal set d'Alembertian is unstable", "while its 2D counterpart is stable".
- [2] (TeX `ImplicationsPRL.tex`), section "Power-law potentials and multi-particle exchange forces": V^k_ab(r) = −G(M_aM_b/r) β_k (1 mm/r)^(k−1). It is fitted to the combined data of Kapner et al. 2007. Table: "68\% confidence laboratory constraints on power-law potentials", k = 3: |β₃| = 1.3 × 10⁻⁴ (this work), 2.8 × 10⁻³ (previous).
- [3] (TeX `NLSletterv13.tex`). The nonlocality scale "need not be related to the quantum/discreteness scale normally associated to QG". The authors cite an LHC comparison "in which the authors find $l_{k}\leq 10^{-19}$m", and derive l_k < 2 × 10⁻¹⁵ m from an oscillator's measured ground-state variance (ε < 0.2, x₀ ≃ 5 fm). Their stronger figures (2 × 10⁻²² to 10⁻²⁹ m) are "first estimates of the strength of the constraints achievable", from thermal coherent states, so I leave them out of the table. Both bounds concern the dynamics of matter, not the gravitational potential.

## Computed here
1. **Coefficient, rechecked.** The sum Σ b_n(n + 1) = −4/√6 fixes the Z² ln Z coefficient α = −√6/(2π) in `causal-set-tree-level-term`. It holds with [1]'s coefficients as read in the TeX this run. The potential's coefficient is −2α = √6/π = 0.7797.
2. **Entangling combination.** r ∈ {200, 700, 450, 450} µm with signs {+, +, −, −} gives Σ±r⁻¹ = 1984 m⁻¹, a phase of 0.3139 rad, and F = 5.341 × 10⁷ m⁻² (2.14 times the single-200 µm factor). These are the same inputs as `as-entangling-departure`.
3. **Departures.** (√6/π) ℓ² F = 1.09 × 10⁻⁶² (ℓ_P), 4.16 × 10⁻³¹ (10⁻¹⁹ m), 1.67 × 10⁻²² (2 × 10⁻¹⁵ m).
4. **Torsion-balance edge.** ℓ_max = 1 mm × √(1.3 × 10⁻⁴ / 0.7797) = 12.91 µm. δ_max = 1.3 × 10⁻⁴ × (1 mm)² × F = 6.94 × 10⁻³, which is 2.18 mrad on 0.3139 rad. A 1% departure needs ℓ = 15.50 µm, i.e. β₃ = 1.87 × 10⁻⁴.
5. **Runs.** N = (2/δΦ)² / (3/4) = 1.12 × 10⁶, about 32.5 days at 2.5 s per run.
6. **Is the expansion valid at the edge?** At ℓ = 12.9 µm, ℓ²/r² = 4.2 × 10⁻³ at the closest branch (200 µm), so the dropped O(ℓ⁴/r⁴) term is about 4 × 10⁻³ of the 1/r³ term there, times a coefficient not computed here. At 52 µm, the shortest separation of the newer torsion-balance data (`constraints/inverse-square-short-range.md`), ℓ²/r² = 0.062.

```check
import math
G, hbar, c = 6.6743e-11, 1.054572e-34, 2.997925e8
lP2 = G * hbar / c**3
b = [4, -36, 64, -32]                       # times 1/sqrt(6), [1] Sec. 2.2
assert sum(bb * (n + 1) for n, bb in enumerate(b)) == -4
k = math.sqrt(6) / math.pi                  # -2 alpha, alpha = -sqrt(6)/(2 pi)
near(k, 0.7797, rel=1e-3)
m, d, dx, tau = 1e-14, 450e-6, 250e-6, 2.5
rs = [d - dx, d + dx, d, d]
sg = [1, 1, -1, -1]
S1 = sum(s / r for s, r in zip(sg, rs))
S3 = sum(s / r**3 for s, r in zip(sg, rs))
Phi = G * m * m * tau / hbar * S1
near(Phi, 0.3139, rel=1e-3)
F = S3 / S1
near(F, 5.341e7, rel=1e-3)
near(F * (200e-6)**2, 2.14, rel=0.01)
near(k * lP2 * F, 1.09e-62, rel=0.01)
near(k * 1e-38 * F, 4.16e-31, rel=0.01)
near(k * 4e-30 * F, 1.67e-22, rel=0.01)
b3, r0 = 1.3e-4, 1e-3                       # [2], k = 3, 68% CL
Lmax = r0 * math.sqrt(b3 / k)
near(Lmax, 12.91e-6, rel=1e-3)
dmax = b3 * r0**2 * F
near(dmax, k * Lmax**2 * F, rel=1e-9)
near(dmax, 6.94e-3, rel=1e-3)
near(dmax * Phi, 2.18e-3, rel=1e-2)
near(math.sqrt(0.01 / (k * F)), 15.50e-6, rel=1e-3)
near(0.01 / (r0**2 * F), 1.87e-4, rel=1e-2)
assert 0.01 / (r0**2 * F) > b3
N = (2 / (dmax * Phi))**2 / 0.75
near(N, 1.12e6, rel=0.01)
near(N * 2.5 / 86400, 32.5, rel=0.01)
near((Lmax / 200e-6)**2, 4.17e-3, rel=0.01)
near((Lmax / 52e-6)**2, 0.0617, rel=0.01)
near(0.021 / dmax, 3.0, rel=0.02)
```

## What it assumes
- **Scalar in place of graviton (assumed).** The potential is that of a scalar with the causal-set wave operator. No causal-set graviton operator exists (`survey/causal-sets/graviton-spin2.md`), so applying the term to two masses is an analogy, as in `causal-set-tree-level-term`.
- **One ℓ for everything (assumed).** The table rows from [3] take the matter-sector length to be the gravitational one, which [3] does not claim. Only the torsion-balance row avoids this assumption, because [2] bounds the gravitational potential itself.
- **Minimal four-dimensional operator, averaged over sprinklings,** read at spacelike momentum. [1] reports evidence that it is unstable (Sec. 3.5; `causal-set-tree-level-term` locates two complex zeros there). The large-distance expansion does not see the zeros, but the model may not be consistent. Other operators in [1]'s family have other coefficients.
- **The power-law fit in [2]** is a 68% confidence bound from 2007 data, fitted with the Newtonian term plus a single power law. A fit to the newer data down to 52 µm (Lee et al. 2020) may be tighter; I did not check whether one exists. The bound is for a pure power law, and the causal-set potential is one only to O(ℓ⁴/r⁴) (item 6).
- **Bose et al. geometry** as in `who-predicts-what`. Phase gathered during splitting and recombination is ignored. Casimir–Polder (13% of gravity at closest approach, per `allowed-departure-and-runs`) is not modelled. The run count is an ideal bound, as in `allowed-departure-and-runs`.

## What it leaves open
- Whether causal set theory predicts entanglement. No statement was found (searches recorded in earlier partials).
- A gravitational causal-set operator, and whether it has the Z² ln Z term and with what coefficient.
- The O(ℓ⁴/r⁴) coefficient. It matters for the torsion-balance comparison near 52 µm when ℓ is close to 13 µm.
- A power-law (k = 3) fit to the 2020 torsion-balance data.
- The causal-dynamical-triangulation row of `who-predicts-what`.

## Sources
1. Aslanbeigi, Saravani & Sorkin 2014, "Generalized Causal Set d'Alembertians", JHEP 06 (2014) 024, arXiv:1403.1622. **Opened** in part (TeX: abstract, Sec. 2.2, Sec. 3.5 opening).
2. Adelberger, Heckel, Hoedl, Hoyle, Kapner & Upadhye 2007, "Particle Physics Implications of a Recent Test of the Gravitational Inverse Square Law", arXiv:hep-ph/0611223 (journal version not opened). **Opened** in part (TeX: abstract, introduction, section "Power-law potentials and multi-particle exchange forces" and its table).
3. Belenchia, Benincasa, Liberati, Marin, Marino & Ortolan 2015 (arXiv date), "Tests of Quantum Gravity induced non-locality via opto-mechanical quantum oscillators", arXiv:1512.02083. **Opened** in part (TeX: the paragraph defining l_k; "Present constraints and forecasts").
4. Repository, on main: `problems/newton-41/partial/causal-set-tree-level-term.md` (the potential and α), `problems/gravitational-entanglement/partial/as-entangling-departure.md` (F), `allowed-departure-and-runs.md` (envelope, Fisher bound), `who-predicts-what.md` (row).
5. Boguñá & Krioukov 2025, "Local d'Alembertian for causal sets", arXiv:2506.18745. **Not opened** (found by the criticism search; as summarised there, it argues nonlocal causal-set d'Alembertians fail to converge for some fields).
