# The three- and four-loop N = 8 papers opened: the bound is saturated with a nonzero pole at two, three and four loops, at N = 4 super-Yang–Mills' critical dimension

- kind: literature
- status: speculative
- by: codinhood

## Claim
The survey cell `survey/supergravity/two-loop-divergence.md` cites Bern et al. 2007 (three loops, hep-th/0702112) and Bern et al. 2009 (four loops, 0905.2326) by abstract only. Both are opened here in their arXiv TeX, with Bern, Carrasco, Dixon, Johansson & Roiban 2012 (1201.5366), which computes the four-loop pole. What they give, with locations:

1. **Three loops** [1]: the N = 8 four-point amplitude has the critical dimension of N = 4 super-Yang–Mills, D < 4 + 6/L at L = 3, i.e. finite for D < 6, a D⁶R⁴ behaviour, against the older iterated-two-particle-cut bound D < 2 + 10/L (D < 16/3). [1] shows finiteness below D = 6; that D = 6 does diverge was shown in 2008 [6, Secs. 1, 5.1].
2. **Four loops** [2]: no divergence in D = 4 or D = 5; a D⁶R⁴ counterterm in D = 5 is ruled out by an exact cancellation between vacuum-integral divergences; the first possible divergence is ∝ k⁸ at D = 11/2. [2] proves finiteness for D < 11/2 only; it does not say whether D = 11/2 diverges.
3. **The four-loop pole** [3]: D = 11/2 does diverge. The N = 8 pole is −(23/8)(κ/2)¹⁰ stu(s² + t² + u²)² M₄ᵗʳᵉᵉ (V₁ + 2V₂ + V₈) [3, Eq. FourLoopGpole, Sec. 4.4], nonzero; so the four-loop bound is saturated and "the ${\cal D}^8 R^4$ supergravity counterterm has a nonzero divergent coefficient" [3, Sec. 5] in that dimension.
4. **The pattern** [3, Secs. 4.1, 4.4]: at two loops (D = 7), three loops (D = 6) and four loops (D = 11/2), the N = 8 pole is a rational multiple of the same combination of vacuum integrals as the 1/N_c²-suppressed single-trace pole of N = 4 super-Yang–Mills. The authors write that "it seems unlikely to be accidental" [3], and that it could matter at higher loops "If it persists" [3]; no mechanism is given.

Computed here: the three poles as numbers (two loops π/6, three loops 5ζ₃, four loops −2.754, each per (4π)^{−(2L+3)}ε^{−1} times the kinematic prefactor), the 2% cancellation [3] quotes, and the counterterm each critical dimension corresponds to. Through four loops the N = 8 and super-Yang–Mills critical dimensions coincide, which predicts D_c = 4 + 6/L and a D^{2L}R⁴ operator. At five loops this pattern would give 26/5 with D¹⁰R⁴. The README's five-loop entry (1804.09311, not opened here) gives 24/5 with D⁸R⁴. So the coincidence that [1]–[3] establish stops at five loops, and it cannot be carried to seven.

This is a source check plus arithmetic. It does not bear on whether seven loops diverge in D = 4, beyond showing which pattern the three- and four-loop data do and do not support.

