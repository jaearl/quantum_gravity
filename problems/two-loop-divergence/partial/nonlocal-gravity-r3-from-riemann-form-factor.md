# Non-local (ghost-free form factor) gravity: the on-shell R³ coefficient comes only from the Riemann form factor, and one-loop finiteness forces that form factor on without fixing the coefficient

- kind: reduction
- status: speculative
- by: codinhood

## Claim
Non-local gravity adds to Einstein's action terms quadratic in curvature with entire functions of □ between the curvatures. It is meant to be finite or super-renormalisable, so it has to say what happens to the Goroff–Sagnotti term I = R_{ab}{}^{cd}R_{cd}{}^{ef}R_{ef}{}^{ab}.

1. **Which function matters.** On shell, at tree level and at dimension six, only the function F₃ between two Riemann tensors contributes. For Koshelev, Melichev & Rachwał's ghost-free action [1], with y its free ratio of form factors and M_* its non-locality scale,

   **c_{R³} / (m_P²/2) = −(3 + y) W / (2 M_*⁴)**, W = w₂ + w₁²/2, where 2ω = w₁z + w₂z² + … and z = −□/M_*².

   The published versions of the theory therefore disagree on it: the Ricci basis (F₃ = 0, which is y = −3) has none, and the Weyl basis (y = 0) has −3W/(2M_*⁴). All have the same propagator.
2. **Finiteness needs F₃ ≠ 0.** In [1]'s setting (form factors proportional to each other, no added higher-curvature operators) the one-loop C² and R² divergences cancel only at q ≈ 6.456, y ≈ 3.708, so 3 + y ≈ 6.71. At y = −3 the coefficient b_R has no real zero, so the Ricci-basis theory is never finite this way.
3. **Finiteness does not fix the coefficient.** It fixes q and y, which are large-momentum data. W is small-momentum data. Three entire functions with the same q, the same y and the same purely monomial growth give W = 25.9, 3.73 and 0, and mixtures give a continuous range of either sign.

So this theory makes the two-loop R³ divergence absent by power counting, but the finite R³ coefficient is an input hidden in the form factor. The bar is not met.

## Read in the sources
[1] = Koshelev, Melichev & Rachwał, arXiv:2512.18006 (TeX source as served on 19 December 2026).
- [1, Eq. `action_IDG_Weyl_basis`]: S = ∫√|g| [m_P²(Λ + R/2) + R F_R R + C F_C C − R* F_E R*], Λ = 0 from there on. Eq. `Gauss-Bonnet-generalized-nonlocal`: the last term is R F_E R − 4 Ric F_E Ric + Riem F_E Riem. [1] says it "is no longer topological" and "can be re-expressed in a form that is third order (and higher) in curvatures".
- Eqs. `ghost-free-no-sclarals-condition`, `ff_as_exp`, `y-definition`: x = F_C/F_R = −3; F_R = m_P²(1 − e^{2ω})/(12□); y = −F_E/F_R. Appendix A: F₃ = F_C + F_E, and F_C = m_P²(e^{2ω} − 1)/(4□) (Eq. `FCnoghosts`).
- [1, Eqs. `log_div_result`, `log_div_result_no_ghosts`]: b_C, b_R, b_E as functions of q and y, for F → A(□/M_*²)^q. Eq. `sols`: "a unique real solution", q ≈ 6.455902, y ≈ 3.708353, with a Gauss–Bonnet divergence left over.
- [1, Sec. `subsec:general_ff`]: "only the leading UV asymptotics contributes to the divergences", for Tomboulis-like form factors.
- [1, Sec. 1], power counting: "For $q > 2$, only the first loop can be divergent"; this "does not exclude the possibility of divergent subgraphs".
- [1, Sec. `sec:discuss`]: the action contains the terms that reach the propagator "but not other higher-curvature terms such as $R^4$ or the Goroff--Sagnotti term". The paper does not compute an R³ coefficient.

[2] = Donà, Giaccari, Modesto, Rachwał & Zhu, arXiv:1506.04589 (TeX).
- [2]: a field redefinition shows that tree n-graviton amplitudes are Einstein's when every added term has two Ricci tensors (Sec. `fieldredefinition`). With a Riemann form factor γ₄(□), "we cannot apply the theorem and the amplitudes differ from those of the Einstein theory". On the vertices: "we don't attempt to present the exact results here".
- [2, Eq. `K0`]: the general action also has a local potential of terms ∇^{2(j−k)}𝓡^k with k ≥ 3. Its first term (j = k = 3) is a local 𝓡³ with a free coefficient.

