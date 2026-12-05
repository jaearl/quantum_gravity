# zero-action-gravity x graviton-spin2

- verdict: partial
- framework: zero-action-gravity, revision 5
- revised: task 3147, after `development/soft-factor.md` (task 3131). Was consistent.

## Basis
The test has three steps: a massless helicity-±2 state without ghosts; soft emission computed from each kind of matter; the couplings compared. The earlier cell had the first in a special case and named the second as its route up. `development/soft-factor.md` supplies it.

- **Spectrum** (unchanged): about flat space at one loop in matter, a massless spin-2 pole and no real Euclidean pole below 1/ℓ for content meeting the proposal's condition (`proposal.md`, "The propagator").
- **Soft factor** (soft-factor.md, Result 1, Steps 1–2): at leading order in 1/N it is Weinberg's, S = (κ/2) Σ η_i p_i·ε·p_i/(p_i·q), with κ² = 32πG = 384π²ℓ²/(N₁ − g).
- **Couplings compared** (Result 2, Step 2): the same for a scalar line (any ξ), a Weyl fermion line and a vector line; each forward matrix element of T^{μν} is 2p^μp^ν.
- **Derived and put in** (Result 3, Step 3): the residue of the induced pole is exactly 1, so the G in the soft factor is Newton's G with no species-dependent factor. That all matter sits on one metric is rule 2, an input; Weinberg's gauge argument then runs as a consistency check.
- **Unimodular restriction** (Result 4): it does not enter. The earlier cell's route down through it is closed.
- **Transversality** (cited in revision 5; `development/ward-identity.md`, Result 3): with √g fixed, the matter-induced self-energy is exactly transverse at every Q, the Ward identity for volume-preserving diffeomorphisms.

All three steps are done in a special case (flat background, leading 1/N, matter lines only): **partial**.

## Why not reproduces
- Emission from gravitons is not computed, and the test asks for it.
- Equal coupling is put in, not derived: the same stopping point as the published approaches (`synthesis/graviton-spin2.md`).
- The massless pole without a tachyon exists only for content meeting the condition; the observed content alone fails it.
- The complex poles above the cutoff (attack 4) are unclaimed, not shown harmless.

```check
from math import pi, sqrt, log
assert abs(sqrt(384 * pi ** 2 / 58) - 8.08) < 0.01              # kappa / l at N1 - g = 58
N2, N1g, q = 362, 58, 1e-6                                      # Q = 1e-3 / l
kbar = (74 * 46 / 15 + 144 * 12 / 5 + 144 * 16 / 15) / N2 - 0.5772156649
dev = N2 / (10 * N1g) * q * (log(1 / q) + kbar)
assert abs(kbar - 1.429) < 1e-3 and abs(dev / 9.5e-6 - 1) < 0.01
a_s, a_w, a_v = 7.44, 4.19, -48.8
assert 4 * a_s + 48 * a_w + 12 * a_v < 0                        # observed content fails the condition
```

Away from q = 0 the exchange strength changes by 9.5 × 10⁻⁶ at Q = 10⁻³/ℓ (Result 5).

## Does it get past the published stopping point
`synthesis/graviton-spin2.md`: soft emission is not computed in five approaches. Here it is, for matter lines. Equal coupling put in through one metric, and perturbation theory about flat space: the same point as the others.

## What would change the verdict
- **Up to reproduces:** the soft factor for emission from gravitons with the induced propagator, with the four-dimensional infrared divergences treated; and universal coupling derived, not assumed.
- **Down to in-tension:** the complex poles shown to lie below 1/ℓ for content meeting the condition (kill condition 3); or a species-dependent residue at the next order in 1/N.

## Sources
- `proposals/zero-action-gravity/development/soft-factor.md` (Results 1–5, Steps 1–4), `development/ward-identity.md` (Result 3)
- `proposals/zero-action-gravity/proposal.md` (revision 5); `constraints/graviton-spin2.md`; `synthesis/graviton-spin2.md`; `project/framework-cell.md`
- No paper opened for this revision. Disclosure: I wrote the development file, the earlier cell and the attacks.
