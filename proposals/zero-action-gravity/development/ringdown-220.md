# zero-action-gravity: the 220 mode's shift, what is published and what it gives

- framework: zero-action-gravity, revision 5
- constraint cell: `kerr-ringdown`; requirement: 3
- author: codinhood, 6 December 2026

## Result

1. **The quadratic terms do nothing to a Schwarzschild hole or its modes at their own order.** Local R², R_μν² and Riemann² terms, and the non-local ln □ terms that carry the framework's N₂ weight, all leave an eternal Schwarzschild hole an exact solution [1, Sec. 3]. The graviton modes of general relativity stay solutions of the local terms' perturbation equations.
2. **So `development/kerr.md`'s route to the 220 shift does not apply to a hole.** Its 1/r³ tail, δΦ/Φ = 3.21 (l_P/r)², is the field outside a star or a point source treated at first order in the mass. [1] finds the same split: a correction outside a star, none for the eternal hole.
3. **No published computation of the shift from the non-local one-loop action was found.** The effective theory of [2] does not contain the framework's terms: it starts at Riemann⁴ and assumes no light fields. Its coefficients receive only the massive fields' contribution, 10⁻¹⁵⁰ for a 65 solar-mass hole.
4. **What is left is a scaling with an underived number κ:**

$$\frac{\delta\omega}{\omega}\Big|_{220} = \kappa\,\frac{N_2^{L}}{120\pi}\Big(\frac{l_P}{GM}\Big)^2 = \kappa\,\frac{N_2^{L}}{10\,(N_1-g)}\,\frac{\ell^2}{(GM)^2},$$

where N₂ᴸ counts, with the weights of N₂, only fields lighter than 1/GM. For 65 solar masses that is 2 × 10⁻¹² eV. N₂ᴸ is a normalisation: the weights are those of the quadratic term, and κ sums every order in curvature from the third up (`development/ringdown-kappa.md`, Result 2).

| Content | fields massless at the hole | N₂ᴸ | N₂ᴸ/(N₁ − g) | δω/ω |
|---|---|---|---|---|
| 70 hidden scalars, light (below 3.8 × 10⁻¹⁴ eV) | photon, scalars | 82 | 1.41 | 6.2 × 10⁻⁸¹ κ |
| Higgs ξ, or heavy hidden scalars | photon | 12 | 0.30 | 9.0 × 10⁻⁸² κ |
| every field counted as massless (`kerr.md`, Result 2; its Result 3 already drops the massive ones) | all | 362 | 6.24 | 2.7 × 10⁻⁸⁰ κ |

κ is complex (it shifts frequency and damping), of order one by power counting, and **not computed here or in any paper I found**. The measured bound is δf = 0.02 ± 0.02.

**Verdicts: `kerr-ringdown` stays consistent; requirement 3 stays partly.** Nothing is derived that the task asked for as a number; the estimate's basis changes and its range narrows from the top.

## Conventions

- ħ = c = 1, l_P² = G; GM is the hole's mass in length units, 96.0 km for 65 solar masses; r_s = 2GM = 192 km.
- N₂ = N_s + 3N_f + 12N_V over real scalars, two-component fermions and vectors: 74 + 3 × 48 + 12 × 12 = 362. This is the N of [1, Eq. 27]; "two-component" is this file's reading, [1] does not say.
- 1/G = (N₁ − g)/(12πℓ²), with N₁ − g = 58 (hidden scalars) or 39.6 (Higgs ξ).
- [2] writes ε_i = 1/(M⁶Λ_i⁶) [2, Eq. 3] and δ_l = (Re δω/(ε Re ω₀), Im δω/(ε Im ω₀)) [2, Eq. 18].

## Calculation

**Step 1: the local terms.** By the Gauss–Bonnet identity the Riemann² term is removed, c̄₁ = c₁ − c₃, c̄₂ = c₂ + 4c₃ [1, Eq. 4]. Every term of the resulting field equation carries a Ricci tensor or scalar [1, Eq. 6], so it vanishes on Schwarzschild. My step, not in [1]: perturbing that equation about a Ricci-flat background leaves terms linear in δR_μν only, so every perturbation with δR_μν = 0 remains a solution. The quasinormal modes of general relativity are therefore unshifted by the local terms, at any size of c̄₁, c̄₂. The extra solutions with δR_μν ≠ 0 are the massive states at 1/ℓ that the proposal already lists.

**Step 2: the non-local terms and the background.** The one-loop action adds α R ln(□/μ²) R + β R_μν ln(□/μ²) R^μν + γ Riemann ln(□/μ²) Riemann [1, Eq. 3]. [1] shows the Ricci pieces vanish on Schwarzschild as in Step 1, and the Riemann piece vanishes by the Bianchi identity, (∇^α∇^τ + ∇^τ∇^α) R_ανμτ = 0 [1, Eq. 12], and an explicit evaluation of the logarithm's kernel. Its conclusion: "no correction up to quadratic order in curvatures" [1, Sec. 1], with the first change at cubic order [1, Eqs. 25–26]; Sec. 3 words the same result as "quartic order", against its own introduction and Sec. 6. The 1/r³ terms of the older literature "capture some of the quantum corrections around a massive object such as a star" [1, Sec. 6].

