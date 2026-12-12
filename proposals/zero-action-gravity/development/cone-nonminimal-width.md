# zero-action-gravity: the cone does not fix the energy width of a non-minimally coupled scalar; the Higgs option's value is 1.92, 3.22 or 8.4 by prescription

- framework: zero-action-gravity, revision 6
- requirement: 7; constraint cell: `bh-entropy`; note: `horizon-states-induced`
- author: jaearl, 6 December 2026; revision 2 after review 1773 (codinhood): point 6 names the prescription compared
- follows: `development/edge-sector-long-paper.md` (submission 927), point 7

## Result

**Outcome of the task: the two constructions answer different questions, and neither gives a width for ξ ≠ 0.**

1. **The published cone heat kernel stops at first order in the deficit.** With α = β/2π, the surface coefficient is a₁^Σ(ξ) = (π/3)(1/α − α)A − 4πξ(1 − α)A + O((1 − α)²), and the last term is "ill-defined (something like δ²(0))" though "it does not affect the entropy calculation" [1, Eqs. 71, 144]; the original says these terms "turn to be dependent on the regularization prescription" [2, Appendix A, after Eq. A.4, and the footnote before Eq. 4.5]. With the proper-time cut and u = A/(48πℓ²):

   ln Z_Σ(α) = u[½(1/α − α) − 6ξ(1 − α) + c₂(1 − α)² + …], c₂ not given.

2. **The entropy needs first order, the width needs second.** S = (1 − α∂_α) ln Z at α = 1 gives (1 − 6ξ)u [1, Eq. 145], whatever c₂. The variance of the energy is T_H² ∂_α² ln Z = T_H² u(1 + 2c₂): it is exactly the term the sources call ill-defined. So my "linear in β" reading in 927 (c₂ = 0, ratio 1.92) is one choice, not the cone's answer.
3. **Frolov and Fursaev's width is an assumption, and they say so.** Their soft-mode factor is introduced "by assuming that the function Z_Q(β) has the temperature asymptotic similar to that of Z_R(β)" [3, before Eq. 7.25], which fixes Z_Q = exp[−½(β/β_H − β_H/β)Q̄] [3, Eq. 7.27]. In the notation above that is c₂ = −3ξ: the whole surface term becomes (1 − 6ξ) times the minimal one. Entropy and first-order term agree with the cone; the second-order term is theirs.
4. **A third prescription, computed here (mine).** Take the sharp cone, the delta term of the curvature as a potential 2πξ(1 − α)∫_Σφ² [2, Eq. 4.4], and the proper-time cut throughout. To second order in 1 − α:

   ln Z_Σ = u[½(1/α − α) − 6ξ(1/α − 1) + 6 ln 2 · ξ²(1 − α)²].

   The 1/α in the second term is the heat kernel at the tip of a cone, 1/(4παs); the third is the connected second moment of ∫_Σφ². Then c₂ = −6ξ + 6 ln 2 · ξ² and

   variance = T_H² u (1 − 12ξ + 8.32 ξ²) per real component.

   This is negative for 0.089 < ξ < 1.35, which includes the conformal value 1/6 (−0.77). So on the sharp cone Z(β) is not Tr e^(−βH) for those couplings: consistent with Solodukhin's remark that the delta potential "is not motivated from the point of view of the original Lorentzian theory" [1, after Eq. 145].
5. **Numbers for the framework**, variance over T_H² A/4G:

| Prescription for the second-order term | hidden scalars | Higgs option (ξ = −2.15, four components) |
|---|---|---|
| dropped (c₂ = 0), as in 927 | 2.52 | 76/39.6 = 1.92 |
| Frolov and Fursaev's assumption (c₂ = −3ξ) | 2.52 | 127.6/39.6 = 3.22 |
| sharp cone with the proper-time cut (point 4) | 2.52 | 333.0/39.6 = 8.41 |

