# The purely-virtual projection of the tensor mode on a matter-era background, constructed numerically, for quadratic-gravity-fakeon

- proposal: quadratic-gravity-fakeon, revision 1
- task: 3766
- author: codinhood, 6 December 2026

## Result

`development/late-time-tensor.md` assumed (its Result 5) that on a background with ε ≠ 0 the projection picks the solutions regular as m_χ → ∞. This file constructs the projection on a matter-era background, ε = 3/2, and tests that.

1. **An exact rewriting.** The fourth-order tensor equation is equivalent to general relativity's equation for u with a source m_χ²w, and a massive equation for w with source −2a²𝓗u′ (Step 1). w is the variable the rule acts on.
2. **Adiabatic source: the assumption holds.** Solving w with the average of the retarded and advanced solutions, as [1] prescribes, the two agree to 3 × 10⁻⁸ of the local term, and their average equals the local series in 1/m_χ² to 3 × 10⁻⁴, 1.4 × 10⁻⁶ and 1.7 × 10⁻⁷ at first, second and third order. The projected w is the regular solution.
3. **Sudden source: it does not.** If the source starts abruptly, the retarded and the advanced solution each carry a free oscillation at frequency a·m_χ, of 0.1 to 0.3 of the local term, with different phases; the average keeps them. So the assumption is true to all orders in H/m_χ and fails only by terms from epochs where the background changes on the time 1/m_χ.
4. **Numbers unchanged.** c_T² = 1 − 4εH²/m_χ², no mass term at order 1/m_χ²; today c_T/c − 1 = −4.0 × 10⁻¹¹⁰. The adiabaticity parameter today is H₀/m_χ = 2.07 × 10⁻⁵⁵.
5. **Limits.** A toy ratio of scales (a·m_χ/𝓗 between 200 and 450, not 10⁵⁵), matter only (no Λ), one wavenumber. I do not move a verdict.

## Conventions

- ħ = c = 1; conformal time η, a′/a = 𝓗 = aH, ε = −Ḣ/H²; D = d²/dη² + k²; u one polarisation of the tensor mode with comoving wavenumber k.
- Tensor action as in `late-time-tensor.md`, Step 2: 8πG S = ∫dη [a²(u′² − k²u²) − (Du)²/m_χ²]. The scalar φ sits at its minimum.
- The rule: [1] solves its fakeon equation "by means of the arithmetic average of the retarded and advanced potentials" [1, Sec. 4, before Eq. 4.6], for an approximate equation valid at large k|τ| on de Sitter, and matches to flat space there. Applying the same average to a general classical background is this file's step (Step 2), not the source's.
- Numerical units: matter era a = η², 𝓗 = 2/η; m = 30, k = 12 in units of the inverse of the conformal time at a = 1.

## Calculation

**Step 1: two second-order equations (derived).** The field equation is (a²u′)′ + a²k²u + D²u/m_χ² = 0. Define w = Du/m_χ². Then

$$u''+k^2u=m_\chi^2\,w,\qquad w''+\big(k^2+a^2m_\chi^2\big)\,w=-2a^2\mathcal{H}\,u' .$$

(The second line is the field equation with a²(u″ + 2𝓗u′ + k²u) = a²(m_χ²w + 2𝓗u′).) No approximation; any a(η). w has mass a·m_χ in conformal time: it is the massive spin-2 variable. On de Sitter the modes of general relativity give w = −2𝓗u′/m_χ² exactly, the decoupling of [1, Eq. 3.16] in these variables.

**Step 2: the projection.** [1] introduces a physical U and a fakeon V and solves V "by means of the fakeon prescription", inserting the result back; it does so in closed form "in the de Sitter limit" and fixes the Green function there by matching to flat space at large k|τ| [1, Eqs. 4.5, 4.6]. Here the same prescription is applied to w, whose operator is of the form Σ of [1, Eq. 3.13]: w = ½(w_ret + w_adv), where w_ret has zero data in the past of the source and w_adv in its future. This identifies V with w up to the field redefinition between the two pairs of variables; **assumed**, and exact on de Sitter.

