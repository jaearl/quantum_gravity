# zero-action-gravity: no rule selects a continuation of the metric's kernel; the zero of D₂ is independent of it only under conditions not yet shown

- framework: zero-action-gravity, revision 6
- requirement: 2; kill conditions 1 and 2; prediction 1
- author: jaearl, 6 December 2026; revision 3, 12 December, after reviews 1943 and 2073: Result 4 conditional

## Result

1. **The published coefficient covers three of the four continuations of submission 883, and is unbounded in both directions.** Gonçalves, de Paula Netto & Shapiro [1] compute the one-loop divergences of Einstein gravity for the general parametrisation g′ = g + κ(γ₁φ_αβ + γ₂φ g_αβ) + κ²(γ₃φ_αρφ^ρ_β + γ₄φ_ρωφ^ρω g_αβ + γ₅φφ_αβ + γ₆φ² g_αβ) [1, Eq. 8, conformal factor set aside]. The Weyl-squared coefficient is

$$g_1 = \frac{7}{20} + x_2^2 + \frac{2c^2}{b_1\gamma_1^2},\qquad x_2 = -\frac{2\gamma_3}{\gamma_1^2},\quad c = \frac{\gamma_3}{4}+\frac{\gamma_5}{2},\quad b_1 = -\frac{(\gamma_1+4\gamma_2)^2}{16}$$

in four dimensions [1, Eqs. 83, 15, 27]. A minimal scalar has 1/120 in the same normalisation, so 120 g₁ is the 120 k_met(0) of submission 883.

