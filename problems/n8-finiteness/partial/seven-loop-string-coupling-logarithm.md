# In string theory a seven-loop divergence of N = 8 is one pure number, the constant multiplying log g₄ in ∂⁸R⁴

- kind: reduction
- status: speculative
- by: codinhood

## Claim
Type II string theory on a six-torus contains N = 8 supergravity, and its ∂⁸R⁴ coupling 𝓔₍₂,₀₎ is a function on the E₇₍₇₎ moduli space. By the argument of Green, Russo & Vanhove [1], an ultraviolet logarithm of supergravity appears in such a function as a logarithm of the string coupling g_D.

1. **Conversion, checked where the answer is known.** One formula turns a supergravity pole into the coefficient of log g_D. It reproduces the string values at one loop (D = 8), two loops (D = 7), three loops (D = 6) and for the two-loop ∂⁸R⁴ pole in D = 9 and ∂¹⁰R⁴ pole in D = 10. At three loops it gives 5ζ(3). That confirms Pioline's correction [2] of [1], whose printed value is six times too large and which called the mismatch "a puzzle". In D = 9 it gives −208π⁴/3969; the −416π⁴/3969 printed in the summary equation of [3] is twice what that paper's own rule gives.
2. **The seven-loop slot.** In D = 4, if the seven-loop pole is P₇(4π)⁻¹⁴ε⁻¹(κ/2)¹⁴ stu(s² + t² + u²)² M₄ᵗʳᵉᵉ, then 𝓔₍₂,₀₎ contains **c₇ log g₄ with c₇ = 7P₇/(4096π⁷)**, a number independent of the moduli. Seven loops diverge if and only if c₇ ≠ 0.
3. **What must not be confused with it.** Four other logarithms are allowed at this order by power counting, from supergravity loops with a string-generated vertex inserted. Each multiplies a modular function (𝓔₍₀,₀₎, 𝓔₍₁,₀₎, 𝓔₍₀,₁₎ or 𝓔₍₀,₀₎²) whose perturbative terms all carry negative powers of g₄. So c₇ is the only g₄⁰ log g₄ term in string perturbation theory, and it sits at genus seven.
4. **The one-loop members, from supergravity alone.** A two-particle cut gives, in D = 4, (1/2π)(3𝓔₍₀,₁₎ + ½𝓔₍₀,₀₎²) log g₄, equal to what Pioline [3] read off from string integrands. The soft divergence does not change these coefficients, a point [3] left aside.

This does not determine P₇. It says which single number a string-duality argument would have to supply. Lower loops were fixed by known automorphic functions; for ∂⁸R⁴ none of the sources opened here has one.

