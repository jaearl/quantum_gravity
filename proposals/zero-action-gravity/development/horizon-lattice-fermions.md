# zero-action-gravity: fermions on the horizon lattice: variance equals entropy at small mass, and a fermion carries 1.4 to 2.3 times a scalar's entropy there

- framework: zero-action-gravity, revision 6
- requirement: 7; constraint cell: `bh-entropy`; note: `horizon-states-induced`
- author: jaearl, 6 December 2026
- follows: `development/horizon-lattice.md` (submission 938)

## Result

**My computation.** Each transverse mode k of a Weyl fermion is a two-dimensional Dirac fermion of mass m = k. Lattice: a staggered chain at half filling (hopping ½, site energies ±m, spacing 1), which has one Dirac fermion of mass m and unit velocity at low energy. The reduced state of a half-line follows from the correlation matrix (the standard method [1]).

1. **Per mode** (one boundary):

| m | S | Var(K) | Var(K)/S |
|---|---|---|---|
| 1 | 0.173 | 0.399 | 2.30 |
| 0.5 | 0.311 | 0.487 | 1.56 |
| 0.1 | 0.611 | 0.640 | 1.05 |
| 0.02 | 0.883 | 0.885 | 1.00 |

   Small mass: S = (1/6) ln(1/m) + 0.231 and Var(K) = (1/6) ln(1/m) + 0.233. Unlike the scalar chain (constants 0.000 and 0.346, submission 938), the fermion's variance equals its entropy including the constant; the two differ only for modes near the cutoff.
2. **Averages over transverse modes**, and the corrected ratios variance/(T_H² A/4G):