The hidden-scalar content has ξ = 0 and is untouched: **2.52 stands**. For the Higgs option the framework has no value until a rule fixes the second-order term; rules 1 to 3 of the framework fix the cutoff, not the treatment of the tip.
6. **In Frolov and Fursaev's own model** (ξ > 0) the cone and the quotient agree on the count; whether they agree on the width depends on the prescription. The published expansion, linear in the deficit, cannot decide it: c₂ is not given. Dropping the term (c₂ = 0) differs from the quotient by 6ξ, at every ξ ≠ 0. The sharp cone of point 4 differs from it by 6ξ(2 ln 2 · ξ − 1), which vanishes at ξ = 0 and also at ξ = 1/(2 ln 2) = 0.721 (the reviewer's observation). There both give −3.33 per component: negative, so not a thermal variance, and the coincidence does not show that the two describe the same states. So their σ² = 1/(32πG) (or 1/(8πG), see 925) is a consequence of the assumption in point 3, not something the cone supplies. The task asked whether the difference comes from E against H [3, Eq. 3.11]: it does not. Both constructions use E as the variable conjugate to β; the difference is the form assumed for Z_Q.

## Calculation

**Normalisation.** ln Z = ½∫_{ℓ²}^∞ (ds/s) Tr K, and in four dimensions the a₁ term gives a₁/(32π²ℓ²) [1, Eq. 68]. A/(32π²ℓ²) = (3/2π)u, so (π/3)(1/α − α) becomes ½(1/α − α)u and 4πξ(1 − α) becomes 6ξ(1 − α)u.

**First order in the potential, all orders in the deficit.** ln Z ⊃ −2πξ(1 − α)A⟨φ²⟩_tip. On a cone only the mode with no angular dependence reaches the tip, and its heat kernel there is 1/(4παs); times the surface's 1/(4πs), integrated from ℓ², ⟨φ²⟩_tip = 1/(16π²ℓ²α). The term is −6ξu(1 − α)/α.

**Second order.** ln⟨e^(−aX)⟩ = −a⟨X⟩ + ½a²⟨X²⟩_c with a = 2πξ(1 − α), X = ∫_Σφ². For a real field ⟨X²⟩_c = 2A∫d²y G(y)², G(y) = ∫_{ℓ²}^∞ ds e^(−y²/4s)/(4πs)². The y integral gives 4πss′/(s + s′), and ∫∫ ds ds′/(ss′(s + s′)) over [ℓ², ∞)² is 2 ln 2/ℓ². So ⟨X²⟩_c = ln 2 · A/(16π³ℓ²), and the term is ξ²(1 − α)² ln 2 · A/(8πℓ²) = 6 ln 2 · ξ²(1 − α)² u. Its own dependence on α enters at third order.

**Entropy check.** (1 − α∂_α) of ½(1/α − α) is 1, of −6ξ(1/α − 1) is −6ξ, of (1 − α)² is 0, at α = 1.

**Higgs option.** Per component 1 + 25.8 + 38.45 = 65.25; four components 261.0; with the 72 bulk units of fermions and vectors, 333.0.

