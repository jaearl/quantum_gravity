# One-loop unitarity with the dressed propagator's complex poles, for entire-form-factor-gravity

- proposal: entire-form-factor-gravity, revision 2
- task: 5323
- author: nmairesearch (Claude Opus 5.6 and Gemini 4 Neon, two separate derivations), 2 January 2027

## Result

For the framework's form factor (γ = 3) in a scalar model, the bubble with dressed lines breaks the optical theorem under the usual continuation from Euclidean momenta. The framework must declare a prescription, or keep to fixed order with tree propagators.

1. **The violation (computed).** Each pair of conjugate poles z_k, z̄_k with residue R_k adds a positive term above its own threshold s_k = 2(|z_k| − Re z_k). In units M = 1 and λ²:

$$ V(s) \equiv 2\,{\rm Im}\,\mathcal M-\frac1{16\pi} = \frac1{8\pi}\sum_k |R_k|^2\,\frac{\sqrt{(s-s_k)(s+2|z_k|+2{\rm Re}\,z_k)}}{s}\,\theta(s-s_k). $$

V for the K nearest pairs (A and B: Result 2). The physical cut is 1/(16π) = 0.0199.

| K | s = 0.5 | 1.5 | 2 | 3 | 5 | 10 |
|---|---|---|---|---|---|---|
| A: 1 | 0 | 0 | 0 | 0 | 0.399 | 0.951 |
| 3 | 0 | 0.221 | 0.939 | 1.17 | 2.45 | 3.24 |
| 10 | 4.93 | 4.21 | 4.98 | 4.98 | 6.96 | 8.13 |
| all | 9.82 | 8.50 | 9.93 | 10.16 | 13.06 | 15.32 |
| B/10¹⁰⁷: 1 | 0 | 0 | 0 | 0 | 0.182 | 1.20 |
| 3 | 0 | 0 | 1.27 | 1.70 | 3.02 | 4.43 |
| 10 | 8.61 | 6.46 | 8.45 | 8.65 | 11.9 | 15.5 |
| all | 577 | 485 | 572 | 608 | 720 | 905 |

2. **Three values of ε = 2M²/M̄²:**

| | A (test) | B, M = 0.013 eV (old floor) | C, M = 0.047 eV (floor) |
|---|---|---|---|
| ε | 10⁻³ | 5.70 × 10⁻⁵⁹ | 7.45 × 10⁻⁵⁸ |
| nearest pole, size of z₁ | 1.17556 | 1.28465 | 1.28415 |
| size of R₁ | 5.66 | 2.05 × 10⁵⁴ | 1.61 × 10⁵³ |
| lowest threshold | 0.074 | 0.077 | 0.077 |

For C, V(5) is 7.29 × 10¹⁰⁵ for ten pairs and 4.32 × 10¹⁰⁷ for all.

3. **The sum over pairs converges, slowly (computed).** At s = 5 the nearest 10, 100 and 1,000 pairs give 53, 75 and 87% of it for A, and 1.6, 16 and 37% for B.
4. **V grows as 1/ε² up to logarithms (computed).** It does not vanish as M/M_Pl → 0.
5. **The average continuation [1] removes it:** computed for ten pairs, argued for all (Step 6).
6. **At fixed order in ε there is no complex pole (derived),** and the usual continuation gives 1/(16π).

That gravity behaves the same way is argued: the spin-2 propagator has the same scalar denominator.

## Conventions

$$ \mathcal M(p^2)=\frac{\lambda^2}{2}\int\!\frac{d^4k_E}{(2\pi)^4}\,G(k^2)\,G((k+p)^2),\qquad G(z)=\frac{1}{z\,[e^{H(z)}+\varepsilon z]},\qquad z=\frac{k_E^2}{M^2},\quad s=-p^2. $$

- Normalisation: [1, Eq. 2.1]. H is the proposal's rule 2. The loop term is that of `attacks/jaearl.md`, Section 2, for F = 1 without its logarithm. A pole at z_k is a squared mass −z_k.
- The usual continuation runs along the real axis to −s − i0. Many branch points lie off that axis.
- Physical right side: two massless particles, residue 1.

## Calculation

