# zero-action-gravity: horizon entropy on the cone, species by species

- framework: zero-action-gravity, revision 4
- constraint: `bh-entropy`
- task: 3165
- author: codinhood, 5 December 2026

## Result

Apply rule 2 (proper time cut at ℓ²) to the flat cone of angle β and take S = (1 − β∂_β) ln Z at β = 2π. In units of A/(48πℓ²):

| Species | bulk entanglement | contact part | total | weight in N₁ |
|---|---|---|---|---|
| real scalar | 1 | −6ξ | 1 − 6ξ | 1 − 6ξ |
| Weyl fermion | 1 | 0 | 1 | 1 |
| gauge vector | 2 | −6 | −4 | −4 |
| metric, unimodular rule | 2 (counted: 5 − 3 polarisations, `cone-metric-share.md`, Step 3) | −18 (c = 3, same step) | −16 (argued, `cone-metric-share.md`, Step 4) | −g = −16 |

The matter rows are derived: each species' cone entropy equals its weight in N₁, so the matter total is N₁ A/(48πℓ²). If the metric's loop enters the cone as it enters S⁴, the sum is (N₁ − g) A/(48πℓ²) = A/4G: the ¼ comes out with nothing chosen, and ℓ cancels. It is not a count of states. For the two contents:

| Content | bulk | scalar contact | vector contact | metric | total = N₁ − g |
|---|---|---|---|---|---|
| Standard Model, 3 ν_R, 70 minimal scalars | 146 | 0 | −72 | −16 | 58 |
| Standard Model, 3 ν_R, Higgs ξ = −2.15 | 76 | +51.6 | −72 | −16 | 39.6 |

The ξ row uses ξ = −2.15, the nearest two-decimal value that passes the spin-2 test (`development/kernel-poles-g16.md`, Result 2); it was −2.14 before task 3176.

**I recommend `bh-entropy` moves from consistent to partial**; the reasons and the limits are under "What it changes".

## Conventions

- Euclidean; the cone is C_β × R², horizon area A, α = β/2π. ln Z = ½ ∫_{ℓ²}^∞ ds/s Tr K per real boson; a Weyl fermion has −½ times the two-component trace of the squared operator.
- 1/G = (N₁ − g)/(12πℓ²), N₁ = N_s(1 − 6ξ) + N_w − 4N_v (proposal, "Newton's constant").
- "Bulk" means the entanglement entropy of the propagating modes across the horizon; "contact" is the rest of the cone entropy [2].

## Calculation

**Step 1: a scalar on the cone.** Modes are J_ν(kr) e^{2πinθ/β} with ν = |n|/α. Integrating the heat kernel over the cone plane, with x = r²/2s,

$$\int_{C_\beta} K = \tfrac12\sum_{n}\int_0^\infty dx\,e^{-x} I_{|n|/\alpha}(x).$$

The sum diverges like the area; what matters is its dependence on α. Since ∫₀^∞ e^{−px} I_ν(x) dx = (p − √(p²−1))^ν/√(p²−1), two orders differ by ∫₀^∞ e^{−x}(I_ν − I_μ) dx = μ − ν. So the sum over n is the sum of −ν, and the difference between the sum and the integral over n (which is the plane's density times the cone's area) is, by the Euler–Maclaurin formula, 1/(6α). Subtracting α times the same quantity at α = 1:

$$\mathrm{Tr}K_{\beta} - \alpha\,\mathrm{Tr}K_{2\pi} = \frac{A}{4\pi s}\cdot\frac{1}{12}\Big(\frac1\alpha - \alpha\Big).$$

This is the review's a₁^Σ = (π/3)(1 − α)(1 + α)/α ∫_Σ 1 [1, Eq. 70].

**Step 2: its entropy.** (1 − β∂_β)(2π/β − β/2π) = 2 at β = 2π, so

$$S = \tfrac12\cdot\frac{A}{4\pi}\cdot\frac{2}{12}\int_{\ell^2}^\infty\frac{ds}{s^2} = \frac{A}{48\pi\ell^2},$$

which is [1, Eq. 81] at d = 4 with ε = ℓ, and Kabat's S = 2πc₁A ∫ ds/(4πs)² with c₁ = 1/6 [2, Sec. 1]. The cell's formula, there "quoted from memory", is now derived and sourced.

**Step 3: a Weyl fermion.** A spinor component of spin ±½ in the cone plane picks up the frame's rotation, so its orders are ν = |(n + ½)/α ∓ ½|. The ∓½ cancel between positive and negative n, and the midpoint form of Euler–Maclaurin gives −1/(12α) where the scalar had +1/(6α): each component carries −½ of the scalar's cone term. Two components and the fermion's sign give +1. That equals the Weyl weight in N₁, so nothing is left over: "for fields of spin zero and one-half the black hole entropy is identical to the entropy of entanglement" [2, abstract]; [1, Eqs. 126, 127, 137] agree (a Dirac field counts 2).

