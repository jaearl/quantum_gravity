# A positivity test for induced gravity: the horizon entropy of each free sector

- id: sector-entropy-positivity
- kind: note
- status: speculative

## The idea

If gravity has no action of its own and Newton's constant comes entirely from matter loops with a physical cutoff, then the horizon entropy A/4G is a sum of one term per field, with no bare term to absorb anything. Free fields in the vacuum are uncorrelated with each other, so if A/4G is the entanglement entropy of the fields across the horizon, each field's term is the entropy of a density matrix and cannot be negative. With a proper-time cutoff a gauge vector's term is negative: −4 against +1 for a real scalar. So in such a framework either the horizon entropy is not a count of states, or the proper-time cutoff is not one that a Hilbert space can realise, in which case the vector's weight in 1/G is not −4 either. This note sets out the budget, species by species, and puts numbers to it for the contents in `proposals/zero-action-gravity`.

## Assumptions

1. Gravity is induced: 1/G is the sum of one-loop contributions with a physical cutoff length ℓ and no bare term, as in [1, Sec. 8.2] and rule 2 of `zero-action-gravity`.
2. The cutoff is a lower limit ℓ² on proper time, the same for the effective action and for the entropy [1, Eqs. 126, 131].
3. The entropy of a horizon is computed by the conical (replica) method, as in [1].
4. Fields are free on the background, so the vacuum is a product over species.
5. A von Neumann entropy is non-negative.

## Mathematical structure

Write every area term in units of $A/(48\pi\ell^2)$. From [1], four dimensions:

$$
\frac{1}{G} = \frac{N_1 - g}{12\pi\ell^2},\qquad N_1 = N_s(1-6\xi) + N_w - 4N_v \qquad \text{[1, Eqs. 137, 141, 148, 319]}
$$

$$
S_{\rm BH} = \frac{A}{4G} = (N_1 - g)\,\frac{A}{48\pi\ell^2},\qquad S_{\rm bulk} = N_{\rm b}\,\frac{A}{48\pi\ell^2},\quad N_{\rm b} = N_s + N_w + 2N_v \qquad \text{[1, Eqs. 126–128, 320]}
$$

$N_s$, $N_w$, $N_v$ count real scalars, Weyl fermions and gauge vectors; $g$ is the metric's own loop in `zero-action-gravity`. $N_{\rm b}$ counts physical polarisations, with a Weyl fermion counting 1 (the review's weight ½ per fermionic degree of freedom). $S_{\rm bulk}$ is the entanglement entropy of the propagating modes. The difference is

$$
S_{\rm BH} = S_{\rm bulk} - \big(6\xi N_s + 6N_v + g\big)\frac{A}{48\pi\ell^2} \qquad \text{(compare [1, Eq. 322])}
$$

| Sector | share of $1/G$ | bulk entropy | remainder | status of the remainder |
|---|---|---|---|---|
| real scalar | $1 - 6\xi$ | 1 | $-6\xi$ | "no known way to give a statistical meaning to this entropy" [1, after Eq. 142] |
| Weyl fermion | 1 | 1 | 0 | – |
| gauge vector | $-4$ | 2 | $-6$ | Kabat's contact term; the entanglement entropy of edge modes [2, abstract] |
| metric loop | $-g$ | not computed for rule 2 | – | for ordinary gravity $2 - 48 = -46$ [1, Eq. 150] |

**The test.** By assumption 4 the reduced state of the vacuum outside the horizon is a product over species, so $S = \sum_i S_i$ with each $S_i \ge 0$ (assumption 5). With a bare $1/G$ only the total is physical; [2] notes that the sign of the leading term of the contact entropy "is not universal under a change of regulator scheme". With no bare term and a physical ℓ (assumption 1) there is nothing to shift: each sector's share of $A/4G$ is fixed, and the vector's is $-4$. Then one of two things holds.

- **(i)** The conical entropy at a proper-time cutoff is not the sector's von Neumann entropy. $A/4G$ is then not the constituents' entanglement entropy, and the framework still owes an account of what it counts.
- **(ii)** The proper-time cutoff has no realisation as a regulated Hilbert space for gauge fields. In a regulator that has one (a lattice), the vector's horizon entropy is non-negative, and if entropy and $1/G$ stay locked together as they do for minimal fields [1, Eq. 320], its share of $1/G$ is non-negative too. The weight $-4N_v$ in $N_1$ is then an artefact of the cutoff. **Argued, not computed.**

The same holds for a scalar with $\xi > 1/6$, whose share $1 - 6\xi$ is negative [1, after Eq. 144].

