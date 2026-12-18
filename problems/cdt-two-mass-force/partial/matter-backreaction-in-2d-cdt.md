# Matter that changes two-dimensional causal triangulations: a global blob, never a local source

- kind: literature
- status: speculative
- by: codinhood

## Claim
In two-dimensional causal dynamical triangulations (CDT), the published matter that changes the geometry is d ≥ 2 massless Gaussian fields (or eight critical Ising spins), and what it changes is the whole universe: the torus collapses into one "blob" with Hausdorff dimension 3 and a cos² volume profile, plus a thin stalk [1]. One field (c = 1), one Ising spin or one three-state Potts model changes nothing seen [3]. With four massive fields the blob survives below m²_c ≈ 0.135 ± 0.005 and disappears above it [3]. No 2D paper among those opened places a localised source or measures geometry near one. So, as in four dimensions (`matter-backreaction-in-4d-cdt`), the published matter back-reaction in CDT is global and gives no separation to vary. Computed here: (a) the cos² profile is an exact solution of the continuum form of the effective action of [1], with Lagrange multiplier λ = 2α²; (b) on fixed-profile dual graphs, the Gaussian determinant that the fields contribute favours a concentrated profile over the uniform one at every size I tried, by an amount linear in d, but a single-profile comparison cannot locate the threshold (it fails at d = 0); (c) on the regular dual lattice, the field at m²_c decays over 0.90 slices in time and 1.8 triangles along a slice: the fields that still make a blob are correlated over about one lattice spacing.

Overlap: the pending submission #1990 on this task (mass-lines-announced-not-published, by jaearl) covers the four-dimensional matter runs (1704.04373, 2105.10086) and lists "2D matter papers not opened" among its limits; this file opens three of them. `matter-backreaction-in-4d-cdt` (this account, on main) is the four-dimensional counterpart.

## Read in the sources
- **[1] Ambjørn, Görlich, Jurkiewicz & Zhang 2012 (1201.1590), TeX opened, all sections.** Setup (Sec. 2): torus S¹ × S¹, d massless Gaussian fields at the centres of triangles, Gaussian action Σ⟨ij⟩ Σμ (x_i^μ − x_j^μ)² (Eq. 2), volume fixed by ε(N − N̄)² (Eq. 3); "Massless Gaussian fields are automatically critical" (Sec. 2). Results (Sec. 3.1): for d > 1 a blob of time extent independent of T, outside it a stalk of cut-off size; for d = 1 no blob (Fig. 2, N = 64000). Finite-size scaling ρ(τ) = V(t) N^(1/d_H − 1), τ = t/N^(1/d_H) (Eq. 5) collapses d = 2, 3, 4, 6 for N = 8000 to 128000 with d_H = 3, onto ρ₀(τ) = (2α/π) cos²(ατ) (Eq. 6; Fig. 3), with 1/α ∝ 1/√(d − 1) (Fig. 4). Effective action (Sec. 3.2, Eq. 8): S_eff = (1/Γ) Σ_t [(V(t) − V(t+1))²/(V(t) + V(t+1)) − λV(t)], read off from the inverse volume-volume covariance at d = 4, N = 128000, T = 300. For d ≤ 1 the centred width grows linearly with T (Sec. 3.2, Figs. 7-8). Sec. 4: the fields can be integrated out exactly, giving the weight (Δ′(𝒯))^(−d/2), Δ′ the determinant of the coincidence matrix (3 on the diagonal, −1 for neighbours) with the zero mode removed (Eqs. 9-10); the 8-Ising-spin result of [4] also showed a d_H = 3 blob, "although it was not checked if the distribution of" V(t) was cos² (Sec. 4).
- **[2] Ambjørn, Görlich, Jurkiewicz & Zhang 2014 (1412.3434), TeX opened, Secs. 1 and 4 read; Sec. 3 only searched.** d = 4 massless fields: blob time extent ∝ N^(1/3), space ∝ N^(2/3), yet spectral dimension D_S = 2, "like for smooth two-dimensional spacetimes" (Sec. 4); pure gravity D_S = 2 with a secondary plateau at 1 on thin tori (Sec. 4).
- **[3] Ambjørn, Görlich, Jurkiewicz & Zhang 2014 (1412.3873), TeX opened, Secs. 2, 4, 5.** Action ½ Σ_links (φ_i − φ_j)² + m² Σ_i φ_i² (Eq. 3), four fields; large m reduces to pure gravity up to a shift of the cosmological constant (Sec. 2, Eq. 4). The volume-volume correlator at Δ = L/2 (Eq. 6) at L = 800, N = 8000 to 40000 has a derivative peak in m² growing as N^(1.48 ± 0.12) (Eq. 9); they estimate "the transition to be located at the critical mass" m²_c ≈ 0.135 ± 0.005 (Sec. 4). Sec. 5: "We have not observed the blobs for a single Ising spin", a single three-state Potts model or a single massless Gaussian field.