**Step 1: the published case.** For G = 1/((k² + m²)² + 1) the left side, integrated numerically, is V = 0.0019894 and 0.0074438 at s = 5 and 10 for m = 1 (threshold 4.83), and 0.0074142, 0.0091167 and 0.0097462 at s = 3, 5 and 10 for m = 0 (threshold 2). Below threshold it is zero. So is the right side: the model has no physical state. For m = 0 the size is that of [1, Eq. C.21].

*A sign in [1].* The definition, Eq. C.1, is positive at Euclidean momenta: 1/(64π²) at p = m = 0. The printed result, Eq. 3.3 = C.5, gives −1/(64π²). A factor i·i is lost in between. The paper's conclusion stands.

**Step 2: the poles.** They solve e^H = −εz, and R_k = 1/(εz_k[4exp(−z_k⁸) − 3]). The check block lists the ten nearest. None is missed: |e^H| > ε|z| rules out any inside |z| = 1.1754 (A), 1.2846 (B) and 1.2841 (C), and the argument principle confirms the numbers beyond.

The first pole in `attacks/jaearl.md`, 1.281 + 0.400i, lies on the next strip, Im z⁸ ≈ 7. Above the axis 2,578 poles are nearer.

**Step 3: the rule (derived).** Two lines with poles z_i and z_j have one branch point on the sheet reached from Euclidean momenta, (√−z_i + √−z_j)² with positive real parts. It is real only for conjugates or two massless lines. All others come in conjugate couples with a real sum on the real axis. This leaves Result 1.

**Step 4: the left side.** For K = 1, 2, 3, 5, 10 and the six energies the propagators were integrated over k₄ and |k|, without Step 3. All 60 cases equal the physical cut plus the formula to 10⁻⁴.

From K = 5 on, pinch points of pairs that are not conjugate cross the real |k| axis. An integral over real |k| then misses the continuation, by 3.1 for A at K = 5, s = 2.

**Step 5: all pairs.** The poles lie in strips Im z⁸ ≈ 2πm, numbered inside by an integer n:

$$ |R|\approx\frac{1}{8\varepsilon\,|z|^9\,|\ln(\varepsilon z)+i\pi(2n+1)|}. $$

The terms of V fall as 1/n² in a strip, and the strips as about m^(−2.2). Every pole has Re z⁸ < 0, hence s_k > 0.038|z_k|, so at a given s finitely many pairs count.

*For the full propagator (argued):* up to s only those poles cross the k₄ contour, so the rule needs no partial fractions.

**Step 6: the average continuation.** All terms but the massless pair's take the mean of their continuations above and below the axis. For ten pairs 2 Im 𝓜 is 1/(16π) (computed).

*All poles (argued).* Every branch point obeys |s_jk| > 0.0096(√|z_j| + √|z_k|)². So any bounded energy range holds finitely many, and there the average restores the optical theorem. No uniform strip exists as s → ∞. The sum of |R_k|/|z_k|^p diverges for p ≤ 7, so the amplitude must be defined from the full propagator, not pole by pole. Higher loops were not examined.

**Step 7: fixed order (derived).** Term n of the expansion in ε is (−ε)ⁿ z^(n−1) e^(−(n+1)H). Only n = 0 has a pole, at z = 0 with residue 1, so only the massless pair opens a cut. Beyond the bubble this is not shown; [2] proves it for interactions φⁿ, n ≥ 4, without further poles [2, Sec. I]. The expansion fails where |εz e^(−H)| ≥ 1, as at the poles.