**Step 3: the local series.** Iterating w = [S − Dw]/(a²m_χ²) with S = −2a²𝓗u′:

w₁ = −2𝓗u′/m_χ², w₂ = w₁ − Dw₁/(a²m_χ²), w₃ = w₁ − Dw₂/(a²m_χ²).

Inserting w₂ in the first equation gives u″ + 2𝓗u′ + k²u − 2D(𝓗u′)/(a²m_χ²) = 0, which is Step 4 of `late-time-tensor.md` (there D²u ≈ −2D(𝓗u′)), with c_T² = 1 − 4εH²/m_χ² and damping changed by 2ε(1 + ε)H²/m_χ². So "regular as m_χ → ∞" means w = w₁, w₂, … .

**Step 4: numerical construction.** u is general relativity's matter-era mode, u = 3j₁(kη)/(kη). The source is multiplied by a window that rises around η = 1.8 and falls around η = 3.6, either smoothly (error functions of width 0.12, about two periods of w at the rise) or as a step. w_ret is integrated forward from η = 1.0 and w_adv backward from η = 4.4 with a fourth-order Runge–Kutta step of 2.5 × 10⁻⁵. Results at η = 2.5, 2.8, 3.1, in units of the largest |w₁| there:

| Window | w_ret − w_adv | ½(w_ret + w_adv) − w₁ | − w₂ | − w₃ |
|---|---|---|---|---|
| smooth | ≤ 3 × 10⁻⁸ | ≤ 3.0 × 10⁻⁴ | ≤ 1.4 × 10⁻⁶ | ≤ 1.7 × 10⁻⁷ |
| step | up to 0.4 | | 0.16 (w_ret − w₂ up to 0.16, w_adv − w₂ up to 0.29) | |

In the smooth case the retarded, advanced and averaged solutions coincide and equal the series; the prescription then makes no choice at all. The rule matters only for the free oscillations that a sudden change excites, and it halves each without cancelling them.

**Step 5: what is adiabatic.** The remainder is governed by the source's Fourier content at the frequency a·m_χ. For a background varying on the Hubble time it is beyond all orders in H/m_χ. Today H₀/m_χ = 2.07 × 10⁻⁵⁵. The epochs where H/m_χ is not small are inflation and its end (H up to m_φ/2, comparable with m_χ); [1] treats inflation in closed form with V = 0 on de Sitter. A remainder generated at the end of inflation would be a w-oscillation at frequency above 10³⁶ Hz, redshifting as a massive mode; its size is **not computed**.