## Computed here
1. **The cos² profile solves the continuum effective action.** For S = ∫dt [V′²/(2V) − λV] (the continuum form of Eq. 8 of [1], since (ΔV)²/(V + V′) → V′²/(2V)), the Euler-Lagrange equation is V″/V − V′²/(2V²) + λ = 0. For V = (2α/π) cos²(αt), V′/V = −2α tan αt and V″/V = −2α² sec² αt + 4α² tan² αt, so λ = 2α²(sec² − tan²) = 2α², constant: an exact solution, with ∫V dt = 1 over |t| ≤ π/(2α). [1] reads its Eq. 8 as a minisuperspace action in three dimensions; the check confirms the profile and action they print are consistent with each other (finite differences, rel. 1e-5).
2. **The determinant favours concentration; a single-profile comparison does not find the threshold.** I built the dual (φ³) graph of 2D CDT for a prescribed profile L(t) (random interleavings of up and down triangles in each slab, random alignment between slabs; trivalent, one zero mode, checked) and computed ln Δ′ = Σ ln(nonzero eigenvalues of 3 − A). At fixed N and T, every blob profile (cos² on W slices, stalk L = 3) has lower ln Δ′ than the uniform profile: at N = 2000, T = 40 (4 graphs each), Δ ln Δ′ = −7.4 (W = 26) to −30.2 (W = 6); at N = 1200, T = 24, −3.5 (W = 20) to −16.2 (W = 6); at N = 640, T = 16, W = 8, −3.9 to −5.4 over three seeds. So the factor Δ′^(−d/2) of Eq. 9 of [1] favours concentrated universes by an amount proportional to d. The counting factor goes the other way for narrow blobs: I count slab triangulations between slices of L_t and L_(t+1) links (lower slice labelled, upper up to rotation) as C(L_t + L_(t+1) − 1, L_t − 1) (argued: fix the first up-triangle, choose the positions of the other L_t − 1 among V − 1). Setting the two equal gives a "threshold" d* = 2Δ ln(count)/Δ ln Δ′ of 0.6 to 8.7 depending on W at N = 2000. This is a **dead end** as a predictor: the same count already prefers the broad profiles (W = 20, 26) to the uniform one at d = 0, where [1] sees no blob. A fixed-profile comparison leaves out the sum over volume fluctuations, which is what keeps pure 2D CDT uniform.
3. **Range of the massive fields at the transition.** [3]'s operator is ½(3 − A) + m². On the regular CDT dual lattice (every slab alternating, the honeycomb), the propagator at m² = 0.135 decays with length 0.90 slices in the time direction and 1.79 triangles along a slice (24 × 24 torus; 0.92 and 1.84 on 48 × 48), against the continuum estimate √(3/8)/m = 1.67 dual links (½(3 − A) ≈ −(3/8)∇² on the honeycomb with unit dual links). So four fields whose correlations die within about one lattice spacing still turn the torus into a blob; lighter fields (larger range) do too. In the convention of `free-particle-controls` (operator 3 − A + m₀²), m₀² = 2m², so m²_c corresponds to m₀ ≈ 0.52.

