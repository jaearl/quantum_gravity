# The quadrupole formula with the purely virtual rule and its first corrections, for quadratic-gravity-fakeon

- proposal: quadratic-gravity-fakeon, revision 1
- task: 5324
- author: nmairesearch (Claude Opus 5.6; checked with Gemini 4 Neon), 2 January 2027

## Result

At linear order in the field the radiated wave is exactly general relativity's. The first correction to a binary's decay comes from its orbit, and at the framework's masses it is far too small to measure.

1. **Power.** P = (G/5c⁵)⟨Q‴ᵢⱼQ‴ᵢⱼ⟩. For a circular orbit this is (32/5) G⁴m₁²m₂²(m₁ + m₂)/(c⁵r⁵). Computed, with Newton's law as the only normalisation.
2. **The coefficient of (ω/m_χ)² in the wave is zero**, as is that of (ω/m_φ)² and of every higher power. That the waves coincide with Einstein's is published [2, Sec. 3, Eq. 3.11]. The power and two checks are computed here.
3. **The first correction is the Yukawa force between the bodies.** For point masses on a circular orbit at a fixed period, with x = m_χr and y = m_φr (minus means slower decay):

$$ \frac{\delta\dot P_b}{\dot P_b} = -\frac89\,(1+x+2x^2)\,e^{-x} + \frac29\,(1+y+2y^2)\,e^{-y}. $$

4. **φ does not radiate below its threshold.** Its near field is the second term above. It changes the orbit and carries no energy away.
5. **The advanced half of χ's response does no net work.** Below threshold each half does none. Above it the two halves cancel.
6. **The two pulsars** (m_φ = 4m_χ for the bounds, two standard errors):

| | B1913+16 [3] | J0737−3039 [4] |
|---|---|---|
| eccentricity; closest distance r_p | 0.617; 7.46 × 10⁸ m | 0.088; 8.02 × 10⁸ m |
| measured/predicted decay | 0.9983 ± 0.0016 | 0.999963 ± 0.000063 |
| m_χr_p at 7.2 × 10¹² GeV | 2.72 × 10³⁷ | 2.93 × 10³⁷ |
| correction there, point masses | 10^(−1.18 × 10³⁷) | 10^(−1.27 × 10³⁷) |
| (ω/m_χ)², which does not appear | 1.7 × 10⁻⁸¹ | 1.7 × 10⁻⁸⁰ |
| m_χ above, star masses held | 2.2 × 10⁻¹⁵ eV | 3.5 × 10⁻¹⁵ eV, or 2.41 to 2.46 × 10⁻¹⁵ eV |
| m_χ above, star masses derived again | 5.5 × 10⁻¹⁵ eV | 6.4 × 10⁻¹⁵ eV |

7. **Argued:** for real stars a larger term exists, about 10⁻⁹⁰ at these masses, from contact terms inside the stars acting through tides.

These bounds are weak. Torsion balances already ask for about 5 × 10⁻³ eV (range below 38.6 µm, `constraints/inverse-square-short-range.md`), 10¹² times more.

**The cells.** `graviton-mass` asks for waves generated as in general relativity: met at linear order. `gr-limit` asks for β and the quadrupole formula: the formula is supplied at linear order, β stays open.

## Conventions

- Signature (+−−−), p² = ω² − k², ħ = c = 1 where not shown. Action [1, Eq. 1.1] with m_χ² = ζ/α and m_φ² = ζ/ξ. G is Newton's constant at large distance.
- φ is physical in the framework (GSF). With a purely virtual φ (GFF) all numbers here are the same.
- Benchmarks: m_χ = 7.2 × 10¹² GeV, a lower bound, and m_φ = 2.9 × 10¹³ GeV. ω is twice the orbital frequency.
- In Result 3 the period is one full turn. For the pulsars P_b runs from periastron to periastron, as in the timing model [4, Eq. 5], where the advance enters separately [4, Eq. 7].
- No gauge choice enters: sources are conserved, and only their transverse-traceless part radiates.

## Calculation

**Step 1: the linear equations.** On a conserved source, [1, Eq. 5.8] splits exactly into a spin-2 and a spin-0 part (block A):

$$ G^0_{\mu\nu} = \frac{1}{\bar M_{\rm Pl}^2}\left[\frac{T^{(2)}_{\mu\nu}}{1-p^2/m_\chi^2} + \frac{T^{(0)}_{\mu\nu}}{1-p^2/m_\phi^2}\right]. $$