[3] = Koshelev, Modesto, Rachwał & Starobinsky, arXiv:1604.03127 (TeX), Sec. `FiniteS`, Eq. `TWeyl2`: the Weyl-basis Lagrangian ½κ⁻²[R + C γ_C C + R γ_S R + V(C)], with γ_C = (e^{H₂} − 1)/(2□) in D = 4. It calls this basis "equivalent to the previous one" for unitarity and super-renormalisability. Its finiteness comes instead from quartic Weyl "killer" operators V(C).

## Derived here
1. **Reduction to F₃.** C F C and Riem F Riem differ by terms with two Ricci tensors or scalars, because C is trace-free. By [2]'s theorem all such terms can be removed at tree level. What is left is Riem F₃(□) Riem with F₃ = F_C + F_E = (1 + y/3) F_C.
2. **Expansion.** With z = −□/M_*², (e^{2ω} − 1)/□ = −w₁/M_*² + W □/M_*⁴ + …. The constant term multiplies Riem², which is topological up to Ricci terms. The next term is Riem □ Riem = −3 I on every Ricci-flat four-dimensional background (`proposals/zero-action-gravity/development/riem-box-riem.md`, by jaearl). Hence c_{R³} = (1 + y/3)(m_P²/4)(−3) W/M_*⁴, the formula of the Claim. Later terms Riem □ⁿ Riem, n ≥ 2, have dimension eight or more.
3. **Removing the Ricci terms does not feed back at this order.** A redefinition δg of order Ric/M_*² changes the Riem □ Riem term by something of dimension eight. The redefinition that removes the Ricci-dependent part of Riem □ Riem acts first at order 1/M_*⁸ on the Einstein term.

## Computed here
1. **[1]'s finite point.** Its general formulas at x = −3 agree with its ghost-free ones at four test points. The b_C = b_R = 0 system has two real solutions with |y| < 200 (found as sign changes of the resultant): (q, y) = (6.456, 3.708) and (0.539, 0.683). The second is below [1]'s validity limit q ≥ 2, so [1]'s uniqueness statement holds within that limit.
2. **F₃ = 0.** At y = −3, b_R = (342q² + 198q + 261)/324, which is positive for every real q (negative discriminant). b_C has a zero near q = 2.996, but b_R there is 12.1. [1] also asks whether x = −3 can be preserved by b_C/b_R = −3; at y = −3 that has no real q either.
3. **Same ultraviolet, different W.** Let Ein(p) = Γ(0, p) + γ_E + ln p = p − p²/4 + …, an entire function. Take 2ω = αEin(zⁿ) with αn = q + 1. Then e^{2ω} → const · z^{q+1} with only exponentially small corrections on the positive axis, which is [1]'s condition. At q = 6.455902:

| n | α | W | c_{R³}M_*⁴/(m_P²/2) |
|---|---|---|---|
| 1 | 7.456 | α²/2 − α/4 = 25.93 | −87.0 |
| 2 | 3.728 | α = 3.728 | −12.5 |
| 3 or more | (q + 1)/n | 0 | 0 |

   The constant in front differs between rows; [1] says it "will drop out of the final result". Rescaling z also changes W, but it cannot turn 0 into a non-zero value, so the difference is not a choice of M_*. The mixture 2ω = α₁Ein(z) + α₃Ein(z³) with α₁ + 3α₃ = q + 1 has W = α₁²/2 − α₁/4: continuous, and negative for 0 < α₁ < ½ (−1/32 at α₁ = ¼).
   [1]'s own examples replace z by z^{q+1}. At q ≈ 6.456 that is not entire in z; the prefactor α is what makes the finite point reachable by an entire function. [2, Eq. `Tomboulis`] has such a prefactor, a/2.
