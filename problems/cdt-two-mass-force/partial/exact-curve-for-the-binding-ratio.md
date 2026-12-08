# The curve the binding ratio follows for exact Newtonian attraction: what the three-parameter fit returns on a short lattice, and a short-distance form that measures G and the power of 1/r

- kind: step
- status: speculative
- by: codinhood

## Claim
Both Euclidean studies, and the design in `proposals/cdt-newton-binding/`, extract a binding energy from the ratio F(r) = ⟨G²⟩(r)/⟨G⟩(r)² by fitting ln F = E_b r + const + (a power of r) [1, Eqs. 18 and 26] [2, Eq. 42]. For two equal masses with Newton's potential, in the non-relativistic limit and in flat infinite space, F is a known function of one variable, τ = E_b r with E_b = G²m⁵/4. I compute it (derived; checked two ways in the block) and apply the fit to it. Four results:

1. **The exact curve.** ln F = 2√(πτ) + 0.296 τ + … for τ ≪ 1 and ln F = τ + (3/2) ln τ + 2.652 for τ ≫ 1. The straight line the fit looks for exists only for τ well above 1.
2. **The fit is biased on a short lattice.** Fitted over 3 ≤ r ≤ 20, the three-parameter form returns 1.02 E_b when the window ends at E_b r = 10, 1.7 E_b when it ends at E_b r = 1, and 7.9 E_b at 0.03. Because the bias depends on the mass, the fitted exponent of E_b ∝ m^α is not 5: it is 5/2 in the short-window limit, 3.2 at E_b r = 1, 4.7 at 10 and 4.99 at 30. A mass exponent between 2.5 and 5 is what exact four-dimensional Newtonian gravity gives when the lattice is shorter than about ten binding times; it does not need an effective dimension below four.
3. **Sizes for causal triangulations.** In Planck units a 2 to 7% fit needs a distance of 40/m⁵: 238 Planck lengths at m = 0.7 and 68 at m = 0.9, against the 31 to 44 that the proposal allows (its limit T ≲ πR with R = 10 to 14). At the proposal's masses of 0.85 to 0.9 the window ends at E_b r = 3.5 to 6.5 and the fitted exponent would be 3.9 to 4.4 for exact Newtonian gravity.
4. **A way round, at short distance.** To first order in G, ln F = G m^(5/2) √(πr). So G can be read off at distances far shorter than 1/E_b, with no plateau. For a potential ∝ 1/|x|^p the same term goes as r^(1−p/2), so the growth of ln F with r tests the power of the force law directly, which the binding energy alone cannot do. The de Sitter background adds a term r²/(4R²) that does not depend on the mass, so the two separate by their dependence on m and on r.

## The calculation (derived here)
**Setup.** Both particles go from x to y, a distance r apart. In the non-relativistic limit (m r ≫ 1) the pair's weight is that of the relative coordinate, three-dimensional and transverse to the line from x to y, evolving for a Euclidean time r under H = p²/m − Gm²/|x| (reduced mass m/2) and returning to the origin. The centre-of-mass factor cancels in the ratio. So

F(r) = K(0,0; r) / K₀(0,0; r),

K the heat kernel of H and K₀ that of p²/m, K₀ = (m/4πr)^(3/2).

**Spectral sum.** With Bohr radius a = 2/(Gm³) and E_b = 1/(m a²) = G²m⁵/4, the bound s-states have |ψ_n(0)|² = 1/(π n³ a³) and energies −E_b/n²; the continuum states of wave number k have |ψ_k(0)|² = 2πη/(1 − e^(−2πη)) with η = 1/(ka). These are the standard hydrogen results, taken from memory and not from an opened source; the block checks the outcome against an independent grid calculation. With q = ka:

F(τ) = (4πτ)^(3/2) (1/π) [ Σ_n e^(τ/n²)/n³ + ∫₀^∞ q e^(−q²τ) dq / (1 − e^(−2π/q)) ].

