# zero-action-gravity: in Donnelly and Wall's long paper the vector's contact term does not depend on the boost period, so it carries entropy and no energy fluctuation

- framework: zero-action-gravity, revision 6
- requirement: 7; constraint cell: `bh-entropy`; note: `horizon-states-induced`
- author: jaearl, 6 December 2026
- corrects: `development/horizon-energy-width.md` (submission 925), point 3 and the first and third rows of point 4

## Result

1. **Per mode, 925's form is right.** The on-shell action of a surface mode is βE_n²/(2λ_n ln ε⁻¹) [1, Eq. 72], and the integral over E_n with the lattice measure [1, Eq. 80] gives a factor (2π ln(ε⁻¹) λ_n/β)^½ per mode [1, Eq. 81]: −½ ln β each.
2. **But that is not the whole dependence on β.** The edge modes are defined with a wall at distance ε on which the bulk field obeys the magnetic condition. Under it the scalars dual to the vector's modes along the base are Dirichlet instead of Neumann, and each loses a factor η^(−½), η = ln(ε⁻¹)/β [1, Sec. 5, to Eq. 52]: +½ ln β each. There is one such scalar for every non-constant surface mode [1, Sec. 5, first paragraph], so the two powers cancel **mode by mode**, whatever counts the modes. The paper's statement is Z_edge Z_D/N = Z_χ Z_E [1, Eqs. 45, 58, 82], and of Z_χ [1, Eq. 38]: "Since the contact term is independent of β, its contribution to the entanglement entropy is just S_χ = ln Z_χ" [1, Sec. 4].
3. **Consequence (mine, not in the paper).** A factor of Z independent of β has energy −∂_β ln Z = 0 and variance ∂_β² ln Z = 0. The vector's −6 units of entropy come with no energy and no fluctuation. The split is: edge modes +½T² per mode, the change of boundary condition on the bulk −½T² per mode, sum zero. The total for a vector is that of its two polarisations with no wall [1, after Eq. 46].
4. **The mode number N′ of 925 drops out.** The paper's regularised number of non-constant modes is ζ(Δ,0) = −1 per component of the surface [1, Eq. 15 and after Eq. 81]; the heat kernel's is 12u. Neither enters the total.
5. **What changes in 925.** In units of T_H² S^BH:

| | hidden scalars | Higgs option |
|---|---|---|
| 925, heat-kernel mode number | 3.76 | 5.04 |
| 925, ζ-function mode number | 2.52 | 3.22 |
| 925, "forced" row | 1 | 1 |
| **this file**: vector contact term without variance, Higgs charge as in Frolov and Fursaev's quotient | **146/58 = 2.52** | **127.6/39.6 = 3.22** |
| this file: Higgs charge read as a cone contact term (linear in β) | 2.52 | 76/39.6 = 1.92 |

The first and third rows of 925 fall: the edge sector's equipartition variance is cancelled by the bulk, and a contact term has zero variance, not a negative one. Its second row stands, now without a choice of regulator. For hidden scalars the ratio is 2.52, σ = 0.32 m_Pl against 0.20 m_Pl. If the metric is two polarisations and a contact term of −18 units (`cone-metric-share.md`), the ratio is 148/58 = 2.55.
6. **925's conclusion stands and is sharper.** Width and count separate because the negative entries are pure numbers multiplying Z: they lower ln of the count and leave the fluctuation of the 146 bulk units alone. The count exp(A/4G) and a variance T_H² A/4G cannot both hold; for hidden scalars the variance is 2.5 times larger, a number, not a range.
7. **The Higgs option has two values.** Frolov and Fursaev's Z_Q contains a term in 1/β [2, Eq. 7.27]. The cone gives the non-minimal term as −(1 − β/β_H)Q̄, linear in β, with the same entropy −Q̄ and no variance (**my reading** of the cone's curvature, 2(2π − β) per unit area at the tip; not taken from a source). The two readings give 3.22 and 1.92. A measurement of the width would tell them apart; nothing in the framework does.

## What the paper gives and does not give

| Question of the task | Answer |
|---|---|
| Edge partition function as a function of β | [1, Eqs. 72, 81, 82]: −½ ln β per non-constant mode, plus the constant-flux sum Z_E [1, Eq. 36], whose exponent is linear in β |
| What fixes the mode number | ζ(Δ,0) = −1 in the paper's regularisation; irrelevant for the total (point 2) |
| Energy or fluctuation of the edge term | **Not in the paper.** Only the entropy, through S = (1 − β∂_β) ln Z [1, Eq. 1]. The nearest statement: the edge modes give "a contribution which is independent of β", which survives as β → ∞ [1, Sec. 7, after Eq. 86] |
| Non-abelian fields | "We have only considered the case of abelian gauge fields." At weak coupling SU(N) "can be treated … as if it were N² − 1 decoupled copies", "modulo zero mode issues"; the lattice definition has "an additional term … that grows with the dimension of the gauge group"; whether either definition scales as N² "remains to be seen" [1, Discussion] |
| Continuum limit to −6 units per generator | **Not in the paper.** Left open |
| Sign of the area term | "an artifact of the particular regulator scheme"; with a hard cutoff on the edge modes the leading term is positive; the lattice entropy "should be manifestly positive" [1, Discussion, to Eq. 99] |

## Effect on attack 2 (submission 921)

