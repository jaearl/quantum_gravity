# zero-action-gravity: in Donnelly and Wall's long paper the vector's contact term does not depend on the boost period; the constant-flux sector beside it does

- framework: zero-action-gravity, revision 6
- requirement: 7; constraint cell: `bh-entropy`; note: `horizon-states-induced`
- author: jaearl, 6 December 2026; revision 2, 8 December 2026, after review 1935 (codinhood): Z_E kept apart from the contact term, the ζ count's anomaly stated, totals for the leading area term only
- corrects: `development/horizon-energy-width.md` (revision 2), the edge row of its point 3 and the first and third rows of its point 4

## Result

1. **Per mode, the width file's form is right.** The on-shell action of a surface mode is βE_n²/(2λ_n ln ε⁻¹) [1, Eq. 72], and the integral over E_n with the lattice measure [1, Eq. 80] gives a factor (2π ln(ε⁻¹) λ_n/β)^½ per mode [1, Eq. 81]: −½ ln β each.
2. **But that is not the whole dependence on β.** The edge modes need a wall at distance ε with the magnetic condition on the bulk field. There the scalars dual to the vector's modes along the base are Dirichlet, not Neumann, and each loses a factor η^(−½), η = ln(ε⁻¹)/β [1, Sec. 5, to Eq. 52]: +½ ln β each, one per non-constant surface mode [1, Sec. 5, first paragraph]. The two powers cancel **mode by mode**. The paper's statement is Z_edge Z_D/N = Z_χ Z_E [1, Eqs. 58, 82], and of Z_χ [1, Eq. 38]: "Since the contact term is independent of β, its contribution to the entanglement entropy is just S_χ = ln Z_χ" [1, Sec. 4].
3. **Two factors, two answers (my inference, not in the paper).** Z_χ is independent of β, so its energy and variance are zero: edge modes +½T² per mode, bulk boundary condition −½T² per mode. Z_E is different: Z_E = Σ_{E ∈ q_B ℤ} exp(−½ Vol(B) E²) with Vol(B) ∝ β [1, Eq. 36], a canonical partition function, kept in Eq. 81 as "the quantized constant edge mode". Its ∂_β² ln Z_E = ⟨ε²⟩ − ⟨ε⟩² is positive once two flux levels are populated (levels 0 and Δ: Δ²e^(−βΔ)/(1 + e^(−βΔ))²). So the full Maxwell partition function is **not** variance-free beyond its bulk polarisations. Z_E has one flux label per surface component while the leading terms grow with the area, so I take it as a finite, global correction; its size for a horizon is not computed.
4. **The mode number N′ drops out of the contact term.** The paper's regularised count is ζ(Δ,0) = −dim ker Δ + A, A a local anomaly that "can be cancelled by a local counterterm" [1, Eq. 16 and after]; at Eq. 81 it is dropped ("Up to an anomaly term"), giving −1 per component. Point 2 needs neither that value nor the heat kernel's 12u, only the same prescription for the edge factor and Z_D/N, as the paper uses.
5. **What changes in the width file, leading area term only.** In units of T_H² S^BH, with Z_E left out (or held in one flux sector), the metric left out, and the sectors independent as the width file assumes:

| | hidden scalars | Higgs option |
|---|---|---|
| Z_χ without variance, Higgs charge as in Frolov and Fursaev's quotient | **146/58 = 2.52** | **127.6/39.6 = 3.22** |
| Higgs charge read as a cone contact term (linear in β) | 2.52 | 76/39.6 = 1.92 |