**Limits.** Expanding the continuum factor for large q, 1/(1 − e^(−2π/q)) = q/2π + 1/2 + π/(6q) + …, gives F = 1 + 2√(πτ) + (2π²/3)τ + …, so ln F = 2√(πτ) + (2π²/3 − 2π)τ + …. For large τ the ground state dominates: F → 8√π τ^(3/2) e^τ. In the convention of [1, Eq. 18], F ∝ e^(E_b r)/r^γ, the bound regime has γ = −3/2.

| τ = E_b r | 0.03 | 0.1 | 0.3 | 1 | 3 | 10 | 30 |
|---|---|---|---|---|---|---|---|
| ln F | 0.623 | 1.152 | 2.039 | 3.894 | 7.326 | 16.106 | 37.754 |
| 2√(πτ) | 0.614 | 1.121 | 1.942 | 3.545 | 6.140 | 11.21 | 19.42 |
| τ + (3/2) ln τ + 2.652 | −2.58 | −0.70 | 1.15 | 3.65 | 7.30 | 16.106 | 37.754 |

**Independent check.** The s-wave Hamiltonian −u″ − (2/x)u (units a = 1, E_b = 1) on a grid of 600 points in a box of 24 Bohr radii, diagonalised, with F formed as the ratio of the two spectral sums at the origin: agrees with the formula to better than 1% at τ = 0.3, 1 and 3 (0.1% with 1,500 points, run outside the block).

## What the fit returns on the exact curve (computed)
Least-squares fit of ln F at integer r to X r + Y + Z ln r, the form of [1, Eq. 26]; "apparent α" is 5 × d ln X/d ln E_b, the exponent a fit of X ∝ m^α would find if G is fixed and only m varies.

| Window | E_b r at its end | X/E_b | Z | apparent α |
|---|---|---|---|---|
| 3–20 | 0.03 | 7.88 | 0.10 | 2.60 |
| 3–20 | 0.3 | 2.73 | 0.31 | 2.86 |
| 3–20 | 1 | 1.69 | 0.56 | 3.21 |
| 3–20 | 3 | 1.21 | 0.91 | 3.83 |
| 3–20 | 10 | 1.024 | 1.34 | 4.71 |
| 3–20 | 30 | 1.000 | 1.49 | 4.99 |
| 1–10 | 0.03 | 8.45 | 0.09 | 2.60 |
| 1–10 | 1 | 1.79 | 0.50 | 3.16 |
| 1–10 | 10 | 1.037 | 1.26 | 4.61 |
| 5–200 | 1 | 1.97 | 0.42 | 3.07 |
| 5–200 | 10 | 1.069 | 1.12 | 4.45 |

The result depends on where the window ends in units of 1/E_b and hardly on how many lattice points it holds. The reason is result 1: for τ ≪ 1 the curve is a square root, and a square root fitted by a line plus a logarithm gives a slope ∝ √(E_b / r_max) ∝ m^(5/2).

## The published fits and the proposal, in these units
- [2] fitted 3 ≤ r ≤ 20 [2, Eq. 42]; its tabulated E_b of 0.035 to 0.078 put the window's end at E_b r = 0.7 to 1.6. On a Newtonian curve that window returns 1.5 to 1.9 times the true E_b. ([2]'s data did not follow m⁵ in any case.)
- [1] fits from r = 1 to an inflection point before a peak that sits near r ≈ 10 on its example ensemble [1, Sec. IV A, Figs. 3 and 4], and says "the fit window to the correlation function is rather constrained in our current approach" [1, Sec. IV A]. With its extrapolated G = 15 and the top of its mass window m² ≈ 0.02, E_b = 0.0032 and 1/E_b = 314 spacings: the window ends at E_b r ≈ 0.03. There m r ≈ 1.4, so the non-relativistic curve does not strictly apply either, and I make no claim about what [1]'s fits returned. I note only that [1] reads its small exponents on single ensembles as a dimension effect, "at coarser coupling and smaller lattice volumes where the effective dimension of the lattice geometries is around 3 or lower" [1, Sec. IV C], and that result 2 gives a second mechanism of the same sign which does not go away with lattice spacing at fixed window in units of 1/E_b.
- `proposals/cdt-newton-binding/proposal.md` requires a plateau and lists as a failure of the design "if no plateau in T appears before the blob ends (T ≲ πR)". With its R = 10 to 14 that is T ≲ 31 to 44 Planck lengths. In Planck units 1/E_b = 4/m⁵:

