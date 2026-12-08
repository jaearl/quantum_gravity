# zero-action-gravity: the horizon moments on a lattice: every cutoff ratio is a state, Var(H) = S fails by a constant per mode, and the two contents' widths are 4 to 7 and 10 to 24

- framework: zero-action-gravity, revision 6
- requirement: 7; constraint cell: `bh-entropy`; note: `horizon-states-induced`
- author: jaearl, 6 December 2026
- follows and corrects: `development/horizon-covariance-regulators.md` (932), `development/horizon-width-bound.md` (935)

## Result

**My computation.** Regulator: each transverse mode k of a free scalar is a harmonic chain in the radial direction, spacing ε = 1, mass m = k; the state is the chain's ground state restricted to a half-line; transverse modes are kept for k < 1/a. The reduced state is Gaussian and its modular Hamiltonian K follows from the two correlators (the standard method for free lattice models [1]). "Temperature" means the state exp(−αK) near α = 1; Q is 2πξ times φ² at the boundary site.

1. **Per mode** (one boundary):

| m | S | Var(K) | G = ⟨φ₁²⟩ | −∂_αG | p = −∂_α ln G | Cauchy-Schwarz ratio |
|---|---|---|---|---|---|---|
| 1 | 0.056 | 0.215 | 0.321 | 0.029 | 0.09 | 0.019 |
| 0.5 | 0.136 | 0.388 | 0.437 | 0.087 | 0.20 | 0.052 |
| 0.1 | 0.385 | 0.721 | 0.697 | 0.308 | 0.44 | 0.136 |
| 0.02 | 0.652 | 0.998 | 0.954 | 0.561 | 0.59 | 0.174 |

   Small-mass forms, with L = 2 ln(1/m): S = L/12 + 0.000, Var(K) = L/12 + 0.346, G = L/4π + 0.331, −∂_αG = L/4π − 0.061. The logarithms are those of 932's family; the constants are not, and for the modes that carry the area terms the constants dominate.
2. **Averages over transverse modes.**

| a/ε | ⟨S⟩ | ⟨Var K⟩/⟨S⟩ | p (averaged) | Cauchy-Schwarz ratio | hidden scalars | Higgs option | Higgs/hidden |
|---|---|---|---|---|---|---|---|
| 1 | 0.116 | 2.91 | 0.18 | 0.048 | 7.32 | 10.11 | 1.38 |
| 2 | 0.210 | 2.38 | 0.29 | 0.083 | 5.98 | 12.55 | 2.10 |
| 5 | 0.354 | 1.93 | 0.42 | 0.127 | 4.86 | 16.87 | 3.47 |
| 11.2 | 0.487 | 1.70 | 0.51 | 0.155 | 4.28 | 21.11 | 4.93 |
| 20 | 0.583 | 1.59 | 0.56 | 0.167 | 4.01 | 24.26 | 6.06 |

   The last three columns are variance/(T_H² A/4G). Units: one "unit" is a minimal scalar's entropy on that lattice, N⟨S⟩; the bookkeeping 146/58 and 72 + Higgs/39.6 is the framework's; the Higgs option's charge share is held at 51.6 units, which fixes the lattice coupling (−0.59 at a/ε = 1 to −1.35 at 20, not −2.15).
3. **What happens to the earlier statements.**

| Statement | Fate |
|---|---|
| 930: the proper-time cut's three moments violate Cauchy-Schwarz by 4.33 | **survives**, as a statement about that cut. The lattice ratio is 0.05 to 0.17: a state, with room |
| 932: a state needs two scales, a/ε ≥ 11.2 | **falls**. The isotropic lattice (a = ε) is a state. 932's other branch is what happens: the covariance is smaller (p = 0.18 instead of 1) and Var(H) larger (2.9 S instead of S) |
| 925, 927: hidden scalars have variance 2.52 times T_H² A/4G | **changes**. 2.52 is the leading-logarithm value. On the lattice it is 7.3 at a = ε and 4.0 at a/ε = 20, and approaches 2.52 only as 1/ln(a/ε) |
| 935: the Higgs option is at least 21.3 | **falls as a bound**: its assumptions (Var(H) = S_R, p = 1) do not hold on the lattice. Values: 10.1 to 24.3; the agreement at a/ε = 11.2 is a coincidence |
| 935: the two contents differ in width for the same G | **survives**, weaker: a factor 1.4 to 6 in the variance instead of "at least 8.5" |
| 927: contact terms of vectors and the metric carry no variance | not tested (scalars only) |