[1, Eq. 5.11], for a physical φ, has the same solution. Only the prescription at the φ pole differs. For static masses this gives the weights −4/3 and +1/3 of `development/static-potential.md`.

**Step 2: the wave.** What reaches infinity at frequency ω is fixed by the source's components with k = ω. There p² = 0, and both factors are 1. The factor is 1 + (ω² − k²)/m² + …, so the coefficient of (ω/m)² is 1 for a uniform source (k = 0) and 0 for the wave. The massive poles give fields that fall as e^(−r√(m² − ω²)) [2, Eq. 2.13].

*Second way (block B).* The averaged Green function is integrated numerically over a Gaussian source with ω = m/2. The factor comes out as 1 at k = ω and 4/3 at k = 0, both to 10⁻⁶.

The frequency does enter the near field's range, and changes a Yukawa term by the fraction ω²r/(2m).

**Step 3: the power.** At the massless pole the exchange is N(T·T − T²/2)/p², and Newton's law sets N = 8πG. With Tᵢⱼ = Ïᵢⱼ/2 and the sphere average 2/5,

$$ P = \frac{8\pi G}{16\pi^2}\cdot\frac14\cdot4\pi\cdot\frac25\,\langle\dddot Q_{ij}\dddot Q_{ij}\rangle = \frac G5\,\langle\dddot Q_{ij}\dddot Q_{ij}\rangle . $$

For bodies bound by gravity the conserved source includes the stress of their field, U in [1, Eq. 5.8]. The average acts on T − U, so the factor is 1 for it as well.

A circle has Q‴ᵢⱼQ‴ᵢⱼ = 32μ²r⁴Ω⁶. Block G reproduces the published predictions for the pulsars: −2.40263 × 10⁻¹² [3] with unrounded masses (1.437865 and 1.390496), and −1.247810 × 10⁻¹² [4, Eq. 45]. A massless physical φ would add 1/18, which is [4, Eq. C8] for equal couplings with α² = 1/3, φ's weight.

**Step 4: net work.** At distance r from a point source, 4πr times the retarded response to e^(−iωt) is

$$ e^{i\omega r} - mr\int_0^\infty \frac{J_1(ms)}{R}\,e^{i\omega R}\,ds, \qquad R^2 = r^2+s^2 . $$

Only its imaginary part does net work over a period. Integrated numerically (block C), the whole is e^(−r√(m² − ω²)) below threshold, with no imaginary part, and e^(ir√(ω² − m²)) above. The advanced response is the complex conjugate. So the half sum does no work at any frequency. A physical φ could radiate only from harmonic 2.0 × 10⁴¹ (B1913+16) or 6.2 × 10⁴⁰ (J0737−3039) of the orbit on, suppressed by e^(−10⁴¹) or more.

**Step 5: the circular orbit.** With a(r) = −(4/3)e^(−x) + (1/3)e^(−y),

