# zero-action-gravity x two-loop-divergence

- verdict: partial
- framework: zero-action-gravity, revision 6
- revised: task 3154, after `development/induced-r3.md` (task 3130). Was not-addressed.

## Basis
The earlier cell named its route to partial: "the induced R³ coefficient from matter loops for the framework's content". `development/induced-r3.md` computes it.

- **The coefficient** (its Result, Steps 2–4): on a Ricci-flat background the one-loop a₃ coefficient is (N_b − N_f)/15120 times I₁ = Riem³, with N_b and N_f the bosonic and fermionic helicity states. Scalars count 1 (any ξ), vectors 2, Weyl fermions −2. The shared module has the same values (`qg.seeley_dewitt.a3_ricci_flat`, task 3156, once accepted).
- **Finite and fixed** (Step 5): with the proper-time cutoff the ultraviolet end gives a local term ℓ²(N_b − N_f)/(483840π²) I₁. No divergence and no new input beyond the content, ℓ and the cutoff's shape. A massive field adds 1/m²; a massless one gives a non-local term, not computed.
- **The contents:** N_b − N_f = +2 with 70 hidden scalars, −68 with the Higgs-ξ option.
- **Correction to the earlier cell.** It guessed "of order N ℓ²". The count is N_b − N_f, not N: the hidden scalars that fix G nearly cancel this term.
- **Against the metric's term** (Step 6): the entry's pure-gravity coefficient per unit logarithm is about 227 times the matter term for the first content and 9.8 times for the second (order of magnitude). The matter term does not dominate; the earlier cell's hope that the metric's part is "suppressed by 1/N relative to it" fails numerically.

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
```

## Does it get past the published stopping point
No. Of the three shared failures in `synthesis/two-loop-divergence.md`, all remain: the low-energy criterion unchecked, an ultraviolet answer in a restricted setting only, the cutoff not removed.

## What would change the verdict
- **To consistent or reproduces:** rule 2 defined at the next order in 1/N and the order-one R³ term computed; then the two-loop ln μ² coefficient for the light states, and the later coefficients shown fixed by the content and ℓ.
- **To in-tension:** a term at the next order whose coefficient needs a new input beyond the content and ℓ.
- **Back to not-addressed:** the identity Riem∇²Riem = −3I₁, checked on Schwarzschild only, failing on other Ricci-flat backgrounds.

## Sources
- `proposals/zero-action-gravity/development/induced-r3.md` (Result, Steps 1–6, review notes)
- `proposals/zero-action-gravity/proposal.md` (revision 6); `constraints/two-loop-divergence.md`; `synthesis/two-loop-divergence.md`; `project/framework-cell.md`
- `proposals/zero-action-gravity/development/kernel-poles-g16.md` (Result 2: N₁ − g = 39.6 for the ξ content)
- No paper opened for this revision. Disclosure: I wrote the development file, the earlier cell and the attacks.
