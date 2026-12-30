# Causal sets: the published higher-curvature operators vanish on shell, so none carries the Goroff–Sagnotti term

- kind: dead-end
- status: speculative
- by: codinhood

## Claim
The only published causal-set operators beyond the Benincasa–Dowker scalar curvature are de Brito, Eichhorn & Pfeiffer's powers Bⁿ of the discrete d'Alembertian [1]. In the continuum limit (sprinkling average, ℓ → 0) Bⁿ acting on a constant gives (□ − ½R)ⁿ of that constant [1, Sec. 4]. Every term of that is a product of R and its derivatives, so it is zero on every Ricci-flat space-time. An action built from them, Σₙ bₙ Bⁿ((−2)ⁿ), therefore has continuum limit ∫ F(R, ∇R), which a field redefinition removes from pure-gravity on-shell amplitudes. The Goroff–Sagnotti density R^{αβ}_{γδ}R^{γδ}_{ρσ}R^{ρσ}_{αβ} is nonzero on Ricci-flat backgrounds (Schwarzschild below). So no published causal-set action has a coupling that is the counterpart of the R³ coefficient in `constraints/two-loop-divergence.md`. A test in causal sets needs a discrete operator that sees the Weyl tensor; the only work toward one that I found reconstructs the Riemann tensor from normal coordinates [3] or estimates one Weyl component from geodesic deviation [4], and neither builds an action.

## Read in the source
- [1, Sec. 3, Eq. `eq:Bsq_expected`]: lim B(B(4)) = R² − 2□R; [1, Eq. `eq:RicciScalar_CS`]: lim B(−2) = R.
- [1, Sec. 4, Eq. `eq:Bn-expect_value` and the line after]: ⟨Bⁿ(φ)⟩ → (□ − ½R)ⁿφ, proved by induction from the recursion Eq. `eq:Bn-expect_value_recursive`. The ℓ-suppressed remainder Ω_φ, which [1, Sec. 3.1] says "contains possible higher order contributions", is not computed.
- [1, Sec. 5, Eq. `eq:discreteAction`]: the proposed action is ℓ⁴ Σ_x [B(−2)/(16πG) + b² B²(4)], with continuum limit ∫√−g (R/16πG + b²R² − 2b²□R). In interval counts it is N − N₁ + 9N₂ − 16N₃ + 8N₄ plus b̃² times a bracket whose stacked-interval coefficients are the products C_nC_m of (1, −9, 16, −8).
- [1, Sec. 6]: the authors describe their result as "a way of extracting higher-order scalar curvature in causal sets", and list as a new direction "the construction of new operators that converge to curvature-invariants beyond the Ricci-scalar".
- [3, abstract] (Madsen 2026) constructs approximate normal coordinates and recovers "the full Riemann tensor from causal order and element counts", with an error bound for samples in a fixed space-time. [4, abstract] (Ibrahim & Bombelli 2026) report "on the feasibility of using the analog of geodesic deviation to find a component of the Weyl tensor" and estimate that N ≳ 10⁸ elements are needed.

