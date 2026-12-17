# Free particles give a positive "binding energy": the estimator on regular lattices and on two-dimensional causal triangulations

- kind: special-case
- status: speculative
- by: codinhood

## Claim
The binding energy of the Euclidean studies, and of the design in `proposals/cdt-newton-binding/`, comes from the ratio F(r) = ⟨G²⟩(r)/⟨G⟩(r)², averaged over pairs of lattice points at lattice distance r [1, Eqs. 12 to 18]. I ran that estimator, with the same three-parameter fit, where there is no force at all (simulations and a short derivation; code in the check block). Four results:

1. **F ≥ 1 always (derived).** F − 1 is the relative variance of the propagator among the pairs that share a lattice distance. It is positive whenever the propagator is not a function of lattice distance alone, whatever the cause.
2. **A free field on a regular flat lattice gives E_b > 0.** One fixed geometry, no fluctuation, no interaction. On the dual of a regular two-dimensional triangulation the fit over 3 ≤ r ≤ 20 gives E_b = 0.002 to 0.021 for masses 0.17 to 0.86; on a four-dimensional hypercubic lattice it gives 0.006 to 0.043 for masses 0.11 to 0.56, with a mass exponent that falls from 2.6 to 1.0. The cause is that points at equal lattice distance are at unequal true distance.
3. **Two-dimensional causal triangulations give the same kind of signal, and all of it is present on single configurations.** There is no Newtonian force in two dimensions. The ensemble (3,200 triangles, 40 configurations) gives E_b = 0.0014(4) to 0.0151(5) for masses 0.13 to 1.02 (window 3 to 20), with a local mass exponent falling from 2.0 to 0.6. The ratio computed on one configuration at a time agrees with the ensemble ratio to better than 2% at every distance checked: averaging over geometries adds nothing measurable.
4. **Signatures.** In all the force-free cases ln F grows more slowly than linearly (as r^0.5 to r^0.9 on the triangulations), the fitted E_b changes with the fit window by factors of 2 or more on the triangulations, and on a small torus ln F peaks and turns over, as [1] reports for its ensembles. The mass exponents, 0.6 to 2.6, cover the range of the published Euclidean values on single ensembles (0.8 in [2]'s table; "2 or lower" on [1]'s coarse lattices).

Consequence for the design: a positive E_b, and an exponent near 1 or 2, are what a lattice with no gravitational attraction returns. Of the proposal's two controls, the factorised one (propagators from different configurations) is identically 1 by construction and cannot see this; the smooth-lattice one is not zero and has to be subtracted, or the estimator changed.

## Why F ≥ 1 (derived here)
Write ⟨·⟩ for the average over configurations and over pairs at lattice distance r. Then ⟨G²⟩ − ⟨G⟩² is the variance of G over that set, so F = 1 + Var(G)/⟨G⟩² ≥ 1 and ln F ≥ 0 at every r and every mass. (With the configuration average taken outside the pair average, as in [1, Eqs. 12 and 13], the same follows from the Cauchy–Schwarz inequality applied twice.) Two consequences:

- The variance splits into a part within configurations and a part between them. Only the second needs a fluctuating geometry. The proposal says "on one fixed geometry free particles don't interact"; true, but F on one fixed geometry is not 1.
- If the two particles' propagators are taken from different configurations, the average of the product is ⟨G⟩² exactly when pairs are pooled, so that control returns F = 1 whatever the lattice does.

For heavy particles G ≈ e^(−m d), with d the distance the particle actually travels. If d varies among pairs at lattice distance r, ln F = ln⟨e^(−2md)⟩ − 2 ln⟨e^(−md)⟩ = m² Var(d) − m³ κ₃(d) + … (cumulants of d at fixed r). So the light-mass end of the artefact goes as m², and it grows with r as the spread of d does.

