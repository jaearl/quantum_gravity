# quadratic-gravity-fakeon: the one-loop diagrams with a heavy line, expanded below m_χ

- framework: quadratic-gravity-fakeon, revision 1
- constraint cells: `newton-quantum-correction`, `one-loop-gravity`; requirement: 4
- author: codinhood, 6 December 2026 (task 3445; follows `development/newton-correction.md`, Step 2)

## Result

For the scattering of two heavy scalars of masses M₁, M₂ at momentum transfer q² = −**q**², **q**² ≪ m_χ², m_φ², at one loop:

1. **No diagram with a graviton loop has both a heavy line and a cut through massless lines only.** A heavy line outside the loop would need a vertex with one χ or φ and gravitons only, and there is none (`newton-correction.md`, Step 1). So the graviton-loop term, the 41/(10π), has **no mixed correction at one loop**: not order **q**²/m², zero.
2. **The only mixed diagrams with a massless cut are loops of massless matter with χ or φ on one or both legs.** Their sum with the general-relativity diagram is exact: each spin sector of the matter loop is multiplied by

$$ \Big(1+\frac{\mathbf{q}^2}{m_s^2}\Big)^{-2}=1-\frac{2\mathbf{q}^2}{m_s^2}+\frac{3\mathbf{q}^4}{m_s^4}-\dots,\qquad m_2=m_\chi,\; m_0=m_\phi . $$

The leading suppressed coefficient is −2**q**²/m_s², from the two diagrams with one heavy leg. In position space the matter loops' 1/r³ term is multiplied by 1 + 12/(m_s r)².
3. **Every loop that contains a heavy line beside massless ones has no non-analytic term in q² at any order in 1/m²**: after the heavy propagator is expanded, no denominator contains q. These diagrams give terms falling as e^{−mr} and delta functions.

So the coefficient of the graviton-loop term is general relativity's, with corrections only through the massless-matter loops, of relative size 12/(m r)² × (their share).

**Recommendation: `newton-quantum-correction` consistent → partial.** A coordinator's call: items 1 and 2 are carried out; item 3 is carried out for denominators, with numerators not written.

## Conventions

- Signature (+ − − −); static limit q⁰ = 0. θ_μν = η_μν − q_μq_ν/q². Spin projectors on symmetric tensors: P² = ½(θ_μρθ_νσ + θ_μσθ_νρ) − ⅓θ_μνθ_ρσ, P⁰ = ⅓θ_μνθ_ρσ.
- Fields as in [1, Eq. 1.2]: graviton h, purely-virtual χ_μν, scalar φ; matter couples to g + 2χ and to φ through e^{κφ}.
- Overall normalisations of the amplitude are general relativity's and are not tracked; every statement is a ratio to the general-relativity diagram.

## Calculation

**Step 1: the vertices** (from `newton-correction.md`, Step 1). Gravitons alone: Einstein–Hilbert. One heavy field: only with matter (matter–matter–χ, matter–matter–φ, and seagulls). Two or more heavy fields: hχχ, hφφ, and higher. No hhχ, no hhφ.

**Step 2: the propagator between conserved sources.** In these variables the three fields are separate, and between transverse tensors

$$ G=\Big(\frac{1}{q^2}-\frac{1}{q^2-m_\chi^2}\Big)P^2-\frac12\Big(\frac{1}{q^2}-\frac{1}{q^2-m_\phi^2}\Big)P^0 , $$

up to an overall constant: the graviton's P² − ½P⁰, the massive spin-2 field's P² with the opposite sign, and the scalar's P⁰. This is the standard decomposition for this action (Stelle's; taken as known, not from an opened source; it agrees with the static potential of `scorecard/inverse-square-short-range.md`). P² and P⁰ are orthogonal projectors (check block), and for static sources T₁P²T₂ = ⅔M₁M₂, T₁P⁰T₂ = ⅓M₁M₂.

**Step 3: the list.** One-loop diagrams with at least one χ or φ line:

| # | Diagram | Loop lines | First threshold in q² |
|---|---|---|---|
| a | massless-matter loop, legs (h, χ), (χ, h), (χ, χ) | matter, matter | 0 |
| b | the same with φ: (h, φ), (φ, h), (φ, φ) | matter, matter | 0 |
| c | the same, legs (χ, φ), (φ, χ) | matter, matter | 0, but zero (Step 4) |
| d | box and crossed box, one h and one χ (or φ) exchanged | h, χ, M₁, M₂ | m² |
| e | triangles: seagull hχ on one mass, both lines to the other | h, χ, M | m² |
| f | double seagull | h, χ | m² |
| g | vertex type: h and χ from one mass join at hχχ into a χ leg | h, χ (, M) | m² |
| h | self-energy of a χ leg by an hχ loop; of a φ leg by hφ | h, χ | m² |
| i | any of d to h with two heavy lines in the loop | χ, χ … | 4m² |