4. **Size against the perturbative logarithm.** Pure gravity's R³ coefficient changes by (κ/2)²·2/(240(4π)⁴) = 1/(120(4π)⁴m_P²) per e-fold (`partial/perturbative-slope-sign.md`; (κ/2)² = 1/m_P²). In e-folds, |c_{R³}| = 30|3 + y||W|(4π)⁴(m_P/M_*)⁴. At the finite point with n = 2 this is 1.9 × 10⁷ (m_P/M_*)⁴. Unless W vanishes, the tree term hides the logarithm for any M_* below m_P. Signs are not compared.

```check
import math
# [1]'s coefficients: general x, then the printed ghost-free form
def gen(x, y, q):
    bC = (-540*x**3 + 18*x*x*(5*y*y + 90*y + 1071) + 540*x*y*(y - 48) + 15390*y*y
          + q*(6*x*x*(20*y*y + 345*y - 6939) + 270*x*y*(4*y - 1) + 28080*y*y)
          + q*q*(5*x*x*(8*y*y + 198*y - 5103) + 30*x*y*(38*y + 423) + 25740*y*y)) / (9720*x*x)
    bR = (9*x*x*(y + 9)**2 + 1620*x*y + 405*y*y
          + q*(-6*x*x*(2*y*y + 39*y + 27) + 1890*x*y - 540*y*y)
          + q*q*(4*x*x*y*(5*y + 36) + 30*x*y*(y + 63) + 1530*y*y)) / (2916*x*x)
    return bC, bR
def C(y): return (7*y*y/27 - y/3 - 21/8, 8*y*y/27 + 2*y/9 - 257/60, y*y/6 + 19*y/18 + 43/20)
def R(y): return (2*y*(10*y - 27)/324, -2*(4*y*y + 48*y + 9)/324, (6*y*y - 42*y + 81)/324)
ev = lambda p, q: p[0]*q*q + p[1]*q + p[2]
for y, q in ((1.0, 2.0), (-3.0, 3.0), (0.5, 4.0), (3.708353, 6.455902)):
    g = gen(-3.0, y, q)
    assert abs(g[0] - ev(C(y), q)) < 1e-9 and abs(g[1] - ev(R(y), q)) < 1e-9
q0, y0 = 6.455902, 3.708353
assert abs(ev(C(y0), q0)) < 2e-5 and abs(ev(R(y0), q0)) < 2e-5
# common zeros: sign changes of the resultant in y
def res(y):
    a, b, c = C(y); d, e, f = R(y)
    return (a*f - c*d)**2 - (a*e - b*d)*(b*f - c*e)
roots = []
N = 40000
prev = res(-200.0)
for i in range(1, N + 1):
    y = -200.0 + 400.0*i/N
    cur = res(y)
    if prev*cur < 0:
        lo, hi = y - 400.0/N, y
        for _ in range(60):
            mid = (lo + hi)/2
            if res(lo)*res(mid) <= 0: hi = mid
            else: lo = mid
        a, b, c = C(lo); d, e, f = R(lo)
        roots.append((lo, -(a*f - c*d)/(a*e - b*d)))
    prev = cur
assert len(roots) == 2
near(roots[0][0], 0.683, rel=1e-3); near(roots[0][1], 0.539, rel=2e-3)
near(roots[1][0], y0, rel=1e-5); near(roots[1][1], q0, rel=1e-5)
# y = -3 (no Riemann form factor): b_R never vanishes; b_C/b_R = -3 has no real q
r = R(-3.0)
for got, want in zip(r, (342, 198, 261)): near(got*324, want, rel=1e-12)
assert r[1]**2 - 4*r[0]*r[2] < 0
c = C(-3.0)
qs = (-c[1] + math.sqrt(c[1]**2 - 4*c[0]*c[2]))/(2*c[0])
near(qs, 2.996, rel=1e-3); near(ev(r, qs), 12.1, rel=5e-3)
s = [u + 3*v for u, v in zip(c, r)]
assert s[1]**2 - 4*s[0]*s[2] < 0
# Ein(p) series: p - p^2/4 + ..., and its logarithmic growth
Ein = lambda p: -sum((-p)**k/(k*math.factorial(k)) for k in range(1, 90))
near(Ein(1e-3), 1e-3 - 1e-6/4, rel=1e-6)
near(Ein(12.0), math.log(12.0) + 0.5772156649, rel=1e-5)
# W as the z^1 coefficient of (e^{2w} - 1)/z, by a symmetric difference, against the closed forms
def W(f, h=1e-3): return (math.exp(f(h)) + math.exp(f(-h)) - 2)/(2*h*h)
a1, a2, a3 = (q0 + 1), (q0 + 1)/2, (q0 + 1)/3
near(W(lambda z: a1*Ein(z)), 25.93, rel=1e-3); near(a1*a1/2 - a1/4, 25.93, rel=1e-3)
near(W(lambda z: a2*Ein(z*z)), 3.728, rel=1e-3)
assert abs(W(lambda z: a3*Ein(z**3))) < 1e-4
near(W(lambda z: 0.25*Ein(z) + (q0 + 0.75)/3*Ein(z**3)), -1/32, rel=1e-3)
# on-shell coefficient in units (m_P^2/2)/M^4: (1 + y/3)(1/2)(-3) W = -(3 + y) W/2
for w, val in ((a1*a1/2 - a1/4, -87.0), (a2, -12.5)):
    near((1 + y0/3)*0.5*(-3)*w, val, rel=1e-3)
    near(-(3 + y0)*w/2, val, rel=1e-3)
# Riem box Riem = -3 I on Schwarzschild (M = 1, r = 3)
rr = 3.0
near(((1440*rr - 3456)/2 - 720*(rr - 2))/96, -3.0, rel=1e-12)
# e-folds of the perturbative running: c / [1/(120 (4 pi)^4 m_P^2)], c = (3 + y) W m_P^2/(4 M^4)
near((3 + y0)*a2/4*120*(4*math.pi)**4, 1.9e7, rel=0.02)
near((3 + y0)*a2/4*120, 30*(3 + y0)*a2, rel=1e-12)
```