## Read in the sources
- [1, Sec. 3.1]: in string frame there is no log g, so changing to Einstein frame turns log(−ℓ_s²s) into log(−ℓ_D²s) − (2/(D − 2)) log y_D, with y_D = g_D². "the logarithmic terms in the automorphic functions, determine the coefficients of the" [1] log s factors, and so the ultraviolet logarithms.
- [1, Sec. 3.1]: log y coefficients 2π/3 (D = 8, R⁴), 8π²/15 (D = 7, ∂⁴R⁴) and 15ζ(3) (D = 6, ∂⁶R⁴). The supergravity calculation gives (5/2)ζ(3) in the last case. The relative factor of 6 "is a puzzle that is presumably due to difficulties in comparing the normalisations in the two computations" [1].
- [2, Sec. 2, Eqs. Enonan, alpha654]: in log g_D the values are 4π/3, 16π²/15 and 5ζ(3). The value in [1] "was erroneous" [2]; "the value $5\zeta(3)$ obtained herein resolves this discrepancy" [2]. Also 𝓔₍₀,₀₎ log g₆ in ∂⁴R⁴ (D = 6), (2π/9)𝓔₍₀,₀₎ log g₈ (D = 8) and (5/π)𝓔₍₁,₀₎ log g₄ (D = 4) in ∂⁶R⁴.
- [2, Sec. 2, "Dimensional regularization: a puzzle"]: pole coefficients guessed from the differential equations for D = 5 and D = 4 "are in conflict with the fixed order differential equations and decompactification limits" [2]. This is left open there.
- [4, abstract and Eq. final]: Basu derives the ∂⁴R⁴ and ∂⁶R⁴ logarithms of [2] from nested divergences of two- and three-loop supergravity. They agree, apart from one extra (log g₄)² term with the on-shell-vanishing ∂²R⁴.
- [3, Secs. 3.2 and 4, Eq. E20nonan]: the ∂⁸R⁴ logarithms read off from genus-one and genus-two string integrands, in the convention 𝓔₍p,q₎σ₂ᵖσ₃^q/(p! q!). In D = 4: (1/2π)(3𝓔₍₀,₁₎ + η𝓔₍₁,₀₎ + ½𝓔₍₀,₀₎²) log g₄ and a (log g₄)² term with 𝓔₍₁,₀₎; the dots there "indicate contributions which could in principle arise at genus 3 or higher" [3]. The D = 4 reading is made "Ignoring possible contamination from infrared effects" [3]. For D = 10, "it would be desirable to recover" [3] the coefficient from the one-loop form factor in supergravity.
- [3, Sec. 3.2, Eqs. div1, div2sugmul; Sec. 4]: in D = 9 both the string integrand and the supergravity pole give −(52π⁴/567) log L, and α log L becomes (4α/(D − 2)) log g_D. That is −(208π⁴/3969) log g₉, but Eq. E20nonan prints −416π⁴/3969. All its other single-log coefficients that I compared follow the rule. arXiv's comment on v2 says a factor-of-2 mistake in Eq. (2.41) was fixed there, so the 416 may be left over from v1 (my guess; v1 was not opened). [3] also notes that the κ–ℓ_D relation needs a factor 4 against [1, App. B]; the same relation is used here.
- [5, Sec. on closed-string UV divergences]: Edison et al. match one-loop matrix elements with tree-level string vertices to genus-one integrands, including the ζ(3)² and ζ(7) terms. So the tree-level part of item 4 was already checked from the field-theory side.
- [1, Sec. 5]: the discussion of ∂⁸R⁴, which "would lead to a seven-loop logarithmic ultraviolet divergence in maximal supergravity in" D = 4, is called speculative in its introduction. Pending submission #2033 (jaearl, `string-theory-seven-loop-prediction`) covers that prediction and its critics; it is not repeated here.

## Derived here
**Conversion.** Let the L-loop pole be P(4π)^(−LD/2)ε⁻¹(κ/2)^(2L) stu M₄ᵗʳᵉᵉ K, with D → D − 2ε, K = (s² + t² + u²)ᵖ(s³ + t³ + u³)^q, k = 2p + 3q and (D − 2)L = 6 + 2k. Each loop carries (−s)^(−ε), so the logarithm is −LP log(−s). In the normalisation where the tree amplitude is 64/(stu ℓ_D⁶), and with (κ/2)² = (2π)^(D−3)ℓ_D^(D−2)/2, the frame change gives

c = (4L/(D − 2)) · 64 · 4ᵏ · P · [(2π)^(D−3)/2]^L (4π)^(−LD/2) per σ₂ᵖσ₃^q, where σₙ = (sⁿ + tⁿ + uⁿ)ℓ_D^(2n)/4ⁿ.

**Seven loops.** With L = 7, k = 4, D = 4 and the 2! of [3]'s convention, c₇ = 7P₇/(2¹²π⁷). N = 8 supergravity is taken to be finite in D = 4 below seven loops: computed through five loops, a consensus from symmetry at six (README). Then there is no subdivergence and c₇ does not depend on the scheme.

**Power counting of the other logarithms.** A vertex ∂^(2kᵢ)R⁴ uses up 6 + 2kᵢ powers, so a logarithm at ∂⁸R⁴ in D = 4 needs 2L + Σ(6 + 2kᵢ) = 14. The solutions are: none inserted, L = 7; R⁴, L = 4; ∂⁴R⁴, L = 2; ∂⁶R⁴, L = 1; two R⁴, L = 1. In Einstein frame the genus-h term of a ∂^(2k)R⁴ coupling goes as g₄^(2(h − 3 − k)). R⁴, ∂⁴R⁴ and ∂⁶R⁴ stop at genus 1, 2 and 3, so all their perturbative terms have negative powers, while ∂⁸R⁴ reaches g₄⁰ only at genus 7.

