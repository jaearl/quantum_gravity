# zero-action-gravity: a smooth proper-time cut does not remove the spin-2 zero for the hidden-scalar content, and can for the Higgs option

- framework: zero-action-gravity, revision 4 (revision 5 pending, task 3193)
- requirement: 2; kill conditions 3 and 4; prediction 1
- author: codinhood, 6 December 2026

## Result

1. **The value of D₂ far above the cutoff does not depend on the regulator.** For any weight w on the proper time that leaves 1/G finite,

$$D_2(q\to\infty) = 1 - \frac{N_s + N_w - 4N_v}{N_1 - g},$$

because the 1/x tail of each species' Weyl form factor is the Einstein term's own second-order part. With ξ = 0 this is −g/(N₁ − g) = −0.276 for 70 hidden scalars: negative, so **D₂ has a zero on the Euclidean axis for every weight**. The zero is where matter's share of 1/G, dying away above the cutoff, falls below the metric's share g, which the framework keeps constant.
2. **Hidden-scalar content: the zero moves outward and its residue grows** (table). It never leaves the real axis. The undecaying term in the static force grows from −2.9 cos(1.01 r/ℓ) to as much as −6.2 cos(1.67 r/ℓ).
3. **Higgs option (ξ = −2.15): D₂ → +0.90, and the zeros come as a pair** (q = 1.004 and 7.06 for the sharp cut). Softer weights bring them together and off the axis: none for w = 1 − exp(−u^{1.5}) or for the Pauli–Villars weight (1 − e^{−u})². The oscillation then decays, over 1.0ℓ and 3.3ℓ.
4. **Long distances do not move.** G is fixed by the normalisation; the 1/r³ coefficient is unchanged exactly; the 1 and 10 per cent distances move by 0.3 and 0.9 per cent (hidden scalars), 2.6 and 4.4 per cent (Higgs option).
5. **The numbers in prediction 1 do move.** "No zero below 1/ℓ", with ℓ defined through G, needs 51 to 70 hidden scalars, or ξ below −1.67 to −2.15, depending on the weight.

| Weight | 70 scalars: q₀ | residue | ξ = −2.15: zeros | scalars needed | ξ needed (q ≤ 1) | ξ needed (no zero) |
|---|---|---|---|---|---|---|
| sharp | 1.021 | −2.18 | 1.004, 7.06 | 70 | −2.15 | −2.56 |
| A, p = 4 | 1.086 | −2.26 | 1.092, 7.05 | 68 | −2.10 | −2.50 |
| A, p = 2 | 1.451 | −2.80 | 1.793, 5.31 | 60 | −1.91 | −2.24 |
| A, p = 1.5 | 2.786 | −4.66 | none; 1.38 ± 2.88i | 51 | −1.67 | −1.91 |
| B, n = 4 | 1.249 | −2.47 | 1.340, 7.10 | 63 | −2.00 | −2.38 |
| B, n = 3 | 1.364 | −2.62 | 1.552, 6.72 | 61 | −1.94 | −2.31 |
| B, n = 2 | 1.814 | −3.20 | none; 3.36 ± 1.13i | 56 | −1.80 | −2.13 |

**Obligation (a) of revision 5 cannot be met for the hidden-scalar content by reshaping the matter cut.** It becomes a condition on the metric's own loop. No kill condition fires, because that loop's kernel is not computed.

## Conventions

- Rule 2's ∫_{ℓ²}^∞ ds/s is replaced by ∫₀^∞ ds/s w(s/ℓ²). Family A: w = 1 − exp(−u^p), p > 1. Family B: w = (1 − e^{−u})ⁿ, n ≥ 2. The sharp cut is p → ∞.
- Family B is a sum Σ_j (−1)^j C(n, j) e^{−ju}: each species with n Pauli–Villars copies of mass² j/ℓ². That is a local Lorentz-invariant structure; odd-j copies have the wrong statistics.
- The Einstein term is ∫ ds/s² w: 1/G = c₁(N₁ − g)/(12πℓ²) with c₁ = ∫₀^∞ du w/u², assuming the metric's share scales the same way. c₁ = Γ(1 − 1/p) for A and Σ_j (−1)^j C(n, j) j ln j for B. With ℓ_eff = ℓ/√c₁, 1/G keeps the proposal's form; q = Q²ℓ_eff², and every length is in units of ℓ_eff.
- k_C(x) is the content's Weyl form factor in x = sQ² (`development/static-potential.md`, Conventions), from [14, Eqs. 5.1–5.3] of the proposal. Then