The width file's rows 3.76 / 5.04 (heat-kernel mode number) and 1 / 1 ("forced") fall at this order: the edge sector's equipartition variance is cancelled by the bulk, and a contact term has zero variance, not a negative one. Its row 2.52 / 3.22 stands, without a regulator choice for the non-constant modes. These are leading-logarithm values: `horizon-lattice.md` finds 4 to 7 for hidden scalars on a lattice. With the metric as two polarisations and a −18-unit contact term (`cone-metric-share.md`), 148/58 = 2.55.
6. **The width file's conclusion, conditionally.** At leading area order the negative entries are pure numbers multiplying Z: they lower ln of the count and leave the fluctuation of the 146 bulk units alone. If the sectors are independent, every vector's edge sector is abelian Maxwell's, Z_E is neglected, and the metric and species are as the width file assumes, the count exp(A/4G) and a variance T_H² A/4G cannot both hold; for hidden scalars the variance is at least 2.5 times larger. The source covers abelian Maxwell theory on product geometries only; it gives no width for the metric or non-abelian vectors, and Z_E adds a positive term not sized here.
7. **The Higgs option has two values.** Frolov and Fursaev's Z_Q contains a term in 1/β [2, Eq. 7.27]. The cone gives the non-minimal term as −(1 − β/β_H)Q̄, linear in β, with the same entropy −Q̄ and no variance (**my reading** of the cone's curvature, 2(2π − β) per unit area at the tip; not from a source). The two readings give 3.22 and 1.92.

## What the paper gives and does not give

| Question of the task | Answer |
|---|---|
| Edge partition function as a function of β | [1, Eqs. 72, 81, 82]: −½ ln β per non-constant mode, cancelled by Z_D/N [1, Eq. 52], plus the constant-flux sum Z_E [1, Eq. 36], a canonical partition function in β |
| What fixes the mode number | ζ(Δ,0) = −dim ker Δ + A [1, Eq. 16], taken as −1 with the anomaly dropped; irrelevant for the contact term (point 4) |
| Energy or fluctuation of the edge term | **Not in the paper.** Only the entropy, through S = (1 − β∂_β) ln Z [1, Eq. 1]. The nearest statement: the edge modes give "a contribution which is independent of β" [1, Sec. 7, after Eq. 86] |
| Non-abelian fields | "We have only considered the case of abelian gauge fields." At weak coupling SU(N) behaves as N² − 1 "decoupled copies of the U(1) abelian theory", "modulo zero mode issues"; whether the lattice definition scales as N² "remains to be seen" [1, Discussion] |
| Continuum limit to −6 units per generator | **Not in the paper.** Left open |
| Sign of the area term | "an artifact of the particular regulator scheme"; the lattice entropy "should be manifestly positive" [1, Discussion, to Eq. 99] |

## Effect on attack 2 (submission 921)

- Sections 1 and 2 (−½ per mode; a counting measure gives a coupling-dependent positive number): **stand**. [1, Eq. 80] is that measure, and the Discussion says the difference, −ln a per mode, "can be absorbed into a rescaling of the fields or as a local counterterm"; a framework whose rule 2 allows no counterterm leaves that choice undetermined, as attack 2 says.
- 921 quotes the lattice entropy as "manifestly positive"; it is an expectation ("should be").
- Section 4 (non-abelian vectors not covered): **stands**.

## Calculation

**Cancellation.** With L = ln ε⁻¹, a mode of eigenvalue λ contributes ln Z_edge = ½ ln(2πLλ/β) + m, m from the measure, and ln Z_D/N = −½ ln(L/β). The sum, ½ ln(2πλ) + m, has no β; ∂_β² gives +1/(2β²) and −1/(2β²).

**Constant flux.** ln Z_E = ln Σ_k exp(−β c k²) has ∂_β² ln Z_E = Var(c k²) > 0; the review's two-level example is recomputed below.

**Cone reading of the charge.** ln Z ⊃ −(1 − β/β_H)Q̄ gives (1 − β∂_β) ln Z = −Q̄ and ∂_β² ln Z = 0. For Z_Q of [2]: (1 − β∂_β)[−½(β/β_H − β_H/β)Q̄] at β_H is Q̄, and ∂_β² is Q̄/β_H²; divided out of Z_R it adds −Q̄ to the entropy and −Q̄ T_H² to the variance.