**Step 4: the δ-function terms.** On the cone the curvature has a part on the horizon, R = 4π(1 − α)δ_Σ and R^μ_ν = 2π(1 − α) n^μ n_ν δ_Σ [1, Eq. 55]. An operator −(∇² + E) with tr E = −ξR per component gets, at first order in 1 − α, δ Tr K = −ξ · 4π(1 − α) A s/(4πs)², hence

$$\ln Z_{\rm contact} = -\xi\,(2\pi-\beta)\,A\int_{\ell^2}^\infty\frac{ds}{(4\pi s)^2},\qquad S_{\rm contact} = -\frac{\xi A}{8\pi\ell^2} = -6\xi\ \text{units}.$$

This is [1, Eqs. 143, 144]. The review states that it cannot be read as entanglement entropy: the δ potential "is not motivated from the point of view of the original Lorentzian theory", and "there is no known way to give a statistical meaning to this entropy" [1, after Eqs. 144, 142].

**Step 5: a gauge vector.** The gauge-fixed operator acts on four components with E = −Ric, less two scalar ghosts. Four scalar-like components minus two ghosts leave the two polarisations, 2 units. The trace of Ric over the vector index is R, so Step 4 applies with ξ = 1: −6. Kabat's result is the same: βF_gauge = (d − 2) βF_scalar + A(2π − β) ∫ ds/(4πs)^{d/2} [2, Sec. 3], a contact term "which appears in the black hole entropy but not in the entropy of entanglement" [2, abstract]. Total −4.

**Step 6: the matter sum.** Adding Steps 2 to 5, S_matter = N₁ A/(48πℓ²): 74 for the first content and 55.6 for the second. This had to happen: for small deficit only the term of Γ linear in curvature contributes ([2, Sec. 1], after Susskind and Uglum), and ∫√g R = 2A(2π − β) on the cone.

**Step 7: the metric's share.** Two facts and one step that was an assumption here and is now argued in `development/cone-metric-share.md`.

- In ordinary gravity (de Donder gauge, conformal mode kept) the review finds the weight 𝒟₂ − 6c(4) = 2 − 48 = −46 [1, Eq. 150]. This is the "46" benchmark of the proposal's table, obtained from the same heat-kernel coefficient.
- For the unimodular rule, attack 5 finds g = 16 on S⁴, where the background is on shell and the value is gauge-independent.
- **Argued** (`development/cone-metric-share.md`, Step 4; assumed when this file was written): that the same coefficient multiplies ∫R on the cone. The cone is not an Einstein space, the decomposition used in attack 5 does not exist on it, and the first-order deficit is an off-shell deformation; I did not compute the unimodular determinants on the cone. If the two gravitational polarisations carry bulk entropy 2 as the review's counting gives [1, Eq. 130], the metric's contact part is −18.

**Step 8: Step 6 of `light-sheet-entropy.md`.** That file found the bulk entanglement alone to be 146 and 76 units, 2.52 and 1.92 times A/4G. The table above is the reconciliation: the cone entropy is smaller than the bulk entropy by the vector and metric contact terms, and for the ξ option it is the Higgs contact term, +51.6, that is the largest single entry, larger than the total.

```check
from fractions import Fraction as F
from math import exp
e = 0.01                                              # regulated sums: sum of nu, minus the integral 1/e^2
s_int = sum(n * exp(-e * n) for n in range(1, 20000)) - 1 / e**2
s_half = sum((n + 0.5) * exp(-e * (n + 0.5)) for n in range(0, 20000)) - 1 / e**2
assert abs(s_int + 1 / 12) < 1e-4 and abs(s_half - 1 / 24) < 1e-4
scalar = -2 * (-F(1, 12))                             # sum over n of -|n|: +1/6 (per 1/alpha)
spinor = -2 * F(1, 24)                                # sum of -(n+1/2), both signs of n: -1/12
assert spinor / scalar == F(-1, 2)
f = lambda b: F(2) / b - b / F(2); df = lambda b: -F(2) / b**2 - F(1, 2)     # beta in units of pi
assert f(F(2)) - 2 * df(F(2)) == 2                    # (1 - beta d/dbeta)(2pi/beta - beta/2pi) at 2pi
assert F(1, 2) * F(1, 4) * F(2, 12) == F(1, 48)       # Step 2, coefficient of A/(pi l^2)
unit = F(1, 48)
assert 2 * F(1, 6) * F(1, 16) == unit                 # Kabat: 2 pi c1 A/(16 pi^2 l^2), c1 = 1/6
contact = lambda xi: -xi * F(1, 8) / unit             # Step 4: -xi A/(8 pi l^2)
assert contact(1) == -6
weyl = 2 * F(-1, 2) * (-1)
vector = (4 - 2) + contact(1)
assert (weyl, vector) == (1, -4)
c4 = F(4 * 4 - 4 + 4, 2)
assert 2 - 6 * c4 == -46                              # ordinary gravity, [1, Eq. 150]
g = 16
bulkA, bulkB = 74 + 48 + 2 * 12, 4 + 48 + 2 * 12
assert (bulkA, bulkB) == (146, 76)
xi = F(-214, 100)
totA = bulkA - 6 * 12 - g
totB = bulkB + 4 * contact(xi) - 6 * 12 - g
assert totA == 58 and 4 * contact(xi) == F(5136, 100) and totB == F(3936, 100)
assert abs(bulkA / 58 - 2.52) < 0.01 and abs(bulkB / 39.6 - 1.92) < 0.01
assert 4 * contact(xi) > totB                         # the Higgs contact term exceeds the total
```

