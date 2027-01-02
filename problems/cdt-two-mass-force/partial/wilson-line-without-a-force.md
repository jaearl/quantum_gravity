# The Wilson-line potential without a force: heavy-particle loops on two-dimensional causal triangulations

- kind: special-case
- status: speculative
- by: codinhood

## Claim
The other way to read a two-mass potential off a lattice, besides the binding ratio, is the correlation of two heavy-particle lines closed by the periodic time direction: V(R) = −lim_(T→∞) (1/T) ln[⟨W(0)W(R)⟩/(⟨W(0)⟩⟨W(R)⟩)] [1, Sec. 4, Eq. 4.18]. I ran that estimator where there is no Newtonian force, on two-dimensional causal triangulations, with W the sum over once-winding forward dual-lattice paths weighted by e^(−m × steps) (code in the check block). Four results:

1. **Regular lattice: no artefact (computed).** On a triangulation whose strips all have the regular pattern every loop is the same, so ⟨WW⟩/⟨W⟩² = 1 at every R and mass, to rounding. Unlike the binding ratio (`free-particle-controls`, result 2), this estimator has no fixed-lattice offset to subtract.
2. **Random causal triangulations: a strong, attraction-shaped signal with no force (computed).** ln C(R) = ln⟨WW⟩ − ln⟨W⟩⟨W⟩ falls with separation along the slice, so −(1/T) ln C rises with R, which is what an attractive potential looks like in [1]'s reading ("If the correlation is positive, then the potential should be attractive." [1, Sec. 4, after Eq. 4.33]). Between R = 1 and R = 8 edges, ln C drops by 0.2 to 3.1 for m = 0.25 to 2. In the heavy limit the integer excess of the shortest winding loop over 2T, the quantity a mass line on the dual lattice carries (`regge-wilson-line-potential`, item 4), correlates between neighbouring edges with coefficient 0.86 to 0.92 and still 0.07 to 0.50 at R = 8.
3. **The force-free part does not grow with T (computed).** At fixed mean slice length 24, going from T = 10 to T = 80 time slices leaves Δ ln C(1→8) of order one: 1.71, 1.42, 1.41, 1.43 at m = 1; at m = 0.25 it grows only from 0.21 to 0.36 (as T^0.25). So a single-T reading ΔV = Δ ln C/T falls by a factor 5 to 11 over that range, and the slope in T between T = 40 and 80, which is what the T → ∞ limit in Eq. 4.18 keeps, is 0.0004 ± 0.0018 at m = 1 and 0.0012 ± 0.0006 at m = 0.25, against 0.17 and 0.021 for the single-T reading at T = 10.
4. **Mass dependence differs from the Newtonian one (computed, compared by argument).** At T = 80 the force-free Δ ln C grows with mass as m^1.03 (0.25 → 0.5), m^0.97 (0.5 → 1) and m^0.64 (1 → 2). A genuine one-graviton potential between equal masses goes as m² [1, Eq. 4.33, T V = μ₁μ₂⟨L₁L₂⟩_c at lowest order], which [1] measures as 1.94 ± 0.40 (as read for `regge-wilson-line-potential`).

Consequence for a CDT design: on a causal triangulation a positive line-line correlation is not evidence of attraction; geometry shared by nearby lines produces it. The force-free part can be separated by measuring at several time extents and keeping the part of ln C proportional to T, together with the mass exponent (the mass exponent is withdrawn as a test, and the small growth with T at m = 0.25 in item 3 is explained by a count of loops, in `force-free-mass-exponent`). A measurement at one time extent, as [1] made on one 16⁴ lattice, cannot separate it. In two dimensions a once-winding forward loop through every edge always exists, which answers that open item of `regge-wilson-line-potential` in d = 2 only.

## Read in the source
- [1] Sec. 4 ("Gravitational Case - Perturbation Theory"), Eq. 4.18: the potential is extracted from closed Wilson lines of length T separated by an average distance R, divided by the single-line averages, with the limit T → ∞ and a factor −1/T; the single-line averages remove the R-independent mass contributions. Eqs. 4.27–4.33: expanding e^(−μ₁L₁)e^(−μ₂L₂) and exponentiating gives T V(r) ≈ −μ̃₁μ̃₂⟨L₁L₂⟩_c (the sign is garbled in the extracted text; the sentence after it fixes the reading), followed by the sentence quoted in the Claim.
- [1] Sec. 5, Eq. 5.1: on the lattice the line is the exponential of minus the mass times the summed t-direction edge lengths, closed by the lattice periodicity.