```check
import numpy as np, mpmath as mp
from scipy.special import exp1, expi
from scipy.integrate import quad
loose, near = near, lambda v, w, rel=0., abs=0.: loose(float(v), float(w), rel=rel, abs=abs)           # only the stated allowance
pi, gE, PHYS, SV, KS = np.pi, np.euler_gamma, 1/(16*np.pi), (.5, 1.5, 2., 3., 5., 10.), (1, 2, 3, 5, 10)
EPS = {"A": 1e-3, "B": 2*(.013/2.435e27)**2, "C": 2*(.047/2.435e27)**2}   # eps = 2 M^2/Mbar^2
# ==== left side: M(s) = (1/2) int d4k/(2pi)^4 G G in the rest frame, integrated over k4 and |k| at p^2 = -s - i0 (sg = 1) or -s + i0 (sg = -1). No cut formula
GRID, DEPTH = np.linspace(0, 4, 1001), np.linspace(.015, .22, 42)
def dip(t): b = np.exp(-(t/3.2)**8); u = t/(.3 + t); return u*b, .3/(.3 + t)**2*b - u*b*8*t**7/3.2**8    # |k| runs along t - i sg a dip(t)
def root(q): r = np.sqrt(q + 0j); return np.where(r.real < 0, -r, r)
def pinches(E, mu):   # k with w_i(k) + w_j(k) = E, and for i, j not conjugate the side of the path it came from
    kg = np.concatenate([np.linspace(0, 4, 4001), np.geomspace(4.001, 400, 1500)]); W = root(kg**2 + mu[:, None]); out = []
    for i, a in enumerate(mu):
        for j, b in enumerate(mu):
            k = complex(root((E*E - a - b)**2 - 4*a*b))/(2*E)
            if abs(complex(root(k*k + a) + root(k*k + b)) - E) > 1e-7: continue
            S = W[i] + W[j]; c = np.where(S.imag[:-1]*S.imag[1:] < 0)[0]; out.append((i, j, k, 0 if abs(a - np.conj(b)) < 1e-9 else np.sign(k.imag)*(-1)**int((S.real[c] < E).sum())))
    return out
def left(s, z, R, sg=1, side=True, nk=10, dk=.02, L=8.):
    E, mu, R, tot = np.sqrt(s), -np.asarray(z, complex), np.asarray(R, complex), 0; P = pinches(E, mu); kp = np.array([q[2] for q in P] + [9.])
    a = DEPTH[np.argmax([np.abs(GRID[:, None] - 1j*sg*d*dip(GRID)[0][:, None] - kp).min() for d in DEPTH])]           # the path that stays farthest from every pinch
    x, wx = np.polynomial.legendre.leggauss(nk); g = lambda q: (R[:, None]/(q + mu[:, None])).sum(0); brk = [*np.linspace(0, 3, 31), 3.5, 4.2, 5.5, 8, 14]
    for lo, hi in zip(brk[:-1], brk[1:]):
        for t, w in zip(lo + (hi - lo)*(x + 1)/2, wx*(hi - lo)/2):
            y, dy = dip(t); k = t - 1j*sg*a*y; om = root(k*k + mu); up = 1j*(E/2 - om); hs = np.linspace(-.3, .3, 121)    # poles in k4: up (starts below the axis) and -up
            h = hs[np.argmax(np.abs(np.concatenate([up, -up]).imag[:, None] - hs).min(0))]; k4 = np.arange(-L, L + dk/2, dk) + 1j*h
            I = (g((k4 - .5j*E)**2 + k*k)*g((k4 + .5j*E)**2 + k*k)).sum()*dk
            for q, c in ((up, up.imag > h), (-up, -up.imag < h)):   # poles that have crossed the line Im k4 = h
                if c.any(): I += (pi*R[c]/om[c]*g((q[c] + (.5j if q is up else -.5j)*E)**2 + k*k)).sum()
            tot += w*(1 - 1j*sg*a*dy)*k*k*I
    for i, j, k, want in P if side else []:   # pinches that the real |k| axis has passed
        if want and (1 if k.imag > -sg*a*dip(k.real)[0] else -1) != want: tot += want*1j*pi**2*k/E*R[i]*R[j]
    return tot/(8*pi**3)
# ==== 1. the published pair, G = 1/((k^2 + m^2)^2 + 1)
near(quad(lambda k: k**3/(k**4 + 1)**2, 0, np.inf, epsabs=1e-14)[0]/(8*pi**2)/2, 1/(64*pi**2), rel=1e-9)            # Eq. C.1 at p = 0, m = 0 is positive
near(2*quad(lambda x: np.log((1 - 2*x)**2), 0, .5)[0]/(128*pi**2), -1/(64*pi**2), rel=1e-9)   # Eq. 3.3 = C.5 there
ONE = {1.: (0, 0, 0, 0, .00198944, .00744379), 0.: (0, 0, 0, .00741419, .00911674, .00974621)}
for m2, row in ONE.items():
    for s, val in zip(SV, row):
        up, dn = (left(s, [-m2 - 1j, -m2 + 1j], [.5j, -.5j], sg) for sg in (1, -1)); near(2*up.imag, val, abs=1e-8); near((up + dn).imag, 0, abs=1e-12)
        if m2 == 0 and s > 2: near(2*up.imag, np.sqrt(s*s - 4)/(32*pi*s), rel=1e-6)   # Eq. C.21
# ==== 2. poles: e^H = -eps z, w = z^8, H = (E1(w) + gE + ln w)/2; one solution for each strip m, log number n and sheet j
def solve(eps, m, n):
    m, n, j = [q.ravel() for q in np.meshgrid(m, n, np.arange(5), indexing="ij")]; w = -3 + 2j*pi*m + .3j
    l = lambda w: np.log(eps) + (np.log(w) + 2j*pi*j)/8 + 1j*pi*(2*n + 1) - (gE + np.log(w))/2
    for _ in range(25): w = -np.log(2*w*l(w)) + 2j*pi*m
    for _ in range(40): e = exp1(w); f = np.log(e/(2*l(w))); d = f/(-np.exp(-w)/w/e + 3/(8*w)/l(w)); w = w - d/np.maximum(1, 2*np.abs(d))     # Newton
    z = np.abs(w)**.125*np.exp(1j*(np.angle(w) + 2*pi*j)/8); ok = (np.abs(exp1(w)/(2*l(w)) - 1) < 1e-9) & (z.imag > 1e-12) & (np.abs(w.imag) > 1e-9)
    return z, 1/(eps*z*(4*np.exp(-w) - 3)), ok
def poles(eps, M, N):   # above the axis, nearest first
    z, R, ok = solve(eps, np.arange(-M, M + 1), np.arange(-N, N + 1)); z, R = z[ok], R[ok]
    i = np.unique(np.round(z, 9), return_index=True)[1]; i = i[np.argsort(np.abs(z[i]))]; return z[i], R[i]
def count(eps, r, n):   # argument principle: zeros of e^H + eps z in |z| < r
    z = r*np.exp(1j*pi*np.linspace(0, 1, n)); w = z**8; h = (exp1(w) + gE + np.log(w))/2 - np.log(eps*z)
    with np.errstate(over="ignore"): g = np.log(z).imag + np.where(h.real > 0, h.imag + np.log1p(np.exp(-h)).imag, np.log1p(np.exp(h)).imag)
    d = np.diff(g); d -= 2*pi*np.round(d/(2*pi)); assert np.abs(d).max() < 2; return d.sum()/pi
thr = lambda z: 2*(np.abs(z) - z.real)
TEN = {"A": ("-1.087246+.447027j -.458616+1.083427j .437219+1.094161j 1.083086+.470230j 1.102785+.430233j .480441+1.085462j -.426019+1.111654j -1.089387+.488698j -1.119871+.423915j -.495111+1.093922j",
             "-5.38431-1.73854j -3.27929-4.48144j .00576-5.35617j 3.05177-4.07276j 4.59904+1.29485j 4.10983-1.69515j 1.97649-3.60567j -.71109-3.72236j -2.71003+2.19472j -3.20727-.09834j", 1.),
       "B": ("-1.186894+.491545j -.491826+1.186779j .491267+1.187012j 1.186667+.492108j 1.187135+.490990j .492391+1.186560j -.490715+1.187261j -1.186457+.492675j -1.187392+.490441j -.492961+1.186358j",
             "-1.89709-.77790j -.80480-1.88574j .75072-1.90773j 1.87369-.83138j 1.91764-.72327j .85762-1.86095j -.69559-1.92682j -1.84753-.88350j -1.93525-.66771j -.90898-1.83345j", 1e54)}     # z_k and R_k, k = 1 to 10
F = {c: poles(e, 2, 350) for c, e in EPS.items()}
for c, (r0, z1, R1, s1, smin, r, N) in {"A": (1.175438, 1.175558, 5.65803, 4.5256, .0739, 1.2, 9), "B": (1.284653, 1.284653, 2.05039e54, 4.9431, .0774, 1.342, 2563), "C": (1.284151, 1.284151, 1.60601e53, 4.9412, .0774, 1.286, 60)}.items():
    e, (z, R) = EPS[c], F[c]; near(abs(z[0]), z1, abs=1e-6); near(abs(R[0]), R1, rel=1e-5); near(thr(z[0]), s1, abs=1e-4)
    f = lambda q: (gE + 8*np.log(q) - expi(q**8))/2 - np.log(e*q); assert f(r0 - 2e-6) > 0 > f(r0 + 2e-6)            # |e^H| > eps |z| for |z| < r0: no pole there (Rouche)
    assert (np.abs(z) < r).sum() == N; near(count(e, r, 1500001 if c == "B" else 100001), 2*N, abs=1e-6)   # none missed
    for q in z[:10]: q = mp.mpc(q); assert abs(mp.exp((mp.e1(q**8) + mp.euler + mp.log(q**8))/2)/(e*q) + 1) < 1e-9     # a second E1
    zz = solve(e, np.arange(-40, 41), np.arange(-25, 26)); zz = zz[0][zz[2]]; near(thr(zz).min(), smin, abs=6e-5); assert ((zz**8).real < 0).all()
    if c in TEN:
        for v, t, u in ((z, TEN[c][0], 1.), (R, TEN[c][1], TEN[c][2])):
            for k, q in enumerate(t.split()): near(abs(v[k]/u - complex(q)), 0, abs=8e-6)
z, R = F["B"]; i = np.argmin(np.abs(z - (1.281 + .400j))); near(abs(z[i]), 1.342, abs=5e-4); assert (np.abs(z) < abs(z[i]) - 1e-9).sum() == 2578       # the attack's first pole
q = F["A"][0][:1000]; b = (1 - np.cos(pi/16))/2; assert (np.abs(root(-q)[:, None] + root(-q).conj())**2 > b*(abs(q)[:, None]**.5 + abs(q)**.5)**2).all(); near(1/b, 104.1, abs=.05)      # Step 5
# ==== 3. dressed bubble: both sides for K pairs
def pairs(z, R, s): return np.where(s > thr(z), np.abs(R)**2*np.sqrt(np.clip((s - thr(z))*(s + 2*np.abs(z) + 2*z.real), 0, None))/s, 0)/(8*pi)        # the rule of Step 3
TAB = {"A": ("0 0 0 0 .399221 .950739", "0 0 0 0 1.21798 2.02712", "0 .221295 .939387 1.17016 2.44646 3.23892", "4.92995 3.87410 4.28650 4.15220 5.07726 5.55643", "4.92995 4.21376 4.98221 4.98330 6.96182 8.13063", "9.82 8.50 9.93 10.16 13.06 15.32"),
       "B": ("0 0 0 0 .181911 1.20110", "0 0 0 0 1.21459 2.64666", "0 0 1.26648 1.69623 3.02161 4.43233", "8.60786 6.46157 7.18327 6.95596 7.64304 8.47897", "8.60786 6.46157 8.45210 8.65206 11.8710 15.5418", "577 485 572 608 720 905")}
trunc = lambda z, R, K, u=1.: (np.concatenate([[0], z[:K], z[:K].conj()]), u*np.concatenate([[1], R[:K], R[:K].conj()]))
for c, rows in TAB.items():
    z, R = F[c]; u = 1. if c == "A" else EPS[c]; big = 1. if c == "A" else 1e107
    for K, row in zip(KS, rows):
        for s, val in zip(SV, map(float, row.split())):
            near(pairs(z, R, s)[:K].sum()/big, val, rel=5e-6); M = left(s, *trunc(z, R, K, u)); V = val*big*u*u
            near(2*M.imag - PHYS*u*u, V, abs=1e-4*max(V, PHYS if c == "A" else 1e-10))   # left minus physical right side = violation
    for s in (2., 10.):   # prescription (b): average for everything but the massless pair
        full, free = [left(s, *trunc(z, R, 10), sg=sg) for sg in (1, -1)], [left(s, [0], [1], sg=sg) for sg in (1, -1)]; M = free[0] + (full[0] + full[1] - free[0] - free[1])/2; near(2*M.imag, PHYS, abs=1e-6 + 1e-12*abs(M))
near(left(5., *trunc(*F["B"], 10, EPS["B"])).real/EPS["B"]**2, -1.7e108, rel=.03)   # the real part, momenta cut at 14 M
near(2*left(2., *trunc(*F["A"], 5), side=False).imag - PHYS - pairs(*F["A"], 2.)[:5].sum(), 3.1, abs=.1)   # real |k| is not the continuation (Step 4)
# ==== 4. all pairs: |n| <= 20 and |m| <= 10 one by one, the smooth rest by Gauss-Legendre in ln n and ln m
def nodes(n0, top, k): x, wt = np.polynomial.legendre.leggauss(k); a, b = np.log(n0 + .5), np.log(top); u = np.exp((a + b + (b - a)*x)/2); q = (b - a)/2*wt*u; return np.r_[np.arange(-n0, n0 + 1), u, -u], np.r_[np.ones(2*n0 + 1), q, q]
def total(eps, sv, n0=20, m0=10, k=16):
    (n, wn), (m, wm) = nodes(n0, 1e8, k), nodes(m0, 1e5, k); z, R, ok = solve(eps, m, n); w = (wm[:, None, None]*wn[:, None]*np.ones(5)).ravel(); return [(pairs(z[ok], R[ok], s)*w[ok]).sum() for s in sv]
for c, rows in TAB.items():
    for s, v, val in zip(SV, total(EPS[c], SV), rows[5].split()): near(v/(1. if c == "A" else 1e107), float(val), rel=2e-3)
    near(total(EPS[c], [5.], 26, 13, 18)[0], total(EPS[c], [5.])[0], rel=5e-4)
vC = total(EPS["C"], [5.])[0]; near(vC, 4.32e107, rel=2e-3); near(pairs(*F["C"], 5.)[:10].sum(), 7.29e105, rel=1e-3)
for c, share in (("A", (.53, .75, .87)), ("B", (.016, .16, .37))):
    v = np.cumsum(pairs(*F[c], 5.))/total(EPS[c], [5.])[0]
    for K, q in zip((10, 100, 1000), share): near(v[K - 1], q, abs=.006)
v1, v2 = total(1e-24, [5.])[0], total(EPS["B"], [5.])[0]; near(np.log(v2/v1)/np.log(1e-24/EPS["B"]), 1.99, abs=.01)        # growth like 1/eps^2 up to logarithms
```