A graviton loop with a heavy leg is absent (Step 1): rows a to c need matter in the loop. Heavy matter loops are not "mixed" in the task's sense and decouple as usual.

**Step 4: rows a to c, exactly.** The matter loop is one tensor Π(q), transverse, so Π = A(q²)P² + B(q²)P⁰ with A, B ∝ q⁴ ln(−q²) for massless matter (B = 0 for conformal matter). Summing the leg choices is inserting Π between two full propagators: T₁GΠGT₂. By Step 2,

$$ T_1G\Pi G\,T_2=\frac{A}{q^4}\,\frac{T_1P^2T_2}{(1-q^2/m_\chi^2)^2}+\frac{B}{4q^4}\,\frac{T_1P^0T_2}{(1-q^2/m_\phi^2)^2}. $$

With m → ∞ this is general relativity's matter-loop term. The cross terms (row c) vanish because P²P⁰ = 0. Diagram by diagram, in the spin-2 sector with z = **q**²/m_χ²: legs (h, h) give 1; (h, χ) + (χ, h) give −2z/(1 + z); (χ, χ) gives z²/(1 + z)². In the language of regions, the heavy leg's propagator −1/(q² − m²) is 1/m² + q²/m⁴ + …: the leg shrinks to a point and each shrink costs q²/m². **Derived.** The Fourier transform of ln(**q**²)(1 − 2**q**²/m²) is −(1/2πr³)(1 + 12/(mr)²), the factor found in `newton-correction.md` from a published potential.

**Step 5: rows d to h.** Route the loop momentum k along the graviton; the heavy line carries q − k (or q). Expand its propagator for k², q² ≪ m²:

$$ \frac{-1}{(q-k)^2-m^2}=\frac{1}{m^2}\sum_{n\ge 0}\Big(\frac{(q-k)^2}{m^2}\Big)^n . $$

The remaining denominators are: (d) k², (p₁ − k)² − M₁², (p₂ + k)² − M₂²; (e) k², (p₂ + k)² − M₂²; (f) k²; (g) k², and (p₁ − k)² − M₁² in the triangle version, times the external leg 1/(q² − m²), itself a power series; (h) k². None contains q. The numerators are polynomials in k and q. So each term is a polynomial in q times an integral that depends on p₁, p₂ and the masses only: **no ln(−q²), no √(−q²), at any order in 1/m²**; (f) and (h) are scaleless and vanish in dimensional regularisation. The hard region k² ~ m² is analytic in q² by construction. Row i is analytic below 4m². **Carried out for the denominators; the numerators were not written out**, and none is needed for the conclusion.

**Step 6: a check in the static limit.** The iteration of one graviton and one χ exchange is, in position space, the product of 1/r and e^{−mr}/r. Its transform, (4π/q) arctan(q/m) = (4π/m)(1 − q²/3m² + …), is a power series in q²: short-range, as Step 5 says. For two gravitons the same transform is 2π²/q, non-analytic. The scalar bubble with one massless and one heavy line is ∫₀¹ ln[1 + (1 − x)z] dx = −Σ(−z)ⁿ/(n(n + 1)), a power series, where the massless bubble is ln(**q**²).

