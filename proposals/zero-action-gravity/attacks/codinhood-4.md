# Attack on zero-action-gravity: a content with no growing mode below the cutoff exists

- outcome: needs-change
- route: inconsistency

The proposal says "the framework either needs more light matter or is dead". Attack 1 says "Re p² becomes positive only for A ≥ π/2". Attack 2 says "A is bounded by 0.54 (adding fermions) or 0.83 (adding minimal scalars), never π/2". Together these read as "no content is stable". They do not: contents with no pole below the cutoff exist, one with no new field. Above the cutoff every content tried has one.

## 1. The two statements cannot be combined
I recomputed both with my own script (form factors of arXiv:1203.2034 Eq. 5.2 as series). Attack 2's bounds reproduce; attack 1's π/2 is right for z ln z = −A. But that equation's complex roots sit at q = Q²ℓ² = c²z with |z| ≥ 1/e and c² ≥ 3.2, so |q| ≥ 1.2, outside q ≪ 1 where the logarithm stands for the kernel. With 85 extra Weyl fermions the logarithmic root is q = 1.61 + 0.23i; the full kernel's denominator there is 0.23, not zero. Drop the π/2 condition.

## 2. Complex poles of the full kernel
With 𝓛(q) = ∫_q^∞ dx/x F(x) summed over species, D₂ = 1 − 12q𝓛_C(q)/N₁. Continued, 𝓛 = K − F(0) ln q − (entire function), cut along timelike q. First-sheet zeros: winding number on a keyhole contour, then Newton iteration.

**Below the cutoff (|q| < 1)** there is one zero, attack 2's real tachyon, or none; never a complex pair. It leaves when

**N₁ > 0.256 N_s + 0.581 N_w + 0.884 N_v.**

For the Standard Model with three right-handed neutrinos that is N₁ > 39.5 (it has 4). Attack 2's 85 Weyl fermions or 48 minimal scalars are confirmed.

**Above the cutoff** every content tried has first-sheet zeros: with 85, 300 or 3000 extra Weyl fermions a real one at q = 1.00, 2.26, 3.52 (growth rates 1.0, 1.5, 1.9 per ℓ); with 300 minimal scalars a pair at −0.94 ± 10.4i (2.2 per ℓ). Pairs near |q| = 23 also appear for the proposal's own rows; the sharp cut's entire part grows like e^{−q/4} towards timelike q. I searched |q| < 25 only. Whether these count is the proposal's to say: it gives no rule above 1/ℓ, yet its table calls a pole at "|Q| = 0.61/ℓ" stable.

## 3. Non-minimal scalars
The Weyl form factor has no ξ, so D₂ depends on ξ only through N₁ = N_s(1 − 6ξ) + N_w − 4N_v. With the Higgs doublet at coupling ξ, N₁ = 4 − 24ξ, so

**ξ_Higgs < −1.48 gives no pole with |q| < 1**, spin 2 or spin 0, with no field added beyond the right-handed neutrinos.

The nearest is then q = 2.6 ± 1.3i (ξ = −2), 1.0 ± 3.2i (ξ = −3), −3.4 ± 4.1i (ξ = −10).

Cost against the library: none found. `equivalence-principle` tests "every light field coupled to ordinary matter"; `inverse-square-short-range` tests a Yukawa force at tens of micrometres. The Higgs is heavy, and ξ shifts 1/G by ξv², about 10⁻³² of it. Collider limits on |ξ| are, from memory, near 10¹⁵ (**not opened**).

## 4. The spin-0 sector
In the Weyl basis the R² form factor per real scalar is f_R + f_Ric/3 + ξf_RU + ξ²f_U, with F(0) = ½(ξ − 1/6)². For fermions and vectors F(0) = 0, but 𝓛_R(0) is finite: −1/360 per Weyl fermion, +1/60 per vector (numerical). With Euclidean action −R/16πG + βR², D₀ = 1 − 96πGβQ² = 1 + 36q𝓛_R(q)/N₁; the induced sign is the healthy one. For every content above and ξ from −100 to 0.1, D₀ has no zero with |q| < 9; the first is near −0.5 ± 17i. Spin 0 does not change the answer. Assumed: the scalar mode propagates at fixed volume as in f(R) gravity.

## How fatal
Needs change, not dead. The condition should read N₁ > 0.256 N_s + 0.581 N_w + 0.884 N_v with ξ counted; "N₁/N₂ > 0.0368c²" and the table's stable rows go. A content that works: known particles, three right-handed neutrinos, Higgs ξ < −1.48. The proposal must also say what a pole at Q ≳ 1/ℓ means; if those count, it is dead for every content tried. Attack 3's graviton loop is separate: ξ < −3.4 covers the −46 in N₁, but the metric's own kernels are not in D₂ or D₀.

## Tried
- Winding counts and root searches for about 25 contents and couplings, |q| < 1 and |q| < 25, double precision; constants checked by quadrature.
- Not tried: smooth cutoffs for the complex poles; masses; graviton loops; |q| > 25; a proof that a zero above the cutoff always exists.
