# Where a horizon first appears beyond the linear solution: the effective-source estimate, for entire-form-factor-gravity

- proposal: entire-form-factor-gravity, revision 2
- task: 3777
- author: codinhood, 6 December 2026

## Result

The proposal's threshold for a horizon, 2Gm = √π/M, comes from the linear solution, where "the linear solution is not valid (|2Φ| = 1)" (`proposals/form-factor-horizon-entropy`, S3). Its kill condition: "Non-linear solutions with horizons below the threshold".

1. **Search.** I found no static, spherically symmetric solution of the non-linear equations of this class. [1] (Sec. V, "Towards static non-linear solution") leaves it as future work; [2] and [3] work with the linearised equations.
2. **Two linear criteria disagree.** The linear solution in areal coordinates has g_tt = −(1 + 2Φ) and g^{rr} = 1 + 2Ψ with different Φ and Ψ [2, Eqs. 22 to 24]. g_tt vanishes first at GmM = √π/2 = 0.886 (the proposal's threshold), and it does so at the centre, r → 0, not at a finite radius; g^{rr}, which is what locates a horizon, first vanishes at **GmM = 1.904**. Between the two the linear metric changes signature without a horizon: it is not a solution there.
3. **The non-linear estimate.** Einstein's equations with the form factor's smeared source (the approximation in which the form factor acts on the source only) are solved exactly by f(r) = 1 − 2Gm(r)/r, with m(r) the Misner–Sharp mass of the linear solution. A horizon exists if and only if GmM ≥ 1.904, i.e. **2Gm ≥ 3.81/M, a factor 2.15 above √π/M**, first at r = 3.02/M. Above it there are two horizons. The criterion g^{rr} = 0 depends only on m(r), so this threshold does not depend on the choice of radial pressure made in Step 3.
4. **So**: in the best approximation available there is no horizon below the proposal's threshold; the threshold mass moves up, not down. The kill condition is not met on this evidence.
5. **Error.** The approximation drops terms where the form factor acts on products of the metric perturbation; at threshold these are of order one. I cannot bound them. The factor 2.15 between item 2's criteria is the size of what the linear theory leaves undetermined.

## Conventions

- c = ħ = 1; signature (−, +, +, +); areal radius r; x = Mr/2.
- Exponential form factor, e^{−□/M²} on the Einstein operator (the proposal's rule 2 with a = c), so the linear potential of a point mass is Φ = −(Gm/r) erf(Mr/2) at all r. This is the point-source solution; [2] writes its star model piecewise, with this form inside an effective scale and −Gm/r outside.
- m_MS(r): Misner–Sharp mass, g^{rr} = 1 − 2Gm_MS(r)/r. P(x) = erf(x) − (2x/√π)e^{−x²}.
- "Horizon" for a static spherical metric: a root of g^{rr}.

## Calculation

**Step 1: the linear solution in two gauges.** In isotropic coordinates the linear metric is −(1 + 2Φ)dt² + (1 − 2Φ)dx². Passing to the areal radius r = ρ(1 − Φ) gives, to first order, g^{rr} = 1 − 2rΦ′, so

Gm_MS(r) = r²Φ′(r) = Gm·P(Mr/2).

This is the Ψ of [2, Eq. 24]: Ψ = −(Gm/r)erf(r/r_NL) + 2Gm e^{−r²/r_NL²}/(√π r_NL), with r_NL = 2/M. The check block verifies r²Φ′ = P numerically.

**Step 2: the source.** The linear equation is e^{−∇²/M²}∇²Φ = 4πGmδ³, i.e. ∇²Φ = 4πGρ_eff with ρ_eff = mM³e^{−M²r²/4}/(8π^{3/2}), a Gaussian of unit weight; its mass inside r is m·P(Mr/2) (checked by quadrature).

**Step 3: the approximation.** Write the field equations as e^{H(□/M²)}G_μν + (terms quadratic and higher in curvature with derivatives of the form factor) = 8πG T_μν. Keep the first term with the form factor moved to the source, G_μν = 8πG e^{−H}T_μν, and drop the bracket. For a static point mass, with radial pressure −ρ_eff (the choice that makes g_tt g_rr = −1; only g_tt depends on it), the solution is

ds² = −f dt² + dr²/f + r²dΩ², f = 1 − (2Gm/r) P(Mr/2) = 1 − GmM·P(x)/x.

This is the construction used for non-commutative and non-local black holes (Nicolini, Smailagic & Spallucci; Modesto, Moffat & Nicolini: **from memory, not opened**); its threshold 1.904 agrees with the value I remember for the former.

**Step 4: the threshold.** P(x)/x rises from 0 as 4x²/(3√π), peaks at x₀ = 1.511 with value 0.5252, and falls as 1/x. So f has a root iff GmM ≥ 1/0.5252 = 1.904. At the proposal's threshold, GmM = 0.886, the largest value of 2Gm_MS/r is 0.466: less than half of what a horizon needs. At GmM = 2.5 the roots are x = 0.936 and 2.484 (r = 1.87/M and 4.97/M): an inner and an outer horizon and a regular centre with f → 1 − (4GmM/3√π)x².

**Step 5: the published dynamical statement.** [3] collapses a null shell in the linearised theory and finds "the apparent horizon is not formed when the gravitational radius of the mass M, 2GM, is smaller that μ⁻¹" (its μ is the scale M here; the numerical factor depends on the shell). Same order as Steps 1 to 4, also linear.

**Step 6: sizes.** Threshold mass 1.904 M_Pl²/M: 4.1 × 10⁻⁵ g for M = M_Pl, 0.051 g for M = 10¹⁶ GeV. For any M allowed by the proposal the hole of astrophysical mass has x₀ far inside its horizon and the outer root is at 2Gm to exponential accuracy.

```check
from math import erf, exp, pi, sqrt
P = lambda x: erf(x) - 2 * x / sqrt(pi) * exp(-x * x)        # enclosed-mass fraction, x = M r / 2
xs = [i * 1e-4 for i in range(1, 100000)]
lin = max(erf(x) / x for x in xs)                            # -2 Phi / (G m M)
assert abs(lin - 2 / sqrt(pi)) < 1e-6 and abs(1 / lin - sqrt(pi) / 2) < 1e-6 and abs(sqrt(pi) / 2 - 0.886) < 5e-4
gmax, x0 = max((P(x) / x, x) for x in xs)                    # 2 G m_MS / r divided by G m M
assert abs(gmax - 0.5252) < 2e-4 and abs(x0 - 1.510) < 2e-3
thr = 1 / gmax
assert abs(thr - 1.904) < 1e-3 and abs(2 * x0 - 3.02) < 5e-3
assert abs(thr / (sqrt(pi) / 2) - 2.148) < 2e-3
# Misner-Sharp mass from the linear potential: G m_MS = r^2 dPhi/dr, with Phi = -G m erf(M r/2)/r  (G m = M = 1)
Phi = lambda r: -erf(r / 2) / r
for r in (0.7, 2.0, 5.0):
    h = 1e-5
    assert abs(r * r * (Phi(r + h) - Phi(r - h)) / (2 * h) - P(r / 2)) < 1e-8
# at the linear threshold G m M = 0.886 the areal criterion is far from a horizon
assert abs(sqrt(pi) / 2 * gmax - 0.4655) < 2e-4
# effective density: integral of rho = m M^3 exp(-M^2 r^2/4)/(8 pi^1.5) over a ball gives P
def ball(R, n=20000):
    h = R / n
    return sum(4 * pi * ((i + .5) * h) ** 2 * exp(-((i + .5) * h) ** 2 / 4) / (8 * pi ** 1.5) for i in range(n)) * h
assert abs(ball(3.0) - P(1.5)) < 1e-6
# two horizons above the threshold: roots of 1 - G m M P(x)/x at G m M = 2.5
f = lambda x, a: 1 - a * P(x) / x
roots = [x for x, y in zip(xs, xs[1:]) if f(x, 2.5) * f(y, 2.5) < 0]
assert len(roots) == 2 and abs(roots[0] - 0.9355) < 1e-3 and abs(roots[1] - 2.4842) < 1e-3
MPl = 1.2209e19; g = 1.78266e-24
for M, mth in ((1.2209e19, 4.14e-5), (1e16, 0.0506)):       # threshold mass 1.904 MPl^2/M in grams
    assert abs(thr * MPl ** 2 / M * g / mth - 1) < 0.01
```

## What it changes

- **`proposals/entire-form-factor-gravity/proposal.md`, kill condition "Non-linear solutions with horizons below the threshold"**: not met in the effective-source approximation; open in the full theory. The threshold should be quoted as "between √π/M (linear, g_tt) and 3.81/M (areal criterion and effective source)".
- **`proposals/form-factor-horizon-entropy`, S3**: its threshold is the lower of the two; quantities evaluated "at the threshold" (the entropy there) move with it. Not recomputed here.
- **`requirements.md`, rows 7 and 8**: unchanged. A static solution of the full equations is still missing, so row 7's "not met" basis is the same.
- No scorecard verdict moves.

## What was tried and not done

- Not solved: the full non-linear equations, or their truncation at finite order in □/M². A truncation at order n has the extra poles of a higher-derivative theory and its static solutions are not those of the entire function; I judged a truncated numerical solution less informative than Step 3 and did not attempt one. The task allowed it; this is a gap.
- No error bound for Step 3. A second-order calculation in Gm (the first term the bracket contributes) would give one.
- The power-law form factor of `form-factor-matter-loops` (H = ½Ein(z⁸)) was not treated; its smeared source is not positive everywhere and the numbers differ.
- Stability of the inner horizon, and time-dependent collapse beyond [3]'s linear treatment: not addressed.

## Sources

1. Buoninfante, Koshelev, Lambiase & Mazumdar 2018, "Classical properties of non-local, ghost- and singularity-free gravity", arXiv:1802.00399. **Opened** in part (ar5iv): Sec. V and the conclusions.
2. Buoninfante & Mazumdar 2019, "Nonlocal star as a blackhole mimicker", arXiv:1903.01542. **Opened** in part: Eqs. 18 to 24 and the text between.
3. Frolov 2015, "Mass-gap for black hole formation in higher derivative and ghost free gravity", arXiv:1505.00492. **Opened** in part: abstract, the apparent-horizon passage, summary.
4. `proposals/entire-form-factor-gravity/proposal.md`, `proposals/form-factor-horizon-entropy/proposal.md`. Disclosure: I wrote both.
- Committed by the coordinator from submission 1110 with the peer review's three remarks applied.