```check
from fractions import Fraction as F
def budget(ns, nw, nv, g, xi_scalars=0, xi=F(0)):
    """Units of A / (48 pi l^2): bulk, xi term, vector contact term, metric loop, total = N1 - g."""
    bulk = ns + nw + 2*nv
    xi_term = -6*xi*xi_scalars
    contact = -6*nv
    total = bulk + xi_term + contact - g
    n1 = (ns - xi_scalars) + xi_scalars*(1 - 6*xi) + nw - 4*nv
    assert total == n1 - g
    return bulk, xi_term, contact, -g, total
assert budget(4, 45, 12, 0) == (73, 0, -72, 0, 1)                      # Standard Model
assert budget(74, 48, 12, 16) == (146, 0, -72, -16, 58)                # SM + 3 nu_R + 70 scalars, g = 16
assert budget(104, 48, 12, 20) == (176, 0, -72, -20, 84)               # proposal table, 100 scalars, g = 20
assert budget(154, 48, 12, 46) == (226, 0, -72, -46, 108)              # proposal table, 150 scalars, g = 46
b = budget(4, 48, 12, 14, xi_scalars=4, xi=F(-206, 100))               # no new field, Higgs xi = -2.06, g = 14
assert b[0] == 76 and abs(float(b[1]) - 49.44) < 1e-9 and abs(float(b[4]) - 39.44) < 1e-9
assert abs(146/58 - 2.517) < 1e-3 and abs(72/58 - 1.241) < 1e-3 and abs(float(b[1]/b[4]) - 1.254) < 1e-3
assert F(2, 6) - 1 == F(-4, 6) and F(2, 6) - 8 == F(-46, 6)            # [1] Eqs. 148 and 150 at d = 4, times 6
```

## What it has been checked against

- `bh-entropy`: not passed and not failed. The note shows that reproducing the coefficient ¼ with the induced G does not by itself make the entropy a count; **computed** for the budget, **argued** for the fork.
- `entropy-bounds` and the rest: not yet checked.

## How it differs from existing approaches

The ingredients are published: the mismatch between entropy and 1/G for non-minimal fields and vectors [1, Secs. 3.15, 3.16], its form in the induced-gravity models of Frolov, Fursaev and Zelnikov [1, Eqs. 321–323], and the vector's term as edge modes [2]. What I have not found stated is the use made here: with no bare term, each sector's share has a fixed sign that can be tested against positivity. I searched only [1] and [2]; an earlier statement of the same test would not surprise me.

## What it predicts

Nothing measurable. For `zero-action-gravity` it gives numbers a derivation of its black-hole states must reproduce (units of $A/(48\pi\ell^2)$; each row sums to $N_1 - g$):

| Content | bulk | ξ term | vector contact | metric | total |
|---|---|---|---|---|---|
| Standard Model, g = 0 | 73 | 0 | −72 | 0 | 1 |
| SM + 3ν_R + 70 scalars, g = 16 | 146 | 0 | −72 | −16 | 58 |
| SM + 3ν_R + 100 scalars, g = 20 | 176 | 0 | −72 | −20 | 84 |
| SM + 3ν_R + 150 scalars, g = 46 | 226 | 0 | −72 | −46 | 108 |
| SM + 3ν_R, Higgs ξ = −2.06, g = 14 | 76 | +49.4 | −72 | −14 | 39.4 |

- Second row: the entropy is (2.52 − 1.24 − 0.28) × A/4G, a difference of terms larger than itself. The Standard Model's twelve vectors always cost 72.
- Last row (no new field): the ξ term is 1.25 × A/4G, more than the whole entropy, and of the kind [1] says has no statistical meaning.
- Under horn (ii) the content condition of `zero-action-gravity` changes. Its "67 to 110 hidden minimal scalars" exist to outweigh $-4N_v = -48$ and $-g$; if the vectors' weight is not negative, far fewer are needed. Not computed.

## What would kill it

1. A weight misread from [1] (Eqs. 126–128, 137, 141, 148): the table is then wrong.
2. A term in the framework that acts as a bare 1/G after all (from the measure, or from the metric loop), so that the split by sector depends on the regulator: the test is then void, as in ordinary gravity.
3. Sectors that are not independent at this order, for instance through the metric loop: assumption 4 fails and only the total needs to be non-negative. It is, in every row.
4. A regulated Hilbert space for the Maxwell field in which the horizon entropy is non-negative and the field's share of the induced 1/G is still −4 times a scalar's: horn (ii) is then false and horn (i) is forced.

Disclosure: I wrote the seven attacks on `zero-action-gravity` and most of its scorecard cells.

## Sources

1. Solodukhin 2011, "Entanglement entropy of black holes", Living Rev. Relativ. 14, 8, arXiv:1104.3712, Secs. 3.14–3.16 and 8.1–8.2 (Eqs. 126–151, 318–323). **Opened** in part.
2. Donnelly & Wall 2015, "Entanglement entropy of electromagnetic edge modes", arXiv:1412.1895, abstract and introduction. **Opened** in part.
