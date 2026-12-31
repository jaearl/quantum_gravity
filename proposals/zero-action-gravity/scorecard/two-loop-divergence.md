# zero-action-gravity x two-loop-divergence

- verdict: partial
- framework: zero-action-gravity, revision 6
- revised: task 5239, after `development/riem-box-riem.md` (task 3774). Verdict unchanged since task 3154, which followed `development/induced-r3.md` (task 3130).

## Basis
The earlier cell named its route to partial: "the induced R³ coefficient from matter loops for the framework's content". `development/induced-r3.md` computes it.

- **The coefficient** (its Result, Steps 2–4): on a Ricci-flat background the one-loop a₃ coefficient is (N_b − N_f)/15120 times I₁ = Riem³, with N_b and N_f the bosonic and fermionic helicity states. Scalars count 1 (any ξ), vectors 2, Weyl fermions −2. It uses Riem∇²Riem = −3I₁, now derived for every four-dimensional Ricci-flat background (`development/riem-box-riem.md`, Steps 1 and 2). The shared module has the same values (`qg.seeley_dewitt.a3_ricci_flat`).
- **Finite and fixed** (Step 5): with the proper-time cutoff the ultraviolet end gives a local term ℓ²(N_b − N_f)/(483840π²) I₁. No divergence and no new input beyond the content, ℓ and the cutoff's shape. A massive field adds 1/m²; a massless one gives a non-local term, not computed.
- **The contents:** N_b − N_f = +2 with 70 hidden scalars, −68 with the Higgs-ξ option.
- **Ruled out:** this cell's "back to not-addressed" condition, that the identity fail off Schwarzschild. It is proved there for all cases, and holds on a Kasner metric that file does not use (block below).
- **Against the metric's term** (Step 6): the entry's pure-gravity coefficient per unit logarithm is about 227 times the matter term for the first content and 9.8 times for the second (order of magnitude).

The test's pass as a completion is "the R³ coefficient and all later ones fixed from finitely many inputs". The leading-order R³ coefficient is fixed, in a special case (matter loops, Ricci-flat background, one loop): **partial**.

## Why not higher
- Between the matter term and the pure-gravity two-loop term lies an order-one term, a matter loop containing one metric propagator. It is not computed, and rule 2 is "defined to this order only".
- The low-energy criterion (the two-loop ln μ² coefficient of the four-graviton amplitude) is not checked. `constraints/two-loop-divergence.md` gives it as −K(N_b − N_f)/8 for the light states; with the graviton's two states, N_b − N_f is 4 or −66 for the two contents if every state is light.
- The cutoff is kept, not removed (kill condition 4).

```check
count = lambda ns, nw, nv: ns + 2 * nv - 2 * nw           # N_b - N_f, matter only
assert count(74, 48, 12) == 2 and count(4, 48, 12) == -68
assert count(74, 48, 12) + 2 == 4 and count(4, 48, 12) + 2 == -66     # with the graviton
assert 3 * 5040 == 15120 and 32 * 15120 == 483840
ratio = lambda n1g, net: 209 / 3840 * 483840 / (n1g * abs(net))
assert abs(ratio(58, 2) - 227) < 0.1 and abs(ratio(39.6, -68) - 9.78) < 0.01
# Riem box Riem = -3 I1 on Kasner (-3/13, 4/13, 12/13), in an orthonormal frame at t = 1 (every component goes as t^-2)
from fractions import Fraction as F
from itertools import product
p = [F(0), F(-3, 13), F(4, 13), F(12, 13)]; eta = (-1, 1, 1, 1); N = range(4)
assert sum(p) == 1 and sum(q * q for q in p) == 1
Rm = {}
for a, b in ((a, b) for a in N for b in N if a < b):
    v = p[b] * (1 - p[b]) if a == 0 else p[a] * p[b]         # R_{0i0i} = -a''/a, R_{ijij} = H_i H_j
    Rm.update({(a, b, a, b): v, (b, a, b, a): v, (a, b, b, a): -v, (b, a, a, b): -v})
r = lambda *k: Rm.get(k, F(0))
assert all(sum(eta[a] * r(a, b, a, c) for a in N) == 0 for b in N for c in N)              # Ricci-flat
up = lambda k: eta[k[0]] * eta[k[1]] * eta[k[2]] * eta[k[3]]
K = sum(up(k) * v * v for k, v in Rm.items())
box_K = -(20 - 4) * K                                        # K ~ t^-4, box = -(d_t^2 + (1/t) d_t)
grad2 = F(0)
for ax in N:
    for k in product(N, repeat=4):
        v = -2 * r(*k) if ax == 0 else F(0)                  # d_t of t^-2
        for pos, x in enumerate(k):                          # nabla_i e_0 = H_i e_i, nabla_i e_i = H_i e_0
            if ax and x in (0, ax): v -= p[ax] * r(*k[:pos], ax if x == 0 else 0, *k[pos + 1:])
        grad2 += eta[ax] * up(k) * v * v
I1 = sum(v * up(k) * eta[m] * eta[n] * r(k[2], k[3], m, n) * r(m, n, k[0], k[1]) for k, v in Rm.items() for m in N for n in N)
assert I1 != 0 and box_K / 2 - grad2 == -3 * I1
```

## Does it get past the published stopping point
No. All three shared failures in `synthesis/two-loop-divergence.md` remain: the low-energy criterion unchecked, an ultraviolet answer in a restricted setting only, the cutoff not removed.

## What would change the verdict
- **To consistent or reproduces:** rule 2 defined at the next order in 1/N and the order-one R³ term computed; then the two-loop ln μ² coefficient for the light states, and the later coefficients shown fixed by the content and ℓ.
- **To in-tension:** a term at the next order whose coefficient needs a new input beyond the content and ℓ.

## Sources
- `proposals/zero-action-gravity/development/induced-r3.md` (Result, Steps 1–6, review notes), `development/riem-box-riem.md` (Results 1–4, Steps 1–3)
- `proposals/zero-action-gravity/proposal.md` (revision 6); `constraints/two-loop-divergence.md`; `synthesis/two-loop-divergence.md`; `project/framework-cell.md`
- `proposals/zero-action-gravity/development/kernel-poles-g16.md` (Result 2: N₁ − g = 39.6 for the ξ content)
- No paper opened for this revision. Disclosure: codinhood wrote `induced-r3.md`, the earlier cells and the attacks; jaearl wrote `riem-box-riem.md` and this revision.