| Case | 120 g₁ | Row of submission 883 |
|---|---|---|
| linear, γ₁ = 1 [1, Eqs. 85 to 87: the 't Hooft–Veltman value] | 42 | linear (42): agrees |
| exponential, γ₃ = ½ [1, Eq. 83] | 102 | none. The row called "exponential" (162) is x₂ = −1 with c = 0: it leaves out the mixing of the trace with the traceless part, worth −60 |
| x₂ = −2, c = 0 (γ₃ = 1, γ₅ = −½) | 522 | "Lichnerowicz" (522): agrees |
| γ₅ = 1, others as linear | −918 | none |
| unimodular gravity in the Weyl-invariant formulation, gauge parameter α [2, Eq. 3.39] | 78 + 10/α² | none |
| 162 with the vector operator −∇² − R/4 | – | third row (222): no published counterpart found |

The x₂² term is not negative and the c² term is not positive (b₁ < 0), and both are free: **120 g₁ can be any real number.** Submission 883's growth "in every continuation tried" is true of its four and false of the family.
2. **The same formula gives the framework's known values of g.** The Einstein-term coefficient [1, Eq. 84] gives −23/3 for the linear parametrisation and −11/3 for the exponential one against a scalar's 1/6: g = 46 and g = 22, the two historical entries of the number register.
3. **The framework's rules do not select a case.** Rule 2 and attack 5 fix the integral over unimodular metrics and its measure. That fixes g(0) = 16, because a maximally symmetric background solves the tracefree equations (attack 5, section 2). It does not fix the second-order term γ₃ of the parametrisation, and for the Weyl-squared term there is no background that makes the choice irrelevant: on an Einstein space only the sum g₁ + g₂ = 53/45 with the Euler coefficient is fixed [1, Eqs. 83, 95], and the flat-space two-point function does not see the Euler term.
4. **The spread is proportional to the equations of motion at first insertion, and the equations of motion of this framework are not Einstein's; whether that removes it is conditional.** [1, Eq. 4] writes the whole gauge and parametrisation ambiguity as ∫(b₁R_μν + b₂R g_μν + …)ε^μν, with ε^μν the first variation of the action whose loop is being computed. Submission 883 computed the metric's loop with Einstein's kinetic operator, so its ambiguity is proportional to the Einstein tensor and shifts the kernel by a constant times q. The framework's graviton is the induced one: at leading order in 1/N its quadratic action in the tensor sector is κ q D₂(q), and ε^μν is κ D₂(□) times the linearised Einstein tensor. With that operator in the loop, the ambiguity in the tensor two-point function is

$$\delta\big[M(q) - g(q)\big] = a(q)\,q\,(N_1-g)\,D_2(q) + O(D_2^2),$$

with a(q) depending on gauge and parametrisation (Step 2). What is needed is D₂(q)a(q) → 0 as q → q₀. A finite a(q) suffices but is not necessary (a ∝ log|D₂| diverges, yet the product vanishes). A compensating pole, a ∝ 1/D₂, gives a finite non-zero product and is not excluded: the loop a(q) closes uses the inverse dressed Hessian, which carries 1/D₂. The limit would keep the original zero; it would not show that the redefined kernel has no new zeros. Also unshown: (i) this is the first insertion of Tr ln(1 + (JᵀS″J)⁻¹ S′·F″), not the exact finite redefinition; (ii) a stationary background adds S‴·K unless the displacement K vanishes there; (iii) the proper-time cut and unimodular measure must be invariant under the redefinition. **If** all four hold, the zero is continuation-independent and the factor 2.3 between rows comes from setting D₂ = 1. **Unshown, so the spread stands.**
5. **What this leaves.** The rows of submission 883 and task 3420 remain alternatives (Result 3). The linear row (x₂ = c = 0), with no ambiguous term of this kind, is the reference, not a selection: a zero below 1/ℓ for 70 hidden scalars (q = 0.95), none for 72 or more, or for ξ below −2.25; with the dressing of task 3420, 96 (momentum cut) or 91 (proper-time cut). It has its own uncomputed part, the cubic vertices of the induced action (Step 3).
6. **One ambiguity would survive in any case.** The curvature-free term b₃g_μν ε^μν/ℓ² changes ℓ, moving g(0) and the zero together with Q₀²G fixed; the unimodular integral removes it (point 3).

## Conventions

- As in submission 883: q = Q²ℓ², D₂ = (M(q) − g(q))/(N₁ − g(0)); a minimal scalar contributes 1 to 120 k(0).
- [1, Eq. 82] and [2] both give 53/45 for the on-shell Riemann-squared coefficient of general relativity, which fixes their relative normalisation.
- C² from [2]: R_μναβ² = 2C² − E₄ + R²/3 and R_μν² = C²/2 − E₄/2 + R²/3 [1, Eq. 81].

## Calculation

**Step 1: the published cases.** For γ₁ = 1 and the rest zero, x₂ = c = 0 and g₁ = 7/20. For the exponential g e^h, γ₃ = ½: x₂ = −1, c = 1/8, b₁ = −1/16, so g₁ = 7/20 + 1 − ½ = 17/20. The last term does not depend on the conformal gauge parameter of [1]: with rβ₃ ≠ 0, c and b₁ change by the same factor (check block). Submission 883's bundle traces are c_U = 5 + 4y + 2y² = 3 + 2x₂² with x₂ = −(y + 1): its rows are the points x₂ = 0, −1, −2 of the line c = 0. For [2]: 2 · 119/90 + ½(1/(6α²) − 359/90) = 13/20 + 1/(12α²).

**Step 2: why the ambiguity carries D₂.** For any action S and any change of the quantum field φ → φ(φ′), the one-loop effective action changes by ½ G^{jk}(∂²φ^i/∂φ′^j∂φ′^k) δS/δφ^i: the propagator closed on the second-order term of the map, times the first variation of S. This is the origin of [1, Eq. 4], and the gauge dependence has the same form. Nothing in it uses the form of S. For the induced action expanded about flat space, δS/δg_μν starts at first order in curvature and is κ D₂(□) G^{(1)}_μν in the tensor sector. The closed propagator is a local functional of the background at leading order, a g_μν/ℓ² + a₁R_μν + a₂R g_μν + …. The a₁ term gives Result 4; the a term gives Result 6. The term of second order in the map (the x₂² of [1]) is two insertions of δS/δg and carries D₂(q)². **Derived here**, by the standard argument; not taken from a source for a non-local action. [1]'s argument uses the locality of the divergent part; locality of the closed propagator is assumed here, and is where a 1/D₂ could enter (Result 4).

**Step 3: common to all rows.** The x₂-independent part needs the induced action's cubic and quartic vertices; submission 883 keeps Einstein's (as submission 894, Result 6).

```check
from fractions import Fraction as Fr
from math import exp, log
D = 4
def pars(g1, g2, g3, g4, g5, g6, rb=Fr(0)):
    x1 = -Fr(2) / g1**2 * (g3 + (D - 2) * g4); x2 = -2 * g3 / g1**2
    c = Fr(D - 4, 4 * D) * g1 * (g1 + D * g2) + g3 / D + g5 / 2 + Fr(D - 2, 2) * g1 * rb
    b1 = -Fr(D - 2, 8 * D) * (g1 + D * (g2 + 2 * rb))**2
    b3 = (D - 2) * (Fr(D - 4, 8 * D * D) * (g1 + D * g2)**2 + Fr(1, 2 * D * D) * ((g3 + D * g4) + D * (g5 + D * g6)))
    return x1, x2, c, b1, b3
def G1(*a, rb=Fr(0)):
    x1, x2, c, b1, b3 = pars(*map(Fr, a), rb=rb); return Fr(7, 20) + x2**2 + 2 * c**2 / (b1 * Fr(a[0])**2)
def A1(*a):                                              # [1, Eq. 84] at D = 4, coefficient of R
    x1, x2, c, b1, b3 = pars(*map(Fr, a))
    return b3 / b1 - Fr(5 * D**3 - 3 * D**2 + 12 * D + 48, 12 * D) - Fr((D - 1) * (D + 2), 2 * D) * (D * x1 - 2 * x2)
h = Fr(1, 2)
assert 120 * G1(1, 0, 0, 0, 0, 0) == 42 and 120 * G1(1, 0, h, 0, 0, 0) == 102
assert 120 * G1(1, 0, h, 0, -Fr(1, 4), 0) == 162 and 120 * G1(1, 0, 1, 0, -h, 0) == 522 and 120 * G1(1, 0, 0, 0, 1, 0) == -918
assert all(120 * G1(1, 0, h, 0, 0, 0, rb=r) == 102 for r in (Fr(1, 10), Fr(-1, 3)))
assert A1(1, 0, 0, 0, 0, 0) == Fr(-23, 3) and -6 * A1(1, 0, 0, 0, 0, 0) == 46 and -6 * A1(1, 0, h, 0, 0, 0) == 22
for y in (-1, 0, 1): assert 5 + 4 * y + 2 * y * y == 3 + 2 * (y + 1)**2 and 42 + 120 * (y + 1)**2 in (42, 162, 522)
assert 2 * Fr(119, 90) + h * (-Fr(359, 90)) == Fr(13, 20) and 120 * Fr(13, 20) == 78 and 120 * Fr(1, 12) == 10
assert Fr(7, 20) + Fr(149, 180) == Fr(53, 45)            # g1 + g2, the x2 and c terms cancel in the sum
C = [1.0]
for n in range(1, 160): C.append(C[-1] * n / ((2 * n) * (2 * n + 1)))
def kern(x):                                             # matter Weyl kernels (s, w, v) and the linear row of submission 883
    if x < 40:
        v = sum((-x) ** n * C[n] for n in range(160)); fRic = sum((-1) ** n * x ** (n - 2) * C[n] for n in range(2, 160))
        fO = 0.5 * sum((-1) ** (n + 1) * x ** (n - 1) * C[n] for n in range(1, 160))
    else:
        v = 2 / x + 4 / x**2 + 24 / x**3 + 240 / x**4; fRic = 1 / (6 * x) + (v - 1) / x**2; fO = -(v - 1) / (2 * x)
    b = lambda d, cU, cOm: 0.5 * d * fRic + cU * v / 2 + cOm * fO
    return [fRic / 2, -0.5 * (2 * fRic - fO), fRic + v / 4 - 2 * fO] + [b(9, 3 + 2 * x2 * x2, -12) - 2 * b(4, 0.5, -2) + 0.5 * fRic for x2 in (0, 1, 2)]
H, LO = 0.02, log(1e-3); NG = int((log(1e7) - LO) / H) + 1
K = [kern(exp(LO + i * H)) for i in range(NG)]
L = [[0.0] * NG for _ in range(6)]
for j in range(6):
    L[j][-1] = K[-1][j]
    for i in range(NG - 2, -1, -1): L[j][i] = L[j][i + 1] + 0.5 * H * (K[i][j] + K[i + 1][j])
def at(j, q):
    i = (log(q) - LO) / H; m = int(i); return L[j][m] + (i - m) * (L[j][m + 1] - L[j][m])
assert abs(120 * K[0][3] - 42) < 0.5 and abs(120 * K[0][4] - 162) < 0.5 and abs(120 * K[0][5] - 522) < 0.5
def zero(Ns, xi, row, weight):                           # weight: 0 = x2 term as in 883 (D2 = 1), 2 = carrying D2^2
    N1 = Ns * (1 - 6 * xi)
    for i in range(1, 501):
        q = 0.002 * i; lin = N1 - 16 - 12 * q * (Ns * at(0, q) + 48 * at(1, q) + 12 * at(2, q) + at(3, q)); d = lin / (N1 - 16)
        extra = 12 * q * (at(3 + row, q) - at(3, q))
        if weight == 2:                                  # solve d2 = d - extra d2^2 / (N1 - 16) for the root that tends to d
            e = extra / (N1 - 16); d2 = d if e == 0 else (-1 + (1 + 4 * e * d) ** 0.5) / (2 * e) if 1 + 4 * e * d >= 0 else -1.0
        else: d2 = d - extra / (N1 - 16)
        if d2 <= 0: return q
z = [zero(74, 0, r, 0) for r in (0, 1, 2)]
assert abs(z[0] - 0.946) < 0.004 and abs(z[1] - 0.546) < 0.004 and abs(z[2] - 0.227) < 0.004   # submission 883's zeros
assert zero(74, 0, 1, 2) == z[0] and zero(74, 0, 2, 2) == z[0]                                 # IF D2*a -> 0 (e.g. a regular): original zero kept
d2s = [1e-2, 1e-4, 1e-6]                                                                       # review's counterexample: a = k / D2
assert all(abs(d * (0.7 / d) - 0.7) < 1e-12 for d in d2s)                                      # product stays 0.7, not 0
import math; assert abs(d2s[-1] * math.log(d2s[-1])) < 1e-4                                # a = log|D2| diverges, product -> 0
assert zero(4 + 72, 0, 0, 0) is None and zero(4 + 71, 0, 0, 0) is not None
assert zero(4, -2.25, 0, 0) is None and zero(4, -2.2, 0, 0) is not None
```

## What it changes

- **Submission 883**: two row labels need correcting (the exponential parametrisation of the full metric gives 102), and its direction of the effect holds only for c = 0. The kernel has no on-shell value; the zero has one only under Result 4's conditions.
- **Task 3420** and **prediction 1**: unchanged; Result 4 says what would remove the spread.
- **Kill condition 2**: the dependence at the zero is small only under Result 4's conditions.
- `susy-content-condition` (submission 889), Step 5: unchanged.
- Requirement row 2 stays "partly".

## What was tried and not done

- Ohta, Percacci & Pereira [3] expand about a maximally symmetric background [3, Sec. 3.1], where the Weyl tensor vanishes: not usable.
- arXiv:2105.13886: first order in curvature only.
- Not done: a(q) and whether D₂a → 0 at the zero, whether new zeros appear, and conditions (i) to (iii) of Result 4; the cubic vertices; a unimodular computation in the exponential parametrisation on a general background (none in these four papers).
- [2]'s on-shell Euler coefficient is 119/90, not 53/45 [2, Eq. 3.45]; not looked into, and not in the table.

## Sources

1. Gonçalves, de Paula Netto & Shapiro 2018, "Gauge and parametrization ambiguity in quantum gravity", arXiv:1712.03338, Eqs. 2 to 5, 8, 15, 27, 81 to 85, 95. **Opened** (TeX source, those sections).
2. Álvarez, González-Martín, Herrero-Valea & Martín 2015, "Quantum Corrections to Unimodular Gravity", arXiv:1505.01995, Eqs. 3.39 and 3.45. **Opened** in part.
3. Ohta, Percacci & Pereira 2016, arXiv:1605.00454, abstract and Sec. 3.1. **Opened** in part.
4. In this repository: `proposal.md` (revision 6), `attacks/codinhood-5.md`, `map/numbers.json`; submissions 883, 894 and the file of task 3420 (my own, pending). Disclosure: I proposed this task; it corrects my own submission 883; files of this framework were committed under this account in other sessions.