**One-loop cut.** The N = 8 state sum of two four-point amplitudes that are R⁴ times a function is R⁴ times s⁴ times the product of the functions. For a tree 1/(stu) on one side and a contact term f on the other, the s-channel logarithm is −(1/4π)(κ/2)² · 2 · s⁴ · Φ_D(s) · ⟨4f/(s³(1 − c²))⟩, where Φ_D is two-particle phase space, c the angle between the incoming and internal directions, and f is taken at the internal–outgoing angle. Two contact terms give f² without the 2. Then the three channels are added.

**Soft region in D = 4.** The average diverges at c = ±1. There f takes its external value, the same in every channel, so the divergent part is proportional to f · Σ s log(−s). Under a change of units this shifts by s + t + u = 0, so it adds nothing to the coefficient of log g₄. It is the usual infrared factor multiplying the vertex.

## Computed here
| D | inserted | operator | coefficient of log g_D from the cut | string value |
|---|---|---|---|---|
| 6 | 𝓔₍₀,₀₎ | ∂⁴R⁴ | 1 | 1 [2] |
| 8 | 𝓔₍₀,₀₎ | ∂⁶R⁴ | 2π/9 | 2π/9 [2] |
| 4 | 𝓔₍₁,₀₎ | ∂⁶R⁴ | 5/π | 5/π [2] |
| 10 | 𝓔₍₀,₀₎ | ∂⁸R⁴ | 2π²/45 | 2π²/45 [3] |
| 6 | 𝓔₍₁,₀₎ | ∂⁸R⁴ | 5/3 | 5/3 [3] |
| 8 | 𝓔₍₁,₀₎ | ∂¹⁰R⁴ | 116π/405 | (58π/135)·(2/3) [3, App. A] |
| 4 | 𝓔₍₀,₁₎ | ∂⁸R⁴ | 3/(2π) | 3/(2π) [3] |
| 4 | 𝓔₍₀,₀₎² | ∂⁸R⁴ | 1/(4π) | 1/(4π) [3] |

The string values were read before the cut was evaluated, but nothing in the formula was adjusted to them: the normalisation is fixed by κ and ℓ_D. The D = 4, ∂⁶R⁴ row supports the bootstrap value 5/π in [2]; it does not explain where the dimensional-regularisation guess there goes wrong.

**What is new.** The ∂⁴R⁴ and ∂⁶R⁴ rows repeat Basu [4] by a shorter route, and [5] had the tree-level part of the others. I did not find the following in the papers opened: the full-coefficient ∂⁸R⁴ rows from supergravity, with 𝓔₍₀,₁₎ and 𝓔₍₀,₀₎² separated; the soft-region argument; the factor 2 in D = 9; and the formula for c₇ with its isolation at g₄⁰.