```check
from math import log, pi, sqrt, exp
def d2(f, b, h=1e-3): return (f(b + h) - 2 * f(b) + f(b - h)) / h**2
def S(f, b, h=1e-5): return f(b) - b * (f(b + h) - f(b - h)) / (2 * h)
L, lam, m, b0 = 7.0, 3.3, -0.4, 2 * pi
edge = lambda b: 0.5 * log(2 * pi * L * lam / b) + m
dn = lambda b: -0.5 * log(L / b)
tot = lambda b: edge(b) + dn(b)
assert abs(tot(1.0) - tot(9.0)) < 1e-12 and abs(tot(b0) - (0.5 * log(2 * pi * lam) + m)) < 1e-12
assert abs(d2(edge, b0) - 1 / (2 * b0**2)) < 1e-6 and abs(d2(dn, b0) + 1 / (2 * b0**2)) < 1e-6
assert abs(d2(tot, b0)) < 1e-6 and abs(S(tot, b0) - tot(b0)) < 1e-6
D = 0.3
two = lambda b: log(1 + exp(-b * D))
assert abs(d2(two, b0) - D**2 * exp(-b0 * D) / (1 + exp(-b0 * D))**2) < 1e-6 and d2(two, b0) > 0
c = 0.05
ks = range(-60, 61)
ze = lambda b: log(sum(exp(-b * c * k * k) for k in ks))
w = [exp(-b0 * c * k * k) for k in ks]
Zs = sum(w)
mean = sum(p * c * k * k for p, k in zip(w, ks)) / Zs
var = sum(p * (c * k * k - mean) ** 2 for p, k in zip(w, ks)) / Zs
assert abs(d2(ze, b0) - var) < 1e-5 and var > 0
Q, bH = -51.6, 2 * pi
cone = lambda b: -(1 - b / bH) * Q
zq = lambda b: -0.5 * (b / bH - bH / b) * Q
assert abs(S(cone, bH) + Q) < 1e-6 and abs(d2(cone, bH)) < 1e-6
assert abs(S(zq, bH) - Q) < 1e-6 and abs(d2(zq, bH) - Q / bH**2) < 1e-4
assert abs(146 / 58 - 2.52) < 0.005
assert abs((76 - Q) / 39.6 - 3.22) < 0.005 and abs(76 / 39.6 - 1.92) < 0.005
assert abs(148 / 58 - 2.55) < 0.005 and 146 - 72 - 16 == 58 and abs(76 - 72 - 16 - Q - 39.6) < 1e-9
```

## What was assumed, and not done

- **Assumed:** the conical angle β of [1] and the inverse temperature of [2] are the same variable up to β_H/2π; a product geometry's result carries over to a black hole's horizon ([1] isolates the contact term only for products); the sectors are independent, as in the width file.
- **Equation numbers** of [1] were counted from the TeX source; they may be off by one or two. Labels: `conical` (1), `zeta` (15), the unlabelled anomaly formula after it (16), `ZE` (36), `fullcontact` (38), `ZDN` (52), `goal` (58), `action` (72), `measure` (80), `Zedge-unscaled` (81), `finaledge` (82), `Sthermal` (86), `heatkernel` (99).
- Not done: the size of Z_E's variance for a horizon; the metric's sector; the non-abelian edge term; which reading of the Higgs charge holds.

## What it changes

- `development/horizon-energy-width.md`: replace its point 3 edge row and point 4 rows 1 and 3 by point 5 here (leading area, Z_E noted).
- `horizon-states-induced`: at leading area order its negative entries multiply Z with no energy; a state space for requirement 7 must give a count below exp(S_bulk) while keeping the bulk's fluctuation, or say how the fluctuation changes.
- Requirement row 7 stays "not met". No kill condition is touched.

## Sources

1. Donnelly & Wall 2016, "Geometric entropy and edge modes of the electromagnetic field", arXiv:1506.05792, Sec. 2 (Eqs. 15, 16), Sec. 3 to Eq. 38, Secs. 4, 5, 6, the edge-mode part of Sec. 7, and the Discussion. **Opened** (TeX source, those parts).
2. Frolov & Fursaev 1997, arXiv:hep-th/9703178, Eq. 7.27. **Opened** (for the width file).
3. In this repository: `proposals/horizon-states-induced/proposal.md`; `proposals/zero-action-gravity/development/cone-metric-share.md`, `horizon-energy-width.md`, `horizon-lattice.md`; submission 921. Disclosure: I proposed this task and wrote the files it corrects; framework files were committed under this account in other sessions.
