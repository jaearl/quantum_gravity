# zero-action-gravity: equal entropy per component on the horizon lattice needs a fermion spacing 2.5 to 3.9 times the scalar's; the widths barely move

- framework: zero-action-gravity, revision 6
- requirement: 7; constraint cell: `bh-entropy`; note: `horizon-states-induced`
- author: jaearl, 6 December 2026
- follows: `development/horizon-lattice-fermions.md` (submission 941); last file of the lattice series

**Outcome against requirement 7 (one line, as the coordinator asked): the row stays "not met"; the series shows that a positive lattice regulator can carry the framework's entropy bookkeeping only with a species-dependent spacing (fermions 2.5 to 3.9 times coarser than scalars), and that the horizon-energy variance is regulator dependent at order one (3.6 to 7.1 times T_H² A/4G for hidden scalars, 9.7 to 23.6 for the Higgs option), so requirement 7 can be asked for the count and not for the width.**

## Result

**My computation**, with the chains of 938 and 941. ε is the scalar chain's spacing, λε the staggered fermion chain's, a the transverse cut. λ is fixed by demanding that a Weyl fermion and a real scalar have the same entropy averaged over transverse modes (the framework's "one unit each").

| a/ε | λ | Var(K)/S fermion | Var(K)/S scalar | hidden scalars | Higgs option | Higgs/hidden |
|---|---|---|---|---|---|---|
| 1 | 2.53 | 2.59 | 2.91 | 7.06 | 9.73 | 1.38 |
| 2 | 2.76 | 1.98 | 2.38 | 5.65 | 12.07 | 2.14 |
| 5 | 3.29 | 1.43 | 1.93 | 4.45 | 16.26 | 3.66 |
| 11.2 | 3.70 | 1.16 | 1.70 | 3.84 | 20.46 | 5.33 |
| 20 | 3.86 | 1.07 | 1.59 | 3.57 | 23.63 | 6.61 |

The last three columns are variance/(T_H² A/4G).

1. **λ is not one number.** It runs from 2.5 to 3.9 and tends to e^(6 × 0.231) = 4.0, the value that cancels the difference of the two chains' small-mass constants. A single matched lattice exists only for one value of a/ε at a time.
2. **Matching the entropies does not match the variances.** On the matched lattice the fermion's Var(K)/S is still 11 to 33 per cent below the scalar's. Second moments are a separate, regulator-dependent datum for each species.
3. **The widths barely move** from 941's same-spacing values (hidden scalars 6.32 to 3.52, Higgs option 8.65 to 23.55): the fermions' share is too small to matter beside the scalars' and the Higgs charge's. This table is the internally consistent version; 941's and 938's are superseded.
4. **What λ means.** A regulator in which the cutoff length depends on the species is not what rule 2 states (one ℓ for every field). Either the discrete structure behind rule 2 is not a pair of independent chains like these, or the equality of weights has to come from a symmetry that ties the species together. That is an obligation for `horizon-states-induced`, not a refutation.

## Method

A fermion chain of spacing λ has mode mass kλ in its own units, so its transverse average at cut a is 941's function evaluated at a/(λε). λ solves ⟨S_f⟩(a/λε) = ⟨S_s⟩(a/ε) by bisection (done outside the block; the block verifies the solutions). Ratios as in 941: hidden scalars (98 r_s + 48 r_f)/58; Higgs option (48 r_f + 24 r_s + H)/39.6, H the Higgs sector's variance from 938.

```check
import numpy as np
from math import pi, log, exp
def fmoments(m, ncell, nk=4000):
    k = (np.arange(nk) + 0.5) * (2 * pi / nk)
    f = -(1 + np.exp(1j * k)) / 2; E = np.sqrt(m * m + np.abs(f) ** 2)
    ph = np.exp(1j * np.outer(np.arange(-ncell + 1, ncell), k))
    caa = (ph * 0.5 * (1 - m / E)).mean(axis=1); cbb = (ph * 0.5 * (1 + m / E)).mean(axis=1)
    cba = (ph * (-0.5 * f / E)).mean(axis=1)
    D = np.arange(ncell)[:, None] - np.arange(ncell)[None, :] + ncell - 1
    C = np.zeros((2 * ncell, 2 * ncell), dtype=complex)
    C[0::2, 0::2] = caa[D]; C[1::2, 1::2] = cbb[D]; C[1::2, 0::2] = cba[D]; C[0::2, 1::2] = cba[D].conj().T
    z = np.linalg.eigvalsh(C); z = z[(z > 1e-12) & (z < 1 - 1e-12)]
    eps = np.log((1 - z) / z)
    return -np.sum(z * np.log(z) + (1 - z) * np.log(1 - z)) / 2, np.sum(eps ** 2 * z * (1 - z)) / 2
sz = lambda m: int(min(300, max(20, 7 / m)))
r02 = fmoments(0.02, sz(0.02)); c0 = [r02[i] - log(50) / 6 for i in range(2)]
g = lambda m: fmoments(m, sz(m)) if m >= 0.02 else tuple(c0[i] + log(1 / m) / 6 for i in range(2))
xs, ws = np.polynomial.legendre.leggauss(24); ts = (xs + 1) / 2; wt = ws / 2
def favg(R):
    acc = np.zeros(2)
    for t, w in zip(ts, wt): acc += w * 4 * t ** 3 * np.array(g(t * t / R))
    return acc
scal = {1.0: (0.1156, 2.909, 10.11), 20.0: (0.5828, 1.591, 24.26)}       # <S>, Var/S, Higgs ratio: submission 938
want = {1.0: (2.525, 2.59, 7.06, 9.73, 1.38), 20.0: (3.863, 1.07, 3.57, 23.63, 6.61)}
for R, (lam, rf_w, hid_w, hig_w, x_w) in want.items():
    Ss, rs, h0 = scal[R]; S, vK = favg(R / lam); rf = vK / S
    assert abs(S - Ss) < 5e-4                                               # entropies matched at this lambda
    assert favg(R / (lam * 1.05))[0] < Ss < favg(R / (lam * 0.95))[0]       # and lambda is bracketed
    hid = (98 * rs + 48 * rf) / 58; hig = (48 * rf + 24 * rs + h0 * 39.6 - 72 * rs) / 39.6
    for a_, b_ in zip((rf, hid, hig, hig / hid), (rf_w, hid_w, hig_w, x_w)): assert abs(a_ - b_) < 0.01 * max(1.0, abs(b_)), (R, a_, b_)
    assert rf < rs
assert abs(exp(6 * 0.231) - 4.0) < 0.01 and abs(1 - 2.59 / 2.909 - 0.11) < 0.01 and abs(1 - 1.07 / 1.591 - 0.33) < 0.01
```

## Limits

- As in 938 and 941: two particular chains, not covariant, vectors' polarisations as scalars, edge sector and metric absent, flat half-line. Rows a/ε = 2, 5 and 11.2 were computed with the same code outside the block.
- Matching was done on the averaged entropy only; a mode-by-mode match is impossible with one λ.

## What it changes

- Supersedes the ratio columns of `horizon-lattice.md` (938) and `horizon-lattice-fermions.md` (941).
- `horizon-states-induced`: point 4 above as an open obligation.
- No verdict, requirement row or kill condition moves.

## Sources

1. In this repository: submissions 938 and 941 (my own, pending). No external source is used. Disclosure: I proposed this task and wrote both; framework files were committed under this account in other sessions.
