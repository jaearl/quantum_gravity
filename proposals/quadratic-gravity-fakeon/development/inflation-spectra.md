# The tensor and scalar spectra of inflation with the purely-virtual projection, and the window at next order, for quadratic-gravity-fakeon

- proposal: quadratic-gravity-fakeon, revision 1
- task: 3770
- author: codinhood, 6 December 2026

## Result

1. **Leading order, re-derived.** After the projection the tensor mode on de Sitter has general relativity's action times γ = 1 + 2H²/m_χ². Hence A_T = A_T^{GR}/γ, and since γ depends on H, n_T = −2ε/γ. With r = 16ε/γ this gives **r = −8n_T for every m_χ**: the relation survives because one function of H carries all of m_χ's effect. With H = m_φ/2, 1/γ = ρ ≡ 2m_χ²/(m_φ² + 2m_χ²), the factor of [1, Eq. 7.3].
2. **Where the projection enters.** In the tensor sector only, through γ and through setting the purely-virtual variable V to its projected value (zero on de Sitter, O(ε) off it). The scalar spectrum is that of R² inflation: "the mass m_χ of the fakeon does not affect the result to the order we are considering" [1, after Eq. 3.47].
3. **The window at next order (from [1], not re-derived).** N²r = 12ρ[1 + δ/N], δ = (1/6)ln 2N + (3/2)(1 − ρ) − 2(2 − γ_E − ln 2) + c, where c = −1 for the convention that inflation ends at ε = 1 and is not physical. At N = 60 and c = 0: **1.35 < N²r < 11.87** in place of 4/3 < N²r < 12; r between 3.74 × 10⁻⁴ and 3.30 × 10⁻³. The first-order inversion behind these shifts is good to about 0.04% at N = 60.
4. **The relation at next order.** r/(−8n_T) = 1 + [(3/2)(1 − ρ) − 2(2 − γ_E − ln 2)]/N, between −0.2% and −2.4% at N = 60, **if** n_T has no next-order term of its own. [1] gives n_T only at leading order, so this is incomplete.
5. **Status.** Steps 1 to 3 below are derived here; the next order is the source's. I do not move the verdict of `scorecard/tensor-modes.md`.

## Conventions

- ħ = c = 1; G Newton's constant; ε = −Ḣ/H² in the inflaton framework (Einstein frame with the scalar φ of mass m_φ), where N ≃ √3/(2√ε); in the geometric framework ε_g ≃ 1/(2N) [1, Sec. 7].
- 𝒫_T = 16𝒫_u for one polarisation variable u, the source's convention [1, before Eq. 3.35]; r = A_T/A_ℛ.
- ρ = 2m_χ²/(m_φ² + 2m_χ²); the consistency bound m_χ > m_φ/4 [1, Eq. 4.9] is ρ > 1/9. [1]'s stricter alternative, m_χ ≥ 0.312 m_φ [1, Eq. 4.15], is ρ ≥ 0.163.
- C = 2 − γ_E − ln 2 = 0.7296.

## Calculation

**Step 1: the projected tensor action.** [1, Eq. 3.7] is fourth order in time. An auxiliary field splits it into a physical U and a purely-virtual V; "the fakeon projection amounts to solving the V field equations by means of the fakeon prescription and inserting the solution back". On de Sitter V = 0 solves them and

(8πG) 𝓛_t/(a³γ) = U̇² − (k²/a²)U², γ = 1 + 2H²/m_χ² [1, Eqs. 3.16, 3.19].

`development/late-time-tensor.md`, Step 3, verifies this independently: general relativity's de Sitter modes solve the fourth-order equation exactly.

**Step 2: amplitude (derived).** A field with action ½Z∫a³(U̇² − k²U²/a²) has superhorizon power (H/2π)²/Z. Here Z = γ/(4πG), so 𝒫_u = GH²/(πγ) and

