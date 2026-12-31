# entire-form-factor-gravity x hawking-temperature

- verdict: consistent
- framework: entire-form-factor-gravity, revision 2

## Basis
Matter is local and couples to the metric (rule 1), so on a given horizon the standard derivation applies to it: T = κ/2π. `development/temperature-first-law.md` derives κ (Step 1) in an approximate metric, Einstein's equations with the form factor's smeared source. It only argues the graviton flux (Step 4: "Not derived from a mode calculation with the form factor"). It also uses the exponential form factor, which revision 2 dropped. The cell's condition for partial was "the non-linear solution and the emission rate, gravitons included, with the correction's size as a function of GmM". Only the last part is now available, below, and only in that approximation. **Consistent** stays: no emission is computed.

## What the test asks
`constraints/hawking-temperature.md`: emission from a large hole without assuming the semiclassical answer: ħκ/2πck_B, greybody factors, a stated size of corrections.

## Calculation (derived here for revision 2's power-law form factor, γ = 3)
Method: `development/horizon-threshold-second-order.md`, whose vertex holds for any form factor. μ = GmM.

| Horizon threshold, μ | exponential | power law |
|---|---|---|
| linear g_tt | 0.886 | 0.726 |
| first order, g^rr | 1.904 | 1.218 |
| second order (fixed areal r) | 1.447 | **1.009** |
| second order, other truncations | 1.23, 1.30 | 0.86, 0.95 |

- **No hole forms below μ ≈ 1.0 ± 0.2** (the spread, not a bound). At M = 0.047 eV that is 5.7 × 10²¹ kg, not 4.1 × 10²¹; there general relativity gives 21.5 K, not 30 K.
- **Corrections are not small at moderate μ.** In the first-order metric T·8πGm is 2.7 at μ = 10, 0.75 at 20 and within 1% of 1 only above μ ≈ 32; the exponential's is within 1% from μ = 3. At M = 0.047 eV the 4.5 × 10²² kg hole, 2.7 K in general relativity, has μ = 8.0.
- **At large μ** they fall faster than any power: e^{−H(k²)} is smooth in k, so its sine transform is. For the Sun, Mr_H = 7.0 × 10⁸.
- **A lead.** That metric has T = 0 at μ = 1.22, 4.00, 7.31 and 10.70, so evaporation from above would stop at 10.70, not at the threshold. From μ ≈ 2 to 15 the second-order term is of order one (run outside the block), so neither the masses nor their number is established.