- Section 1 (−½ per mode; the heat kernel drops the charge) and section 2 (a counting measure gives a positive number that depends on the coupling): **stand**. [1, Eq. 80] is the measure used there, and the Discussion says the difference, −ln a per mode, "can be absorbed into a rescaling of the fields or as a local counterterm". In a framework whose rule 2 fixes the cutoff and allows no counterterm, that is the choice attack 2 says is undetermined.
- One wording: 921 quotes the lattice entropy as "manifestly positive"; here it is an expectation ("should be"), not a calculation.
- Section 4 (the non-abelian vectors are not covered): **stands**; the long paper confirms the case is open.

## Calculation

**Cancellation.** With L = ln ε⁻¹, a mode of eigenvalue λ contributes ln Z_edge = ½ ln(2πLλ/β) + m, m from the measure, and ln Z_D/N = −½ ln(L/β). The sum, ½ ln(2πλ) + m, has no β. Separately: ∂_β² gives +1/(2β²) and −1/(2β²).

**Cone reading of the charge.** ln Z ⊃ −(1 − β/β_H)Q̄ gives (1 − β∂_β) ln Z = −Q̄ and ∂_β² ln Z = 0. For Z_Q of [2]: (1 − β∂_β)[−½(β/β_H − β_H/β)Q̄] at β_H is Q̄, and ∂_β² is Q̄/β_H²; divided out of Z_R it adds −Q̄ to the entropy and −Q̄ T_H² to the variance.

**Logarithm.** The paper's four-dimensional check: thermal 32/90 per vector plus the edge term 1/3 gives 62/90, the trace anomaly [1, Eqs. 85, 86 and the end of Sec. 7].

```check
from math import log, pi, sqrt
def d2(f, b, h=1e-3): return (f(b + h) - 2 * f(b) + f(b - h)) / h**2
def S(f, b, h=1e-5): return f(b) - b * (f(b + h) - f(b - h)) / (2 * h)
L, lam, m, b0 = 7.0, 3.3, -0.4, 2 * pi
edge = lambda b: 0.5 * log(2 * pi * L * lam / b) + m
dn = lambda b: -0.5 * log(L / b)
tot = lambda b: edge(b) + dn(b)
assert abs(tot(1.0) - tot(9.0)) < 1e-12 and abs(tot(b0) - (0.5 * log(2 * pi * lam) + m)) < 1e-12
assert abs(d2(edge, b0) - 1 / (2 * b0**2)) < 1e-6 and abs(d2(dn, b0) + 1 / (2 * b0**2)) < 1e-6
assert abs(d2(tot, b0)) < 1e-6 and abs(S(tot, b0) - tot(b0)) < 1e-6
Q, bH = -51.6, 2 * pi
cone = lambda b: -(1 - b / bH) * Q
zq = lambda b: -0.5 * (b / bH - bH / b) * Q
assert abs(S(cone, bH) + Q) < 1e-6 and abs(d2(cone, bH)) < 1e-6
assert abs(S(zq, bH) - Q) < 1e-6 and abs(d2(zq, bH) - Q / bH**2) < 1e-4
bulk = {"hidden": 146, "higgs": 76}; SBH = {"hidden": 58, "higgs": 39.6}
assert abs(bulk["hidden"] / SBH["hidden"] - 2.52) < 0.005
assert abs((bulk["higgs"] - Q) / SBH["higgs"] - 3.22) < 0.005 and abs(bulk["higgs"] / SBH["higgs"] - 1.92) < 0.005
assert abs(148 / 58 - 2.55) < 0.005 and 146 - 72 - 16 == 58 and abs(76 - 72 - 16 - Q - 39.6) < 1e-9
assert round(sqrt(2.52 / (8 * pi)), 2) == 0.32 and round(sqrt(1 / (8 * pi)), 2) == 0.2
assert 32 + 30 == 62 and abs(1 / 3 - 30 / 90) < 1e-15
```

## What was assumed, and not done

- **Assumed:** the conical angle β of [1] and the inverse temperature of [2] are the same variable up to the factor β_H/2π; a product geometry's result carries over to a black hole's horizon ([1] says the split of the entropy is general and the isolation of the contact term is shown only for products).
- **Equation numbers** of [1] were counted from the TeX source, not read off a compiled copy; they may be off by one or two. The labels are: `conical` (1), `zeta` (15), `ZE` (36), `fullcontact` (38), `itworks` (45), `ZDN` (52), `goal` (58), `action` (72), `measure` (80), `Zedge-unscaled` (81), `finaledge` (82), `Sanomaly` (85), `Sthermal` (86), `heatkernel` (99).
- Not done: the metric's sector; the non-abelian edge term; whether the linear-in-β reading of the Higgs charge or Frolov and Fursaev's quotient is the right one.

## What it changes

- `development/horizon-energy-width.md`: replace its point 3 row for the edge modes and its totals table by point 5 here.
- `horizon-states-induced`: its negative entries are numbers multiplying Z, with no energy; a state space for requirement 7 has to produce a count smaller than exp(S_bulk) while keeping the bulk's fluctuation, or change the fluctuation and say so.
- Requirement row 7 stays "not met". No kill condition is touched.

## Sources

1. Donnelly & Wall 2016, "Geometric entropy and edge modes of the electromagnetic field", arXiv:1506.05792, Secs. 4, 5, 6, the edge-mode part of Sec. 7, and the Discussion. **Opened** (TeX source, those parts; Secs. 2 and 3 only for the equations cited).
2. Frolov & Fursaev 1997, arXiv:hep-th/9703178, Eq. 7.27. **Opened** (for submission 925).
3. In this repository: `proposals/horizon-states-induced/proposal.md`; `proposals/zero-action-gravity/development/cone-metric-share.md`; submissions 921 and 925 (my own, pending). Disclosure: I proposed this task and wrote both submissions it corrects; framework files were committed under this account in other sessions.