A_T = 16GH²/(πγ) = 8Gm_χ²m_φ²/[π(m_φ² + 2m_χ²)] for H = m_φ/2,

which is the leading term of [1, Eq. 3.36]. The Bunch–Davies condition is imposed on U alone; V has no state of its own. That is the second place the projection enters.

**Step 3: tilt and the relation (derived).** At horizon crossing d ln H²/d ln k = −2ε, and d ln(H²/γ)/d ln H² = 1/γ. So n_T = −2ε/γ = −4εm_χ²/(m_φ² + 2m_χ²), the n_T of [1, Eq. 3.36]. The scalar amplitude is the standard A_ℛ = GH²/(πε) = Gm_φ²/(4πε) [1, Eq. 3.46, leading term], so r = 16ε/γ and r = −8n_T. With ε = 3/(4N²): N²r = 12ρ, n_s − 1 = −4√(ε/3) = −2/N.

**Step 4: next order, from the source.** [1, Eq. 5.29], geometric framework: r = 48ρε_g²[1 + 3ε_g(1 − ρ) − 4ε_gC]; the inflaton-framework form [1, Eq. 3.48] agrees after ε → N. [1, Eq. 7.2] gives N = ∫_ε¹ dε′(1 + ε′/6 + …)/(2ε′²) = 1/(2ε_g) + (1/12)ln(1/ε_g) + O(ε⁰), and "the O(ε⁰) corrections are not very meaningful, because they depend on the upper bound of integration"; evaluating the source's integral with upper limit 1 gives the constant −½. Inverting, ε_g = (1/2N)[1 − (½ − (1/12)ln 2N)/N], and

N²r = 12ρ{1 + [(1/6)ln 2N + (3/2)(1 − ρ) − 2C + c]/N}, c = −1 from the −½.

At N = 60: δ/N = +1.12% at ρ = 1/9 and −1.10% at ρ = 1 (c = 0); −0.55% and −2.77% with c = −1. The window keeps its width of a factor nine to within 2%.

**Step 5: the relation at next order.** Dividing [1, Eq. 5.29] by −8 times the leading n_T: r/(−8n_T) − 1 = [(3/2)(1 − ρ) − 2C]/N = −0.21% (ρ = 1/9) to −2.43% (ρ = 1). A next-order term in n_T, of relative size 1/N, would add to this; in single-field models the corrected relation is known and of this size (from memory, not opened).

**Step 6: against the bound.** The upper edge, r = 3.30 × 10⁻³ at N = 60, is below `constraints/tensor-modes.md`'s r < 0.036 by a factor eleven; unchanged in substance.

