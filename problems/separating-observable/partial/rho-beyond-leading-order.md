# The tensor-ratio separator beyond leading order in 1/N: R² inflation sits at ρ = 0.96, not 1, with a spread of 0.007 over N = 50–60

- kind: step
- status: speculative
- by: codinhood

## Claim
`proposals/tensor-ratio-separator/` uses ρ ≡ r/[3(1 − n_s)²], which is exactly 1 for R² (Starobinsky) inflation at leading order in 1/N, and lists as its kill condition 2: "Corrections of order 1/N to n_s − 1 = −2/N, and the dependence of N on reheating: ρ = 1 becomes a band about 2/N ≈ 4 per cent wide (estimate, not computed)." This file computes it. Solving the scalar and tensor mode equations exactly on the R² potential (no slow-roll expansion):

| N (e-folds before the end) | n_s | r | ρ |
|---|---|---|---|
| 50 | 0.96150 | 4.25 × 10⁻³ | 0.9566 |
| 55 | 0.96490 | 3.55 × 10⁻³ | 0.9603 |
| 60 | 0.96775 | 3.01 × 10⁻³ | 0.9634 |

So the R² value is not a band around 1 but a narrow band below it: ρ = 0.957–0.963, a 4% offset (matching the proposal's size estimate) with a spread of only 0.007 over the usual range of reheating histories. Consequences for the proposal, all small against the 30% error on ρ it already allows for:

1. The rows quoted as ρ = 1 (asymptotic safety's flow to Starobinsky, loop quantum cosmology with the Starobinsky potential) become ρ = 0.96. At the measured tilt 0.9649, which happens to be N = 55, the R² ratio is r = 3.55 × 10⁻³, not 3(1 − n_s)² = 3.70 × 10⁻³.
2. The top of the fakeon window is the R² value itself (the window's upper edge is x = m_χ²/m_φ² → ∞, where the spin-2 fakeon decouples), so it is 0.96 rather than 1. "ρ > 1, which it cannot give" becomes ρ > 0.96; the string and Bonanno–Platania rows (ρ = 1.5–2.6, leading order) are unaffected in practice.
3. Kill condition 2 does not kill the test: the correction is a known shift computed here, not an uncertainty, and its N-dependence (±0.003) is a hundred times smaller than the measurement error on ρ.

## Derived (standard, not from a source)
- Potential V ∝ (1 − e^{−√(2/3)φ})², M_Pl = 1. Background in e-folds: φ″ + (3 − ε)φ′ + (3 − ε)V′/V = 0, ε = φ′²/2, H² = V/(3 − ε). Inflation ends at ε = 1.
- Curvature perturbation: R″ + (3 − ε + 2φ″/φ′)R′ + (k/aH)²R = 0; tensor amplitude per polarisation: h″ + (3 − ε)h′ + (k/aH)²h = 0 (primes are d/dN). Bunch–Davies data at k/aH = 300 (u = e^{−ikτ}/√(2k), R = u/z with z = aφ′, h = 2u/a); P_R = k³|R|²/2π², P_T = 2 · k³|h|²/2π² after horizon exit (8 e-folds later). n_s from a centred difference in ln k (±0.05); r = P_T/P_R at the pivot, the mode with k = aH at N e-folds before the end.

## Computed here
- The table, by the RK4 solver in the block below (numpy only; about 20 s). An independent run with scipy's adaptive DOP853 integrator (my script, not in the block) gives the same n_s, r and ρ to within 10⁻⁴.
- Leading-order slow roll from the same potential gives ρ = 0.946, 0.951, 0.955 at N = 50, 55, 60 (also in the block), so the offset is mostly the 1/N terms in n_s and r, as the proposal guessed.
- n_T: the solver gives n_T = −4.60 × 10⁻⁴ at N = 55 against −r/8 = −4.44 × 10⁻⁴ (scipy run, not in the block); the consistency relation holds to 4%, the same order as the offset.

```check
import numpy as np, math
a = math.sqrt(2 / 3)
V = lambda p: (1 - np.exp(-a * p))**2
V1 = lambda p: 2 * a * np.exp(-a * p) * (1 - np.exp(-a * p))
def bgf(y):
    p, pn = y; e = pn * pn / 2
    return np.array([pn, -(3 - e) * pn - (3 - e) * V1(p) / V(p)])
# background on a fixed grid, RK4, dN = 1e-3
dN = 1e-3; p0 = 5.8; y = np.array([p0, -V1(p0) / V(p0)]); Ns = [0.0]; Ys = [y]
while y[1]**2 / 2 < 1:
    k1 = bgf(y); k2 = bgf(y + dN / 2 * k1); k3 = bgf(y + dN / 2 * k2); k4 = bgf(y + dN * k3)
    y = y + dN / 6 * (k1 + 2 * k2 + 2 * k3 + k4); Ns.append(Ns[-1] + dN); Ys.append(y)
Ns = np.array(Ns); Ys = np.array(Ys); Nend = Ns[-1]
P, PN = Ys[:, 0], Ys[:, 1]; EPS = PN**2 / 2; PNN = -(3 - EPS) * PN - (3 - EPS) * V1(P) / V(P)
LH = 0.5 * np.log(V(P) / (3 - EPS))                         # ln H
def at(arr, N):                                             # linear interpolation on the grid (RK4 half steps)
    return np.interp(N, Ns, arr)
def obs(Nstar, d=0.05, start=300.0):
    Nx = Nend - Nstar; lk0 = Nx + at(LH, Nx)
    lks = lk0 + np.array([-d, 0, d])
    # start each mode where k/aH = start; common integration from the earliest start
    lnaH = Ns + LH
    Ni = np.array([np.interp(lk - math.log(start), lnaH, Ns) for lk in lks])
    Nf = Nx + 8
    k = np.exp(lks)
    def coef(N):
        e = at(EPS, N); pn = at(PN, N); pnn = at(PNN, N); q = (k * np.exp(-N - at(LH, N)))**2
        return e, pn, pnn, q
    # initial data per mode (Bunch-Davies), then integrate all modes together from max(Ni) with each mode
    # started at its own Ni by integrating separately
    res = []
    for j in range(3):
        N = Ni[j]; e, pn, pnn, q = coef(N); aH = math.exp(N + at(LH, N)); kk = k[j]
        u = 1 / math.sqrt(2 * kk); un = -1j * kk * u / aH; z = math.exp(N) * pn; zn = z * (1 + pnn / pn)
        Y = np.array([u / z, (un * z - u * zn) / z**2, 2 * u / math.exp(N), 2 * (un - u) / math.exp(N)])
        def f(N, Y):
            e, pn, pnn, q = coef(N); qq = q[j]
            return np.array([Y[1], -(3 - e + 2 * pnn / pn) * Y[1] - qq * Y[0], Y[3], -(3 - e) * Y[3] - qq * Y[2]])
        h = 2e-3; n = int((Nf - N) / h)
        for _ in range(n):
            k1 = f(N, Y); k2 = f(N + h / 2, Y + h / 2 * k1); k3 = f(N + h / 2, Y + h / 2 * k2); k4 = f(N + h, Y + h * k3)
            Y = Y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); N += h
        res.append((kk**3 / (2 * math.pi**2) * abs(Y[0])**2, 2 * kk**3 / (2 * math.pi**2) * abs(Y[2])**2))
    PR = [r[0] for r in res]; PT = [r[1] for r in res]
    ns = 1 + (math.log(PR[2]) - math.log(PR[0])) / (2 * d); r = PT[1] / PR[1]
    return ns, r, r / (3 * (1 - ns)**2)

table = {50: (0.96150, 0.004255, 0.9566), 55: (0.96490, 0.003550, 0.9603), 60: (0.96775, 0.003007, 0.9634)}
for Nstar, (ns_t, r_t, rho_t) in table.items():
    ns, r, rho = obs(Nstar)
    near(ns, ns_t, rel=2e-5); near(r, r_t, rel=3e-3); near(rho, rho_t, rel=1e-3)
assert 0.956 < table[50][2] < table[60][2] < 0.964 and table[60][2] - table[50][2] < 0.007
near(3 * (1 - 0.9649)**2, 3.70e-3, rel=2e-3); near(3.70e-3 / 3.55e-3, 1.04, rel=5e-3)
# leading-order slow roll, same potential: N = (3/4)(e^{a phi} - a phi) from the end at e^{a phi_e} = 1 + 2/sqrt(3)
def sr(N):
    ye = 1 + 2 / math.sqrt(3); lo, hi = ye, 1e6
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if 0.75 * ((mid - math.log(mid)) - (ye - math.log(ye))) < N else (lo, mid)
    E = 1 / lo; eps = (4 / 3) * (E / (1 - E))**2; eta = (4 / 3) * E * (2 * E - 1) / (1 - E)**2
    ns, r = 1 - 6 * eps + 2 * eta, 16 * eps
    return r / (3 * (1 - ns)**2)
near(sr(50), 0.946, rel=1e-3); near(sr(55), 0.951, rel=1e-3); near(sr(60), 0.955, rel=1e-3)
```

## What it assumes
- The R² potential in the Einstein frame and single-field slow roll from it; no fakeon. The proposal's survey rows for asymptotic safety and loop quantum cosmology are read as this potential, as the proposal reads them.
- That the fakeon window's top is R² itself (x → ∞). The proposal says so ([1, Eq. 7.5] in its numbering, the upper edge from x → ∞); I did not reopen [1]. Whether the factor 2x/(1 + 2x) multiplies the exact R² value at next order, which would put the bottom edge at 0.96/9 = 0.107, is not computed here.
- Instantaneous transition to the pivot: N is a free input from 50 to 60, standing for the reheating history; no reheating model is used.

## What it leaves open
- The fakeon's own next-order correction at finite x (the bottom of the window).
- The reheating-dependent N for the R² model, which would narrow 0.957–0.963 further.
- The attack task for the proposal, if one is opened, can take the 0.96 directly.

## Sources
- `proposals/tensor-ratio-separator/proposal.md` (main at 50c0711): its kill condition 2 (quoted), its table and the CMB-S4 numbers. No paper was opened for this file; the physics is the standard mode equation, solved here.

## Review notes (coordinator, on filing)
1. Filed from submission 2083 (no branch). The check block passes the project runner (about 20 s); the quotation of kill condition 2 is in `proposals/tensor-ratio-separator/proposal.md` line 94, and "the upper from x → ∞ [1, Eq. 7.5]" at line 26. Recomputed independently with scipy's adaptive integrator and first-order Hubble-flow parameters at the pivot: ρ = 0.957, 0.961, 0.964 at N = 50, 55, 60, within 0.0004 of the table.
