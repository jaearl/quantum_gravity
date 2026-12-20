# What the two-line force measurement costs: noise, probe mass and time extent

- kind: step
- status: speculative
- by: codinhood

## Claim
The two-mass estimators proposed for causal dynamical triangulations (CDT) compare the pair average ⟨W₁W₂⟩ with ⟨W₁⟩⟨W₂⟩. This file works out their statistical noise and the time extent they need. No estimate of either was found in the repository.

1. **Noise (derived; tested in two dimensions).** For N independent pairs of uncorrelated lines, the error of ln C = ln[⟨W₁W₂⟩/(⟨W₁⟩⟨W₂⟩)] is (e^s − 1)/√N, where e^s = ⟨W²⟩/⟨W⟩². For W = e^(−mL) with Gaussian L, s = m²V, with V(T) the variance of one line's length.
2. **The signal is a correlation coefficient (derived).** At lowest order ln C = m²K, with K = Cov(L₁, L₂). So an n-sigma detection needs N = n²[(e^s − 1)/(sρ)]², with ρ = K/V. This is smallest as s → 0, where it is n²/ρ² and the mass drops out. Heavy probes only add noise: the factor is 3.0 at s = 1, 10 at s = 2 and 180 at s = 4. It is better to measure Cov(L₁, L₂) itself than e^(−mL).
3. **Size (conditional).** If K = GT/r with G = 0.23a² [1] and V = cT, then ρ = G/(cr). A 3σ signal at r = 4a needs 144 independent pairs if c = 0.23a, and 2,700 if c = 1a. Fixing the exponent of 1/r to ±0.25 from r = 4a and 8a needs 2,700 or 50,000, and five times that if the part that does not grow with T is removed with a second time extent. c has not been measured in CDT.
4. **The slab of `cdt-spherical-force` is too short, at every lattice size (derived, flat-space kernel).** Its "less than 5% variation" slab lasts T = 0.369R, and its separations are 0.2 ≤ r/R ≤ 0.8, so T/r is between 1.84 and 0.46. For lines of finite length the force it extracts is 0.95, 0.79, 0.63 and 0.52 of Gm₁m₂/r² at r/R = 0.2, 0.4, 0.6 and 0.8. This deficit is larger than the geometric excess the proposal corrects (1% to 12%) and has the opposite sign. It depends only on ratios to R, so a larger lattice does not remove it. The finite-T kernel has to be fitted in place of a plateau.

## Read in the sources
- [1, Sec. 7]: "we obtain $G\approx 0.23 a^2$" and "$R=3.1 a$", at N₄⁽⁴'¹⁾ = 160,000.
- [2, Sec. 4]: Eqs. 4.27–4.33 expand ⟨e^(−μ₁L₁)e^(−μ₂L₂)⟩ and exponentiate it, so that T V(r) is the product of the renormalised masses times ⟨L₁L₂⟩ connected (the sign is garbled in the extracted text). "If the correlation is positive, then the potential should be attractive." Eqs. 4.13–4.16 obtain the Newtonian potential from a double time integral of 1/((τ − τ′)² + R²) over two lines of length T (prefactors garbled; I fix mine by the limit GT/r).
- [2, Sec. 6]: 1100 configurations for each k on a 16⁴ lattice. Beyond 5 average lattice spacings "the errors become quite large", and the potential "tends to be drowned in the statistical noise".
- [3, Technical setup]: a recent four-dimensional CDT run at κ₀ = 2.2, Δ = 0.6 with 80k, 160k and 320k (4,1)-simplices: "In total, we calculated for each case 5000 (2000 for $N_\text{simp}=320$k" (and 500 for an appendix study) configurations. This is twice the volume used in `lattice-size-for-the-slice-force` [4], which did not survey later papers.
- [5], the proposal: a slab with "less than 5% variation in spatial volume", 0.2 ≤ r/R ≤ 0.8, "Require a T plateau", and a probe spread "much smaller than r".

