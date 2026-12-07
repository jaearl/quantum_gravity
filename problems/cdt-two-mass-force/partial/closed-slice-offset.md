# On a closed spatial slice the binding ratio's slope is not the binding energy: an offset 3Gm²/(2πR), the same for both operators in the repository

- kind: step
- status: speculative
- by: jaearl

## Claim
The binding estimator of `proposals/cdt-newton-binding/` and of the partial `exact-curve-for-the-binding-ratio` reads a binding energy from the slope of ln F(r), F = ⟨G²⟩/⟨G⟩². On a closed spatial slice, a round S³ of radius R, a static Newtonian source needs compensating, and the pair's interaction energy at short distance is then not −Gm²/x but

**V(x) = −Gm²/x + 3Gm²/(2πR) + k Gm² x/R² + …**

with k = 1/3 for the Poisson operator with its constant mode removed (`proposals/cdt-spherical-force/`) and k = 11/6 for the linearised constraint ∇² + 3/R² with an l = 1 compensator (attack `jaearl-1` on that proposal). The constant is the same, 3/(2π), for both (derived; checked below). Unlike in the force estimator of `cdt-spherical-force`, where a constant drops out, it enters the binding ratio directly:

1. **Short distances.** While the pair stays well inside the slice, the constant shifts ln F by −3Gm²r/(2πR) exactly, a term linear in r, of the form the fit reads as binding. At the partial's example (m = 0.7, r = 10, Planck units), where the pair spreads to about 4.6 Planck lengths and the expansion is only rough, it is 0.23 for R = 10 and 0.17 for R = 14, the size of the de Sitter term r²/(4R²) there (0.25 and 0.13).
2. **The bound state.** The ground-state energy rises by V₀ = 3Gm²/(2πR) plus (3k − 1)/(mR²) at next order. In the proposal's range (m = 0.85 to 1.0, R = 10 to 14) a fit would return 13 to 29% too little binding with the Poisson operator and 21 to 60% too little with the general-relativity one (table below).
3. **The mass exponent.** Because the offset scales as m², not m⁵, the apparent exponent of the fitted binding energy at fixed R is 5.5 to 6.1 (Poisson) and 6.0 to 10.3 (general relativity) for exact Newtonian attraction, instead of 5. This pushes the other way from the short-window bias of the earlier partial (which pulls it below 5).
4. **The remedy.** The offset goes as 1/R, not 1/R². The proposal's plan to separate background from signal by varying R (its section "Separating signal from background", item 2, which allows only an R⁻² background) must include a 1/R term. At fixed m, X(R) = G²m⁵/4 − 3Gm²/(2πR) + O(R⁻²): both coefficients are fixed by the same G, so fitting both is a consistency test, and the 1/R term measures G linearly.

## The calculation (derived here)
**Poisson operator.** On the unit S³, f(χ) = (π − χ) cot χ has Δf = 2 away from the pole and f ≈ π/χ near it, so Δf = −4π²δ + 2; its mean over S³ is 1/2. The zero-mean potential of a mass m on a slice of radius R is Φ = −(Gm/πR)[f(χ) − 1/2], and

(f − 1/2)/π = 1/χ − 3/(2π) − χ/3 + χ²/(3π) + …

For two masses each with its uniform compensator, the cross term of the energy ½∫ρΦ is mΦ₁(x₂) (each compensator integrates to zero against a zero-mean potential), which gives V above with k = 1/3.

**Linearised general relativity.** With (∇² + 3/R²)Ψ = 4πGρ there is no zero mode at l = 0, but the four l = 1 harmonics are, so a single mass needs a compensator orthogonal to them; take ρ_c = −2m cos χ/(π²R³). Then Ψ₁ = −(Gm/R)(1 − χ/π) cos 2χ/sin χ (this is the "single" profile in attack jaearl-1). The cross term is mΨ₁(x₂) + ∫ρ_c2Ψ₁. The integral equals (Gm²/2πR) cos(r/R): only the cos χ part of ρ_c2 survives, ∫cos χ (1 − χ/π)(cos 2χ/sin χ) dV = π/4 on the unit sphere, times 2Gm²/(π²R). So

V(r) = −(Gm²/R)[(1 − x/π) cos 2x/sin x − cos x/(2π)], x = r/R,

whose expansion is −Gm²/r + 3Gm²/(2πR) + (11/6)Gm²r/R². Adding a zero mode c cos χ to Ψ₁ changes the two cross terms by +cm cos x and −cm cos x, so V does not depend on it.