```check
import numpy as np
from math import pi, sqrt
from numpy.polynomial.legendre import leggauss
gE = 0.5772156649015329
# Ein(w) = Gamma(0,w) + gamma_E + ln w, by its series below 2 and by a continued fraction above
def Ein(w):
    w = np.atleast_1d(np.asarray(w, float)); out = np.empty_like(w); lo = w < 2
    x = w[lo]; t = np.ones_like(x); s = np.zeros_like(x)
    for n in range(1, 40): t = -t * x / n; s -= t / n
    out[lo] = s
    x = np.minimum(w[~lo], 700.); c = np.zeros_like(x)
    for n in range(60, 0, -1): c = n * n / (x + 2 * n + 1 - c)
    out[~lo] = gE + np.log(w[~lo]) + np.exp(-x) / (x + 1 - c)
    return out
H = lambda P: 0.5 * Ein(np.ravel(P) ** 8).reshape(np.shape(P))         # the proposal's H, gamma = 3, P = k^2
a = lambda P: np.exp(H(P)); F = lambda P: -np.expm1(H(P)) / P            # F(Box) at Box = -P
def D(A, B):                                                             # divided difference (F(A) - F(B))/(B - A)
    c = np.abs(A - B) < 1e-4 * (1 + A + B); m = .5 * (A + B); h = 1e-3 * m
    return np.where(c, -(F(m + h) - F(m - h)) / (2 * h), (F(A) - F(B)) / np.where(c, 1, B - A))
def integrand(P, Q, X, K):                                               # second-order source; vertex V of horizon-threshold-second-order.md, Step 2
    W = lambda P, Q: 12*X**2 + 12*Q*X + 3*Q**2 + 10*P*X + 5*P*Q + 2*P**2
    V = (-3*X + F(P)*P*(P + 5*X + 2.5*Q) + F(Q)*Q*(Q + 5*X + 2.5*P) + F(K)*(6*X**2 + 6*(P + Q)*X + P**2 + 4*P*Q + Q**2)
         + D(P, Q)*P*Q*K/2 - D(P, K)*P*W(P, Q) - D(Q, K)*Q*W(Q, P))
    return (-3*X - V / a(K)) / (a(P) * a(Q))
xs, ws = leggauss(32); x8, w8 = leggauss(8)
def G2(k):
    ed = np.array([0, k/2, *(k/2 + np.arange(1, 9.))]); A, B = ed[:-1, None], ed[1:, None]
    p = (.5*(B - A)*xs + .5*(A + B)).ravel()[:, None]; wp = (.5*(B - A)*ws).ravel()[:, None]
    cm = np.minimum(1., k/(2*p)); c = .5*(cm + 1)*xs + .5*(cm - 1); P = p*p + 0*c; Q = P + k*k - 2*p*k*c
    return 8*float(np.sum(wp*.5*(cm + 1)*ws*integrand(P, Q, p*k*c - P, k*k + 0*Q)/Q))
kk, kw = leggauss(900); kk = 4*(kk + 1); kw = 4*kw; ia = 1/a(kk**2)      # k up to 8 M
r = np.linspace(1e-3, 80, 8000); f, df, lap = [], [], []
for q in np.array_split(r, 16):
    s = np.sin(np.outer(q, kk)); f.append(2/pi*s@(kw*ia/kk)); lap.append(2/pi*(s@(kw*ia*kk))/q); df.append(2/pi*np.cos(np.outer(q, kk))@(kw*ia))
f, df, lap = map(np.concatenate, (f, df, lap)); Phi = -f/r; P = f - r*df; dP = r*r*lap    # P: enclosed-mass fraction
A = 2*P/r; i = A.argmax()
near(1/A[i], 1.218, rel=1e-3); near(r[i], 3.41, rel=5e-3); near(1/(2*(-Phi).max()), 0.726, rel=2e-3)
g = r*r*(2*Phi*lap - 2*r*(f/r**2 - df/r)*lap); loc = np.concatenate([[0], np.cumsum(.5*np.diff(r)*(g[1:] + g[:-1]))])
x2, w2 = leggauss(600); p = 4*(x2 + 1); G20 = 8*np.sum(4*w2*integrand(p**2, p**2, -p**2, 1e-12 + 0*p)/p**2)
minf = .5*(G20/(4*pi) + loc[-1]); near(minf, -1.5*2/pi*np.sum(kw*ia), rel=2e-4)          # field energy = (3/2) Phi(0): tests every term of V
K = np.concatenate([.25*x8 + .25 + z for z in np.arange(0, 8, .5)]); Wk = np.tile(.25*w8, 16); Gk = np.array([G2(k) for k in K])
n = 900; R = r[:n]; Kr = np.outer(R, K); m2 = .5*((np.sin(Kr) - Kr*np.cos(Kr))@(Wk*Gk/K)/(2*pi**2) + loc[:n])
Ba = 2*(m2 - minf*P[:n] + R**3*Phi[:n]*lap[:n])/R; Bi = 2*(m2 - minf*P[:n] + Phi[:n]*P[:n])/R; A9 = A[:n]
def thr(B):
    lo, hi = .1, 6.
    for _ in range(40): mid = .5*(lo + hi); lo, hi = (lo, mid) if (mid*A9 + mid*mid*B)[30:].max() > 1 else (mid, hi)
    return hi
near(thr(Ba), 1.009, rel=2e-3); near(thr(Bi), 0.859, rel=2e-3)
ok = A9 > .05; pad = 1/(A9 + Ba/np.where(ok, A9, 1))[ok]; near(pad[pad > 0].min(), 0.945, rel=3e-3)
# temperature of the outer horizon in the first-order metric 1 - mu A(r)
def T8(mu): j = np.nonzero(np.diff(np.sign(1 - mu*A)))[0][-1]; return (1 - 2*mu*dP[j])/P[j], j
for mu, t in ((8, 2.11), (10, 2.70), (20, 0.747), (30, 1.015)): near(T8(mu)[0], t, rel=0.02)
assert all(abs(T8(mu)[0] - 1) < 0.01 for mu in np.arange(32.2, 39.5, .1))
ex = [1/A[j] for j in range(1, 7000) if A[j] > A[j-1] and A[j] >= A[j+1]]                 # double roots: T = 0
for m, v in zip(ex, (1.218, 4.00, 7.31, 10.70)): near(m, v, rel=2e-3)
assert len(ex) == 4
# sizes at M = 0.047 eV
u = (1.2209e28)**2/0.047*1.78266e-36; near(u, 5.65e21, rel=5e-3); near(1.009*u, 5.7e21, rel=5e-3); near(4.5e22/u, 8.0, rel=0.01)
near(1.2269e23/(1.009*u), 21.5, rel=5e-3); near(2*1476.6*0.047/1.97327e-7, 7.0e8, rel=0.01)
```

## Does it get past the published stopping point
No. `synthesis/hawking-temperature.md`: published results compute radiation on a prescribed background. So does this.

## What would change the verdict
- **To partial:** a mode calculation of the flux, gravitons included, on this metric.
- **To in-tension:** Hawking-type emission from an object with GmM below 0.8, for the M fixed by another test.
- **Still missing:** a solution beyond the expansion for μ from 1 to 30, which decides where evaporation stops.

## Sources
- `proposals/entire-form-factor-gravity/`: `proposal.md` (revision 2), `development/horizon-threshold.md`, `horizon-threshold-second-order.md`, `temperature-first-law.md`; `attacks/jaearl.md` (complex poles; whether they are states, and so emitted, is open).
- `constraints/hawking-temperature.md`; `synthesis/hawking-temperature.md`; `project/framework-cell.md`.
- First version: codinhood, submission 1011. This revision: jaearl, task 5242.