## The lattices
- **Regular two-dimensional.** A torus of 40 × 40 vertices in which every strip is the regular pattern (3,200 triangles); scalar on the dual lattice with operator 3 − A + m₀², A the adjacency matrix of triangles; distances are steps on the dual lattice, as in [1] and [2].
- **Regular four-dimensional.** Periodic hypercubic lattice, 48⁴ sites, nearest-neighbour Laplacian plus m₀²; distance = number of lattice steps. This is not the dual of a triangulation; it is the simplest regular four-dimensional lattice on which the same binning can be done exactly.
- **Two-dimensional causal triangulations.** Torus with T time slices and N triangles; every triangulation with labelled slices has equal weight (fixed volume, no matter). Slice lengths are sampled by Metropolis moves that pass one edge between two slices, with the number of strips between slices of lengths a and b, C(a + b − 1, b), as weight and a minimum length of 3; each strip is then a uniformly random arrangement of its up and down triangles with a random twist. Runs: T = 40, N = 3,200, 40 configurations; T = 28, N = 1,568, 60 configurations; 1,000 sweeps between configurations. All pairs of triangles are used as source and sink. The check block runs the same functions on a smaller ensemble (T = 16, 512 triangles, 4 configurations) and holds the regular lattices in full; the two production ensembles took about ten minutes and are reproduced by the two calls named in the block.
- **Fit.** ln F = X r + Y + Z ln r and −ln⟨G⟩ = m r + Y′ + Z′ ln r by unweighted least squares; E_b = X. Errors on the triangulations are single-elimination jackknife over configurations.

## Results
**Regular lattices, free field (no errors: one geometry, exact propagator).**

| Lattice | m | E_b, window 3–20 | E_b, window 5–30 | ln F at r = 5, 10, 20 |
|---|---|---|---|---|
| 2D regular | 0.166 | 0.0021 | 0.0027 | 0.010, 0.010, 0.025 |
| 2D regular | 0.289 | 0.0053 | 0.0068 | 0.022, 0.025, 0.064 |
| 2D regular | 0.503 | 0.0118 | 0.0135 | 0.048, 0.059, 0.153 |
| 2D regular | 0.862 | 0.0213 | 0.0191 | 0.096, 0.127, 0.305 |
| 4D hypercubic 48⁴ | 0.110 | 0.0058 | 0.0035 | |
| 4D hypercubic 48⁴ | 0.191 | 0.0132 | 0.0132 | |
| 4D hypercubic 48⁴ | 0.330 | 0.0257 | 0.0261 | |
| 4D hypercubic 48⁴ | 0.563 | 0.0434 | 0.0399 | |

Local mass exponents d ln E_b/d ln m (window 3–20): 1.7, 1.4, 1.1 in two dimensions; 2.6 (from m = 0.059, where E_b = 0.0012), 1.5, 1.2, 1.0 in four. For comparison only: [2] reports E_b = 0.035 to 0.078 at m = 0.14 to 1.2 with exponent 0.8 at its light end (numbers as read for an earlier partial). The hypercubic values are between a quarter and six tenths of those at equal mass. I do not claim [2]'s signal is this artefact; a hypercubic lattice binned by step count is more anisotropic than a random triangulation's dual. The claim is that the artefact is of the same order as the published signal on the one regular four-dimensional lattice tried, so it cannot be neglected.

**Two-dimensional causal triangulations.**

Ensemble of 40 configurations, T = 40, 3,200 triangles (seed 7):

| m | ln F at r = 5, 10, 20, 30 | same, one configuration at a time (mean) | E_b, window 3–20 | 5–30 | 10–30 |
|---|---|---|---|---|---|
| 0.129 | 0.058, 0.089, 0.123, 0.135 | 0.058, 0.089, 0.123, 0.133 | 0.0014(4) | −0.0010(5) | −0.0021(11) |
| 0.227 | 0.077, 0.131, 0.201, 0.234 | 0.076, 0.131, 0.200, 0.232 | 0.0043(5) | 0.0001(4) | −0.0019(8) |
| 0.382 | 0.097, 0.180, 0.294, 0.357 | 0.097, 0.180, 0.292, 0.352 | 0.0078(5) | 0.0021(5) | −0.0008(6) |
| 0.628 | 0.120, 0.233, 0.392, 0.495 | 0.120, 0.233, 0.391, 0.489 | 0.0113(5) | 0.0052(5) | 0.0023(7) |
| 1.019 | 0.147, 0.290, 0.498, 0.650 | 0.147, 0.290, 0.497, 0.644 | 0.0151(5) | 0.0097(5) | 0.0074(8) |

The smaller ensemble (T = 28, 1,568 triangles, 60 configurations, seed 8) gives, in the window 3–20, E_b = −0.0002(3), 0.0018(4), 0.0044(5), 0.0079(5), 0.0125(4) at m = 0.105, 0.207, 0.366, 0.615, 1.009: smaller at every mass, so the fitted value also depends on the volume.