```check
from math import pi, gamma, factorial, comb
z3 = 1.2020569031595942
# A. pole -> log g_D. Pole P (4 pi)^(-LD/2)/eps (kappa/2)^(2L) stu M_tree K, with K = (s^2+t^2+u^2)^p (s^3+t^3+u^3)^q, k = 2p+3q, D = 2+(6+2k)/L
def logg(L, k, P):
    D = 2 + (6 + 2*k)/L
    return 2 * 2*L/(D - 2) * P * 64 * 4**k * ((2*pi)**(D - 3)/2)**L / (4*pi)**(L*D/2)   # (kappa/2)^2 = (2 pi)^(D-3) l^(D-2)/2
near(logg(1, 0, 1/2), 4*pi/3, rel=1e-12)             # D = 8: three boxes, 1/6 each
near(logg(2, 2, pi/6), 16*pi**2/15, rel=1e-12)       # D = 7
near(logg(3, 3, 5*z3/3), 5*z3, rel=1e-12)            # D = 6 (stu = (s^3+t^3+u^3)/3): 5 zeta(3), not 30 zeta(3)
near(30*z3/logg(3, 3, 5*z3/3), 6, rel=1e-12)         # the printed 15 zeta(3) log y = 30 zeta(3) log g is 6 times too large
near(2*logg(2, 4, -13*pi/(4*9072)), -52*pi**4/567*4/7, rel=1e-12)   # D = 9, two-loop d^8 R^4 pole (2! for E_(2,0)); log L -> 4/(D-2) log g
near(-52*pi**4/567*4/7, -208*pi**4/3969, rel=1e-12)   # not the printed -416 pi^4/3969
near(logg(2, 5, -13/(25920*12)/3), -26*pi**4/3645*4/8, rel=1e-12)     # D = 10, two-loop d^10 R^4 pole
near(2*logg(7, 4, 1.0), 7/(2**12*pi**7), rel=1e-12)  # D = 4, seven loops, per unit pole
# B. one-loop logarithm with one contact vertex sigma2^p sigma3^q, from the s-, t-, u-channel two-particle cuts
def beta(a, b): return gamma(a)*gamma(b)/gamma(a + b)
def ang(m, D):                                       # <c^m/(1-c^2)> over the sphere S^(D-2); in D = 4 without the soft pole
    n = beta(.5, (D - 2)/2)
    if D > 4: return beta((m + 1)/2, (D - 4)/2)/n if m % 2 == 0 else 0.
    return -sum(1/(2*j + 1) for j in range(m//2)) if m % 2 == 0 else 0.
def avg(f, x, D):                                    # f(y) = sum f_j y^j, y = c x + sqrt(1-c^2) sqrt(1-x^2) w, w on S^(D-3)
    w2, w4 = 1/(D - 2), 3/((D - 2)*D); m = lambda c, r: sum((-1)**i*comb(r, i)*ang(c + 2*i, D) for i in range(r + 1))
    z = 1 - x*x
    return f[0]*m(0, 0) + f[2]*(x*x*m(2, 0) + z*w2*m(0, 1)) + f[4]*(x**4*m(4, 0) + 6*x*x*z*w2*m(2, 1) + z*z*w4*m(0, 2))
def Om(D): return 2*pi**((D - 1)/2)/gamma((D - 1)/2)
def pol(p, q):                                       # sigma2^p sigma3^q at s = 1 as a polynomial in y: s2 = (3+y^2)/2, s3 = 3(1-y^2)/4
    r = [1., 0, 0, 0, 0]
    for g in [(1.5, .5)]*p + [(.75, -.75)]*q: r = [g[0]*r[i] + (g[1]*r[i - 2] if i > 1 else 0) for i in range(5)]
    return r
def cut(D, p, q, P, Q, pair=False):                  # coefficient of log g_D in E_(P,Q), per E_(p,q) (or E_(0,0)^2)
    k = 2*p + 3*q; out = []
    for s, t in ((1., -.3), (1.7, -.9)):
        u = -s - t; tot = 0
        for a, b, c in ((s, t, u), (t, u, s), (u, s, t)):
            x = (b - c)/a; n = (D - 4)//2
            ps = a**n/2**(D - 3)*Om(D)/(4*(2*pi)**(D - 2))                            # two-particle phase space
            g = a**4/64 if pair else 2*4*a*a**k*avg(pol(p, q), x, D)/4**k              # supersum s^4; tree 1/(stu) = 4/(s^3(1-c^2))
            tot += -(2*pi)**(D - 3)/2/(4*pi)*ps*g
        s2, s3 = (s*s + t*t + u*u)/16, (s**3 + t**3 + u**3)/64
        out.append(-4/(D - 2)*tot/(s2**P*s3**Q)*factorial(P)*factorial(Q))
    near(out[0], out[1], rel=1e-9)                   # same number at two kinematic points
    return out[0]
near(cut(6, 0, 0, 1, 0), 1, rel=1e-9); near(cut(8, 0, 0, 0, 1), 2*pi/9, rel=1e-9); near(cut(4, 1, 0, 0, 1), 5/pi, rel=1e-9)
near(cut(10, 0, 0, 2, 0), 2*pi**2/45, rel=1e-9); near(cut(6, 1, 0, 2, 0), 5/3, rel=1e-9); near(cut(8, 1, 0, 1, 1), 116*pi/405, rel=1e-9)
near(cut(4, 0, 1, 2, 0), 3/(2*pi), rel=1e-9); near(cut(4, 0, 0, 2, 0, True), 1/(4*pi), rel=1e-9)
# C. D = 4, order d^8 R^4: which insertions and loop numbers can give a logarithm; 2 L + sum (6 + 2 k_i) = 14
ins = {(): 0, ('00',): 6, ('10',): 10, ('01',): 12, ('00', '00'): 12, ('00', '10'): 16}
assert {i: (14 - n)//2 for i, n in ins.items() if n < 14} == {(): 7, ('00',): 4, ('10',): 2, ('01',): 1, ('00', '00'): 1}
# power of g_4 of the genus-h term of E with 2k derivatives: 2(h - 3 - k); only genus 7 is g^0 at k = 4
assert [h for h in range(12) if 2*(h - 3 - 4) == 0] == [7]
for k, hmax in ((0, 1), (2, 2), (3, 3)): assert max(2*(h - 3 - k) for h in range(hmax + 1)) < 0
```