## Computed here
**Noise.** Put wᵢ = Wᵢ/⟨Wᵢ⟩. To first order the error of ln C per pair is the standard deviation of w₁w₂ − w₁ − w₂, which equals that of (w₁ − 1)(w₂ − 1). For independent lines its variance is (⟨w²⟩ − 1)² = (e^s − 1)². No Gaussian assumption enters here.

**Test.** Two-dimensional causal triangulations, sampled as in `wilson-line-without-a-force` [6]: mean slice length 24, 600 configurations per T (12 chains of 50, 300 sweeps apart; lag-1 autocorrelation of the mean excess at most 0.02 in size). W is that file's sum over once-winding loops. Pairs are 8 edges apart on one slice. Brackets are jackknife errors over chains.

| T | s, m = 0.25 | measured/(e^s − 1) | s, m = 0.5 | measured/(e^s − 1) | s, m = 1 | measured/(e^s − 1) |
|---|---|---|---|---|---|---|
| 10 | 0.202(6) | 0.96(2) | 0.68(1) | 1.02(4) | 1.75(5) | 0.97(26) |
| 20 | 0.263(4) | 0.90(3) | 0.75(1) | 0.89(4) | 1.95(8) | 1.06(20) |
| 40 | 0.351(10) | 1.00(8) | 0.95(3) | 1.01(31) | 2.53(9) | 0.84(19) |

"Measured" is the per-pair error of ln C. The formula holds to about 10%, although the pairs are weakly correlated. At m = 1 one pair carries an error of 5 to 10 in ln C.

For the shortest loop through an edge (the heavy limit of [6]):

| T | V = Var L | Cov at 8 edges | effective pairs per configuration | pairs available |
|---|---|---|---|---|
| 10 | 9.2(3) | 0.4(2) | 14(1) | 231 |
| 20 | 7.5(2) | 1.1(2) | 8(1) | 441 |
| 40 | 8.8(2) | 2.8(2) | 6.2(6) | 851 |

- Averaging over all pairs of a configuration gains a factor of 6 to 14, not hundreds (variance of the single-pair product over the variance of its configuration mean). N in the claim counts these effective pairs.
- V does not grow in proportion to T here, so V = cT is an assumption. In four dimensions a lower bound follows if Newton's law holds down to r_min: |Cov(L₁, L₂)| ≤ V for equivalent lines (Cauchy–Schwarz) gives V ≥ GT/r_min at large T, so ρ(r) ≤ r_min/r. With r_min = a this is c ≥ 0.23a, the first value in claim 3.

**Cost.** Below, N is the number of independent pairs as s → 0 and at T ≫ r. The exponent is p = ln(K₁/K₂)/ln 2 from r₁ = 4a and r₂ = 8a, with independent errors. Two extents T and 2T, N pairs each, give the slope of K a variance 5c²/N.

| c | ρ at 4a | 3σ at 4a | p to ±0.25 | same, with two extents |
|---|---|---|---|---|
| 0.23a | 0.25 | 144 | 2,700 | 13,300 |
| 1a | 0.0575 | 2,700 | 50,400 | 252,000 |

By [4]'s scaling, r = 8a at r/R = 0.8 needs R = 10a and N₄⁽⁴'¹⁾ = 1.7 × 10⁷, which is 54 times the 320k of [3].

**Probe mass for propagator probes.** [5] uses massive propagators, whose transverse spread is about √(T/m) per direction in flat space. Asking for a spread of at most r/2 gives m ≥ 4T/r², so s = m²cT ≥ 16cT³/r⁴. At T = r this is 16c/r. At r = 4a it is 0.92 for c = 0.23a (noise factor 2.7) and 4 for c = 1a (factor 180). Lines along shortest paths have no such lower limit on m.

**Finite time extent.** With the flat-space kernel (G/π)/(t² + r²), and x = T/r,

K(T, r) = (GT/r) [(2/π) arctan x − ln(1 + x²)/(πx)],