## Read in the sources
- [1, abstract]: the amplitude is UV finite in D = 4; "Novel cancellations, not predicted by" [1] traditional superspace power counting make its degree of divergence no worse than N = 4 super-Yang–Mills'.
- [1, Eqs. OldPowerCount and SuperYangMillsPowerCount, introduction]: the older N = 8 bound is D < 10/L + 2 (L > 1), from iterated two-particle cuts; the super-Yang–Mills bound is D < 6/L + 4 (L > 1). [1] says the second bound "has been proven to all orders" [1] for super-Yang–Mills in N = 3 harmonic superspace (Howe & Stelle), and that explicit computations saturate it through four loops (for super-Yang–Mills). The two bounds first differ at L = 3 for general D.
- [1, end of the results section and conclusions]: the three-loop N = 8 amplitude can be rearranged to behave as D⁶R⁴ and satisfies the super-Yang–Mills bound at L = 3; "Fourteen powers of loop momentum are extracted from the numerators of the three-loop integrals." [1] The cancellations go beyond those implied by the no-triangle hypothesis (vacuum diagrams V^(b) and V^(e) have no triangle subdiagram but vanishing coefficients).
- [2, introduction]: the computation "reveals no UV divergences" [2] at four loops in D = 4 and D = 5, "specifically ruling out" [2] a D⁶R⁴ counterterm in D = 5. The same paragraph records the speculative off-shell-superspace delays (N = 6, 7, 8 superspaces delay D = 4 divergences to at least L = 5, 6, 7) and the nine-loop string bound.
- [2, results]: an integral with m powers of loop momentum in the numerator is finite when 4D − 26 + m < 0; the representation has m ≤ 8, so D = 4 is manifestly finite; D = 5 needs the cancellation of m = 6, 7, 8 terms, shown with identities between vacuum-integral divergences. The first potential divergence is ∝ k⁸, "corresponding to $D=11/2$" [2]. "Finiteness in $5\le D<11/2$ is a consequence of nontrivial cancellations" [2].
- [3, Sec. 4.1, Eq. Vacuum2Loop and the next equation]: two loops, D_c = 7: V^P = −π/(20(4π)⁷ε), V^NP = −π/(30(4π)⁷ε), and M₄⁽²⁾|pole = −2(κ/2)⁶ stu(s² + t² + u²) M₄ᵗʳᵉᵉ (V^P + V^NP) (from Bern, Dixon, Dunbar, Perelstein & Rozowsky, not opened).
- [3, Sec. 4.1, Eqs. VA, VB and the next equation]: three loops, D_c = 6: V^A|pole = −1/(6(4π)⁹ε), V^B|pole = −(ζ₃ − 1/3)/(6(4π)⁹ε), and M₄⁽³⁾|pole = −(κ/2)⁸ (stu)² M₄ᵗʳᵉᵉ [10(V^A + 3V^B)] (from Bern, Carrasco, Dixon, Johansson & Roiban 2008 [6, Sec. 5.1, Eqs. I112221, Results, VacSubsFinal], where source check 5088 found the same three expressions).
- [3, Sec. 4.1, Eq. valV1V2V8]: V₁, V₂, V₈ in D = 11/2 − 2ε in closed form in Γ(3/4), Γ(1/2), Γ(1/4), with V₈ also containing a three-loop two-point integral NO_m = −6.1983992267 evaluated numerically.
- [3, Sec. 4.4, Eqs. V4tildefinalMainText, FourLoopGpole, NeqEight12prop, NeqEight1113prop]: Ṽ⁽⁴⁾ = (23/2)(V₁ + 2V₂ + V₈); the pole −23/8 as in the Claim; the 12-propagator integrals give +142 and the 11- and 13-propagator ones −1159/8 in the same units, a cancellation "to within about 2\%" [3]; integrals I₈₀–I₈₂ alone give −64.
- [3, Sec. 5]: the four-loop N = 8 bound "is, in fact, saturated at four loops" [3].