**Bound state.** For the relative motion with reduced mass m/2 on the slice, the potential −(Gm²/R) cot χ is the hydrogen atom on S³, whose ground-state energy is exactly −E_b, E_b = G²m⁵/4: with u = sin χ e^(−βχ), β = R/a, a = 2/(Gm³), the cot χ terms cancel. Its linear term (k = 1/3) is cancelled by the slice's curvature in the kinetic term, so a potential with linear coefficient k shifts the ground state by V₀ + (3k − 1)/(mR²) + O(R⁻³). A grid diagonalisation of the full potentials confirms it: the Poisson shift agrees with V₀ − Gm²a²/(πR³) to 0.1% at m = 1, R = 14, and the general-relativity shift approaches V₀ + 4.5/(mR²) as R grows (2% at R = 30).

**Sizes** (Planck units, G = 1; grid diagonalisation of the full potentials; α is d ln(binding)/d ln m at fixed R):

| R | m | a/R | lost binding, Poisson | α, Poisson | lost binding, GR | α, GR |
|---|---|---|---|---|---|---|
| 10 | 0.85 | 0.33 | 29% | 6.06 | 60% | 10.3 |
| 10 | 0.9 | 0.27 | 25% | 5.90 | 49% | 8.5 |
| 10 | 1.0 | 0.20 | 19% | 5.65 | 33% | 6.9 |
| 14 | 0.85 | 0.23 | 21% | 5.76 | 40% | 7.5 |
| 14 | 0.9 | 0.20 | 18% | 5.64 | 32% | 6.8 |
| 14 | 1.0 | 0.14 | 13% | 5.45 | 21% | 6.0 |

At leading order the lost fraction is 6/(πGm³R) for both operators; it reaches 1, so that no binding is seen at all, at m = (6/πGR)^(1/3) = 0.58 for R = 10 and 0.51 for R = 14.