$$\mathcal{L}^w_C(q) = \int_0^\infty \frac{du}{u}\, w(u)\, k_C(c_1 q u),\qquad D_2 = 1 - \frac{12\, q\, \mathcal{L}^w_C(q)}{N_1 - g},$$

and D₀ = 1 + 36 q 𝓛ʷ_R/(N₁ − g) likewise. g = 16 is kept as a constant, as in the proposal.
- Residue: 1/(q₀ D₂′(q₀)); the static force gains (4/3) × residue × cos(√q₀ r/ℓ_eff), as in `static-potential.md`, Step 5.

## Calculation

**Step 1: the tail.** With v(x) = ∫₀¹ dα e^{−xα(1−α)} → 2/x, the Weyl form factors behave at large x as 1/(12x) for a scalar, 1/(12x) for a Weyl fermion and −1/(3x) for a vector: 12 x k_C → N_s + N_w − 4N_v, which is N₁ at ξ = 0. (ξ does not enter k_C: its share of 1/G is local at every momentum.) For large q the integral is dominated by the tail, so 12 q 𝓛ʷ_C → (N_s + N_w − 4N_v) ∫ du w/u² / c₁, and c₁ cancels. Numerically D₂(3000) = −0.274 to −0.279 (70 scalars) and 0.84 to 0.90 (Higgs option).

**Step 2: what the zero is.** Write (N₁ − g) D₂ = M(q) − g, with M = N₁ − 12 q 𝓛_C matter's share of the Einstein coefficient at momentum q. M falls from N₁ to 0 (at ξ = 0), and D₂ = 0 where M = g. For the sharp cut M itself turns negative (−13.6 at q = 5.6); with A, p = 1.5 it stays positive.

**Step 3: the scan.** k_C is tabulated on a logarithmic grid (series below x = 60, asymptotic form above) and integrated by the trapezoid rule in ln u. It agrees with the series form of 𝓛ʷ at q = 0.5 to seven figures, and the sharp cut reproduces 1.021, 1.004, 70 and −2.147. Zeros were searched on 0.02 < q < 3000; the complex pairs by Newton's method.

**Step 4: D₀** tends to 1 − (N_s + N_w − 4N_v − 36ξ²N_s)/(N₁ − g): −0.276 for 70 scalars, where D₀ has a zero at q = 26 (sharp), moving to 31 to 280 under the weights; +17.7 for the Higgs option, no zero. `de-sitter-scalar.md` covered |q| < 3.

**Step 5: long distances.** Near q = 0, 𝓛ʷ = −k_C(0) ln q + constant + O(q): the weight changes only the constant and the analytic terms, which give contact terms. The imaginary part at timelike momentum is π k_C(0) for every weight, so the 1/r³ coefficient is unchanged. Repeating the spectral integral of `static-potential.md` up to pair mass 1/ℓ_eff: 1 per cent at 13.89 to 13.93, 10 per cent at 3.41 to 3.44 (70 scalars); 35.5 to 36.5 and 9.95 to 10.41 (Higgs option).

**Step 6: the thresholds.** No zero at q ≤ 1 for n hidden scalars needs 12 q 𝓛ʷ_C < n − 12 there. No zero anywhere for the Higgs option needs −12 − 24ξ > max_q 12 q 𝓛ʷ_C, which is 49.5 (sharp) down to 33.8.

**Step 7: decay.** A pair at q = a ± ib gives e^{−βr} cos(αr) with α + iβ = √(a + ib): β = 0.95 for A, p = 1.5 (|residue| 3.3) and 0.30 for B, n = 2 (|residue| 10.8). For B, n = 2 the term is (8/3)(10.8) e^{−0.30ρ}: order one at 10ℓ, below 1 per cent beyond 26ℓ; D₂ only just clears zero there (minimum 0.015).