- One configuration at a time: the third column differs from the second by at most 0.006. Essentially all of F − 1 is variance among pairs inside one geometry.
- Growth of ln F between r = 5 and r = 20: as r^0.54 at the lightest mass, rising to r^0.88 at the heaviest. Never linear.
- Window dependence: moving the window from 3–20 to 5–30 lowers E_b by a factor of 2.2 at m = 0.63 and 3.7 at m = 0.38, and from 3–20 to 10–30 by 2.0 at m = 1.02; at the lighter masses the sign changes. There is no plateau.
- Finite size: ln F peaks at r = 27 to 29 on the torus with T = 28 and at r = 39 to 42 with T = 40 (the largest distances present are 45 and 55), then falls; [1] sees "a peak where the derivative of" ln F "changes sign" near r ≈ 10 and ascribes the turn-over to baby universes. Here there are none; the turn-over is the torus closing.

```check
import numpy as np, math
class Rng:                                   # 64-bit linear congruential generator, so that a seed means the same everywhere
    def __init__(self, seed): self.s = seed
    def u(self):
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) % 2**64; return (self.s >> 11) / 2.0**53
    def k(self, n): return int(self.u() * n)
    def shuffle(self, a):
        for i in range(len(a) - 1, 0, -1):
            j = self.k(i + 1); a[i], a[j] = a[j], a[i]
        return a
def lw(a, b): return math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b + 1)     # ln C(a + b - 1, b): strips between slices a, b
def slices(l, rng, sweeps, lmin=3):          # Metropolis on the slice lengths at fixed volume
    T = len(l)
    for _ in range(sweeps * T):
        t, s = rng.k(T), rng.k(T)
        if t == s or l[s] <= lmin: continue
        idx = {(t - 1) % T, t, (s - 1) % T, s}
        old = sum(lw(l[u], l[(u + 1) % T]) for u in idx); l[t] += 1; l[s] -= 1
        new = sum(lw(l[u], l[(u + 1) % T]) for u in idx)
        if math.log(rng.u() + 1e-300) >= new - old: l[t] -= 1; l[s] += 1
    return l
def build(l, rng=None):                      # neighbours of each triangle; rng None gives the regular lattice
    T = len(l); off = np.concatenate(([0], np.cumsum([l[t] + l[(t + 1) % T] for t in range(T)])))
    nb = np.zeros((off[-1], 3), dtype=np.int64); up = []; dn = []
    for t in range(T):
        a, b = l[t], l[(t + 1) % T]
        w = np.array([1, 0] * a if rng is None else [1] + rng.shuffle([1] * (a - 1) + [0] * b))
        idx = off[t] + np.arange(a + b); nb[idx, 0] = np.roll(idx, 1); nb[idx, 1] = np.roll(idx, -1)
        up.append(idx[w == 1]); dn.append(np.roll(idx[w == 0], 0 if rng is None else rng.k(b)))
    for t in range(T):
        nb[up[t], 2] = dn[(t - 1) % T]; nb[dn[(t - 1) % T], 2] = up[t]
    return nb
def measure(nb, m2s, rmax, src=None):        # sums over ordered pairs (source, any point) at dual-lattice distance r: count, G, G^2
    N = len(nb); src = np.arange(N) if src is None else np.array(src); S = len(src)
    D = np.full((S, N), -1, dtype=np.int16); Fr = np.zeros((S, N), dtype=bool); Fr[np.arange(S), src] = True; D[Fr] = 0; r = 0
    while Fr.any():
        r += 1; Fr = (Fr[:, nb[:, 0]] | Fr[:, nb[:, 1]] | Fr[:, nb[:, 2]]) & (D < 0); D[Fr] = r
    A = np.zeros((N, N)); rhs = np.zeros((N, S)); rhs[src, np.arange(S)] = 1
    for k in range(3): A[np.arange(N), nb[:, k]] += 1
    D = D.ravel(); ok = D <= rmax; Dk = D[ok]; out = np.zeros((len(m2s), 3, rmax + 1))
    for i, m2 in enumerate(m2s):
        G = np.linalg.solve((3 + m2) * np.eye(N) - A, rhs).T.ravel()[ok]
        out[i] = [np.bincount(Dk, minlength=rmax + 1), np.bincount(Dk, G, rmax + 1), np.bincount(Dk, G * G, rmax + 1)]
    return out
def lnF(t, r): return np.log(t[2][r] / t[0][r] / (t[1][r] / t[0][r])**2)
def fit3(r, y): return np.linalg.lstsq(np.stack([r, np.ones_like(r), np.log(r)], 1), y, rcond=None)[0]
def Eb(t, lo, hi):                           # (binding energy, mass) from the three-parameter fits of ln F and -ln G
    r = np.arange(lo, hi + 1); return fit3(r * 1.0, lnF(t, r))[0], fit3(r * 1.0, -np.log(t[1][r] / t[0][r]))[0]
M2 = [0.01, 0.0316, 0.1, 0.316, 1.0]
def ensemble(T, V, ncfg, seed, rmax, therm=2000, gap=1000):
    rng = Rng(seed); l = slices([V // T] * T, rng, therm); per = []
    for c in range(ncfg):
        l = slices(l, rng, gap); per.append(measure(build(l, rng), M2, rmax))
    return np.array(per)
def hyper(Ls, m2s, lo, hi):                  # free scalar on a periodic hypercubic lattice, pairs binned by lattice distance
    lat = sum(np.meshgrid(*[2 - 2 * np.cos(2 * np.pi * np.fft.fftfreq(L)) for L in Ls], indexing='ij'))
    D = sum(np.meshgrid(*[np.minimum(np.arange(L), L - np.arange(L)) for L in Ls], indexing='ij')).ravel(); out = []
    for m2 in m2s:
        G = np.real(np.fft.ifftn(1 / (lat + m2))).ravel(); t = [np.bincount(D), np.bincount(D, G), np.bincount(D, G * G)]
        assert np.all(lnF(t, np.arange(1, hi + 1)) > -1e-12); out.append(Eb(t, lo, hi))
    return out
# 1. regular flat two-dimensional lattice, 40 x 40 vertices (3,200 triangles), free field, one fixed geometry
reg = measure(build([40] * 40), M2, 40, [0, 1])          # two sources suffice: every up (down) triangle is equivalent
tab = ((0.166, 0.0021, 0.0027, (0.010, 0.010, 0.025)), (0.289, 0.0053, 0.0068, (0.022, 0.025, 0.064)),
       (0.503, 0.0118, 0.0135, (0.048, 0.059, 0.153)), (0.862, 0.0213, 0.0191, (0.096, 0.127, 0.305)))
for i, (m, e1, e2, lf) in enumerate(tab):
    E, mm = Eb(reg[i + 1], 3, 20); near(mm, m, rel=0.01); near(E, e1, rel=0.03); near(Eb(reg[i + 1], 5, 30)[0], e2, rel=0.03)
    for r, v in zip((5, 10, 20), lf): assert abs(lnF(reg[i + 1], r) - v) < 0.0006
assert all(np.all(lnF(reg[i], np.arange(3, 41)) > 0) for i in range(5))
ex = lambda a, b: math.log(a[1] / b[1]) / math.log(a[0] / b[0])
near(ex(tab[1], tab[0]), 1.7, rel=0.03); near(ex(tab[2], tab[1]), 1.4, rel=0.04); near(ex(tab[3], tab[2]), 1.1, rel=0.03)
# 2. regular four-dimensional hypercubic lattice, 48^4, free field
h = hyper([48] * 4, [0.01, 0.0316, 0.1, 0.316, 1.0], 3, 20); h5 = hyper([48] * 4, [0.0316, 0.1, 0.316, 1.0], 5, 30)
t4 = ((0.059, 0.0012), (0.110, 0.0058), (0.191, 0.0132), (0.330, 0.0257), (0.563, 0.0434))
for (E, mm), (m, e) in zip(h, t4): near(mm, m, rel=0.01); near(E, e, rel=0.03)
for (E, mm), e in zip(h5, (0.0035, 0.0132, 0.0261, 0.0399)): near(E, e, rel=0.03)
for i, v in enumerate((2.6, 1.5, 1.2, 1.0)): near(ex(t4[i + 1], t4[i]), v, rel=0.05)
# the 1996 Euclidean table at equal mass (log-interpolating the hypercubic values): a quarter to six tenths
ip = lambda m: math.exp(np.interp(math.log(m), [math.log(a) for a, b in t4], [math.log(b) for a, b in t4]))
near(ip(0.14) / 0.035, 0.24, rel=0.1); near(ip(0.29) / 0.064, 0.34, rel=0.1); near(0.0434 / 0.078, 0.56, rel=0.02)
# 3. two-dimensional causal triangulations, small run inside the block: T = 16, 512 triangles, 4 configurations, all pairs
per = ensemble(16, 256, 4, 5, 20, therm=500, gap=300); tot = per.sum(0); rr = np.arange(1, 13)
pooled = [[0.0264, 0.0349, 0.0307], [0.0421, 0.0707, 0.0830], [0.0547, 0.1055, 0.1477], [0.0663, 0.1385, 0.2128], [0.0798, 0.1721, 0.2765]]
for i in range(5):
    assert np.all(lnF(tot[i], rr) > 0)
    one = np.mean([lnF(per[c, i], np.array([3, 6, 10])) for c in range(4)], 0)
    for j, r in enumerate((3, 6, 10)):
        near(lnF(tot[i], r), pooled[i][j], rel=0.01); assert abs(one[j] - lnF(tot[i], r)) < 0.001   # one configuration at a time
# 4. the production runs (same functions; ensemble(40, 1600, 40, 7, 60) and ensemble(28, 784, 60, 8, 60)): arithmetic on the table
big = ((0.129, 0.0014), (0.227, 0.0043), (0.382, 0.0078), (0.628, 0.0113), (1.019, 0.0151))
for i, v in enumerate((2.0, 1.1, 0.75, 0.60)): near(ex(big[i + 1], big[i]), v, rel=0.05)
for a, b in ((0.135, 0.133), (0.234, 0.232), (0.357, 0.352), (0.495, 0.489), (0.650, 0.644)): assert abs(a - b) / a < 0.02
near(math.log(0.123 / 0.058) / math.log(4), 0.54, rel=0.02); near(math.log(0.498 / 0.147) / math.log(4), 0.88, rel=0.02)
near(0.0113 / 0.0052, 2.2, rel=0.02); near(0.0151 / 0.0074, 2.0, rel=0.03); near(0.0078 / 0.0021, 3.7, rel=0.02)
near(27 / 28, 1.0, rel=0.05); near(39 / 40, 1.0, rel=0.05)
```