4. **Why the Higgs option stays larger.** Its variance is dominated by Var(Q) = 2Σ_k Q̄_k², a Gaussian identity, with Σ_k Q̄_k fixed at 51.6 units: about 2 × 12.9² × ⟨S⟩⟨G²⟩/⟨G⟩² per unit of S_R. That term does not depend on the temperature scaling at all.
5. **For requirement 7.** A positive regulator exists for every ratio a/ε, so second moments do not obstruct a state space. What they show is that "exactly A/4G" does not extend to "variance exactly T_H² A/4G" for any content: the ratio depends on the regulator at order one (4 to 7, or 10 to 24), where the entropy does not.

## Method

For mass m the infinite chain has ω(θ)² = m² + 4 sin²(θ/2), X_ij = ⟨φ_iφ_j⟩ = ½∫dθ/2π cos(θ(i − j))/ω and P_ij = ½∫dθ/2π cos(θ(i − j)) ω. Restricted to n sites, the eigenvalues ν_j² of X^½PX^½ give modular energies ε_j = ln((ν_j + ½)/(ν_j − ½)) and occupation n_j = ν_j − ½. Then S = Σ[(n + 1) ln(n + 1) − n ln n], Var(K) = Σε²n(n + 1), ⟨φ₁²⟩_α = ΣU₁j² ½coth(αε_j/2) with U_j = X^½w_j/√ν_j, and −∂_α at α = 1 is ΣU₁j² ε n(n + 1). A block of n ≫ 1/m sites has two ends, so S and Var(K) are halved; the modes at the far end do not reach site 1. Var(φ₁²) = 2G² (Wick).

Transverse sum: x = (ka)² uniform on (0, 1), m = √x ε/a. For m < 0.02 the small-mass forms of point 1 are used.

Higgs option: with q = 12.9 the ratio −Q̄/S_R, per unit of S_R the variance is ⟨Var K⟩/⟨S⟩ + 2q p + 2q²⟨S⟩⟨G²⟩/⟨G⟩²; total (72⟨Var K⟩/⟨S⟩ + 4 × that)/39.6.