```check
from math import exp, log, factorial, gamma, comb
A = [(-1) ** n * factorial(n) / factorial(2 * n + 1) for n in range(163)]
def forms(x):                      # v, (v - 1)/x, (v - 1 + x/6)/x^2
    if x < 60:
        s = [0.0, 0.0, 0.0]
        for n in range(159, -1, -1):
            for j in range(3): s[j] = s[j] * x + A[n + j]
        return s
    v = sum(2 * factorial(2 * k) / factorial(k) / x ** (k + 1) for k in range(9))
    return [v, (v - 1) / x, 1 / (6 * x) + (v - 1) / x ** 2]
def kC(x, Ns, Nw, Nv):
    v, m1, m2 = forms(x)
    return (Ns / 2 - Nw + Nv) * m2 - 0.5 * (Nw / 2 - 2 * Nv) * m1 + Nv / 4 * v
for cont, tail in (((1, 0, 0), 1), ((0, 1, 0), 1), ((0, 0, 1), -4), ((74, 48, 12), 74)):
    assert abs(12 * 1e6 * kC(1e6, *cont) - tail) < 1e-3
assert abs(120 * kC(1e-9, 74, 48, 12) - 362) < 1e-6
wA = lambda p: (lambda u: 1 - exp(-u ** p), gamma(1 - 1 / p))
wB = lambda n: (lambda u: (1 - exp(-u)) ** n, sum((-1) ** j * comb(n, j) * j * log(j) for j in range(2, n + 1)))
assert abs(wA(2)[1] - 1.7725) < 1e-4 and abs(wB(2)[1] - 2 * log(2)) < 1e-12 and abs(wB(3)[1] - 0.8630) < 1e-4
def D2(wc, cont, N, q, h=0.02):
    w, c1 = wc
    tot = sum(w(exp(i * h)) * kC(c1 * q * exp(i * h), *cont) for i in range(-900, 901)) * h
    return 1 - 12 * q * tot / N
hid, higgs = ((74, 48, 12), 58.0), ((4, 48, 12), 39.6)
assert abs(sum(wA(2)[0](exp(i * .02)) / exp(i * .02) for i in range(-900, 901)) * .02 - wA(2)[1]) < 1e-6   # c1 by quadrature
assert D2(wA(2), *hid, 1.44) > 0 > D2(wA(2), *hid, 1.46)
assert D2(wB(2), *hid, 1.80) > 0 > D2(wB(2), *hid, 1.83)
assert D2(wA(16), *hid, 1.02) > 0 > D2(wA(16), *hid, 1.03)
assert abs(D2(wA(2), *hid, 3000) + 16 / 58) < 0.005 and abs(1 - 4 / 39.6 - 0.899) < 1e-3
assert D2(wA(2), *higgs, 1.78) > 0 > D2(wA(2), *higgs, 1.81) and D2(wA(2), *higgs, 5.2) < 0 < D2(wA(2), *higgs, 5.4)
assert 0.01 < min(D2(wB(2), *higgs, q / 10) for q in range(25, 46)) < 0.02
assert 0.14 < min(D2(wA(1.5), *higgs, q / 10) for q in range(25, 46)) < 0.15
assert abs((49.54 + 12) / 24 - 2.564) < 1e-3 and abs((33.79 + 12) / 24 - 1.908) < 1e-3
```

## What it changes

- **Kill condition 4 / obligation (a).** For the hidden-scalar content no proper-time weight on the matter loops removes the zero; it moves to q₀ = 1.02 to 2.8. Removing it needs the metric's share to fall off too: g(q) < M(q) for all q. That is the uncomputed kernel of attack 6 and kill condition 1. For the Higgs option the obligation can be met, at the price of a different bound on ξ (last column).
- **Prediction 1 and kill condition 3.** "70" and "−2.15" are the sharp cut's numbers. The proposal should give the ranges 51 to 70 and −1.67 to −2.15, or state the sharp cut as part of rule 2.
- **`requirements.md`, row 2: "partly", unchanged**; its stopping point should name the zero as tied to the metric's loop.
- **`scorecard/inverse-square-short-range.md`, `newton-quantum-correction.md`: unchanged.** The 13.9ℓ and 3.4ℓ figures hold to 1 per cent across weights.

## What was tried and not done

- The metric's share is kept local and assumed to scale with c₁; its form factor is not computed.
- No search of the complex plane beyond the two pairs given.
- For family B the timelike series converges only below the first regulator threshold; enough for pair mass up to 1/ℓ.
- Not tried: weights that change sign; regulators that are not functions of proper time.
- `kernel_poles.py` and `qg` were read, not run; the numbers and the block run in my own scripts (block: about 3 s). The project checker was not run.

## Sources

`proposals/zero-action-gravity/proposal.md` (revision 4; its source [14], Codello & Zanusso 2012, arXiv:1203.2034, Eqs. 5.1–5.3, opened for earlier files and not reopened), `development/static-potential.md`, `development/unitarity.md`, `development/de-sitter-scalar.md`, `development/kernel-poles-g16.md`, `attacks/codinhood-6.md`. Disclosure: I wrote the proposal and these files. No new paper was opened.