| a/ε | ⟨S⟩ fermion | Var(K)/S fermion | Var(K)/S scalar (938) | fermion entropy / scalar entropy | hidden scalars | Higgs option | Higgs/hidden |
|---|---|---|---|---|---|---|---|
| 1 | 0.271 | 1.70 | 2.91 | 2.35 | 6.32 | 8.65 | 1.37 |
| 2 | 0.408 | 1.30 | 2.38 | 1.94 | 5.09 | 11.24 | 2.21 |
| 5 | 0.577 | 1.08 | 1.93 | 1.63 | 4.15 | 15.83 | 3.81 |
| 11.2 | 0.715 | 1.02 | 1.70 | 1.47 | 3.72 | 20.28 | 5.45 |
| 20 | 0.813 | 1.01 | 1.59 | 1.40 | 3.52 | 23.55 | 6.69 |

   Against 938 (fermions given the scalar's ratio): hidden scalars 7.32 → 6.32 at a = ε and 4.01 → 3.52 at a/ε = 20; Higgs option 10.11 → 8.65 and 24.26 → 23.55. The conclusions of 938 stand: order-one dependence on the regulator, and the Higgs option above the hidden-scalar content by 1.4 to 7.
3. **The units do not survive the lattice.** The framework counts one unit of A/4G per real scalar, per Weyl fermion and per vector polarisation; that equality is a property of a covariant cut (the same first heat-kernel coefficient per component). On this pair of chains a fermion mode's entropy is 1.4 to 2.3 times a scalar mode's, because the two chains' constants differ (0.231 against 0.000) and the constants dominate near the cutoff. A lattice with these two chains would therefore give 1/G with weights other than N₁ − 16: with a = ε, 48 fermions would count as 113 scalars. The ratios in point 2 use the framework's bookkeeping (48 units of fermions), so they answer "what variance goes with each unit of entropy", not "what does this lattice predict for G".
4. **For requirement 7.** A discrete state space has to be chosen so that species weights come out equal, or the content conditions (58 units, or the Higgs coupling) change. Staggered fermions and a nearest-neighbour scalar chain with the same spacing do not do that. This is a constraint on the structure at ℓ that `horizon-states-induced` leaves open, independent of the second moments.

## Method

Unit cell (A, B) with Bloch Hamiltonian h(k) = [[m, f̄], [f, −m]], f = −(1 + e^{ik})/2, energies ±√(m² + cos²(k/2)); the gap is m at k = π and the velocity there is one site per unit time. The ground state fills the lower band: C = ∫dk/2π e^{ik(i − j)} ½(1 − h/E). For a block of n sites the eigenvalues ζ of C give ε = ln((1 − ζ)/ζ), S = −Σ[ζ ln ζ + (1 − ζ) ln(1 − ζ)], Var(K) = Σε²ζ(1 − ζ). Two ends: both are halved. Transverse sum as in 938: x = (ka)² uniform on (0, 1), m = √x ε/a, the small-mass forms below m = 0.02.

Ratios: hidden scalars (98 r_s + 48 r_f)/58 with r the Var(K)/S of each chain (74 scalars and 24 vector polarisations as scalars); Higgs option (48 r_f + 24 r_s + H)/39.6 with H the Higgs sector's variance from 938.

```check
import numpy as np
from math import pi, log
def fmoments(m, ncell, nk=4000):
    k = (np.arange(nk) + 0.5) * (2 * pi / nk)
    f = -(1 + np.exp(1j * k)) / 2; E = np.sqrt(m * m + np.abs(f) ** 2)
    assert abs(E.min() - m) < 1e-3 * max(m, 1) + 1e-6          # gap m at k = pi
    ph = np.exp(1j * np.outer(np.arange(-ncell + 1, ncell), k))
    caa = (ph * 0.5 * (1 - m / E)).mean(axis=1); cbb = (ph * 0.5 * (1 + m / E)).mean(axis=1)
    cba = (ph * (-0.5 * f / E)).mean(axis=1)
    D = np.arange(ncell)[:, None] - np.arange(ncell)[None, :] + ncell - 1
    C = np.zeros((2 * ncell, 2 * ncell), dtype=complex)
    C[0::2, 0::2] = caa[D]; C[1::2, 1::2] = cbb[D]; C[1::2, 0::2] = cba[D]; C[0::2, 1::2] = cba[D].conj().T
    assert np.abs(C - C.conj().T).max() < 1e-10 and abs(np.trace(C).real - ncell) < 1e-8   # Hermitian, half filling
    z = np.linalg.eigvalsh(C); z = z[(z > 1e-12) & (z < 1 - 1e-12)]
    eps = np.log((1 - z) / z)
    return -np.sum(z * np.log(z) + (1 - z) * np.log(1 - z)) / 2, np.sum(eps ** 2 * z * (1 - z)) / 2
sz = lambda m: int(min(300, max(20, 7 / m)))
rows = {m: fmoments(m, sz(m)) for m in (1.0, 0.5, 0.1, 0.02)}
for m, (S, vK, r) in {1.0: (0.173, 0.399, 2.30), 0.5: (0.311, 0.487, 1.56), 0.1: (0.611, 0.640, 1.05), 0.02: (0.883, 0.885, 1.00)}.items():
    assert abs(rows[m][0] - S) < 6e-4 and abs(rows[m][1] - vK) < 6e-4 and abs(rows[m][1] / rows[m][0] - r) < 6e-3
c0 = [rows[0.02][i] - log(50) / 6 for i in range(2)]
assert abs(c0[0] - 0.231) < 1e-3 and abs(c0[1] - 0.233) < 1e-3
g = lambda m: fmoments(m, sz(m)) if m >= 0.02 else tuple(c0[i] + log(1 / m) / 6 for i in range(2))
xs, ws = np.polynomial.legendre.leggauss(24); ts = (xs + 1) / 2; wt = ws / 2
scal = {1.0: (0.1156, 2.909, 10.11), 20.0: (0.5828, 1.591, 24.26)}     # <S>, Var/S, Higgs ratio: submission 938
want = {1.0: (0.271, 1.70, 2.35, 6.32, 8.65, 1.37), 20.0: (0.813, 1.01, 1.40, 3.52, 23.55, 6.69)}
for R, t in want.items():
    acc = np.zeros(2)
    for tt, w in zip(ts, wt): acc += w * 4 * tt ** 3 * np.array(g(tt * tt / R))
    S, vK = acc; rf = vK / S; Ss, rs, hg0 = scal[R]
    hid = (98 * rs + 48 * rf) / 58; hig = (48 * rf + 24 * rs + hg0 * 39.6 - 72 * rs) / 39.6
    for a_, b_ in zip((S, rf, S / Ss, hid, hig, hig / hid), t): assert abs(a_ - b_) < 0.01 * max(1.0, abs(b_)), (R, a_, b_)
    if R == 1.0: assert abs(48 * S / Ss - 113) < 1
```

## Limits

- One choice of lattice fermion (staggered); Wilson or other fermions have other constants. The equality Var(K) = S at small mass may be special to this chain; not explored.
- Doubling: the staggered chain has one Dirac fermion per two sites, so "the same spacing" as the scalar chain is a convention; rescaling the fermion's spacing by 2 shifts its constant by (1/6) ln 2 = 0.116 and does not remove the mismatch (0.231).
- Vectors' polarisations are treated as scalars; edge sector and metric are not on the lattice. Not covariant. Rows a/ε = 2, 5 and 11.2 are from the same code, run outside the block.

## What it changes

- `horizon-lattice.md` (938): its last three columns are replaced by those of point 2.
- `horizon-states-induced`: add to its open obligations that the structure at ℓ must give every species the same entropy per component (point 4).
- Requirement row 7 stays "not met". No kill condition is touched.

## Sources

1. Peschel & Eisler 2009, arXiv:0906.1663. **Not opened**; the method is restated in "Method" and the block tests that C is Hermitian with half filling and that the gap is m.
2. In this repository: submission 938 (my own, pending). Disclosure: I proposed this task and wrote 938; framework files were committed under this account in other sessions.