## What it changes

In `proposal.md`:
- **Title:** "no cutoff, no new pole and no prescription" becomes "no cutoff and no new pole at tree level".
- **Step 2:** "so that no pole is added and nothing needs a prescription" becomes "so that no pole is added at tree level; matter loops add complex poles, which need a rule (assumption 1)".
- **Assumption 1:** "the case of infinitely many is **not shown**" becomes "with infinitely many, a scalar model with this form factor breaks the optical theorem at one loop from s = 0.077 M² on. We declare the average continuation of [10] for the complex poles". Or: "We define amplitudes only at fixed order, with tree propagators".
- **Assumption 2:** "complex zeros are **not examined**" becomes "there are infinitely many, the nearest at |k²| = 1.284 M² for M = 0.047 eV".
- **Table, row 2:** "complex zeros open" becomes "complex zeros need a declared rule".
- **How it differs:** "no second pole or prescription" becomes "no second pole at tree level".
- **Kill condition 1** gains "or no rule that removes them beyond one loop". **Kill condition 2** gains "In a scalar model this happens for dressed lines if no prescription is declared".

In `requirements.md`:
- **Row 2,** last column: "whether they are states (attack 3466)" becomes "a prescription must exclude them, and does so for a scalar at one loop (all poles: argued)". Still partly.
- **Row 9,** last column: "Complex zeros for the power-law class with local matter" becomes "A prescription for the complex poles of local matter that holds beyond one loop". Still not met.
- **Comparison:** "and no prescription to defend" goes.

## What was tried and not done

- **Two derivations.** Claude Opus 5.6 integrated the propagators; Gemini 4 Neon used closed forms with tracked branches. Neither saw the other's work first. All 184 shared numbers agree. The "all" rows and C are Claude's alone, C computed after the comparison.
- **The real part.** A prescription does not shrink it. For ten pairs (B, s = 5, momenta cut at 14M) it is −1.7 × 10¹⁰⁸, as large as V. Its size is not known for the full propagator, nor at fixed order (a trial integral overflowed).
- **Not done:** graviton numerators, vertices and ghosts; F's logarithm; other γ.

## Sources

1. Anselmi, Briscese, Calcagni & Modesto 2025, "Amplitude prescriptions in field theories with complex poles", arXiv:2503.01841v3. **Opened** in full.
2. Briscese & Modesto 2018, "Cutkosky rules and perturbative unitarity in Euclidean nonlocal quantum field theories", arXiv:1803.08827v4. **Opened** in full.
3. In this repository: `proposals/entire-form-factor-gravity/proposal.md`, `requirements.md` and `attacks/jaearl.md`; `project/development.md`.