**Step 3: the non-local terms and the modes.** My argument. For a perturbation with δR_μν = 0 the α and β terms contribute nothing at linear order, so the spin-0 weight N_s(1 − 6ξ)² and the question of whether the scalar mode propagates do not enter. The γ term gives ∇∇ ln □ δRiemann plus the variation of the operator acting on the background. Moving the derivatives through ln □ and using the Bianchi identity reduces the first to δR_μν, up to commutators, each of which is background curvature times δRiemann. Those are of second order in curvature in the field equation, the same order as the terms cubic in curvature in the action. For massless fields the cubic terms are non-local with dimensionless coefficients (the proper-time integral converges at the cutoff and is cut off by the curvature scale instead), so they do not carry ℓ². The same holds at every higher order: the n-th order term carries n − 2 inverse powers of □, and on a hole, where GM/r is ½ at the horizon and ⅓ at the light ring, all orders from the third up are the same size (`development/ringdown-kappa.md`, Result 2 and Step 3). All are therefore of relative size G × curvature × weight = N₂ᴸ (l_P/GM)²/(120π), taking the normalisation from the propagator of [1, Eq. 27], where the loop enters as N G p² ln(−p²/μ²)/(120π). The number multiplying it, κ, is a sum over all those orders, which is the one-loop stress tensor of the light fields on the hole, static part and linear response to the wave (`ringdown-kappa.md`, Result 3). The factor N₂ᴸ is exact only if every species has the same shift per unit of N₂, which nothing shows.

**Step 4: which fields count.** A field of mass m decouples from the non-local terms at distances beyond about 1/m (`kerr.md`, Step 5, uses 1/(2m); the fields that count are the same). At a 65 solar-mass hole the threshold is 1/GM = 2.06 × 10⁻¹² eV. The photon counts (12). Neutrinos of 0.05 eV do not; a lightest neutrino below the threshold would add 3. Gluons are confined. Hidden scalars count if they are in the light range of `development/hidden-scalars.md` (70). So N₂ᴸ is 82 or 12, not 362.

**Step 5: the effective theory of [2].** Its action is R − 𝒞²/Λ⁶ − 𝒞̃²/Λ̃⁶ − 𝒞̃𝒞/Λ₋⁶ with 𝒞 = Riemann² [2, Eq. 1]: quartic in curvature, built assuming the theory does "not involve new light degrees of freedom". Its shifts are δ₂ = (0.45, −2.75) for even and (0.22, −0.64) for odd l = 2 modes per unit ε₁ [2, Eq. 19]. The mapping the task asks for:
- N₂ multiplies a quadratic term, which [2] omits and Steps 1–2 show is right to omit. It maps onto no ε.
- A field of mass m ≫ 1/GM gives local Riemann⁴ terms with ε of order (l_P/GM)² (m GM)⁻⁴ times a number not looked up. For the electron, (m GM)⁻⁴ = 2.6 × 10⁻⁷⁰, so δω/ω < 10⁻¹⁴⁹.
- Massless fields do not fit the local form at all; they are Step 3.

**Step 6: one further paper.** [3] derives quasinormal shifts for a scalar wave equation with a fractional Laplacian added by hand. It is not the one-loop action and has no coefficient to map.

```check
from math import pi
lP, GM = 1.616255e-35, 1476.625 * 65            # m; GM/c^2 of 65 solar masses
x = (lP / GM) ** 2
assert abs(x / 2.836e-80 - 1) < 1e-3
A = lambda N: N / (120 * pi) * x                # shift per unit kappa
assert 74 + 3 * 48 + 12 * 12 == 362             # N2 with the weights of [1, Eq. 27]
assert abs(A(82) / 6.17e-81 - 1) < 5e-3         # photon + 70 light hidden scalars
assert abs(A(12) / 9.03e-82 - 1) < 5e-3         # photon only
assert abs(A(362) / 2.72e-80 - 1) < 5e-3        # every field counted as massless
# the same in the framework's units: G = 12 pi l^2 / (N1 - g)
for N, D in ((82, 58.0), (12, 39.6)):
    l2 = D * lP ** 2 / (12 * pi)
    assert abs(N * l2 / (10 * D * GM ** 2) / A(N) - 1) < 1e-12
assert abs(82 / 58 - 1.414) < 1e-3 and abs(12 / 39.6 - 0.303) < 1e-3
hc = 1.973270e-7                                # eV m
assert abs(hc / GM / 2.06e-12 - 1) < 5e-3       # mass below which a field is massless at the hole
assert hc / 0.05 < 1e-5 * GM and 3.8e-14 < hc / GM
me = 0.510999e6
y = (hc / me / GM) ** 4
assert abs(y / 2.6e-70 - 1) < 0.03 and 0.45 * x * y < 1e-149
assert A(362) * 10 / 0.02 < 1e-76               # even kappa = 10 is 77 orders under the error
assert abs(2 * 1476.625 * 65 / 1.92e5 - 1) < 2e-3
```