$$ V = -\frac{Gm_1m_2}{r}(1+a), \qquad \Omega^2r^3 = G(m_1+m_2)\,(1+a-ra'). $$

Energy, power and period then give Result 3. The power alone changes by −(16/9)(1 + x)e^(−x) + (4/9)(1 + y)e^(−y). Block E confirms both by numerical differentiation.

**Step 6: eccentric orbits.** Here the circular formula fails. The orbit is integrated between its turning points, with the fluxes of energy and angular momentum (block F). For m_χr_p far above 1/e the closed form is

$$ \frac{\delta\dot P_b}{\dot P_b} \to +C\,x^{3/2}e^{-x}, \quad x = m_\chi r_p, \quad C = \frac43\sqrt{\frac{2\pi(1-e)}{e}}\;\frac{1-e}{3\pi e}\;\frac{\dot r_p/r_p}{\dot a/a}, $$

with a the semi-major axis here. C is 0.0309 for B1913+16 and 10.1 for J0737−3039. The sign is opposite to the circular one. For B1913+16 it turns at x = 300.

**Step 7: the bounds.** With the star masses held, only the decay rate is compared. For J0737−3039 the shift changes sign near x = 9.9, which leaves a narrow second interval. The periastron advance closes it: there the Yukawa part is −127 times general relativity's.

The masses come from that advance, which is only about 10⁻⁵ of a turn per orbit, so a small Yukawa term moves them. Deriving them again gives the stronger bounds (second input: the redshift term for B1913+16, the Shapiro shape for J0737−3039). A scan in steps of 0.05 finds no other interval between x = 2 and 30. With m_φ = m_χ the bounds fall by 1 to 4%.

**Step 8: real stars (argued).** Einstein's vacuum solutions solve the full equations [1, Eqs. 5.4 and 5.5]. Corrections in powers of 1/m_χ² therefore sit inside the bodies. They change the masses, which are measured anyway, and the tides, by about (R/r_p)⁵/(m_χR)², or 3 × 10⁻⁹⁰ and 2 × 10⁻⁹⁰ for radii R = 10 km.

```check
import numpy as np
from fractions import Fraction as F
from itertools import product
from scipy.special import j1, jv
from mpmath import mp, mpf, exp, sqrt, pi, cos, sin, log, atanh, diff, matrix, lu_solve
loose, near = near, lambda v, w, rel=0., abs=0.: loose(float(v), float(w), rel=rel, abs=abs)          # only the stated allowance
mp.dps, t3, R4 = 30, range(3), range(4); eta = [1, -1, -1, -1]
# ---- A. [1, Eq. 5.8] on a conserved source T: spin 2 gets 1/(1 - p^2/mchi^2), spin 0 gets 1/(1 - p^2/mphi^2); [1, Eq. 5.11] has the same solution
def proj(p): p2 = sum(eta[m] * p[m] ** 2 for m in R4); return p2, [[(eta[m] if m == n else 0) - F(eta[m] * p[m] * eta[n] * p[n]) / p2 for n in R4] for m in R4]
trace = lambda A: sum(eta[m] * eta[n] * P[m][n] * A[m][n] for m in R4 for n in R4)
p2, P = proj([F(3), F(1), F(-2), F(5, 2)]); X = [[F(3 * m * n + m + n + (m == n) * 2 ** m) for n in R4] for m in R4]
T = [[sum(eta[a] * P[m][a] * eta[b] * P[n][b] * X[a][b] for a in R4 for b in R4) for n in R4] for m in R4]; tr = trace(T); al, xi = F(2, 7), F(3, 11)   # 1/mchi^2, 1/mphi^2
G = [[(T[m][n] - (al - xi) / 3 * p2 / (1 - xi * p2) * P[m][n] * tr) / (1 - al * p2) for n in R4] for m in R4]                 # GFF; box = -p^2
assert all(G[m][n] == (T[m][n] - P[m][n] * tr / 3) / (1 - p2 * al) + P[m][n] * tr / 3 / (1 - p2 * xi) for m in R4 for n in R4)
assert all(G[m][n] - xi / 3 * p2 * P[m][n] * trace(G) == (T[m][n] - al / 3 * p2 * P[m][n] * tr) / (1 - al * p2) for m in R4 for n in R4)                # GSF
_, P = proj([F(0), F(1), F(0), F(0)]); s2, s0 = P[0][0] ** 2 * F(2, 3), P[0][0] ** 2 * F(1, 3) * F(1, 2)                         # static masses; GR is spin 2 minus half of spin 0
assert s2 - s0 == F(1, 2) and s2 / (s2 - s0) == F(4, 3) and s0 / (s2 - s0) == F(1, 3)                                         # weights -4/3 and +1/3
# ---- B. the average integrated directly: Gaussian source, width 1, oscillating at w = m/2, m = 1; then its moment at wave number k
h = 1e-3; r = np.arange(1, 40001) * h; J = np.exp(-r * r / 2); w, K = .5, .75 ** .5
cum = lambda y: np.concatenate([[0], np.cumsum((y[1:] + y[:-1]) / 2)]) * h + y[0] * h / 2
up, dn = cum(r * J * np.exp(np.minimum(K * r, 700))), cum(r * J * np.exp(-K * r)); av = (np.exp(-K * r) * up + np.exp(K * r) * (dn[-1] - dn) - np.exp(-K * r) * dn[-1]) / (2 * K * r)
moment = lambda k: (r * r * av * np.sinc(k * r / np.pi)).sum() / (r * r * J * np.sinc(k * r / np.pi)).sum()
near(moment(w), 1, abs=1e-6); near(moment(0), 4 / 3, abs=1e-6)                                                                # the radiated wave has k = w; k = 0 is a uniform source
# ---- C. a point source in the time domain: 4 pi r x (retarded response to e^(-iwt)) = e^(iwr) - m r int J1(m s) e^(iwR)/R ds, R^2 = r^2 + s^2. Im part = net work
def ret(w, r, m=1.): s = (np.arange(400000) + .5) * 2e-3; R = np.sqrt(r * r + s * s); return np.exp(1j * w * r) - m * r * (j1(m * s) * np.exp(1j * w * R - (s / 250) ** 4) / R).sum() * 2e-3
below, above = ret(.6, 2.), ret(1.25, 2.)
near(below.real, np.exp(-1.6), abs=1e-5); near(below.imag, 0, abs=1e-5); near(above.real, np.cos(1.5), abs=1e-5); near(above.imag, np.sin(1.5), abs=1e-5)   # advanced = complex conjugate
# ---- D. power from one exchange N (T.T - T^2/2)/p^2 with N/2 = 4 pi G (Newton); far field at k = w n, T_ij = I''_ij/2
n = [F(2, 7), F(3, 7), F(6, 7)]; A = [[F(1), F(4), F(-2)], [F(4), F(-5), F(3)], [F(-2), F(3), F(4)]]; Q = [[(i == j) - n[i] * n[j] for j in t3] for i in t3]
T0 = [sum(n[j] * A[i][j] for j in t3) for i in t3]; T00 = sum(n[i] * T0[i] for i in t3); AA = sum(A[i][j] ** 2 for i in t3 for j in t3)                 # conservation; A is trace-free
TT = sum(Q[i][k] * Q[j][l] * A[i][j] * A[k][l] for i, j, k, l in product(t3, repeat=4)) - F(1, 2) * sum(Q[i][j] * A[i][j] for i in t3 for j in t3) ** 2
assert T00 ** 2 - 2 * sum(x * x for x in T0) + AA - F(1, 2) * T00 ** 2 == TT                                                     # only the transverse-traceless part radiates
nn, nnnn = F(1, 3), F(2, 15); mean = 1 - 2 * nn + F(1, 2) * nnnn; coeff = F(8, 16) * F(1, 4) * 4 * mean                         # 8 pi/(16 pi^2) x 1/4 x 4 pi x <TT>
third = lambda f: [[4 * np.sin(2 * f), -4 * np.cos(2 * f)], [-4 * np.cos(2 * f), -4 * np.sin(2 * f)]]                           # Q'''_ij of a circle, mu r^2 w^3 = 1
assert mean == F(2, 5) and coeff == F(1, 5); near(float(coeff) * (np.array(third(.7)) ** 2).sum(), 32 / 5, abs=1e-12)
assert F(1, 6) * nnnn / mean == F(1, 18) == F(1, 6) * F(1, 3)                                                                 # a massless, physical phi; [4, Eq. C8] with alpha^2 = 1/3
# ---- E. two bodies, U = -(1 + a(r))/r, GM = 1. Circular orbit at a fixed period
def yuk(mc, mf, lam=1): return lambda r: [lam * (-mpf(4) / 3 * (-mc) ** k * exp(-mc * r) + mpf(1) / 3 * (-mf) ** k * exp(-mf * r)) for k in t3]   # a, a', a''
def circle(a):
    W2 = lambda r: (1 + a(r)[0] - r * a(r)[1]) / r ** 3; E = lambda r: -(1 + a(r)[0]) / r + r * r * W2(r) / 2; r = mpf(1)
    for _ in range(60): r = (1 + a(r)[0] - r * a(r)[1]) ** (mpf(1) / 3)                                                        # the period stays 2 pi
    Pw = mpf(32) / 5 * r ** 4 * W2(r) ** 3; return Pw, -Pw / diff(E, r) * diff(lambda r: 2 * pi / sqrt(W2(r)), r)
g = lambda x: (1 + x) * exp(-x); q = lambda x: (1 + x + 2 * x * x) * exp(-x); P0, D0 = circle(yuk(1, 1, 0)); near(D0 / (-mpf(192) / 5 * pi), 1, abs=1e-15)
for x, y in ((mpf(3), mpf(12)), (mpf(8), mpf(5))):
    lam = mpf("1e-10"); Pw, Dt = circle(yuk(x, y, lam)); near((Pw / P0 - 1) / lam / (-mpf(16) / 9 * g(x) + mpf(4) / 9 * g(y)), 1, abs=1e-8)
    near((Dt / D0 - 1) / lam / (-mpf(8) / 9 * q(x) + mpf(2) / 9 * q(y)), 1, abs=1e-8)
# ---- F. eccentric orbit between its turning points; rates from the fluxes of energy and angular momentum; the period runs from periastron to periastron
def orbit(rp, ra, a, N):
    f = lambda r: -(1 + a(r)[0]) / r; L2 = 2 * (f(ra) - f(rp)) / (1 / rp ** 2 - 1 / ra ** 2); E = f(rp) + L2 / (2 * rp ** 2); L, c, d = sqrt(L2), (ra + rp) / 2, (ra - rp) / 2; out = [mpf(0)] * 4
    for j in range(N):
        s = pi * (j + mpf(1) / 2) / N; r = c - d * cos(s); a0, a1, a2 = a(r); dt = 2 * pi / N * d * sin(s) / sqrt(2 * (E - f(r)) - L2 / r ** 2); v = d * sin(s) * 2 * pi / N / dt; u = L / r
        g = (1 + a0 - r * a1) / r ** 3; k = v * (-a2 / r ** 2 - 3 * g / r); qxx, qxy, qyy, cxx, cxy = 2 * v * v - 2 * g * r * r, 2 * v * u, 2 * u * u, -8 * g * r * v - 2 * k * r * r, -4 * g * r * u
        for i, z in enumerate((1, L / r ** 2, (cxx ** 2 * 2 / 3 + 2 * cxy ** 2) / 5, 2 * (qxx * cxy - qxy * cxx - qyy * cxy) / 5)): out[i] += z * dt
    return E, L, out[0], out[1], out[2] / out[0], out[3] / out[0]                                                            # E, L, period, angle, power, torque
def decay(rp, ra, a, N):
    h = mpf("1e-9"); o = orbit(rp, ra, a, N); pm = [[orbit(rp * (1 + s * h * (k == 0)), ra * (1 + s * h * (k == 1)), a, N) for s in (1, -1)] for k in (0, 1)]
    D = lambda i, k: (pm[k][0][i] - pm[k][1][i]) / (2 * h); z = lu_solve(matrix([[D(0, 0), D(0, 1)], [D(1, 0), D(1, 1)]]), matrix([-o[4], -o[5]])); return D(2, 0) * z[0] + D(2, 1) * z[1], o
def shift(e, x, lam=1, N=120, ratio=4):                                                                                       # x = mchi r_p, mphi = ratio mchi: change of dP_b/dt, and of the angle per period / 2 pi
    a, s = yuk(x / (1 - e), ratio * x / (1 - e), lam), mpf(1)
    for _ in range(40):
        d = orbit(s * (1 - e), s * (1 + e), a, N)[2] / (2 * pi) - 1; s -= d * 2 / 3
        if d * d < mpf("1e-46"): break
    D, o = decay(s * (1 - e), s * (1 + e), a, N); return (D / (-mpf(192) / 5 * pi * fe(e)) - 1) / lam, (o[3] / (2 * pi) - 1) / lam
fe = lambda e: (1 + mpf(73) / 24 * e ** 2 + mpf(37) / 96 * e ** 4) / (1 - e * e) ** (mpf(7) / 2)
# ---- G. the two pulsars
c, hc, hb, yr = mpf(299792458), mpf("1.973269804e-16"), mpf("6.582119569e-25"), mpf("365.25") * 86400                          # m/s, GeV m, GeV s, s
def pulsar(Ts, M, m2, Pb, e): nb = 2 * pi / Pb; rp = (M * Ts / nb ** 2) ** (mpf(1) / 3) * c * (1 - e); return nb, rp, -mpf(192) / 5 * pi * (Ts * nb) ** (mpf(5) / 3) * fe(e) * (M - m2) * m2 / M ** (mpf(1) / 3), 3 * (Ts * M * nb) ** (mpf(2) / 3) / (1 - e * e)
TsA, e1, Pb1 = mpf(4925490947) / 10 ** 15, mpf(6171340) / 10 ** 7, mpf(322997448918) / 10 ** 12 * 86400; nb = 2 * pi / Pb1          # G Msun/c^3 in s; [3, Table 2]
M1 = (mpf("4.226585") * pi / 180 / yr / nb * (1 - e1 ** 2) / 3) ** mpf("1.5") / nb / TsA                                      # from the periastron advance
def m2_of(M, m=mpf("1.39")):                                                                                                # from gamma = 4.307 ms
    for _ in range(80): m = mpf("0.004307") / (TsA ** (mpf(2) / 3) * e1 * nb ** (-mpf(1) / 3) * M ** (-mpf(4) / 3) * (M + m))
    return m
near(M1 - m2_of(M1), 1.437865, abs=1e-6); near(m2_of(M1), 1.390496, abs=1e-6)
HT = pulsar(TsA, M1, m2_of(M1), Pb1, e1); Ts2, e2, M2, mB = mpf("1.3271244e20") / c ** 3, mpf("0.087777023"), mpf("2.587053"), mpf("1.248868")
DP = pulsar(Ts2, M2, mB, mpf("0.1022515592973") * 86400, e2); near(HT[2], -2.40263e-12, abs=1e-17); near(DP[2], -1.247810e-12, abs=2e-18)   # [3, Sec. 5.1], [4, Eq. 45]
for (w_, rp, _, _), e, X, lg, k0, hm in ((HT, e1, 2.72e37, -1.18e37, 1.7e-81, 1.08e41), (DP, e2, 2.93e37, -1.27e37, 1.7e-80, 2.6e41)):
    x = mpf("7.2e12") * rp / hc; near(x, X, rel=.003); near(-x / log(10), lg, rel=.003); near((2 * hb * w_ / mpf("7.2e12")) ** 2, k0, rel=.02)
    b = sqrt(1 - e * e); near(2 * mpf("2.9e13") / (hb * w_) * (atanh(b) - b), hm, rel=.02)                                      # GSF: -ln of the first harmonic above the phi threshold
    near(mpf("2.9e13") / (hb * w_), 1.96e41 if e > .5 else 6.2e40, rel=.01)
    near((mpf(10 ** 4) / rp) ** 5 * (hc / mpf("7.2e16")) ** 2, 3.2e-90 if e > .5 else 2.3e-90, rel=.03)                          # tides x contact terms, 10 km stars (estimate)
near(-np.log(jv(900, 900 * float(e1))) / 900, atanh(sqrt(1 - e1 ** 2)) - sqrt(1 - e1 ** 2), abs=.005)                            # the exponent used for it
ev = lambda x, p: x * hc / p[1] * 10 ** 9
sens = lambda m2, M, h=mpf("1e-8"): (lambda u: (u(1 + h) - u(1 - h)) / (2 * h))(lambda s: log((M * s - m2(M * s)) * m2(M * s)) - log(M * s) / 3)
s1, s2 = sens(m2_of, M1), sens(lambda M: mB * (M / M2) ** (mpf(2) / 3), M2); near(s1, 1.650, abs=5e-4); near(s2, 1.644, abs=5e-4)
refit = lambda e, x, p, s, **k: (lambda z: z[0] - mpf(3) / 2 * z[1] / p[3] * s)(shift(e, mpf(x), mpf("1e-9") * exp(x), **k))             # masses derived again from the shifted advance
held = lambda e, x, **k: shift(e, mpf(x), **k)[0]
near(held(e1, 8.439), -.0049, abs=1e-5); near(ev(8.439, HT), 2.23e-15, rel=.003); near(refit(e1, 20.72, HT, s1), .0015, abs=1e-5); near(ev(20.72, HT), 5.48e-15, rel=.003)
near(held(e2, 9.780), -1.63e-4, abs=2e-6); near(held(e2, 9.999), 8.9e-5, abs=2e-6); near(held(e2, 11), 4.5e-4, abs=5e-6); near(held(e2, 14.282), 8.9e-5, abs=1e-6)
near(refit(e2, 25.96, DP, s2), 8.9e-5, abs=1e-6); near(ev(14.282, DP), 3.515e-15, rel=.001); near(ev(25.96, DP), 6.39e-15, rel=.001); near(ev(9.780, DP), 2.41e-15, rel=.003); near(ev(9.999, DP), 2.46e-15, rel=.003)
near(shift(e2, mpf("9.9"))[1] / DP[3], -127, abs=.6)                                                                            # the advance closes the second interval
for f, e, x, p, want, m in ((held, e1, 8.132, (), -.0049, 2.15e-15), (refit, e1, 20.426, (HT, s1), .0015, 5.40e-15), (held, e2, 13.867, (), 8.9e-5, 3.41e-15), (refit, e2, 25.661, (DP, s2), 8.9e-5, 6.32e-15)):
    near(f(e, x, *p, ratio=1), want, rel=.002); near(ev(x, HT if e == e1 else DP), m, rel=.003)                               # mphi = mchi
mr = mpf("1.0714"); hi = -3.7e-5 + 2 * (6.3e-5 ** 2 + (.0011 * float((1 - mr) / (mr * (1 + mr)))) ** 2) ** .5                  # mass ratio 1.0714(11) in place of the Shapiro shape
near(refit(e2, 25.776, DP, mpf(5) / 3), hi, rel=.002); near(ev(25.776, DP), 6.3e-15, rel=.01); near(6.4e-24 / hc * DP[1] / (1 - e2) * cos(mpf("89.35") * pi / 180), .32, abs=.01)
# ---- H. large mchi r_p, eccentric: +C x^(3/2) e^(-x)
def C(e): al = -mpf(64) / 5 * fe(e); ed = -mpf(304) / 15 * e * (1 + mpf(121) / 304 * e * e) / (1 - e * e) ** mpf("2.5"); return mpf(4) / 3 * sqrt(2 * pi * (1 - e) / e) * (1 - e) / (3 * pi * e) * (1 - ed / (1 - e) / al)
u = [held(e1, x, lam=mpf("1e-10") * exp(x), N=400) / (mpf(x) ** 1.5 * exp(-x)) for x in (320, 640)]
near(held(e1, 300.2, lam=mpf("1e-10") * exp(mpf("300.2")), N=250) / (mpf(300.2) ** 1.5 * exp(-mpf("300.2"))), 0, abs=2e-5); near(C(e1), .0309, abs=5e-5); near(C(e2), 10.1, abs=.05); near((2 * u[1] - u[0]) / C(e1), 1, abs=.015)
```

## What it changes

- **`scorecard/gr-limit.md`, Basis:** "every correction carries e^{−mr} or (ω/m)²". For waves and orbits at linear order only the first remains.
- **`scorecard/gr-limit.md`, "Firmer partial":** the quadrupole formula has no correction in (ω/m_χ)². What is left of that route is β. The README repeats it.
- **`scorecard/graviton-mass.md`, "Not done":** "the quadrupole formula from the framework's rules" is done at linear order.
- **`sources/notes/1809.05037.md`, `gr-limit` item:** "3 × 10⁻⁶⁹ for a 100 Hz source" holds for a uniform source (k = 0), as does the last comment in its check block. For the radiated wave the number is 0.
- No kill condition is touched. Whether a verdict moves is the coordinator's decision.

## What was tried and not done

- **Two derivations.** Claude and Gemini each derived Results 1 to 5 without seeing the other's work, and agree. The 1/18 and the cancellation above threshold are Gemini's points. Eccentric orbits, masses derived again and J0737−3039 are Claude's alone.
- **What the linear equations leave out:** quadratic terms with 1/m² (inside T and U of [1, Eq. 5.8]; Step 8 argues where they act), β, post-Newtonian corrections to the Yukawa force, and the field inside the stars. Loops and the width of χ are not touched.
- **Not a timing fit.** The bounds compare published parameters. In J0737−3039 the light ray passes the companion at about 0.3/m_χ, so the Shapiro delay would change too. The mass ratio in its place gives 6.3 × 10⁻¹⁵ eV.
- **Below observable reach:** every item above, at the framework's masses.

## Sources

1. Anselmi 2018, "Fakeons, microcausality and the classical limit of quantum gravity", arXiv:1809.05037v2. **Opened** in full (TeX; equation numbers from the PDF).
2. Anselmi & Marino 2019, "Fakeons and microcausality: light cones, gravitational waves and the Hubble constant", arXiv:1909.12873v2. **Opened** in full (TeX; equation numbers from the PDF).
3. Weisberg & Huang 2016, "Relativistic Measurements from Timing the Binary Pulsar PSR B1913+16", arXiv:1606.02744v1. **Opened** in full (TeX): Table 2, Sec. 5.1.
4. Kramer et al. 2021, "Strong-field Gravity Tests with the Double Pulsar", arXiv:2112.06795v2. **Opened**, text and appendices in full (TeX; equation numbers from the PDF): Eqs. 5, 7, 45, 48 and C8, Table IV.
5. In this repository: `constraints/gr-limit.md`, `constraints/inverse-square-short-range.md`, `proposals/quadratic-gravity-fakeon/proposal.md`, `scorecard/gr-limit.md`, `scorecard/graviton-mass.md`, `development/static-potential.md`, `sources/notes/1809.05037.md`.