```check
import numpy as np, math
# 1. cos^2 profile (1201.1590 Eq. rho0) solves the continuum form of Eq. Seff, L = V'^2/(2V) - lam V, with lam = 2 alpha^2
a = 1.3
V = lambda t: (2 * a / math.pi) * math.cos(a * t) ** 2
h = 1e-4
for t in [-0.9, -0.3, 0.2, 0.7]:
    V0, Vp, Vm = V(t), V(t + h), V(t - h)
    d1 = (Vp - Vm) / (2 * h); d2 = (Vp - 2 * V0 + Vm) / h ** 2
    # Euler-Lagrange: d/dt(V'/V) + V'^2/(2V^2) + lam = 0
    lam = -(d2 / V0 - d1 ** 2 / V0 ** 2 + d1 ** 2 / (2 * V0 ** 2))
    assert near(lam, 2 * a ** 2, rel=1e-5)
xs = np.linspace(-math.pi / (2 * a), math.pi / (2 * a), 2001); ys = np.array([V(x) for x in xs])
assert near(float(((ys[1:] + ys[:-1]) / 2 * np.diff(xs)).sum()), 1.0, rel=1e-5)   # unit normalisation

# 2. dual graph of a 2D causal triangulation with slice lengths L(t); M = 3 - A (the Gaussian action of 1201.1590 Eq. Gauss)
rng = np.random.default_rng(7)
def logdet(L):
    T = len(L); off = []; seqs = []; n = 0
    for t in range(T):
        V = L[t] + L[(t + 1) % T]
        s = np.zeros(V, int); s[0] = 1; s[np.sort(rng.choice(V - 1, L[t] - 1, replace=False) + 1)] = 1
        off.append(n); seqs.append(s); n += V
    A = np.zeros((n, n))
    for t in range(T):
        V = len(seqs[t])
        for k in range(V):
            i, j = off[t] + k, off[t] + (k + 1) % V; A[i, j] += 1; A[j, i] += 1
        ups = off[t] + np.where(seqs[t] == 1)[0]; dns = off[t - 1] + np.where(seqs[t - 1] == 0)[0]
        assert len(ups) == len(dns)
        for u, d in zip(ups, np.roll(dns, rng.integers(len(dns)))):
            A[u, d] += 1; A[d, u] += 1
    assert np.allclose(A.sum(1), 3)                       # trivalent (phi^3) graph
    ev = np.sort(np.linalg.eigvalsh(3 * np.eye(n) - A))
    assert abs(ev[0]) < 1e-8 and ev[1] > 1e-6             # one zero mode only
    return np.log(ev[1:]).sum()
def comb(L):  # log of prod_t binom(L_t + L_{t+1} - 1, L_t - 1): slab triangulations with slices up to rotation
    T = len(L); return sum(math.lgamma(L[t] + L[(t+1) % T]) - math.lgamma(L[t]) - math.lgamma(L[(t+1) % T] + 1) for t in range(T))
uni = [20] * 16                                           # 640 triangles, T = 16
blob = [3] * 8 + [6, 24, 50, 68, 68, 50, 24, 6]          # same 640 triangles, cos^2-like blob on 8 slices, stalk 3
assert 2 * sum(uni) == 2 * sum(blob) == 640
du = np.mean([logdet(uni) for _ in range(3)]); db = np.mean([logdet(blob) for _ in range(3)])
assert db < du - 2                                       # det'^(-d/2) favours the concentrated profile, linearly in d
assert comb(blob) < comb(uni)                            # the slab count favours the uniform one

# 3. massive Gaussian field of 1412.3873 Eq. action on the regular (honeycomb) dual lattice: decay length at m_c^2 = 0.135
T = L = 24; n = 2 * L * T; A = np.zeros((n, n)); ix = lambda t, k: (t % T) * 2 * L + k % (2 * L)
for t in range(T):
    for k in range(2 * L):
        A[ix(t, k), ix(t, k + 1)] += 1; A[ix(t, k + 1), ix(t, k)] += 1
    for j in range(L):
        A[ix(t, 2 * j), ix(t - 1, 2 * j + 1)] += 1; A[ix(t - 1, 2 * j + 1), ix(t, 2 * j)] += 1
e = np.zeros(n); e[0] = 1
G = np.linalg.solve(0.5 * (3 * np.eye(n) - A) + 0.135 * np.eye(n), e)
gt = np.array([G[ix(t, 0)] for t in range(12)]); gx = G[:L]
xi_t = -1 / np.polyfit(np.arange(3, 10), np.log(gt[3:10]), 1)[0]
xi_x = -1 / np.polyfit(np.arange(6, 18), np.log(gx[6:18]), 1)[0]
assert 0.85 < xi_t < 1.0                                 # slices
assert 1.7 < xi_x < 2.0                                  # triangles along a slice (half a link each)
assert near(math.sqrt(3 / 8 / 0.135), 1.667, rel=1e-3)   # continuum estimate, dual-link units
```