dK/dT = (2G/(πr)) arctan x, and force = −∂ᵣ(dK/dT) = (G/r²)(2/π)[arctan x + x/(1 + x²)].

| r/R | x = 0.369R/r | K/(GT/r) | potential from dK/dT | force |
|---|---|---|---|---|
| 0.2 | 1.84 | 0.43 | 0.68 | 0.95 |
| 0.4 | 0.92 | 0.26 | 0.47 | 0.79 |
| 0.6 | 0.61 | 0.18 | 0.35 | 0.63 |
| 0.8 | 0.46 | 0.14 | 0.28 | 0.52 |

Between r/R = 0.2 and 0.4 an exact 1/r potential would read as r^(−1.53) from dK/dT and r^(−1.71) from K at one T. At r/R = 0.2 the weaker K also raises the cost above by 1/0.43² = 5.4. Keeping the force within 5% out to r/R = 0.4 needs T = 0.73R, a slab over which the spatial volume varies by 19%.

```check
import numpy as np, math
from math import pi, atan, log, sqrt, exp, acos, cos
# 1. noise formula: exact two-dimensional example. A line that always turns the same way on long slices has 1 + k steps per strip, P(k) = 2^-k
f = lambda m: log(exp(-2*m)/(2 - exp(-m)))
g = np.random.default_rng(3); T, m, n = 6, 0.3, 400000
L = (1 + g.geometric(0.5, size=(2, n, T))).sum(2); W = np.exp(-m*L)
s = T*(f(2*m) - 2*f(m)); near((W[0]**2).mean()/W[0].mean()**2, exp(s), rel=0.01)
w = W/W.mean(1, keepdims=True); near((w[0]*w[1] - w[0] - w[1]).std(), exp(s) - 1, rel=0.02)
near((f(2e-3) - 2*f(1e-3))/1e-6, 2.0, rel=0.01)                  # small m: s = m^2 Var(L), Var = 2 per strip
# 2. Gaussian lengths: ln C = m^2 Cov, and the penalty factor
rho = 0.2; z = g.standard_normal((2, n)); a = z[0]; b = rho*z[0] + sqrt(1 - rho**2)*z[1]; mu = 0.7
near(log(np.exp(-mu*(a + b)).mean()/np.exp(-mu*a).mean()/np.exp(-mu*b).mean()), mu**2*rho, rel=0.05)
pen = lambda s: ((exp(s) - 1)/s)**2
near(pen(1), 2.95, rel=0.005); near(pen(2), 10.2, rel=0.005); near(pen(4), 179.5, rel=0.005); assert pen(1e-4) < 1.001
# 3. the same formula on two-dimensional causal triangulations (sampler of wilson-line-without-a-force), small run
class Rng:
    def __init__(self, seed): self.s = seed
    def u(self):
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) % 2**64; return (self.s >> 11) / 2.0**53
    def k(self, n): return int(self.u() * n)
    def shuffle(self, a):
        for i in range(len(a) - 1, 0, -1):
            j = self.k(i + 1); a[i], a[j] = a[j], a[i]
        return a
def lw(a, b): return math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b + 1)
def slices(l, rng, sweeps, lmin=3):
    T = len(l)
    for _ in range(sweeps * T):
        t, s = rng.k(T), rng.k(T)
        if t == s or l[s] <= lmin: continue
        idx = {(t - 1) % T, t, (s - 1) % T, s}
        old = sum(lw(l[u], l[(u + 1) % T]) for u in idx); l[t] += 1; l[s] -= 1
        new = sum(lw(l[u], l[(u + 1) % T]) for u in idx)
        if math.log(rng.u() + 1e-300) >= new - old: l[t] -= 1; l[s] += 1
    return l
def strips(l, rng):
    T = len(l); out = []
    for t in range(T):
        a, b = l[t], l[(t + 1) % T]; w = np.array([1] + rng.shuffle([1] * (a - 1) + [0] * b)); pos = np.arange(a + b)
        out.append((a + b, pos[w == 1], np.roll(pos[w == 0], rng.k(b))))
    return out
def logW(sts, m):
    Ms = []
    for n, pu, pd in sts:
        d = (pd[None, :] - pu[:, None]) % n; Ms.append(np.exp(-m * (1 + d)) + np.exp(-m * (1 + n - d)))
    res = []
    for t in range(len(Ms)):
        P = np.eye(Ms[t].shape[0]); lg = 0.0
        for k in range(len(Ms)): P = P @ Ms[(t + k) % len(Ms)]; mx = P.max(); P = P / mx; lg += math.log(mx)
        res.append(np.log(np.diag(P)) + lg)
    return res
rng = Rng(77); l = slices([24] * 10, rng, 1000); A = []
for c in range(60):
    l = slices(l, rng, 100); A += [np.stack([v, np.roll(v, -8)]) for v in logW(strips(l, rng), 0.25) if len(v) >= 16]
w = np.exp(np.concatenate(A, 1)); es = (w**2).mean()/w.mean()**2; w = w/w.mean(1, keepdims=True)
err = (w[0]*w[1]/(w[0]*w[1]).mean() - w[0] - w[1]).std()
assert abs(log(es) - 0.202) < 0.05 and abs(err/(es - 1) - 0.96) < 0.15      # T = 10, m = 0.25 row
# 4. cost
G = 0.23
for c, r3, rp, r5 in ((0.23, 144, 2664, 13320), (1.0, 2722, 50360, 251800)):
    r = G/(c*4); near(9/r**2, r3, rel=0.002); e = 5/(log(2)*0.25)**2/r**2; near(e, rp, rel=0.002); near(5*e, r5, rel=0.002)
near(160000*(10/3.1)**4, 1.73e7, rel=0.003); near(160000*(10/3.1)**4/320000, 54.1, rel=0.002)
near((0.23/0.14)**2, 2.7, rel=0.01); near(16*0.23/4, 0.92, rel=1e-9); near(pen(0.92), 2.7, rel=0.01)
# 5. finite time extent: closed form against direct integration, then the table
K = lambda T, r: (T/r)*(2/pi*atan(T/r) - log(1 + (T/r)**2)/(pi*T/r))      # units G = 1
u = (np.arange(1500) + 0.5)/1500*1.7; near((1/pi/((u[:, None] - u[None, :])**2 + 0.8**2)).mean()*1.7**2, K(1.7, 0.8), rel=1e-4)
pot = lambda x: 2/pi*atan(x); frc = lambda x: 2/pi*(atan(x) + x/(1 + x*x)); h = 1e-4
near((K(1.7+h, 0.8) - K(1.7-h, 0.8))/(2*h), pot(1.7/0.8)/0.8, rel=1e-6)
near(-(pot(1.7/(0.8+h))/(0.8+h) - pot(1.7/(0.8-h))/(0.8-h))/(2*h), frc(1.7/0.8)/0.8**2, rel=1e-6)
slab = 2*acos(0.95**(1/3)); near(slab, 0.369, rel=0.002)
for q, k, p, F in ((0.2, 0.428, 0.684, 0.950), (0.4, 0.260, 0.474, 0.791), (0.6, 0.185, 0.351, 0.635), (0.8, 0.142, 0.275, 0.516)):
    x = slab/q; near(K(x, 1)/x, k, rel=0.01); near(pot(x), p, rel=0.01); near(frc(x), F, rel=0.01)
x1, x2 = slab/0.2, slab/0.4
near(1 + log(pot(x1)/pot(x2))/log(2), 1.53, rel=0.005); near(1 + log(K(x1, 1)/x1/(K(x2, 1)/x2))/log(2), 1.71, rel=0.005)
near(1/(K(x1, 1)/x1)**2, 5.4, rel=0.02)
lo, hi = 1.0, 5.0
for _ in range(60):
    mid = (lo + hi)/2; lo, hi = (mid, hi) if frc(mid) < 0.95 else (lo, mid)
near(0.4*lo, 0.734, rel=0.01); near(1 - cos(0.2*lo)**3, 0.19, rel=0.02)
```

