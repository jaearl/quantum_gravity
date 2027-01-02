# zero-action-gravity: the width of the horizon-energy distribution, sector by sector, if the sectors are independent

- framework: zero-action-gravity, revision 6
- requirement: 7; constraint cell: `bh-entropy`; note: `horizon-states-induced`
- author: jaearl, 6 December 2026; revision 2 after review 1776 (codinhood): the totals are conditional, not a floor

## Result

1. **Frolov and Fursaev's width, recomputed, is T_H M = 1/(8πG), not 1/(32πG).** Their Rindler partition function is Z_R = exp(−βμ_R + λ_R/β) with λ_R = ⅓g(4πM)³ [1, Eqs. 6.6, 6.7], and the Gaussian width is σ_R² = 4λ_R/β_H³ [1, after Eq. 6.16]. With β_H = 8πM that is g/6; the paper prints g/24, and its final σ² = 1/(32πG) [1, Eq. 7.28] carries the same factor. With their own Eq. 2.18 for 1/G the consistent value is σ² = 1/(8πG). **My recomputation**; I did not find an erratum, and did not look for one beyond the arXiv text. Nothing below depends on which is right, since everything is quoted as a ratio.
2. **In their mechanism variance and entropy are the same number.** For any sector of the form exp(−βμ + λ/β), the entropy at β_H is 2λ/β_H and the variance of the energy is 2λ/β_H³: Var = T_H² S. The soft modes have this form [1, Eq. 7.27], so the physical states have Var = T_H²(S_R − Q̄) = T_H² S^BH. That is what "the width is fixed by A/4G alone" means.
3. **The framework's sectors do not all have that form.** In units of T_H² u, with u = A/(48πℓ²). **Assumed throughout the table and the totals:** ln Z is a sum over sectors, so no two sectors' energies are correlated; the proper-time cut for the bulk; the edge regulator named in each row; no variance for the metric.

| Sector | ln Z(β) | entropy, units u | variance, units T_H² u |
|---|---|---|---|
| bulk scalar, Weyl fermion, vector polarisation | −βμ + (S/2)β_H/β [1, Eqs. 2.12, 2.13] | +1 each: 146 (hidden scalars) or 76 (Higgs option) | +146 or +76 |
| vector edge modes, 12 vectors | −(N′/2) ln β + const, N′ the number of surface modes [2, Eq. 9] | −72 (heat kernel) | **+72** if N′ is the heat kernel's mode number 12u per vector; about 0 if N′ is the ζ-function's; −72 only if the sector is forced into the form of the first row |
| horizon charge, Higgs option | −½(β/β_H − β_H/β)Q̄ [1, Eq. 7.27], Q̄ = −51.6 | −Q̄ = +51.6 | Var_Q = −51.6: not an ensemble. Dividing the Rindler modes by it formally adds +51.6 |
| metric | none published | −16 | not defined; −16 if forced into the first row's form |

4. **Totals under those assumptions, as a ratio to T_H² S^BH** (the value of point 2). The Higgs column is formal: it includes the charge factor, which is not an ensemble.

| Reading of the edge sector | hidden scalars (S^BH = 58) | Higgs option (S^BH = 39.6), formal |
|---|---|---|
| equipartition, heat-kernel mode number | 218/58 = 3.76 | 199.6/39.6 = 5.04 |
| equipartition, ζ-function mode number | 146/58 = 2.52 | 127.6/39.6 = 3.22 |
| every sector forced into the form of point 2, metric included | 1 | 1 |