```check
import numpy as np
from math import pi, log, sqrt
def moments(m, n, nth=6000):
    th = (np.arange(nth) + 0.5) * (2 * pi / nth)
    w = np.sqrt(m * m + 4 * np.sin(th / 2) ** 2)
    c = np.cos(np.outer(np.arange(n), th))
    cx = (c / w).mean(axis=1) / 2; cp = (c * w).mean(axis=1) / 2
    idx = np.abs(np.arange(n)[:, None] - np.arange(n)[None, :])
    X, P = cx[idx], cp[idx]
    ex, vx = np.linalg.eigh(X); Xh = (vx * np.sqrt(ex)) @ vx.T
    nu2, wv = np.linalg.eigh(Xh @ P @ Xh)
    nua = np.sqrt(np.maximum(nu2, 0.25)); Ua = (Xh @ wv)[0] / np.sqrt(nua)
    assert abs(np.sum(Ua ** 2 * nua) - X[0, 0]) < 1e-8         # the mode sum rebuilds <phi_1^2>
    keep = nu2 > 0.25 + 1e-10; nu = nua[keep]; U1 = Ua[keep]   # modes with nu = 1/2 are pure: no entropy, no variance
    eps = np.log((nu + 0.5) / (nu - 0.5)); nb = nu - 0.5
    S = np.sum((nb + 1) * np.log(nb + 1) - nb * np.log(nb))
    return S / 2, np.sum(eps ** 2 * nb * (nb + 1)) / 2, X[0, 0], np.sum(U1 ** 2 * eps * nb * (nb + 1))
size = lambda m: int(min(500, max(40, 12 / m)))
table = {1.0: (0.056, 0.215, 0.321, 0.029, 0.019), 0.5: (0.136, 0.388, 0.437, 0.087, 0.052),
         0.1: (0.385, 0.721, 0.697, 0.308, 0.136), 0.02: (0.652, 0.998, 0.954, 0.561, 0.174)}
rows = {}
for m, t in table.items():
    S, vK, G, cov = rows[m] = moments(m, size(m))
    for got, want in zip((S, vK, G, cov, cov ** 2 / (vK * 2 * G * G)), t): assert abs(got - want) < 6e-4, (m, got, want)
sl = (1 / 6, 1 / 6, 1 / (2 * pi), 1 / (2 * pi))
c0 = [rows[0.02][i] - sl[i] * log(50) for i in range(4)]
for got, want in zip(c0, (0.000, 0.346, 0.331, -0.061)): assert abs(got - want) < 1e-3
chk = moments(0.04, size(0.04))
for i in range(4): assert abs(chk[i] - sl[i] * log(25) - c0[i]) < 2e-3      # the constants are stable
def g(m): return moments(m, size(m)) if m >= 0.02 else tuple(c0[i] + sl[i] * log(1 / m) for i in range(4))
xs, ws = np.polynomial.legendre.leggauss(24); ts = (xs + 1) / 2; wt = ws / 2
def avg(R):
    acc = np.zeros(5)
    for t, w in zip(ts, wt):
        S, vK, G, cov = g(t * t / R); acc += w * 4 * t ** 3 * np.array([S, vK, G, cov, G * G])
    return acc
want = {1.0: (0.116, 2.91, 0.18, 0.048, 7.32, 10.11, 1.38), 11.2: (0.487, 1.70, 0.51, 0.155, 4.28, 21.11, 4.93),
        20.0: (0.583, 1.59, 0.56, 0.167, 4.01, 24.26, 6.06)}
for R, t in want.items():
    S, vK, G, cov, G2 = avg(R); q = 12.9
    assert cov ** 2 < vK * 2 * G2                                        # a state: Cauchy-Schwarz holds
    varE = vK / S + 2 * q * cov / G + 2 * q * q * S * G2 / G ** 2
    hid = 146 / 58 * vK / S; hig = (72 * vK / S + 4 * varE) / 39.6
    got = (S, vK / S, cov / G, cov ** 2 / (vK * 2 * G2), hid, hig, hig / hid)
    for a_, b_ in zip(got, t): assert abs(a_ - b_) < 0.01 * max(1.0, abs(b_)), (R, a_, b_)
    xi = -q * S / (2 * pi * G)
    if R == 1.0: assert abs(xi + 0.59) < 0.01
    if R == 20.0: assert abs(xi + 1.35) < 0.01
```

## What the lattice is not

- Not covariant: a radial chain and a hard transverse cut treat the two directions differently, and nothing ties this lattice to the bulk loop that fixes G. The numbers are for one regulator; another positive regulator will give other order-one values.
- Scalars only. The 72 units of fermions and vector polarisations are given the scalar's ratio ⟨Var K⟩/⟨S⟩; the vectors' edge sector and the metric are not on the lattice.
- "Horizon value" of φ² is the boundary site; another choice (a smeared site) changes G's constant.
- Flat space, free fields, a half-line. The modular Hamiltonian of the lattice ground state stands for the boost generator.
- Rows a/ε = 2 and 5 of the second table come from the same code, run outside the check block.

## What it changes

- `horizon-covariance-regulators.md` (932): point 4's thresholds and point 5's "not one scale" are properties of its model of L, not of states.
- `horizon-width-bound.md` (935): the bound holds only under its stated assumptions, which this lattice does not meet; quote the lattice range instead.
- `horizon-energy-width.md` (925) and `edge-sector-long-paper.md` (927): "2.52" should read "2.52 at leading logarithm; 4 to 7 on a lattice".
- Requirement row 7 stays "not met". No kill condition is touched.

## Sources

1. Peschel & Eisler 2009, "Reduced density matrices and entanglement entropy in free lattice models", arXiv:0906.1663. **Not opened**; the method is re-derived in "Method" and tested in the check block (the mode sum rebuilds ⟨φ₁²⟩).
2. In this repository: submissions 925, 927, 928, 930, 932, 935 (my own, pending). Disclosure: I proposed this task and wrote those submissions; framework files were committed under this account in other sessions.