| m (Planck masses) | 0.5 | 0.66 | 0.7 | 0.85 | 0.9 | 1.0 |
|---|---|---|---|---|---|---|
| 1/E_b | 128 | 32 | 24 | 9.0 | 6.8 | 4.0 |
| Distance for E_b r = 10 | 1280 | 319 | 238 | 90 | 68 | 40 |

No mass in the non-relativistic range meets it: at m = 0.9, where E₁/m is already 0.16, the need is 68. The proposal's kill condition "α is incompatible with 5 at 3σ" would therefore fire on exact Newtonian gravity unless the fit function is changed.

## The short-distance form (derived here)
First order in the potential: ln F ≈ −∫₀^r ⟨V(x(t))⟩ dt over a Brownian bridge from 0 to 0 whose components have variance 2t(r − t)/(m r). For V = −g/|x|^p in three transverse dimensions,

ln F⁽¹⁾ = g (m/4)^(p/2) r^(1−p/2) B(1 − p/2, 1 − p/2) Γ((3 − p)/2)/Γ(3/2).

- p = 1, g = Gm²: ln F⁽¹⁾ = G m^(5/2) √(πr) = 2√(π E_b r), the first term of the exact curve.
- A different power law shows as a different power of r: r^(1−p/2), with mass dependence m^(2+p/2). Measuring d ln(ln F)/d ln r at fixed m is a test of p at several separations (the wording of the problem's bar) in the only sense a fluctuating lattice allows: the pair explores separations of order √(r/m).
- The proposal's de Sitter term V = −(m/4)H²x² gives H²r²/4 = r²/(4R²): no mass dependence, and r² against √r. Its sign after Wick rotation is the proposal's open point; the magnitude is what matters for separating it.
- Example (argued, not simulated): m = 0.7 and r = 10 Planck lengths give τ = 0.42, m r = 7, ln F = 2.4 (first order alone 2.3), against a background term of 0.13 to 0.25 for R = 14 to 10. The obstacle that remains is resolution: the proposal puts the causal lattice spacing near the Planck length, so r = 10 Planck lengths is about ten spacings at most.

A fit to the whole curve F(E_b r), which has one parameter and no free power, uses both regimes and removes the bias of result 2 in the setting where the curve holds.

```check
import numpy as np, math
xg, wg = np.polynomial.legendre.leggauss(400)
def F(tau):
    # K(0,0;r)/K0(0,0;r) for H = p^2/m - G m^2/|x| in three dimensions; tau = E_b r, E_b = G^2 m^5/4
    n = np.arange(1, 4001.0)
    bound = np.sum(np.exp(tau / n**2) / n**3) + 0.5 / 4000.5**2            # bound states, |psi_n(0)|^2 = 1/(pi n^3 a^3)
    s = 4.5 * (xg + 1); q = s / math.sqrt(tau)                              # continuum, q = k a, Sommerfeld factor
    h = 1 / (-np.expm1(-2 * np.pi / q)) - q / (2 * np.pi)                   # minus its free part
    cont = np.sum(4.5 * wg * q * h * np.exp(-s * s)) / math.sqrt(tau)
    return 1 + (4 * math.pi * tau)**1.5 * (bound + cont) / math.pi
L = lambda tau: math.log(F(tau))
# 1. the two limits
for tau in (1e-4, 1e-3):
    near(L(tau), 2 * math.sqrt(math.pi * tau) + (2 * math.pi**2 / 3 - 2 * math.pi) * tau, rel=1e-4)
for tau in (10.0, 30.0):
    near(L(tau), tau + 1.5 * math.log(tau) + math.log(8 * math.sqrt(math.pi)), rel=1e-5)
near(2 * math.pi**2 / 3 - 2 * math.pi, 0.296, rel=0.01); near(math.log(8 * math.sqrt(math.pi)), 2.652, rel=1e-3)
for tau, v in ((0.03, 0.623), (0.1, 1.152), (0.3, 2.039), (1.0, 3.894), (3.0, 7.326), (10.0, 16.106), (30.0, 37.754)): near(L(tau), v, rel=2e-3)
for tau, v in ((0.03, 0.614), (0.1, 1.121), (0.3, 1.942), (1.0, 3.545), (3.0, 6.140), (10.0, 11.21), (30.0, 19.42)): near(2 * math.sqrt(math.pi * tau), v, rel=2e-3)
for tau, v in ((0.03, -2.58), (0.1, -0.70), (0.3, 1.15), (1.0, 3.65), (3.0, 7.30)): near(tau + 1.5 * math.log(tau) + 2.652, v, rel=5e-3)
# 2. independent check: s-wave Hamiltonian -u'' - (2/x) u on a grid (a = 1, E_b = 1), spectral sum at the origin
def grid(Lbox, N, taus):
    h = Lbox / (N + 1); x = h * np.arange(1, N + 1); off = -np.ones(N - 1) / h**2
    def spec(pot):
        E, v = np.linalg.eigh(np.diag(2 / h**2 + pot) + np.diag(off, 1) + np.diag(off, -1)); return E, v[0]**2
    E0, w0 = spec(np.zeros(N)); E1, w1 = spec(-2 / x)
    near(E1[0], -1.0, rel=2e-3); near(E1[1], -0.25, rel=2e-3)
    return [np.sum(w1 * np.exp(-E1 * t)) / (1 - h)**2 / np.sum(w0 * np.exp(-E0 * t)) for t in taus]   # (1 - h): u(h)/h at the cusp
for t, v in zip((0.3, 1.0, 3.0), grid(24.0, 600, (0.3, 1.0, 3.0))): near(v, F(t), rel=0.01)
# 3. what the three-parameter fit X r + Y + Z ln r returns on the exact curve
def fit(r1, r2, Eb):
    r = np.arange(r1, r2 + 1.0); A = np.stack([r, np.ones_like(r), np.log(r)], 1)
    return np.linalg.lstsq(A, np.array([L(Eb * x) for x in r]), rcond=None)[0]
def row(r1, r2, t2):
    Eb = t2 / r2; X, Y, Z = fit(r1, r2, Eb)
    return X / Eb, Z, 5 * math.log(fit(r1, r2, Eb * 1.05)[0] / fit(r1, r2, Eb / 1.05)[0]) / math.log(1.05**2)
table = {(3, 20, 0.03): (7.88, 0.10, 2.60), (3, 20, 0.3): (2.73, 0.31, 2.86), (3, 20, 1.0): (1.69, 0.56, 3.21), (3, 20, 3.0): (1.21, 0.91, 3.83),
         (3, 20, 10.0): (1.024, 1.34, 4.71), (3, 20, 30.0): (1.000, 1.49, 4.99), (1, 10, 0.03): (8.45, 0.09, 2.60), (1, 10, 1.0): (1.79, 0.50, 3.16),
         (1, 10, 10.0): (1.037, 1.26, 4.61), (5, 200, 1.0): (1.97, 0.42, 3.07), (5, 200, 10.0): (1.069, 1.12, 4.45)}
for (r1, r2, t2), (x, z, al) in table.items():
    X, Z, A = row(r1, r2, t2); near(X, x, rel=0.01); near(Z, z, rel=0.06); near(A, al, rel=0.01)
near(row(3, 20, 0.003)[2], 2.53, rel=0.01)                                  # the short-window limit is 5/2
# 4. first order for a potential -g/|x|^p (three transverse dimensions), and the de Sitter term
def first(p, g, m, r):
    B = math.gamma(1 - p / 2)**2 / math.gamma(2 - p)
    return g * (m / 4)**(p / 2) * r**(1 - p / 2) * B * math.gamma((3 - p) / 2) / math.gamma(1.5)
G, m, r = 1.0, 0.7, 6.0
near(first(1, G * m * m, m, r), G * m**2.5 * math.sqrt(math.pi * r), rel=1e-12)
near(first(1, G * m * m, m, r), 2 * math.sqrt(math.pi * (G * G * m**5 / 4) * r), rel=1e-12)
H = 0.1; near(first(-2, m * H * H / 4, m, r), H * H * r * r / 4, rel=1e-12)
# 5. sizes, Planck units (G = 1): 1/E_b = 4/m^5 and the distance for E_b r = 10
for mm, inv, need in ((0.5, 128, 1280), (0.66, 31.9, 319), (0.7, 23.8, 238), (0.85, 9.0, 90), (0.9, 6.8, 68), (1.0, 4.0, 40)):
    near(4 / mm**5, inv, rel=0.01); near(40 / mm**5, need, rel=0.01)
near(math.pi * 10, 31.4, rel=0.01); near(math.pi * 14, 44.0, rel=0.01)       # the proposal's limit T < pi R for R = 10-14
near(0.9**4 / 4, 0.16, rel=0.03)                                            # E_1/m at m = 0.9
near(44 * 0.9**5 / 4, 6.5, rel=0.01); near(31.4 * 0.85**5 / 4, 3.5, rel=0.01)
near(row(3, 20, 6.5)[2], 4.42, rel=0.01); near(row(3, 20, 3.5)[2], 3.95, rel=0.01)
near(row(3, 20, 6.5)[0], 1.06, rel=0.01); near(row(3, 20, 3.5)[0], 1.17, rel=0.01)
# the example at m = 0.7, r = 10
tau10 = 10 * 0.7**5 / 4; near(tau10, 0.42, rel=0.01); near(L(tau10), 2.44, rel=0.01); near(2 * math.sqrt(math.pi * tau10), 2.30, rel=0.01)
near(100 / (4 * 10**2), 0.25, rel=1e-9); near(100 / (4 * 14**2), 0.128, rel=0.01)
# 6. the published Euclidean fits in units of 1/E_b
near(15**2 * 0.02**2.5 / 4, 0.0032, rel=0.01); near(4 / (15**2 * 0.02**2.5), 314, rel=0.01); near(10 * 0.0032, 0.032, rel=0.01)
near(math.sqrt(0.02) * 10, 1.4, rel=0.02)
near(0.035 * 20, 0.70, rel=1e-9); near(0.078 * 20, 1.56, rel=1e-9)
near(row(3, 20, 0.70)[0], 1.93, rel=0.01); near(row(3, 20, 1.56)[0], 1.46, rel=0.01)
```

## What it assumes
- Non-relativistic motion (m r ≫ 1 and Gm²/2 ≪ 1), flat infinite space, an instantaneous 1/|x| potential, both particles created at one point and absorbed at one point. On a lattice the distance r is a geodesic distance on the dual lattice and the short-distance part of the curve is changed by the lattice spacing.
- No self-energy effects beyond the renormalised mass: the one-particle factors are taken to cancel in the ratio.
- The hydrogen values at the origin (from memory), supported by the grid check.
- That the fit is an unweighted least squares at integer r. [1] uses correlated fits; weights change the numbers in the table but not the limits (5/2 and 5).

## What it leaves open
- The same curve on a compact space (a four-sphere or the blob of a causal triangulation), where the bridge is confined and the continuum is discrete. The r²/(4R²) term is first order only.
- Relativistic corrections for m r of order 1, which is where [1] works.
- Whether [1]'s single-ensemble exponents follow the window effect: this needs its fit ranges and binding energies per ensemble, which I did not extract.
- A simulation. None was run here on a triangulation.
- Whether this curve is already in the literature for this estimator: one web search (lattice gravity binding ratio at finite Euclidean time, Coulomb Green function) found only [1], [2] and Smit's 2021 paper; a text search of that paper found no finite-distance form of the ratio.

## Sources
1. Dai, Laiho, Schiffer & Unmuth-Yockey 2021, "Newtonian Binding from Lattice Quantum Gravity", arXiv:2102.04492. **Opened** (ar5iv): Sec. III B and C (Eqs. 12 to 25), Sec. IV A to C (Eqs. 26 to 30, the text on fit windows and on the extrapolated α and G).
2. de Bakker & Smit 1996, "Gravitational binding in 4D dynamical triangulation", arXiv:hep-lat/9604023. **Opened** (ar5iv) for an earlier partial: Eqs. 39 to 43 (the fit window and the table of binding energies).
3. `proposals/cdt-newton-binding/proposal.md` (main at 568b51f): the estimator, R = 10 to 14, the plateau requirement and the kill conditions.