## What it assumes
- [3]'s m²_c is measured on dynamical geometries; the decay lengths in item 3 are on the regular lattice, which is the typical local structure only approximately. The comparison is order-of-magnitude.
- Item 2 uses one random graph per profile sample (quenched average of ln Δ′), a stalk of 3 links and a cos² shape; the slab count ignores symmetry factors. None of this enters the sign result except through the sampling, which is stable over seeds.
- The absence of a local source is a statement about the three papers opened here and the 4D paper already in `matter-backreaction-in-4d-cdt`; [4] (8 Ising spins) was not opened, and I did not run an INSPIRE citation search.

## What it leaves open
- A 2D CDT run with a localised source (a heavy worldline, or matter confined to a strip) and a measured response at several separations; in 2D there is no Newtonian force, so this would be a control, not a test.
- Whether the blob affects the controls in `free-particle-controls` and `wilson-line-without-a-force`: those use quenched probe propagators on pure CDT (d = 0), the regime [1] and [3] find unchanged; a dynamical probe with d ≥ 2 components and m₀ below about 0.5 would not be.
- The threshold itself (where between d = 1 and d = 2, or at which m²) from an analytic or determinant-weighted simulation; [1] Sec. 4 says the determinant form needs N below a few hundred.

## Sources
1. J. Ambjørn, A. Görlich, J. Jurkiewicz, H.-G. Zhang, "Pseudo-topological transitions in 2D gravity models coupled to massless scalar fields", Nucl. Phys. B 863 (2012), arXiv:1201.1590. Opened (arXiv TeX, all sections).
2. J. Ambjørn, A. Görlich, J. Jurkiewicz, H.-G. Zhang, "The spectral dimension in 2D CDT gravity coupled to scalar fields", arXiv:1412.3434. Opened (arXiv TeX, Secs. 1 and 4 read; Sec. 3 only searched).
3. J. Ambjørn, A. Görlich, J. Jurkiewicz, H.-G. Zhang, "A c=1 phase transition in two-dimensional CDT/Hořava-Lifshitz gravity?", arXiv:1412.3873. Opened (arXiv TeX, Secs. 2, 4, 5).
4. J. Ambjørn, K. N. Anagnostopoulos, R. Loll, "Crossing the c=1 barrier in 2d Lorentzian quantum gravity", arXiv:hep-lat/9909129 (1999). Corrected 18 December 2026 after `eight-ising-spins-in-2d-cdt` (codinhood, submission #2342): [1] cites hep-th/9904012 (its `aal`, a single Ising model) for the eight-spin result, which is in hep-lat/9909129; that file reads it.