```check
from math import atan, log, pi, sin, exp
# projectors at a static q, signature (+,-,-,-)
eta = [[0]*4 for _ in range(4)]
for i, s in enumerate((1, -1, -1, -1)): eta[i][i] = s
q = [0.0, 0.3, -0.5, 0.2]                       # contravariant; lower with eta
ql = [sum(eta[i][j]*q[j] for j in range(4)) for i in range(4)]
q2 = sum(q[i]*ql[i] for i in range(4))
th = [[eta[i][j] - ql[i]*ql[j]/q2 for j in range(4)] for i in range(4)]        # theta_{mu nu}
R = range(4)
P0 = lambda a, b, c, d: th[a][b]*th[c][d]/3
P2 = lambda a, b, c, d: (th[a][c]*th[b][d] + th[a][d]*th[b][c])/2 - P0(a, b, c, d)
def mul(X, Y):                                   # (X.Y)_{ab,ef} = X_{ab,cd} eta^{cc'} eta^{dd'} Y_{c'd',ef}
    return lambda a, b, e, f: sum(X(a, b, c, d)*eta[c][c]*eta[d][d]*Y(c, d, e, f) for c in R for d in R)
for (a, b, e, f) in ((0, 0, 0, 0), (1, 2, 1, 2), (1, 1, 3, 3), (0, 2, 0, 2)):
    assert abs(mul(P2, P2)(a, b, e, f) - P2(a, b, e, f)) < 1e-12
    assert abs(mul(P0, P0)(a, b, e, f) - P0(a, b, e, f)) < 1e-12
    assert abs(mul(P2, P0)(a, b, e, f)) < 1e-12
assert abs(P2(0, 0, 0, 0) - 2/3) < 1e-12 and abs(P0(0, 0, 0, 0) - 1/3) < 1e-12   # static sources
# Step 4: G^2 q^4 in one sector, leg by leg, z = |q|^2/m^2 (q^2 = -|q|^2)
z = 0.01
hh, hx, xx = 1.0, -2*z/(1 + z), z*z/(1 + z)**2
assert abs(hh + hx + xx - (1 + z)**-2) < 1e-15 and abs((1 + z)**-2 - (1 - 2*z + 3*z*z)) < 5*z**3
# Fourier: ln(q^2) -> -1/(2 pi r^3); q^2 ln(q^2) -> -laplacian of that = +6/(2 pi r^5)
r, h = 1.7, 1e-3
f = lambda x: x**-3
lap = (f(r + h) - 2*f(r) + f(r - h))/h**2 + (2/r)*(f(r + h) - f(r - h))/(2*h)
assert abs(lap - 6*r**-5) < 1e-5
m = 9.0
assert abs((1 + 2*6/(m*m*r*r)) - (1 + 12/(m*r)**2)) < 1e-15
# Step 6: transform of e^{-mr}/r^2 is (4 pi/q) atan(q/m); radial integral (1/q) int sin(qr) e^{-mr}/r dr
def rad(qq, mm, N=200000, L=40.0):
    hh_ = L/N
    return sum(sin(qq*(i + .5)*hh_)*exp(-mm*(i + .5)*hh_)/((i + .5)*hh_) for i in range(N))*hh_
for qq in (0.2, 0.7):
    assert abs(rad(qq, 1.0) - atan(qq)) < 1e-6
    assert abs(atan(qq)/qq - (1 - qq**2/3 + qq**4/5)) < qq**6
# bubble with one massless and one heavy line
def bub(zz, N=20000): return sum(log(1 + (1 - (i + .5)/N)*zz) for i in range(N))/N
for zz in (0.3, -0.3):
    assert abs(bub(zz) + sum((-zz)**n/(n*(n + 1)) for n in range(1, 60))) < 1e-8
```

## What it changes

- **`development/newton-correction.md`**: Result 5's "corrections of order 10/(mr)²" is sharpened: the factor 1 + 12/(mr)² multiplies the massless-matter loops only; the graviton-loop coefficient has no correction at one loop. Step 2's "argued" becomes Steps 3 to 5 here.
- **`scorecard/newton-quantum-correction.md`**: the route "To partial" asked for the logarithm's coefficient "up to terms of order q²/m_χ²" (as the cell read before this file). Recommended: partial. What it rests on: the vertex list of [1, Eqs. 1.2, 1.3], the propagator decomposition (standard, not opened), and general relativity's own amplitude (the constraint file's sources).
- **`scorecard/one-loop-gravity.md`**: stays partial.
- No kill condition fires.

## What was tried and not done

- The numerators of rows d to h were not written; Step 5 needs only that they are polynomial.
- A(q²) and B(q²) for the Standard Model's massless fields were not evaluated; the result is a ratio.
- The propagator decomposition of Step 2 is quoted as standard; Stelle's papers were not opened.
- No published two-mass amplitude in this theory was found (searched for none beyond [2] of `newton-correction.md`).
- The purely-virtual rule is not used: everything is at spacelike q² (`newton-correction.md`, Step 3).
- Two loops: not treated; there a χ line can sit beside a massless cut.
- sympy is not installed here; the check block is plain Python and numerical. The project checker was not run.

## Review note (coordinator, 6 December 2026)

The recommendation is taken: `newton-quantum-correction` moves to **partial**, the special case being one loop. Rows a to c are exact. For rows d to h, the conclusion (no non-analytic term) needs only the denominators, which are written, and the numerators' being polynomial, which follows from the locality of the action's vertices (Step 1). So writing the numerators would not change it. I re-derived the factor 1 + 12/(mr)² from the Fourier transform: −∇² of −1/(2πr³) is −6/(2πr⁵), times −2/m². Two loops and the propagator decomposition from an opened source remain for reproduces.

## Sources

1. Anselmi 2018, "Fakeons, microcausality and the classical limit of quantum gravity", arXiv:1809.05037. **Opened** in part: Eqs. 1.1 to 1.3 (reading note `sources/notes/1809.05037.md`).
2. `proposals/quadratic-gravity-fakeon/development/newton-correction.md`, `scorecard/newton-quantum-correction.md`, `constraints/newton-quantum-correction.md`. Disclosure: I wrote the first two.