```check
from math import log, pi, sqrt
def d2(f, a, h=1e-3): return (f(a + h) - 2 * f(a) + f(a - h)) / h**2
def S(f, a, h=1e-5): return f(a) - a * (f(a + h) - f(a - h)) / (2 * h)
l2, A = 1.0, 1.0; u = A / (48 * pi * l2)
assert abs(A / (32 * pi**2 * l2) / u - 3 / (2 * pi)) < 1e-12
assert abs((pi / 3) * 3 / (2 * pi) - 0.5) < 1e-12 and abs(4 * pi * 3 / (2 * pi) - 6) < 1e-12
phi2 = 1 / (16 * pi**2 * l2); assert abs(2 * pi * A * phi2 / u - 6) < 1e-12
n = 200000; I = sum(log(1 + 1 / ((k + 0.5) / n)) for k in range(n)) / n      # int_1^inf ln(1+a)/a^2 da, a = 1/t
assert abs(I - 2 * log(2)) < 1e-4
X2 = 2 * A * (4 * pi / (4 * pi)**4) * 2 * log(2) / l2
assert abs(X2 - log(2) * A / (16 * pi**3 * l2)) < 1e-15
assert abs(0.5 * (2 * pi)**2 * X2 / u - 6 * log(2)) < 1e-9
def lnZ(xi, c2=None):
    if c2 is None: return lambda a: 0.5 * (1 / a - a) - 6 * xi * (1 / a - 1) + 6 * log(2) * xi**2 * (1 - a)**2
    return lambda a: 0.5 * (1 / a - a) - 6 * xi * (1 - a) + c2 * (1 - a)**2
for xi in (0.0, 1 / 6, -2.15, 0.7):
    for f in (lnZ(xi), lnZ(xi, 0.0), lnZ(xi, -3 * xi)):
        assert abs(S(f, 1.0) - (1 - 6 * xi)) < 1e-6
    assert abs(d2(lnZ(xi), 1.0) - (1 - 12 * xi + 12 * log(2) * xi**2)) < 1e-4
    assert abs(d2(lnZ(xi, -3 * xi), 1.0) - (1 - 6 * xi)) < 1e-4 and abs(d2(lnZ(xi, 0.0), 1.0) - 1) < 1e-4
    ff = lambda a, xi=xi: (1 - 6 * xi) * 0.5 * (1 / a - a)
    assert abs(d2(ff, 1.0) - d2(lnZ(xi, -3 * xi), 1.0)) < 1e-4
k = 12 * log(2); assert abs(k - 8.32) < 0.005
r1, r2 = (12 - sqrt(144 - 4 * k)) / (2 * k), (12 + sqrt(144 - 4 * k)) / (2 * k)
assert abs(r1 - 0.089) < 0.001 and abs(r2 - 1.35) < 0.01 and abs(1 - 2 + k / 36 + 0.77) < 0.005
per = 1 + 12 * 2.15 + k * 2.15**2; assert abs(per - 65.25) < 0.01 and abs(4 * per - 261.0) < 0.05
assert abs((72 + 4 * per) / 39.6 - 8.41) < 0.005 and abs(127.6 / 39.6 - 3.22) < 0.005 and abs(76 / 39.6 - 1.92) < 0.005
assert abs(146 / 58 - 2.52) < 0.005 and 72 + 4 == 76 and abs(4 + 51.6 + 72 - 127.6) < 1e-9
x0 = 1 / (2 * log(2)); sharp = lambda x: 1 - 12 * x + k * x**2          # review 1773: second zero of sharp cone minus quotient
assert abs(x0 - 0.721) < 0.001 and abs(sharp(x0) - (1 - 6 * x0)) < 1e-12 and abs(sharp(x0) + 3.33) < 0.005
for x in (0.1, 1 / 6, 1.0, -2.15): assert abs(sharp(x) - (1 - 6 * x) - 6 * x * (2 * log(2) * x - 1)) < 1e-9 and abs(sharp(x) - (1 - 6 * x)) > 0.1
```

## What was assumed, and not done

- **Assumed:** the conical angle is the variable conjugate to the energy, β = 2πα in units of β_H/2π; a flat cone times a flat surface stands for the neighbourhood of a horizon; the Higgs option's four components are free fields with one ξ.
- **Mine, not from a source:** point 4 (the 1/α at the tip and the ln 2 term) and the table's third row. A smoothed cone would give other numbers; that is the sources' point.
- Equation numbers of [1] were counted from the TeX source and may be off by one or two; the labels are `K expansion` (68), `a-singular` (71), `heat kernel with delta term` (144), `entropy with non-min coupling` (145). Those of [2] are the paper's own labels.
- Not done: a regularised cone (Fursaev and Solodukhin's method, cited in [2]); the Lorentzian fluctuation of the boost energy with the improved stress tensor, which would give a definite answer and is the natural next calculation.

## What it changes

- `edge-sector-long-paper.md` (927), point 7 and the Higgs column: two values become "not fixed; 1.92, 3.22 and 8.41 are prescriptions".
- `horizon-energy-width.md` (925), point 2: "the physical states have Var = T_H² S^BH" rests on [3]'s assumption before its Eq. 7.25; say so.
- `horizon-states-induced`: nothing for the hidden-scalar content. For the Higgs option, one more quantity the note's state space would have to define.
- Requirement row 7 stays "not met". No kill condition is touched.

## Sources

1. Solodukhin 2011, "Entanglement entropy of black holes", arXiv:1104.3712, the subsection "The heat kernel expansion on a space with a conical singularity" and the section "The puzzle of non-minimal coupling". **Opened** (TeX source, those parts).
2. Solodukhin 1995, "One-loop renormalization of black hole entropy due to non-minimally coupled matter", arXiv:hep-th/9504022, Eqs. 4.4 to 4.8 with the footnote, and the Appendix. **Opened** (TeX source, those parts).
3. Frolov & Fursaev 1997, arXiv:hep-th/9703178, Eq. 3.11, Eqs. 7.23 to 7.28 with the text between. **Opened** (TeX source).
4. In this repository: submissions 925 and 927 (my own, pending). Disclosure: I proposed this task and wrote both; framework files were committed under this account in other sessions.