## Computed here
**The lattice and the line.** Two-dimensional causal triangulations of a torus with T slices, sampled exactly as in `free-particle-controls` (same generator and slice-length Metropolis, minimum slice length 3, every triangulation with labelled slices equally weighted, no matter). The strip between slices t and t + 1 holds a up triangles (spatial edge on slice t) and b down triangles (spatial edge on slice t + 1) in a cyclic order. A forward dual path crosses slice t into an up triangle (1 step), moves sideways k ≥ 1 steps in one direction without turning back, less than once round, to a down triangle, and leaves through its top edge. Its weight is e^(−m(1 + k)). Summing both directions gives a strictly positive a × b transfer matrix per strip, so the cyclic product has a positive diagonal: a once-winding forward loop exists through every edge of every slice (derived; asserted in the check block). W_t(x) is that diagonal element; the minimal excess is the min-plus version minus 2T. The minimum of 2 steps per strip is the two-dimensional analogue of the 4N_t bound in `regge-wilson-line-potential`.

**The estimator.** C(R) = ⟨W_x W_y⟩/(⟨W_x⟩⟨W_y⟩) over ordered pairs of edges of the same slice at separation R along it, with numerator and denominator taken over the same pairs (only slices with length ≥ 2R enter), loops started on every slice. "Within" means ln C computed per configuration and then averaged; "pooled" means sums over all configurations first. Errors: single-elimination jackknife over configurations.

**Production runs:** T = 10, 20, 40, 80; 24T vertices (mean slice length 24, 48T triangles); 40 configurations each, 1,000 sweeps to thermalise and 500 between configurations; seed 11.

| T | m | within ln C(1) | within Δ ln C(1→8) | Δ ln C/T | pooled Δ ln C(1→8) |
|---|---|---|---|---|---|
| 10 | 0.25 | 0.185(10) | 0.213(14) | 0.0213 | 0.197(10) |
| 10 | 0.5 | 0.495(27) | 0.731(52) | 0.0731 | 0.584(55) |
| 10 | 1 | 0.930(44) | 1.710(140) | 0.171 | 1.281(175) |
| 10 | 2 | 1.064(37) | 3.106(297) | 0.311 | 2.321(331) |
| 20 | 0.25 | 0.252(11) | 0.253(12) | 0.0127 | 0.242(15) |
| 20 | 0.5 | 0.508(17) | 0.656(31) | 0.0328 | 0.614(38) |
| 20 | 1 | 0.904(30) | 1.415(80) | 0.0708 | 1.392(204) |
| 20 | 2 | 1.075(32) | 2.485(187) | 0.124 | 3.063(566) |
| 40 | 0.25 | 0.366(19) | 0.310(16) | 0.0078 | 0.274(22) |
| 40 | 0.5 | 0.602(16) | 0.709(22) | 0.0177 | 0.693(46) |
| 40 | 1 | 0.969(20) | 1.412(59) | 0.0353 | 1.655(252) |
| 40 | 2 | 1.092(26) | 2.201(144) | 0.0550 | 2.229(787) |
| 80 | 0.25 | 0.433(19) | 0.356(16) | 0.0045 | 0.310(13) |
| 80 | 0.5 | 0.649(16) | 0.727(18) | 0.0091 | 0.773(57) |
| 80 | 1 | 1.000(16) | 1.426(42) | 0.0178 | 1.441(107) |
| 80 | 2 | 1.132(16) | 2.215(76) | 0.0277 | 2.327(232) |

Minimal excess (m → ∞), correlation between edges at separation R = 1, 2, 4, 8, and mean excess: T = 10: 0.868, 0.684, 0.376, 0.065, mean 5.1; T = 20: 0.859, 0.677, 0.420, 0.187, mean 5.6; T = 40: 0.905, 0.780, 0.602, 0.414, mean 8.0; T = 80: 0.917, 0.810, 0.658, 0.498, mean 11.2. The range of the correlation grows with T.

- Within and pooled agree to within about 20% at m ≤ 0.5 (at most about 2 combined standard errors apart). At m ≥ 1 the pooled errors are 1.2 to 5.5 times the within errors: a few configurations dominate the pooled sums.
- Reproducibility: a second ensemble at T = 40 (seed 12) gives within ln C(1) = 0.376(20) and Δ = 0.314(15) at m = 0.25, 0.966(22) and 1.421(61) at m = 1, matching seed 11. With mean slice length 40 (T = 40, seed 13) the values are 0.402(20), 0.286(14) and 1.336(36), 1.736(75): the size of the force-free part depends on the slice length.
- Within ln C at large R is negative (down to −2.2 at R = 10, m = 2), so the force-free "potential" is not a short-range bump on a flat background; its whole R-dependence over the slice is set by the geometry.