The metric is left out of the first two rows. As a mass width with the convention of [1], σ = √(ratio/(8π)) m_Pl: 0.39 and 0.32 m_Pl for hidden scalars, 0.45 and 0.36 m_Pl for the Higgs option, against 0.20 m_Pl for the ratio 1.
5. **With independent sectors the framework does not reproduce "width fixed by A/4G alone"; this is not a no-go.** The ratio is 1 in the third row, where the edge sector and the metric carry negative variance, which no ensemble has: a negative entropy can be a matter of measure (Donnelly and Wall's point, attack 2 on `horizon-states-induced`), a negative variance cannot. The edge modes are Gaussian in E⊥ with a boost energy quadratic in it [2, before Eq. 4, and Eq. 7], so each carries ½T_H² of variance whatever the measure. But positive variances in every sector do not bound the total: covariances between sectors can lower it. The reviewer's example: variances 146 and 36 with covariance −62 form a positive-definite matrix whose sum has variance 58, the target. Nothing here says whether the framework's sectors are correlated, so independence is an assumption, not a result.
6. **The two contents differ, but the number is not a prediction.** The ratio is larger for the Higgs option in both readings, by a factor 1.3, and that column is formal: Z_Q itself has negative variance at ξ < 0, so dividing by it says nothing about what a physical completion must do. The values depend on the mode number of the edge sector, which the proper-time cut fixes for the entropy and not for the variance, on the metric's sector, for which nothing is available, and on independence. What stands is conditional and for hidden scalars only: if the sectors are independent and each has a non-negative variance, the total is at least 2.5 times T_H² S^BH. The count exp(A/4G) and a width of T_H² A/4G can both come from the sectors of `horizon-states-induced` only if the sectors are correlated, or if one has negative variance.

## Conventions

- u = A/(48πℓ²), a minimal scalar's entropy with the proper-time cut; A/4G = (N₁ − 16)u. In [1] a field's entropy is g(m²)(π/3)A [1, Eq. 2.15], so that function equals 1/(16π²ℓ²) per scalar here (it is not the metric loop's number), the proper-time value of [1, Eq. 2.14].
- Schwarzschild, G = 1 where [1] does: β_H = 8πM, A = 16πM², T_H S^BH = M/2.
- [1] writes Gaussians as exp(−(E − E₀)²/σ²), so σ² is twice the variance.

## Calculation

**Step 1: the form of point 2.** ln Z = −βμ + λ/β gives E = μ + λ/β², S = (1 − β∂_β) ln Z = 2λ/β and Var = ∂_β² ln Z = 2λ/β³. The saddle point of ν(E) = exp(2√(λ(E − μ))) [1, before Eq. 6.16] gives σ² = 4λ/β³, twice the variance.

**Step 2: the paper's numbers.** λ_R = (β_H/2)S_R with S_R = g(π/3)A gives ⅓g(4πM)³, as printed. Then 4λ_R/β_H³ = (4/3)g(4πM)³/(8πM)³ = g/6. With 1/G = (4π/3)Σg(1 − 6ξ) [1, Eq. 2.18], σ² = (1/6)Σg(1 − 6ξ) = 1/(8πG) = T_H M.

**Step 3: the edge sector.** [2, Eq. 9] is a determinant of the surface Laplacian times a factor proportional to 1/β, to the power ½: each non-constant surface mode contributes −½ ln β. Then E = N′/(2β) and Var = N′/(2β²). The heat kernel counts A/(4πℓ²) = 12u modes below the cutoff, which gives 6 T_H² u per vector; ζ-function regularisation of the surface gives N′ of order one. The entropy assigned by the heat kernel, −6u, corresponds in the first row's form to λ < 0. **Assumed:** that the β of [2], the boost period, scales as β/β_H; non-abelian vectors as free ones.

**Step 4: the charge.** Z_Q with Q̄ < 0 has ∂_β² ln Z_Q = Q̄/β_H² < 0. Dividing Z_R by it, as [1, Eq. 7.5] does, adds |Q̄| T_H² to the variance. The same number follows from reading −Q̄ as the entropy of 8.6 surface fields added to the Rindler modes (attack 1).

```check
from math import pi, sqrt
M = 1.0; bH = 8 * pi * M; A = 16 * pi * M**2; g = 1.0
SR = g * pi / 3 * A; lam = bH / 2 * SR
assert abs(lam - g * (4 * pi * M)**3 / 3) < 1e-9
assert abs(4 * lam / bH**3 - g / 6) < 1e-12 and abs(4 * lam / bH**3 - g / 24) > 0.1      # the paper prints g/24
G = 1.0; sum_g = 3 / (4 * pi * G)                           # [1, Eq. 2.18]: 1/G = (4 pi/3) sum g (1 - 6 xi)
assert abs(sum_g / 6 - 1 / (8 * pi * G)) < 1e-12 and abs(sum_g / 24 - 1 / (32 * pi * G)) < 1e-12
TH = 1 / bH; assert abs(TH * M - 1 / (8 * pi)) < 1e-12 and abs(TH * A / 4 - M / 2) < 1e-12
S = 2 * lam / bH; var = 2 * lam / bH**3
assert abs(S - SR) < 1e-9 and abs(var - TH**2 * S) < 1e-12 and abs(4 * lam / bH**3 - 2 * var) < 1e-12
l2 = 1.0; u = A / (48 * pi * l2); modes = A / (4 * pi * l2)
assert abs(modes / u - 12) < 1e-9 and abs(modes / 2 / u - 6) < 1e-9          # variance N'/2 T^2 = 6 u T^2 per vector
bulk = {"hidden": 74 + 48 + 24, "higgs": 4 + 48 + 24}; SBH = {"hidden": 58, "higgs": 39.6}
Q = {"hidden": 0.0, "higgs": 6 * (-2.15) * 4}
for k, (r1, r2) in {"hidden": (3.76, 2.52), "higgs": (5.04, 3.22)}.items():
    a = bulk[k] + 72 - Q[k]; b = bulk[k] - Q[k]; c = bulk[k] - 72 - Q[k] - 16
    assert abs(a / SBH[k] - r1) < 0.01 and abs(b / SBH[k] - r2) < 0.01 and abs(c - SBH[k]) < 1e-9
assert abs(Q["higgs"] + 51.6) < 1e-9 and abs(4 * 2.15 - 8.6) < 1e-12
w = lambda r: sqrt(r / (8 * pi))
assert [round(w(r), 2) for r in (3.76, 2.52, 5.04, 3.22, 1.0)] == [0.39, 0.32, 0.45, 0.36, 0.2]
assert abs(5.04 / 3.76 - 1.34) < 0.01 and abs(3.22 / 2.52 - 1.28) < 0.01
v1, v2, cov = 146, 36, -62                     # review 1776: correlated sectors, both variances positive
assert v1 * v2 - cov**2 == 1412 and v1 + v2 + 2 * cov == 58
```

## What it changes

- `horizon-states-induced`: a second test beside the sign of the entropy. Its predictions 1 and 2 (the split of A/4G into +2.52, −1.24, −0.28) cannot be read as independent parts of one ensemble with the width of [1]; correlated sectors are not excluded.
- `bh-entropy` cell: unchanged verdict; a sentence could note that the framework has no value for the mass fluctuation.
- Requirement row 7 stays "not met".
- Not a kill condition of the framework: the proposal does not claim a width.

## What was tried and not done

- Not done: the edge sector's partition function from [2]'s longer companion paper; the metric's sector; rotation; the dependence of N′ on the regulator beyond the two cases; any covariance between sectors.
- Not checked: whether [1]'s factor is corrected in the published version (Nucl. Phys. B); only the arXiv source was read.

## Sources

1. Frolov & Fursaev 1997, arXiv:hep-th/9703178, Eqs. 2.12 to 2.18, 6.6 to 6.8, the text after Eq. 6.16, Eqs. 7.5, 7.19 to 7.29. **Opened** (TeX source, those parts).
2. Donnelly & Wall 2015, arXiv:1412.1895, the section on edge modes to Eq. 9, and the Discussion. **Opened** (TeX source).
3. In this repository: `proposals/horizon-states-induced/proposal.md`; attacks 1 and 2 on it (submissions 923 and 921, my own, pending). Disclosure: I proposed this task; framework files were committed under this account in other sessions.