## What it assumes
- K = GT/r, that is, that lines in CDT carry the covariant one-graviton correlation of [2]. `static-masses-need-a-local-lapse` gives a case (a lapse depending on time only) where static lines have none. Then there is no signal at any N.
- The flat-space kernel 1/(t² + r²) between static lines, with no curvature of the slice or expansion in time. Open lines of finite length depend on the gauge and on how their ends are fixed, so the finite-T table is an estimate of size, not a correction to apply.
- G = 0.23a² is [1]'s value from volume fluctuations at one coupling point, for spherical slices. [7] gets "G_N = 0.14" a² from its toroidal fit and repeats 0.23 a² for the sphere. At fixed c, 0.14 raises every N by 2.7. c = 1a is only an illustration.
- The error formula is first order in 1/√N and holds for uncorrelated lines. For s above about 2 the averages are dominated by rare pairs, and the true error is less well behaved than the formula.
- The spread √(T/m) is the flat-space value. The path-summed propagator is assumed to have the same c as a single line.

## What it leaves open
- c and the number of effective pairs per configuration in four dimensions. Both follow from existing ensembles with no source and no new run: the variance of shortest-line lengths at two time extents, and the spread of their configuration means.
- The size of the correlation that does not grow with T in four dimensions. It is present in two ([6]).
- The finite-T kernel on a round S³ × time or on S⁴, which a fit would need.
- Autocorrelation times of line lengths in four-dimensional runs.