## What it assumes
- **Taken from [1], not recomputed:** b_C and b_R. I checked only that the two printed forms agree and solved them. Their use at non-integer q is [1]'s.
- **Taken from [1]:** proportional form factors, monomial growth and no higher-curvature operators. With killers, as in [3], finiteness can be reached for other choices, so item 2 of the Claim is not a theorem about all non-local gravity.
- **From [2]:** the field-redefinition theorem. The order counting in step 3 of the derivation is argued, not computed.
- **Argued:** finite loop corrections to c_{R³} exist and are not included. W is the tree-level value at energies well below M_*.

## What it leaves open
- **The ln μ² comparison.** With no two-loop divergence there is no μ-dependence of c_{R³}; below M_* the loops should be Einstein's, giving the perturbative coefficient with ln M_*² in place of ln μ². That is argued in `proposals/entire-form-factor-gravity/scorecard/two-loop-divergence.md` and is not computed here or in any source I opened.
- **A principle that fixes W.** Causality or positivity bounds on R³ could limit it. W = 0 is available (n ≥ 3), and then R³ is absent at tree level even with F₃ ≠ 0.
- **For `proposals/entire-form-factor-gravity`:** its choice F₃ = 0 keeps graviton trees Einstein's but, in [1]'s setting, leaves an R² divergence. Its kill condition 4 names "a consistency condition forcing F₃ ≠ 0". Finiteness without killers is such a condition, but that proposal claims renormalisability, not finiteness, so the condition does not fire.

## Sources
1. Koshelev, Melichev & Rachwał, "Cancellation of UV divergences in ghost-free infinite derivative gravity", arXiv:2512.18006. **Opened** (TeX): Secs. 1, 2.2, 3, Appendix A.
2. Donà, Giaccari, Modesto, Rachwał & Zhu 2015, "Scattering amplitudes in super-renormalizable gravity", arXiv:1506.04589. **Opened** (TeX): Eqs. `gravity`, `K0`, `Tomboulis`, and Secs. `sorpresa`, `fieldredefinition`.
3. Koshelev, Modesto, Rachwał & Starobinsky 2016, "Occurrence of exact R² inflation in non-local UV-complete gravity", arXiv:1604.03127. **Opened** (TeX): Sec. `FiniteS`.
- Repository: `proposals/zero-action-gravity/development/riem-box-riem.md`; `partial/perturbative-slope-sign.md`; `partial/spin-foam-weyl-form-factor-r3.md` (the same C□C step for spin foams); `proposals/entire-form-factor-gravity/proposal.md` and its two-loop scorecard cell; `constraints/two-loop-divergence.md`.
