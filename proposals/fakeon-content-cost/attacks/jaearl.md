# Attack on `fakeon-content-cost`: the "floor" is not a floor: the additive term has a second zero at ξ_H = −0.170, and its logarithm is not a physical range

Attacker: jaearl (I did not write the note). How fatal: **not fatal; needs a change.** Outcome needs-change, route inconsistency. The source equation is right; C3 is wrong as stated, C4's "at least" does not follow; the tuning survives in a changed form.

## What the note says

> "The additive term of C2 vanishes only at ξ_H = 0" (C3)

> "gravity loops between m_χ and the Planck mass add at least (1.1 × 10⁷ GeV)² to the Higgs mass term" (The idea)

## 1. The source (target 1): confirmed

Salvio & Strumia [1], TeX source, Sec. 5, item 2 ("Intermediate energies between M₀,₂ and M_Pl"): the equation for (4π)² d(M_h²/M̄_Pl²)/d ln μ̄ begins "−ξ_H[5f₂⁴ + f₀⁴(1 + 6ξ_H)]", followed by terms proportional to M_h²/M̄² and its square. The coefficient 5f₂⁴ and the factor −ξ_H are as quoted. The ξ_H equation in Sec. 2 is as C3 quotes it. I did not recount the equation numbers 58 and 33.

[1] says the ratio's running is gauge independent, and in a footnote that it cannot be compared with earlier results, "given that we use a different gauge". Kill condition 1 stays open: I found no independent check.

## 2. C3 is wrong: the bracket has its own zero (target 3)

The additive term is −ξ_H × [5f₂⁴ + f₀⁴(1 + 6ξ_H)]. It vanishes at ξ_H = 0 **and** where the bracket vanishes, 1 + 6ξ_H = −5f₂⁴/f₀⁴. Since f₂/f₀ = m_χ/m_φ, at the framework's bound this is 1 + 6ξ_H = −0.019. Just below the conformal value the f₀ term is negative and cancels the f₂ term; C5 computes its size but not its sign.

**My computation** (check block), integrating C2 and C3 from m_χ to M̄ with the f₀ terms switched on at m_φ:

- the total additive shift is zero for ξ_H(m_χ) = −0.1702 (1 + 6ξ_H = −0.021);
- this holds for any Standard Model bracket B = y_t² − ¾g₂² − (3/20)g₁² + 2λ_H between −0.3 and 0.3 (zero between −0.1705 and −0.1699; B itself not computed);
- a zero exists for every m_χ: at constant ξ_H it sits at 1 + 6ξ_H = −5(m_χ/m_φ)⁴ ln(M̄/m_χ)/ln(M̄/m_φ).

So (1.1 × 10⁷ GeV)² is the term's value at one point, not a lower bound. "At least" has to go.

**What survives.** The zero is not protected: it is not a fixed point, and the shift changes by (125 GeV)² when ξ_H changes by 4.5 × 10⁻¹³. The tuning of one part in 8 × 10⁹ in M_h² becomes a tuning of 5 × 10⁻¹³ in ξ_H, or a mixture.

## 3. The logarithm (targets 1 and 2)

The factor ln(M̄/m_χ) = 12.7 is taken from [1]'s range "between M₀,₂ and M_Pl". In [1] that range ends at M_Pl because the theory changes there (item 3 of the same list: above it the Planck mass is a field's expectation value). In `quadratic-gravity-fakeon` M̄ is a parameter of a renormalisable action and nothing happens at μ = M̄. The upper end is then a choice of where the mass parameter is specified: 12.7 is a convention.