## What it assumes
- That the lessons carry from two dimensions and from regular lattices to four-dimensional triangulations. They show what the estimator does without a force; they do not say how large the force-free part is on a four-dimensional causal triangulation. That needs the same measurement on a smooth four-dimensional triangulation, which is the proposal's control (i).
- Pooled averages over all pairs and configurations. [1] uses one source per configuration, on the largest slice, and averages ratios of sums per configuration; result 1 holds for both, the numbers may differ.
- The two-dimensional ensemble is sampled through its slice lengths with a minimum slice length of 3; autocorrelation between configurations was not measured (1,000 sweeps between them; the jackknife errors assume independence).

## What it leaves open
- A subtraction. The obvious candidates fail or are untested: dividing by the smooth-lattice F needs a smooth lattice with the same distance statistics; comparing ⟨G_m²⟩ with ⟨G_2m⟩ (one particle of twice the mass) removes the spread of distances in the continuum but on the regular lattice it left a residue of the opposite sign and similar size (lattice dispersion), so I do not recommend it.
- Whether the variance within one configuration also dominates on four-dimensional triangulations. It is cheap to measure on existing ensembles: compute F per configuration and compare with the ensemble F.
- The cumulant formula was not tested quantitatively against the measured spread of distances.
- No four-dimensional triangulation was simulated.

## Sources
1. Dai, Laiho, Schiffer & Unmuth-Yockey 2021, "Newtonian Binding from Lattice Quantum Gravity", arXiv:2102.04492. **Opened** (ar5iv): Sec. III B (Eqs. 12 to 19), Sec. IV A (sources, the peak in ln F, fit windows), Sec. IV C (single-ensemble exponents).
2. de Bakker & Smit 1996, "Gravitational binding in 4D dynamical triangulation", arXiv:hep-lat/9604023. **Opened** (ar5iv) for an earlier partial: Eqs. 39 to 43.
3. `proposals/cdt-newton-binding/proposal.md` (main at 568b51f): the estimator and its two controls.