## What it assumes
- The frame-change argument of [1] holds at ∂⁸R⁴. It is tested there at two loops in D = 9 (pole from Bern et al. 1998 as quoted in [3]), at one loop in D = 4, 6 and 10, and not at seven loops. In D = 4 the supergravity amplitude is infrared divergent; P₇ means the ultraviolet pole only.
- Contact vertices enter the cut by their on-shell values. Cuts with higher-point vertices and the two-loop (𝓔₍₁,₀₎) and four-loop (𝓔₍₀,₀₎) members in D = 4 were not computed.
- R⁴, ∂⁴R⁴ and ∂⁶R⁴ have no perturbative terms beyond genus 1, 2 and 3 [1, 2].
- The supergravity poles at two and three loops are those in `three-and-four-loop-poles`.

## What it leaves open
- P₇, and so the problem itself. No differential equation or automorphic form that would fix c₇ was found in the sources opened. Weak coupling is used only to label the term; [1] argues that the supergravity limit itself (g₄ → ∞) is swamped by instantons.
- The five-loop pole at D = 24/5 has no such test, because no torus gives that dimension. At order ∂⁸R⁴ the rule D = 2 + 14/L gives a whole number for 4 ≤ D ≤ 10 only at L = 2 (D = 9) and L = 7 (D = 4).
- The two-loop coefficient η in [3] and the four-loop 𝓔₍₀,₀₎ logarithm in D = 4.

## Sources
1. M. B. Green, J. G. Russo & P. Vanhove 2010, "String theory dualities and supergravity divergences", arXiv:1002.3805. **Opened** (TeX; Secs. 1–6 and appendices, without checking the Eisenstein-series expansions).
2. B. Pioline 2015, "D⁶R⁴ amplitudes in various dimensions", arXiv:1502.03377. **Opened in part** (TeX; Secs. 1 and 2 passages on logarithms and dimensional regularisation).
3. B. Pioline 2018, "String theory integrands and supergravity divergences", arXiv:1810.11343. **Opened in part** (TeX; abstract, introduction, the one-loop and D = 10, 9, 5, 4 parts of the divergence section, discussion, end of App. A).
4. A. Basu 2016, "Non-analytic terms from nested divergences in maximal supergravity", arXiv:1604.02667. **Opened in part** (TeX; abstract, results, discussion, appendices).
5. A. Edison, M. Guillen, H. Johansson, O. Schlotterer & F. Teng 2021, "One-loop matrix elements of effective superstring interactions: α′-expanding loop integrands", arXiv:2107.08009. **Opened in part** (TeX; abstract and the closed-string four-point part of the section on UV divergences).
6. Z. Bern et al. 1998, arXiv:hep-th/9802162 (D = 9 and D = 10 two-loop poles). Not opened; through [3, Eqs. div29, div210].
7. `problems/n8-finiteness/partial/three-and-four-loop-poles.md` (this account), for the two- and three-loop poles.