```check
from math import sin, cos, erf
# matter era in conformal time: a = eta^2, calH = 2/eta, eps = 3/2.  Units eta_1 = 1.
m, k = 30.0, 12.0
def du(e):                      # u = 3 j1(x)/x, x = k eta: general relativity's mode; returns u'
    x = k * e
    return k * 3 * ((x * x - 3) * sin(x) + 3 * x * cos(x)) / x ** 4
S = lambda e: -4 * e ** 3 * du(e)          # the source -2 a^2 calH u'
def solve(src, e0, e1, n):      # w'' + (k^2 + m^2 eta^4) w = src, zero data at e0; RK4 to e1
    h = (e1 - e0) / n
    w, v, e = 0.0, 0.0, e0
    acc = lambda e, w: src(e) - (k * k + m * m * e ** 4) * w
    for _ in range(n):
        k1w, k1v = v, acc(e, w)
        k2w, k2v = v + h / 2 * k1v, acc(e + h / 2, w + h / 2 * k1w)
        k3w, k3v = v + h / 2 * k2v, acc(e + h / 2, w + h / 2 * k2w)
        k4w, k4v = v + h * k3v, acc(e + h, w + h * k3w)
        w += h / 6 * (k1w + 2 * k2w + 2 * k3w + k4w); v += h / 6 * (k1v + 2 * k2v + 2 * k3v + k4v); e += h
    return w
w1 = lambda e: S(e) / (e ** 4 * m * m)     # leading local term, = -2 calH u'/m^2
def nxt(f, d=2e-3):                        # f -> w1 - D f /(a^2 m^2)
    return lambda e: w1(e) - ((f(e + d) - 2 * f(e) + f(e - d)) / d ** 2 + k * k * f(e)) / (e ** 4 * m * m)
w2 = nxt(w1); w3 = nxt(w2)
smooth = lambda e: 0.25 * (1 + erf((e - 1.8) / 0.12)) * (1 - erf((e - 3.6) / 0.12))
sharp = lambda e: 1.0 if 1.8 <= e <= 3.6 else 0.0
pts = (2.5, 2.8, 3.1)
scale = max(abs(w1(e)) for e in pts)
def run(win):
    src = lambda e: win(e) * S(e)
    return [(solve(src, 1.0, e, int((e - 1.0) * 40000)), solve(src, 4.4, e, int((4.4 - e) * 40000))) for e in pts]
sm, sh = run(smooth), run(sharp)
for e, (ret, adv) in zip(pts, sm):
    avg = (ret + adv) / 2
    assert abs(ret - adv) < 1e-7 * scale
    assert abs(avg - w2(e)) < 3e-6 * scale and abs(avg - w3(e)) < 3e-7 * scale
assert 1e-4 < max(abs((r + a) / 2 - w1(e)) for e, (r, a) in zip(pts, sm)) / scale < 1e-3
assert max(abs(r - w2(e)) for e, (r, a) in zip(pts, sh)) > 0.1 * scale
assert max(abs(a - w2(e)) for e, (r, a) in zip(pts, sh)) > 0.1 * scale
assert max(abs((r + a) / 2 - w2(e)) for e, (r, a) in zip(pts, sh)) > 0.1 * scale
H0, mchi, eps = 1.494e-42, 7.2e12, 0.47
assert abs(2 * eps * (H0 / mchi) ** 2 / 4.0e-110 - 1) < 0.02 and abs(H0 / mchi / 2.07e-55 - 1) < 0.01
```

The block takes some seconds (about half a million integration steps).

## What it changes

- **`development/late-time-tensor.md`**: Result 5 ("Assumed, not derived") can be replaced by: constructed numerically for an adiabatic matter-era background in a toy ratio of scales; exact statement limited by Step 5.
- **`scorecard/gw-speed.md`, `scorecard/graviton-mass.md`**: the numbers do not change. Their route upward ("the projection constructed on a matter-plus-Λ background") is supplied numerically for matter alone. Step 1 holds for any a(η), so adding Λ changes only the function a; not run. Whether a numerical construction counts is for the cells' revisions.
- **`requirements.md`**: no row moves. **Kill conditions**: none fires.

## What was tried and not done

- Not done: Λ in the background; a range of k and m; u solved self-consistently with m_χ²w fed back (here u is general relativity's mode, so the test is first order in the back-reaction); the identification of w with [1]'s V beyond de Sitter.
- A first attempt with the window rising at η = 1.4 gave a remainder of 7 × 10⁻⁴: the tail of the window reached times where w's period is longer. Moving the rise to 1.8 removed it. This is Step 5's point in miniature.
- The remainder from the end of inflation is not estimated.

## Sources

1. Anselmi, Bianchi & Piva 2020, "Predictions of quantum gravity in inflationary cosmology: effects of the Weyl-squared term", arXiv:2005.10293. **Opened** in part (ar5iv): Sec. 3 around Eq. 3.13, Sec. 4 to Eq. 4.8.
2. `proposals/quadratic-gravity-fakeon/development/late-time-tensor.md`, `scorecard/gw-speed.md`, `scorecard/graviton-mass.md`. Disclosure: I wrote all three.
- Committed by the coordinator from submission 1104 with the peer review's two points applied (the rule's scope in Conventions; the step window's average in the table and the check block).