```check
import sympy as sp, numpy as np, math
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
x = sp.symbols('x', positive=True)
lap = lambda f: sp.diff(f, x, 2) + 2 * sp.cos(x) / sp.sin(x) * sp.diff(f, x)
# Poisson operator, constant mode removed
f = (sp.pi - x) * sp.cot(x)
assert sp.simplify(lap(f) - 2) == 0
near(quad(lambda t: (math.pi - t) / math.tan(t) * 4 * math.pi * math.sin(t)**2, 0, math.pi)[0] / (2 * math.pi**2), 0.5, rel=1e-9)
s = sp.series((f - sp.Rational(1, 2)) / sp.pi, x, 0, 3).removeO()
assert sp.simplify(s - (1 / x - 3 / (2 * sp.pi) - x / 3 + x**2 / (3 * sp.pi))) == 0
# linearised GR, (lap + 3) Psi = 4 pi G rho, l = 1 compensator rho_c = -2 m cos/pi^2 (unit sphere, G = m = 1)
P = (1 - x / sp.pi) * sp.cos(2 * x) / sp.sin(x)
assert sp.simplify(lap(-P) + 3 * (-P) + 8 * sp.cos(x) / sp.pi) == 0
I = quad(lambda t: math.cos(t) * (1 - t / math.pi) * math.cos(2 * t) / math.sin(t) * 4 * math.pi * math.sin(t)**2, 0, math.pi, limit=200)[0]
near(I, math.pi / 4, rel=1e-9); near(2 * I / math.pi**2, 1 / (2 * math.pi), rel=1e-9)
near(quad(lambda t: math.cos(t)**2 * 4 * math.pi * math.sin(t)**2, 0, math.pi)[0], math.pi**2 / 2, rel=1e-9)   # int cos d1 cos d2 = (pi^2/2) cos r
s = sp.series(P - sp.cos(x) / (2 * sp.pi), x, 0, 2).removeO()
assert sp.simplify(s - (1 / x - 3 / (2 * sp.pi) - sp.Rational(11, 6) * x)) == 0
# hydrogen on S3: u = sin(chi) exp(-beta chi) solves -(u''+u)/(2 mu R^2) - (g/R) cot(chi) u = -mu g^2/2 u when beta = mu g R
c, b, mu, g, R = sp.symbols('chi beta mu g R', positive=True)
u = sp.sin(c) * sp.exp(-b * c)
assert sp.simplify((-(sp.diff(u, c, 2) + u) / (2 * mu * R**2) - g / R * sp.cot(c) * u + mu * g**2 / 2 * u).subs(b, mu * g * R)) == 0
# grid ground states, reduced mass m/2, G = 1
def ground(V, m, R, N=6000):
    h = math.pi / (N + 1); ch = h * np.arange(1, N + 1); mu = m / 2
    return eigh_tridiagonal(1 / (mu * R * R * h * h) - 1 / (2 * mu * R * R) + V(ch), -np.ones(N - 1) / (2 * mu * R * R * h * h), select='i', select_range=(0, 0))[0][0]
pois = lambda m, R: (lambda ch: -(m * m / (math.pi * R)) * ((math.pi - ch) / np.tan(ch) - 0.5))
gr = lambda m, R: (lambda ch: -(m * m / R) * ((1 - ch / math.pi) * np.cos(2 * ch) / np.sin(ch) - np.cos(ch) / (2 * math.pi)))
cot = lambda m, R: (lambda ch: -(m * m / R) / np.tan(ch))
Eb = lambda m: m**5 / 4
near(ground(cot(1.0, 14.0), 1.0, 14.0), -0.25, rel=1e-4)
V0 = 3 / (2 * math.pi * 14); a = 2.0
near(ground(pois(1.0, 14.0), 1.0, 14.0) + 0.25, V0 - a * a / (math.pi * 14**3), rel=2e-3)
near(ground(gr(1.0, 30.0), 1.0, 30.0) + 0.25, 3 / (2 * math.pi * 30) + 4.5 / 900, rel=0.03)
def row(m, R, V):
    e = ground(V(m, R), m, R); s = 1.01
    return (e + Eb(m)) / Eb(m), math.log(ground(V(m * s, R), m * s, R) / ground(V(m / s, R), m / s, R)) / math.log(s * s)
table = {(10, 0.85): (0.29, 6.06, 0.60, 10.3), (10, 0.9): (0.25, 5.90, 0.49, 8.5), (10, 1.0): (0.19, 5.65, 0.33, 6.9),
         (14, 0.85): (0.21, 5.76, 0.40, 7.5), (14, 0.9): (0.18, 5.64, 0.32, 6.8), (14, 1.0): (0.135, 5.45, 0.21, 6.0)}
for (R, m), (fp, ap, fg, ag) in table.items():
    near(2 / m**3 / R, {(10, 0.85): 0.33, (10, 0.9): 0.27, (10, 1.0): 0.20, (14, 0.85): 0.23, (14, 0.9): 0.20, (14, 1.0): 0.14}[(R, m)], rel=0.03)
    x1, y1 = row(m, R, pois); x2, y2 = row(m, R, gr)
    near(x1, fp, rel=0.03); near(y1, ap, rel=0.005); near(x2, fg, rel=0.03); near(y2, ag, rel=0.01)
# leading-order lost fraction and where it reaches 1
near((6 / (math.pi * 10))**(1 / 3), 0.58, rel=0.01); near((6 / (math.pi * 14))**(1 / 3), 0.515, rel=0.01)
# short distances: the shift of ln F at m = 0.7, r = 10, and the de Sitter term
near(3 * 0.49 * 10 / (2 * math.pi * 10), 0.23, rel=0.02); near(3 * 0.49 * 10 / (2 * math.pi * 14), 0.17, rel=0.02)
near(100 / 400, 0.25, rel=1e-9); near(100 / (4 * 196), 0.13, rel=0.02)
near(math.sqrt(3 * 10 / (2 * 0.7)), 4.6, rel=0.01)                            # rms pair separation at mid-time, 3r/(2m)
```

## What it assumes
- A static, instantaneous Newtonian interaction on one round S³ slice of fixed radius R, with the particles near the slice where the proposal puts them. The CDT slices are not round (attack jaearl-1 on `cdt-spherical-force`, its section 2), and R varies along the blob.
- The two compensation prescriptions above. That both give 3/(2π) is shown for these two only; a CDT ensemble need not realise either.
- Non-relativistic relative motion with reduced mass m/2, treated as one particle on the slice. On a curved slice the two-body problem does not separate exactly; the error is not estimated.
- The r^(3/2) and higher terms at short distance are left out: the slice's curvature in the kinetic term enters at the same order as the k term, and was not computed for the bridge.

## What it leaves open
- Whether a lattice shows the 1/R offset. The test is the R dependence of the fitted slope at fixed m.
- The same question on the Euclidean four-sphere of the dynamical-triangulation studies, where there is no slicing.
- The compact-space effect on the free kernel at r of order mR², where its zero mode makes F's prefactor constant instead of r^(3/2).

## Sources
Repository files only; no paper was opened for this step.
1. `proposals/cdt-newton-binding/proposal.md`: the estimator, R = 10 to 14, E₁ = m⁵/4, the R⁻² background and the plan to vary R.
2. `proposals/cdt-spherical-force/proposal.md` and its `attacks/jaearl-1.md`: the two operators, the l = 1 zero modes and the single-mass profile.
3. `problems/cdt-two-mass-force/partial/exact-curve-for-the-binding-ratio.md`: the short-distance form of ln F, the example m = 0.7, r = 10, and the short-window bias.