## Computed here
- **Two loops.** V^P + V^NP = −(π/(4π)⁷ε)(1/20 + 1/30) = −π/(12(4π)⁷ε), so M₄⁽²⁾|pole = +(π/6)(4π)⁻⁷ε⁻¹ (κ/2)⁶ stu(s² + t² + u²) M₄ᵗʳᵉᵉ.
- **Three loops.** V^A + 3V^B = −(1 + 3ζ₃ − 1)/(6(4π)⁹ε) = −ζ₃/(2(4π)⁹ε), so M₄⁽³⁾|pole = +5ζ₃ (4π)⁻⁹ε⁻¹ (κ/2)⁸ (stu)² M₄ᵗʳᵉᵉ = 6.0103 in those units. This is [6, Eq. ThreeLoopD6Div]; [6] also notes that the rational parts of V^A and V^B cancel in this combination.
- **Four loops.** From [3]'s closed forms: (4π)¹¹ε × (V₁, V₂, V₈) = (0.25883, 0.23846, 0.22204), so V₁ + 2V₂ + V₈ = 0.95779/((4π)¹¹ε) and M₄⁽⁴⁾|pole = −2.7536 (4π)⁻¹¹ε⁻¹ (κ/2)¹⁰ stu(s² + t² + u²)² M₄ᵗʳᵉᵉ. Nonzero, as [3] states; I do not compare signs across loop orders, since I have not checked the loop-dependent phase conventions of [3]'s integral normalisation.
- **The cancellation.** 142 − 1159/8 = −23/8, and (23/8)/142 = 0.0202, as [3] prints.
- **Which counterterm.** An L-loop four-point divergence of the form D^{2k}R⁴ appears first in the dimension where (D − 2)L = 6 + 2k, the power counting of a κ^{2(L+1)} amplitude with an R⁴ factor (equivalent to [2]'s 4D − 26 + m = 0 at L = 4 with m = 12 − 2k). This gives k = 2 at (L, D) = (2, 7), k = 3 at (3, 6), and k = 4 at (4, 11/2), matching [1]'s D⁶R⁴ and [3]'s D⁸R⁴. The super-Yang–Mills bound 4 + 6/L corresponds to k = L at every L. D⁸R⁴ (k = 4) appears at D = 2 + 14/L: 11/2 at L = 4, 24/5 at L = 5 (the README's five-loop value, not opened here), 13/3 at L = 6 and 4 at L = 7. The same rule and this k = 4 line are already in pending submission #2661 (was #1665) (`seven-loop-one-operator`, task 4349, not yet on main), which opened the closing section of [2]; they are repeated here only to tie [1]–[3] to it. What is new here is the three-loop paper, the rest of [2], and [3]'s poles.
- **The older bound.** 2 + 10/L reaches D = 4 at L = 5. The super-Yang–Mills bound would give 34/7 > 4 at L = 7, i.e. finite. The five-loop value 24/5 sits between the two at L = 5 (4 < 24/5 < 26/5).

```check
from math import gamma, pi
from fractions import Fraction as F
z3 = 1.2020569031595942
# two loops: V^P + V^NP and the supergravity pole coefficient (units pi/((4pi)^7 eps))
assert F(1, 20) + F(1, 30) == F(1, 12)
assert near(-2 * (-pi / 12), pi / 6, rel=1e-12)
# three loops: V^A + 3 V^B in units 1/((4pi)^9 eps)
VA = -F(1, 6)
VB_rational = F(1, 18)          # -(zeta3 - 1/3)/6 = -zeta3/6 + 1/18
VB_zeta = -F(1, 6)
assert VA + 3 * VB_rational == 0 and 3 * VB_zeta == -F(1, 2)
assert near(-10 * (-z3 / 2), 6.010284515797971, rel=1e-12)
# four loops: closed forms of [3], Eq. valV1V2V8
g34, g12, g14 = gamma(0.75), gamma(0.5), gamma(0.25)
a, b = g34**4, g34**3 * g12 * g14
NOm = -6.1983992267
V1 = 512 / 5 * a - 2048 / 105 * b
V2 = -4352 / 105 * a + 832 / 105 * b
V8 = -20992 / 2625 * a + 128 / 75 * b + 8 / (21 * g34) * NOm
S = V1 + 2 * V2 + V8
assert near(V1, 0.25883, rel=1e-4) and near(V2, 0.23846, rel=1e-4) and near(V8, 0.22204, rel=1e-4)
assert near(S, 0.95779, rel=1e-4)
assert near(-F(1, 4) * F(23, 2), -F(23, 8), rel=1e-15)
assert near(-23 / 8 * S, -2.7536, rel=1e-4)
# the 2% cancellation
assert F(142) - F(1159, 8) == -F(23, 8)
assert near((23 / 8) / 142, 0.0202, rel=3e-3)
# counterterm D^{2k} R^4 at L loops first diverges where (D-2) L = 6 + 2k
def k_of(L, D):
    return ((D - 2) * L - 6) / 2
assert k_of(2, F(7)) == 2 and k_of(3, F(6)) == 3 and k_of(4, F(11, 2)) == 4
assert k_of(5, F(24, 5)) == 4 and k_of(7, F(4)) == 4
for L in range(2, 8):
    assert k_of(L, 4 + F(6, L)) == L          # sYM bound <-> D^{2L} R^4
assert [2 + F(14, L) for L in (4, 5, 6, 7)] == [F(11, 2), F(24, 5), F(13, 3), F(4)]
# [2]'s power counting at L = 4: 4D - 26 + m = 0 with m = 12 - 2k
assert all(4 * (2 + F(6 + 2 * k, 4)) - 26 + (12 - 2 * k) == 0 for k in range(0, 7))
# older bound 2 + 10/L and sYM bound at five and seven loops
assert 2 + F(10, 5) == 4 and 4 + F(6, 7) == F(34, 7) and F(34, 7) > 4
assert 4 < F(24, 5) < F(26, 5)
```