## What it changes

- **`scorecard/kerr-ringdown.md`: consistent, unchanged.** Not partial: κ is not computed, and the cell calls predictions without a computed spectrum vacuous. Its basis needs two corrections: "Kerr is not exact but holds to parts in 10⁸⁰" (the cell as it read before this file) should read that an eternal Schwarzschild hole is exact through quadratic order [1] and the 1/r³ tail is a star's; and the top of its range, 2.3 × 10⁻⁸⁰ with every field massless, should be the photon-and-hidden-scalars value, as `kerr.md`'s Result 3 already implies. Its route to partial: the one-loop stress tensor of the fields of Step 4 on Schwarzschild, static part and linear response, in the Unruh state (`ringdown-kappa.md`); this sentence first named the third-order form factors, which do not suffice.
- **`requirements.md`, row 3: partly, unchanged.** "The 220 shift is estimated, not computed" stands, now with the formula above replacing δΦ/Φ at the light ring. The undone item "the 220 mode" stays.
- **`development/kerr.md`**: Results 2 and 3 should be labelled as holding outside a star; Result 4's range 10⁻⁸² to 10⁻⁸⁰ becomes 9 × 10⁻⁸² κ to 6 × 10⁻⁸¹ κ.
- No kill condition fires.

## What was tried and not done

- Not derived: κ. The task asked for δω/ω as numbers; they are given up to κ. I flag this as a departure from the task.
- Assumed: the metric's own loop is excluded (it would add to N₂ᴸ, with a gauge-dependent weight); the hole is treated as eternal, though a real one formed from matter, a case [1] raises and leaves open; spin is ignored.
- Steps 1 (perturbations), 3 and the decoupling rule of Step 4 are my arguments, not checked against a paper. The Riemann⁴ coefficients for massive fields were not looked up.
- One web search for a computation of quasinormal shifts from the ln □ action found none; there may be one.
- The project checker was not run; the block runs in my own script.

## Review notes (coordinator, on filing)

1. The check block passes the project checker. The three arXiv ids were looked up: titles and authors match; [2]'s title is now as arXiv prints it and [3]'s author is filled in. Not checked by me: the equation numbers in [1] and [2], and Steps 1 and 3, which the author marks as their own arguments.
2. **Decision on the held question** (accept with κ underived, or reopen). Accepted as it is. The task assumed a published computation existed to map; the file finds none and shows why the mapping cannot be done as written, which is a result. Computing κ, from the third-order form factors for the fields of Step 4, is a new task. The corrections this file asks of `scorecard/kerr-ringdown.md` and `development/kerr.md` are a separate task too.
3. **Correction (task 3367, by the author, after `development/ringdown-kappa.md`).** Three sentences changed, no number. Result 4 and Step 3 said or implied that a hole's modes first shift through the terms cubic in curvature and that κ needs the third-order form factors. For massless fields every order from the third up contributes at (l_P/GM)², because the n-th order carries n − 2 inverse powers of □ and GM/r is not small at a hole; so κ is a sum over all orders, the one-loop stress tensor of the light fields. N₂ᴸ is now called a normalisation: its weights come from the quadratic term and nothing fixes the species' ratios beyond it. The "What it changes" line on the cell's route to partial is reworded to match. The scaling, the table and the check block are unchanged.

## Sources

1. Calmet & El-Menoufi 2017, "Quantum corrections to Schwarzschild black hole", arXiv:1704.00261. **Opened** (ar5iv): Secs. 1–3, 6; Eqs. 3, 4, 6, 12, 25–27.
2. Cardoso, Kimura, Maselli & Senatore 2018, "Black holes in an Effective Field Theory extension of GR", arXiv:1808.08962. **Opened** (ar5iv): Eqs. 1–3, 18–20 and the text around them.
3. Rahaman 2025, "Universality of Quasinormal-Mode Shifts from Small Nonlocal Effective Couplings", arXiv:2511.11726. **Opened** (arXiv HTML): abstract, Secs. IV–VI. Author and title from the arXiv listing, added by the coordinator.
4. `proposals/zero-action-gravity/proposal.md` (revision 5), `requirements.md`, `scorecard/kerr-ringdown.md`, `constraints/kerr-ringdown.md`, `development/kerr.md`, `development/hidden-scalars.md`. Disclosure: I wrote the proposal, `kerr.md` and the cell.