## Review notes (coordinator, on filing)

1. **What [3] measures.** [3] is cited above for its run sizes only, but its results bear on the assumption K = GT/r. It measures curvature–curvature correlators in four-dimensional CDT and fits them, out to a distance of about 15, with a + b e^(−ms), with m = 0.14 to 0.18 per lattice step of its dual distance (Secs. 4, 5 of the TeX). It finds no significant dependence on volume, and calls the signal "at most a hint". That is a decay with distance, not a power. It does not contradict K = GT/r directly: the correlator is of a scalar curvature on one slice, and for free massless gravitons the linearised scalar curvature vanishes away from sources, so such a correlator need not show the 1/r exchange (coordinator's argument, not in [3]). It does mean that the one published four-dimensional correlator at separated points gives no support for a 1/r line correlation, and that a measurement should fit an exponential as well as a power. Its noise is also a guide: the correlators "eventually drown in noise" before the largest distances, with 2000 to 5000 configurations. Checked on filing: the finite-T table, the 144 and 2,700 pair counts and the ±0.25 exponent error with separate code, and the T = 20 and T = 40 rows at m = 0.5 with a new seed (ratios 0.89 and 0.87, one chain of 150 configurations each). The three quotations from [2] are in the arXiv PDF; the project checker reports them missing because that paper has no TeX source.

## Sources
1. J. Ambjørn, A. Görlich, J. Jurkiewicz & R. Loll 2008, arXiv:0807.4481. **Opened** (TeX, Sec. 7 paragraph with G and R).
2. H. W. Hamber & R. M. Williams 1994, arXiv:hep-th/9406163 (Nucl. Phys. B 435, 361). **Opened** (extracted text, Secs. 4–6; equations partly garbled).
3. A. Maas, S. Plätzer & F. Pressler 2025, arXiv:2504.11047. **Opened** (TeX, section "Technical setup" only).
4. `problems/cdt-two-mass-force/partial/lattice-size-for-the-slice-force.md` (this account): R = 3.1a at 160,000, the N₄ ∝ R⁴ scaling and the slab width 0.369R.
5. `proposals/cdt-spherical-force/proposal.md` (this account).
6. `problems/cdt-two-mass-force/partial/wilson-line-without-a-force.md` (this account): sampler, loop sum and the T-independent part.
7. B. Knorr & F. Saueressig 2018, arXiv:1804.03846. **Opened** (TeX, the paragraphs with the two G_N values only).