## What it changes

- **`scorecard/bh-entropy.md`: consistent → partial (recommended).** `project/framework-cell.md` asks for a derivation in the repository; the cell named this file as its route up. The matter part is now derived with sources opened, and the ¼ follows with no parameter chosen, by a method that does not use the first law (the partition function is taken off shell in β).
- **Why not reproduces.** (i) The metric's share on the cone is argued (`cone-metric-share.md`, Step 4), not computed on the cone itself. (ii) The entropy is not a count: the propagating modes carry 2.5 or 1.9 times A/4G, and the balance is contact terms that the review says have no statistical meaning; for the ξ option the Higgs contact term alone exceeds the total. (iii) Only the flat cone, the leading area term; for a black hole the review says the leading term is the same [1, after Eq. 81], which I did not recheck on Schwarzschild.
- **Requirement 7 stays not met:** no state space. This file shows what a state space would have to account for.
- **`proposals/sector-entropy-positivity`:** the table agrees with that note's budget row by row. Its dilemma stands, and this file sits on one horn: with the proper-time cutoff the horizon entropy of the framework is the Gibbons–Hawking kind, not a von Neumann entropy of the fields.
- **Requirements row 1** lists "the entropy's ¼" as not fixed or declared. With Step 7, now argued, it is fixed.

## What was tried and not done

- Steps 1 and 3 are my own mode sums, checked against [1] and [2]; the Bessel identity is the standard Laplace transform, not taken from a source.
- Not done: the unimodular metric determinants on the cone; the Schwarzschild background; non-abelian or interacting fields; the logarithmic term (see `development/log-coefficient.md`); later work reading the vector contact term as edge modes (the proposal's [7], not opened).

## Review notes (coordinator, on filing)

1. The check block passes the project checker. Recomputed by hand: the regulated sums Σn e^{−εn} − 1/ε² → −1/12 and Σ(n + ½)e^{−ε(n+½)} − 1/ε² → +1/24 (ζ(−1) and the Hurwitz value), so the spinor component carries −½ of the scalar's cone term, as Step 3 says; and 146 − 72 − 16 = 58.
2. **Decision on the held question** (partial or consistent). Partial. `project/framework-cell.md` scores partial for a derivation in a special case, and the repository already scored `newton-quantum-correction` partial with the matter part derived and the metric's part not computed. The same holds here: the matter part on the flat cone is derived, the metric's −16 is assumed, and the cell must say so in its basis. Reproduces needs the metric's share on the cone and a state count.
3. (Task 3356, 7 December 2026, from `development/cone-metric-share.md`.) Step 7's "assumed" is now "argued": under the unimodular rule the coefficient of ∫R is gauge independent off shell, so the cone gives the metric −16 through ∫R = α∫R_reg + 4π(1 − α)A (that file's Step 4), and its Step 3 counts the two polarisations and the contact term −18 directly. The result table, Step 7, "Why not reproduces" and the remark on requirement 1 were changed. `bh-entropy` stays partial. The coordinator's decision note above is left as written.

## Sources

1. Solodukhin 2011, "Entanglement entropy of black holes", arXiv:1104.3712. **Opened** (ar5iv): Eqs. 55, 68–70, 81, Secs. 3.14–3.16 with Eqs. 126–130, 136–137, 142–151.
2. Kabat 1995, "Black hole entropy and entropy of entanglement", arXiv:hep-th/9503016. **Opened** (ar5iv): abstract, Sec. 1 (the c₁ formula), Sec. 3 (final formula for βF_gauge), Sec. 5.
3. `proposals/zero-action-gravity/proposal.md` (revision 4), `attacks/codinhood-5.md`, `scorecard/bh-entropy.md`, `development/light-sheet-entropy.md` (Step 6), `requirements.md`; `proposals/sector-entropy-positivity/proposal.md`. Disclosure: I wrote all of these.