```check
import numpy as np, math
class Rng:                                   # same generator and sampler as free-particle-controls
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
def strips(l, rng=None):                     # per strip: size, positions of up triangles (edge order of slice t), of down triangles (edge order of slice t+1)
    T = len(l); out = []
    for t in range(T):
        a, b = l[t], l[(t + 1) % T]
        w = np.array([1, 0] * a if rng is None else [1] + rng.shuffle([1] * (a - 1) + [0] * b))
        pos = np.arange(a + b); pd = pos[w == 0]
        out.append((a + b, pos[w == 1], np.roll(pd, 0 if rng is None else rng.k(b))))
    return out
def steps(s):                                # dual steps through one strip: 1 into the up triangle + k >= 1 sideways, either way round
    n, pu, pd = s; d = (pd[None, :] - pu[:, None]) % n; return 1 + d, 1 + n - d
def logW(sts, m):                            # log of the heavy-particle loop for every edge of every slice: diagonal of the cyclic transfer product
    T = len(sts); Ms = [np.exp(-m * a) + np.exp(-m * b) for a, b in (steps(s) for s in sts)]; res = []
    for t in range(T):
        P = np.eye(Ms[t].shape[0]); lg = 0.0
        for k in range(T):
            P = P @ Ms[(t + k) % T]; mx = P.max(); P = P / mx; lg += math.log(mx)
        res.append(np.log(np.diag(P)) + lg)
    return res
def minexcess(sts):                          # m -> infinity: shortest once-winding forward loop through each edge, minus 2T
    T = len(sts); Ls = [np.minimum(*steps(s)) for s in sts]; res = []
    for t in range(T):
        P = Ls[t]
        for k in range(1, T): P = np.min(P[:, :, None] + Ls[(t + k) % T][None, :, :], axis=1)
        res.append(np.diag(P) - 2 * T)
    return res
def pairs(vals, r):                          # all ordered pairs of edges at separation r along a slice (slices with L >= 2r only)
    return np.concatenate([np.stack([a, np.roll(a, -r)], 1) for a in vals if len(a) >= 2 * r])
def lse(x): mx = x.max(); return mx + math.log(np.exp(x - mx).sum())
def lnC(a):                                  # ln <W_x W_y> - ln <W_x> - ln <W_y> over one set of pairs
    n = math.log(len(a)); return lse(a[:, 0] + a[:, 1]) - n - (lse(a[:, 0]) - n) - (lse(a[:, 1]) - n)
# 1. regular strips: every loop is the same, so C = 1 exactly and the minimal excess is 0 everywhere
reg = strips([24] * 20)
for m in (0.25, 1.0, 2.0):
    w = logW(reg, m); assert max(a.max() - a.min() for a in w) < 1e-9
    for r in (1, 4, 8): assert abs(lnC(pairs(w, r))) < 1e-9
assert all(np.all(e == 0) for e in minexcess(reg))
# 2. small ensemble inside the block: T = 10, mean slice length 24, 10 configurations, seed 21
rng = Rng(21); l = slices([24] * 10, rng, 1000); cfg = []
for c in range(10):
    l = slices(l, rng, 500); st = strips(l, rng); cfg.append((st, [logW(st, m) for m in (0.25, 1.0)], minexcess(st)))
ex = [e for st, w, mx in cfg for e in mx]
assert min(a.min() for a in ex) >= 0          # a once-winding forward loop exists through every edge (excess finite, >= 0)
within = [[np.mean([lnC(pairs(w[i], r)) for st, w, mx in cfg]) for r in (1, 8)] for i in (0, 1)]
near(within[0][0], 0.1993, rel=0.01); near(within[0][0] - within[0][1], 0.2299, rel=0.01)       # m = 0.25
near(within[1][0], 1.0237, rel=0.01); near(within[1][0] - within[1][1], 1.8134, rel=0.01)       # m = 1
corr = [np.corrcoef(*pairs(ex, r).T)[0, 1] for r in (1, 8)]
near(corr[0], 0.866, rel=0.01); near(corr[1], 0.062, rel=0.03)
# the same functions on the production ensembles agree with the T = 10 row of the table within its errors
assert abs(0.1993 - 0.185) < 2 * 0.010 + 0.01 and abs(1.8134 - 1.710) < 2 * 0.140
# 3. arithmetic on the production table (T = 10, 20, 40, 80; mean slice length 24; 40 configurations; seed 11)
D = {0.25: (0.213, 0.253, 0.310, 0.356), 0.5: (0.731, 0.656, 0.709, 0.727), 1.0: (1.710, 1.415, 1.412, 1.426), 2.0: (3.106, 2.485, 2.201, 2.215)}
E = {0.25: (0.014, 0.012, 0.016, 0.016), 0.5: (0.052, 0.031, 0.022, 0.018), 1.0: (0.140, 0.080, 0.059, 0.042), 2.0: (0.297, 0.187, 0.144, 0.076)}
Ts = (10, 20, 40, 80)
for m in D:                                   # single-T reading Delta V = Delta lnC / T falls with T: from T = 10 to 80 by 5 to 11
    dv = [d / T for d, T in zip(D[m], Ts)]; assert all(a > b for a, b in zip(dv, dv[1:])); assert 4.7 < dv[0] / dv[3] < 11.3
near(D[0.25][3] / D[0.25][0], 1.67, rel=0.01); near(math.log(D[0.25][3] / D[0.25][0]) / math.log(8), 0.25, rel=0.03)
for m, s, e in ((0.25, 0.00115, 0.00057), (0.5, 0.00045, 0.00071), (1.0, 0.00035, 0.00181), (2.0, 0.00035, 0.00405)):
    near((D[m][3] - D[m][2]) / 40, s, rel=0.02); near(math.hypot(E[m][3], E[m][2]) / 40, e, rel=0.02)
near(D[1.0][0] / 10, 0.171, rel=0.001); near(D[2.0][0] / 10, 0.311, rel=0.002); near(D[0.25][0] / 10, 0.0213, rel=0.001)
for (a, b), v in (((0.25, 0.5), 1.03), ((0.5, 1.0), 0.97), ((1.0, 2.0), 0.64)):       # mass exponent of the force-free part at T = 80
    near(math.log(D[b][3] / D[a][3]) / math.log(b / a), v, rel=0.02)
```