## Computed here
1. **The operator identities, for any R(x).** With Δ = □ − ½R and □c = 0 for a constant: Δ(−2) = R; Δ²(4) = R² − 2□R (the paper's equation); Δ³(−8) = R³ − 2R□R − 2□(R²) + 4□²R. The last matches [1, Eq. `eq:R^n`] at n = 3, which reads R³ = lim B³(−8) − 4□²R + …, since −(−2)^{n−1} = −4. The proof needs only that □ is linear and kills constants, so the check uses a periodic finite-difference □ and a random R.
2. **On shell.** If R = 0 then Δc = 0, so Δⁿc = 0 for all n. In the check, n = 1…6 vanish identically with R = 0, and with R → λR, Δ³(−8) is the cubic λ³R³ − 2λ²(R□R + □R²) + 4λ□²R, with no λ⁰ term.
3. **Integrated.** With periodic boundaries the □-total-derivatives drop out: Σ_x Δ²(4) = Σ R² and Σ_x Δ³(−8) = Σ (R³ − 2R□R). Both are zero at R = 0.
4. **The printed count action.** With α₄ = −4/√6 and β₄ = 4/√6 [1, Table 1], ℓ⁴B²(4)/(4α₄²) = 1 − 2Σ C_i(·) + Σ C_iC_j(·), which reproduces the bracket in [1, Sec. 5] (linear coefficient −2; quadratic ones C_iC_j, 16 entries, e.g. 81 for N₂,₂ and −144 for N₂,₃ and N₃,₂).
5. **Goroff–Sagnotti is not zero on shell.** On Schwarzschild the curvature operator on bivectors has eigenvalues a, a, −a/2 (×4) with a = ±2M/r³ (Ricci-flat needs each row to sum to zero). Then R_{abcd}R^{abcd} = 4·tr M² = 48M²/r⁶ (the Kretschmann scalar, check), and R^{αβ}_{γδ}R^{γδ}_{ρσ}R^{ρσ}_{αβ} = 8·tr M³ = 8·(3/2)a³ = ±96M³/r⁹, nonzero (overall sign depends on the curvature sign convention).

```check
import math
import numpy as np
n = 64
L = np.zeros((n, n))
for i in range(n):
    L[i, i] = -2.0; L[i, (i + 1) % n] = 1.0; L[i, (i - 1) % n] = 1.0
rng = np.random.default_rng(7)
R = rng.normal(size=n)
one = np.ones(n)
def Delta(f, R):
    return L @ f - 0.5 * R * f
# box kills constants, and sums of box f vanish (periodic)
assert np.max(np.abs(L @ one)) < 1e-12
assert np.max(np.abs(one @ L)) < 1e-12
# 1. identities
assert np.max(np.abs(Delta(-2 * one, R) - R)) < 1e-12
d2 = Delta(Delta(4 * one, R), R)
assert np.max(np.abs(d2 - (R**2 - 2 * (L @ R)))) < 1e-10
d3 = Delta(Delta(Delta(-8 * one, R), R), R)
rhs3 = R**3 - 2 * R * (L @ R) - 2 * (L @ (R**2)) + 4 * (L @ (L @ R))
assert np.max(np.abs(d3 - rhs3)) < 1e-9
# 2. on shell (R = 0) every power vanishes
for k in range(1, 7):
    f = (-2.0) ** k * one
    for _ in range(k):
        f = Delta(f, 0 * R)
    assert np.max(np.abs(f)) < 1e-12
lam = 0.37
d3l = Delta(Delta(Delta(-8 * one, lam * R), lam * R), lam * R)
pred = lam**3 * R**3 - 2 * lam**2 * (R * (L @ R) + L @ (R**2)) + 4 * lam * (L @ (L @ R))
assert np.max(np.abs(d3l - pred)) < 1e-9
# 3. integrated: total derivatives drop
assert near(d2.sum(), (R**2).sum(), rel=1e-9)
assert near(d3.sum(), (R**3 - 2 * R * (L @ R)).sum(), rel=1e-9)
# 4. printed count action: alpha = -beta = -4/sqrt6, C = (1,-9,16,-8)
a4, b4 = -4 / math.sqrt(6), 4 / math.sqrt(6)
C = [1, -9, 16, -8]
assert sum(C) == 0
assert near(2 * a4 * b4 * 4 / (4 * a4**2), -2.0, rel=1e-12)
assert near(b4**2 * 4 / (4 * a4**2), 1.0, rel=1e-12)
printed = [[1, -9, 16, -8], [-9, 81, -144, 72], [16, -144, 256, -128], [-8, 72, -128, 64]]
assert all(printed[i][j] == C[i] * C[j] for i in range(4) for j in range(4))
# 5. Schwarzschild: eigenvalues a, a, -a/2 x4 with a = 2M/r^3 (M = r = 1)
a = 2.0
ev = [a, a] + [-a / 2] * 4
assert near(4 * sum(e**2 for e in ev), 48.0, rel=1e-12)       # Kretschmann 48 M^2/r^6
riem3 = 8 * sum(e**3 for e in ev)
assert near(riem3, 96.0, rel=1e-12) and abs(riem3) > 0           # Goroff-Sagnotti density nonzero
```

## What it assumes
- The continuum limit is the sprinkling average at ℓ → 0, as in [1]; the ℓ-suppressed remainders Ω are not computed in [1] and could contain Riemann or Weyl terms at higher order in ℓ. Whether such terms survive in an action scaled to keep them finite is not known (argued, not checked).
- The on-shell argument is the standard one: in pure gravity a term with a factor of R or R_{μν} can be moved by a field redefinition into higher-order terms, and does not change on-shell amplitudes or the ln μ² coefficient; the Goroff–Sagnotti density is the only cubic invariant that survives on Ricci-flat backgrounds (as used in `constraints/two-loop-divergence.md` and its source [2]). I apply it to the continuum limits; it was not derived for the discrete sum.
- These are bare operators of a proposed action. In a causal-set path integral the effective R³ coefficient would be generated by the sum over causal sets whatever the bare action is; nobody has computed that.

## What it leaves open
- A discrete operator whose sprinkling average converges to a Weyl or Riemann invariant (Riem², Riem³) built only from interval counts, as [1, Sec. 6] proposes. [3] reconstructs the Riemann tensor but through normal coordinates and parallel transport, not as an action density; I opened only its abstract.
- Any calculation of an effective two-loop coefficient, or its ln μ² dependence, in causal sets. The `survey/causal-sets/two-loop-divergence.md` verdict (not-addressed) is unchanged; this file says why the one family of higher-curvature terms in print cannot change it.

## Sources
1. de Brito, Eichhorn & Pfeiffer 2023, "Higher-order curvature operators in causal set quantum gravity", arXiv:2301.13525 (Eur. Phys. J. Plus 2023). **Opened**: arXiv TeX, Secs. 1–6 and App. A.
2. Bern, Cheung, Chi, Davies, Dixon & Nohle 2015, arXiv:1507.06118. **Not opened** here; through `constraints/two-loop-divergence.md`.
3. Madsen 2026, "Reconstruction of the Riemann tensor from causal order and element counts", arXiv:2610.36695. **Abstract only.**
4. Ibrahim & Bombelli 2026, "The Weyl Tensor for Gravitational-Wave Causal Sets: Thickness of Geodesic Analogs and Geodesic Deviation", arXiv:2611.09056. **Abstract only.**