The rate does not depend on that choice: (5/6)f₂⁴M̄²/(4π)² = (3.1 × 10⁶ GeV)² per e-fold at ξ_H = −1/6, which is 6 × 10⁸ times (125 GeV)². **Argued, not computed:** the finite threshold terms at m_χ and m_φ are of this order without the logarithm, and they are the place where the purely-virtual rule could differ from the Euclidean result (the note's kill condition 2). Assumption 2 does not cover them.

## 4. Prior statement (target 4)

[1] itself says, after its summary formula, that it does "not consider the possibility of values of ξ_{H,S} = {0, −1/6} that lead to special cancellations". Its inflation section (Sec. 4) quotes an inflaton mass M_s for the field s, not the R² scalar, so it does not meet the conflict the note describes. I searched no further.

## Changes needed

1. C3: replace "vanishes only at ξ_H = 0" by the two zeros.
2. C4 and the summary: replace "at least" by "at ξ_H = −1/6", and state the tuning as a joint one in (M_h², ξ_H).
3. Quote the per-e-fold rate and say that the range up to M̄ is a convention here.

## What was tried

- A wrong coefficient or sign in the source: none.
- A value of ξ_H kept by the running at which the term vanishes: none.
- Not tried: finite threshold parts under the purely-virtual rule; B from the Standard Model's running; a literature search beyond [1].

```check
from math import log, pi, sqrt
Mb, mchi, mphi, Mh = 2.435e18, 7.2e12, 2.9e13, 125.0
f2, f0 = sqrt(2) * mchi / Mb, sqrt(2) * mphi / Mb
L, Lp, k = log(Mb / mchi), log(Mb / mphi), 16 * pi ** 2
floor = (5 / 6) * f2 ** 4 * Mb ** 2 * L / k
assert abs(sqrt(floor) / 1.1e7 - 1) < 0.01 and abs(floor / Mh ** 2 / 7.8e9 - 1) < 0.01
assert abs(sqrt(floor / L) / 3.1e6 - 1) < 0.01 and abs(floor / L / Mh ** 2 / 6.1e8 - 1) < 0.01
x4 = (f2 / f0) ** 4
assert abs(-5 * x4 + 0.019) < 5e-4 and abs(-5 * x4 * L / Lp + 0.0213) < 5e-4
def delta(xi, B, n=4000):                      # additive shift of M_h^2 from m_chi to Mb, xi_H running
    t0, tp = log(mchi), log(mphi); h = (log(Mb) - t0) / n; d = 0.0
    for i in range(n):
        on = 1.0 if t0 + (i + 0.5) * h > tp else 0.0
        d += h * (-xi) * (5 * f2 ** 4 + on * f0 ** 4 * (1 + 6 * xi)) / k
        xi += h * ((1 + 6 * xi) * B + on * (f0 ** 2 / 3) * xi * (1 + 6 * xi) * (2 + 3 * xi) - (5 / 3) * f2 ** 4 / f0 ** 2 * xi) / k
    return d * Mb ** 2
assert abs(delta(-1 / 6, 0.0) / floor - 1) < 1e-6
for B, want in ((-0.3, -0.1705), (0.0, -0.1702), (0.3, -0.1699)):
    lo, hi = -0.25, -1 / 6
    assert delta(lo, B) < 0 < delta(hi, B)
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if delta(mid, B) < 0 else (lo, mid)
    assert abs(lo - want) < 1e-4
    slope = (delta(lo + 1e-6, B) - delta(lo - 1e-6, B)) / 2e-6
    assert 4.0e-13 < Mh ** 2 / slope < 5.0e-13
for m in (7.2e12, 2.9e13, 1e15):               # a zero exists for heavier chi too (constant xi_H)
    r = (m / mphi) ** 4 * log(Mb / m) / Lp
    assert -(1 + 5 * r) / 6 < -1 / 6
```

## Sources

1. Salvio & Strumia 2014, "Agravity", arXiv:1403.4226. **Opened** (TeX source): Sec. 2 (the ξ equations), Sec. 4 (in part), Sec. 5 in full.
2. `proposals/fakeon-content-cost/proposal.md`, `proposals/quadratic-gravity-fakeon/proposal.md`. Anselmi & Piva 1803.07777 **not opened**.