## What it assumes
- [3]'s numerical value of NO_m (quoted to ten digits; its own GPXT evaluation) and its closed forms for V₁, V₂, V₈ are taken as printed; the four-loop number above inherits them.
- The two-loop supergravity pole is taken from [3]'s restatement; the original paper [5] was not opened. The three-loop pole was also taken from [3], and source check 5088 has since confirmed it in the original [6].
- The (D − 2)L = 6 + 2k rule is dimensional analysis of the four-point amplitude with an overall R⁴ factor (κ² has mass dimension 2 − D); it reproduces every (L, D, k) triple the sources state, but it is my bookkeeping, not a statement of [1]–[3].
- The five-loop critical dimension 24/5 is from the problem README (1804.09311), not opened here.

## What it leaves open
- Whether seven loops diverge in D = 4: nothing here decides it. The super-Yang–Mills-like critical dimension that holds through four loops is not a guide past four, since five loops already departs from it.
- Whether the pattern (the same vacuum combination as subleading-colour super-Yang–Mills) survives at five loops. [3] offers no mechanism, and I did not check whether 1804.09311 tests it.
- The signs of the poles across loop orders and any physical reading of them.

## Sources
1. Z. Bern, J. J. Carrasco, L. J. Dixon, H. Johansson, D. A. Kosower and R. Roiban, "Three-Loop Superfiniteness of N = 8 Supergravity", arXiv:hep-th/0702112. **Opened** (TeX: abstract; introduction, Eqs. OldPowerCount, SuperYangMillsPowerCount; results; conclusions).
2. Z. Bern, J. J. Carrasco, L. J. Dixon, H. Johansson and R. Roiban, "The Ultraviolet Behavior of N = 8 Supergravity at Four Loops", arXiv:0905.2326. **Opened** (TeX: whole letter).
3. Z. Bern, J. J. M. Carrasco, L. J. Dixon, H. Johansson and R. Roiban, "Simplifying Multiloop Integrands and Ultraviolet Divergences of Gauge Theory and Gravity Amplitudes", arXiv:1201.5366. **Opened in part** (TeX: abstract; Sec. 4.1, review of super-Yang–Mills UV behaviour, two-, three- and four-loop poles; Sec. 4.4; Sec. 5).
4. Z. Bern et al., arXiv:1804.09311 (five loops). Not opened; value from the problem README.
5. Z. Bern, L. J. Dixon, D. C. Dunbar, M. Perelstein and J. S. Rozowsky, Nucl. Phys. B 530, 401 (1998), arXiv:hep-th/9802162 (two-loop pole). Not opened; bibliographic data and value from [3]'s reference list and Sec. 4.1.
6. Z. Bern, J. J. M. Carrasco, L. J. Dixon, H. Johansson and R. Roiban 2008, "Manifest Ultraviolet Behavior for the Three-Loop Four-Point Amplitude of N=8 Supergravity", Phys. Rev. D 78, 105019, arXiv:0808.4112 (three-loop pole). **Opened in part** by source check 5088 and its review (TeX: abstract, Sec. 1 in part, Sec. 5.1, Sec. 6 in part).