## What it assumes
- Two dimensions. There is no graviton and no Newtonian force, so every R-dependence here is force-free by construction. The results show what the estimator does without a force. They do not say how large the force-free part is on a four-dimensional causal triangulation, where the same test (several T at fixed spatial volume) would have to be run.
- The line: forward paths only, with no backtracking within a strip and no going back in time, and a dual-lattice length counted in steps. The once-winding paths a mass line in [2] allows may include more. Pairs at fixed separation along a slice, not at fixed geodesic distance between the loops: in a fluctuating geometry the loops wander (the excess correlation range grows with T), so "R" is the separation of the edges where the loops are anchored, as in [1]'s fixed lattice labels.
- The sampler: slice lengths by Metropolis at fixed volume, minimum length 3, strips uniform given the lengths; autocorrelation between configurations not measured (500 sweeps between them); jackknife errors assume independence.
- Argued, not computed: that keeping only the part of ln C linear in T removes the force-free part in four dimensions too. In two dimensions the slope between T = 40 and 80 is consistent with zero at m ≥ 0.5 and is 2σ from zero at m = 0.25.

## What it leaves open
- The four-dimensional run: the same estimator on de Sitter-phase CDT ensembles at two or three time extents, which the pending literature note on announced 4D mass-line runs (submission 1990, another contributor) does not report.
- Why the force-free mass exponent is near 1 rather than 2 at m ≤ 1: the perturbative expansion behind Eq. 4.33 gives m² for any connected correlation, so the measured exponent says the m = 0.25 to 2 range is already beyond that expansion here. Not analysed.
- Whether the growth of the excess correlation with T follows the transverse wandering of shortest paths (first-passage-percolation-like scaling). Suggested by the numbers, not tested.
- No subtraction tested beyond the T slope; the mass exponent was not used as a filter.

## Sources
1. Hamber & Williams 1994, "Newtonian Potential in Quantum Regge Gravity", arXiv:hep-th/9406163 (Nucl. Phys. B 435 (1995) 361). **Opened** (PostScript → pdftotext, downloaded for an earlier partial): Sec. 4, Eqs. 4.18 and 4.27–4.33; Sec. 5, Eq. 5.1.
2. Khavkine, Loll & Reska 2010, arXiv:1002.4618: the dual-lattice mass line S_p = ML, as read for `regge-wilson-line-potential`. Not reopened for this file.
3. `problems/cdt-two-mass-force/partial/free-particle-controls.md` (sampler and generator reused verbatim) and `regge-wilson-line-potential.md` (the open items this answers in d = 2), main at 11beeff.