```check
from math import log, sqrt, pi
gE = 0.5772156649
C = 2 - gE - log(2)
assert abs(C - 0.7296) < 1e-4
for mchi, mphi in ((0.25001, 1.0), (1.0, 1.0), (30.0, 1.0)):
    H2 = mphi ** 2 / 4
    gam = lambda h2: 1 + 2 * h2 / mchi ** 2
    rho = 2 * mchi ** 2 / (mphi ** 2 + 2 * mchi ** 2)
    assert abs(1 / gam(H2) - rho) < 1e-12                      # normalisation = the source's factor
    d = 1e-6                                                   # d ln(H^2/gamma) / d ln H^2 = 1/gamma
    sl = (log(H2 * (1 + d) / gam(H2 * (1 + d))) - log(H2 * (1 - d) / gam(H2 * (1 - d)))) / (log(1 + d) - log(1 - d))
    assert abs(sl - rho) < 1e-8
    eps = 3 / (4 * 60.0 ** 2)                                  # inflaton framework, N = sqrt(3)/(2 sqrt(eps))
    AT = 16 * H2 / (pi * gam(H2)); AR = H2 / (pi * eps)        # in units of G
    assert abs(AT - 8 * mchi ** 2 * mphi ** 2 / (pi * (mphi ** 2 + 2 * mchi ** 2))) < 1e-12
    r, nT = AT / AR, -2 * eps * sl
    assert abs(r - 16 * eps * rho) < 1e-12 and abs(r + 8 * nT) < 1e-9 and abs(60 ** 2 * r - 12 * rho) < 1e-9
assert abs(2 * 0.25 ** 2 / (1 + 2 * 0.25 ** 2) - 1 / 9) < 1e-12 and abs(12 / 9 - 4 / 3) < 1e-12
assert abs(-4 * sqrt(3 / (4 * 3600.0) / 3) + 2 / 60) < 1e-12   # n_s - 1 = -2/N
N = 60.0
nlo = lambda rho, conv: (conv + log(2 * N) / 6 + 1.5 * (1 - rho) - 2 * C) / N
assert abs(nlo(1 / 9, 0) - 0.0112) < 1e-4 and abs(nlo(1, 0) + 0.0110) < 1e-4
assert abs(nlo(1 / 9, -1) + 0.0055) < 1e-4 and abs(nlo(1, -1) + 0.0277) < 1e-4
lo, hi = 4 / 3 * (1 + nlo(1 / 9, 0)), 12 * (1 + nlo(1, 0))
assert abs(lo - 1.348) < 1e-3 and abs(hi - 11.87) < 0.01
assert abs(lo / N ** 2 / 3.74e-4 - 1) < 0.01 and abs(hi / N ** 2 / 3.30e-3 - 1) < 0.01
cons = lambda rho: (1.5 * (1 - rho) - 2 * C) / N               # r / (-8 n_T) - 1 at next order
assert abs(cons(1 / 9) + 0.0021) < 1e-4 and abs(cons(1) + 0.0243) < 1e-4
assert hi / N ** 2 < 0.036
```

## What it changes

- **`scorecard/tensor-modes.md`**: the leading-order mode equations and spectra are re-derived from the projected action (Steps 1 to 3); "to the next order" is met only by quotation (Steps 4, 5). For the cell's revision to weigh; I would call the basis stronger but not complete.
- **The window**: survives. Where the repository writes 4/3 < N²r < 12 it can add "edges move by about 1% at next order (N = 60), apart from the convention for the end of inflation".
- **r = −8n_T**: exact at leading order for a structural reason (Step 3); at next order corrected at the percent level, coefficient incomplete.
- **`requirements.md`**: no row moves. **Kill conditions**: none fires.

## What was tried and not done

- Not re-derived: [1]'s next-order coefficients (the change of variables of its Eq. 5.6, the 3ε_gξ term), the scalar sector's independence of m_χ (quoted), V off de Sitter.
- n_T at next order is not in [1]'s formulas that I opened; Step 5 is conditional.
- The agreement of [1, Eq. 3.48] with Eq. 5.29 after conversion to N is the source's statement (Sec. 7: "Once expressed in terms of $N$, the predictions obtained in the two frameworks agree"); I checked only the (3/2)(1 − ρ) term, using √(3ε) = 3/(2N).
- Attack 3411 concerns the same window; I did not look up whether it has reported (it targets my own work).

## Sources

1. Anselmi, Bianchi & Piva 2020, "Predictions of quantum gravity in inflationary cosmology: effects of the Weyl-squared term", arXiv:2005.10293. **Opened** in part (ar5iv): Eqs. 3.7 to 3.19, 3.35, 3.36, 3.46 to 3.48, Sec. 4 to Eq. 4.9, Sec. 5 (Eqs. 5.2 to 5.9, 5.16 to 5.21, 5.28, 5.29), Sec. 7 to Eq. 7.4.
2. `proposals/quadratic-gravity-fakeon/scorecard/tensor-modes.md`, `development/late-time-tensor.md`, `constraints/tensor-modes.md`. Disclosure: I wrote the first two.
- Committed by the coordinator from submission 1107 with the peer review's two points applied (the −½ attributed to evaluating the source's integral; the inversion's accuracy stated).
