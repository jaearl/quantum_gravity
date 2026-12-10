# Attack on zero-action-gravity: the number c can be computed, and it is not 1

- outcome: needs-change
- route: library-entry

The proposal says μ = c/ℓ, "with c a pure number of order one fixed by the regulator (**not computed**; c = 1 below)". For the proposal's own regulator c is computable, depends on the particle content, and is about 1.8. Every content the proposal offers as stable then has a real tachyon below the cutoff and fails `graviton-spin2` too.

## 1. c for the proper-time cutoff
To second order in curvature the heat-kernel trace has non-local form factors (Codello and Zanusso, arXiv:1203.2034, Eqs. 5.1–5.3): f(x) = ∫₀¹ dξ e^{−xξ(1−ξ)}, f_Ric = 1/(6x) + (f−1)/x², f_U = f/2, f_Ω = −(f−1)/(2x). In four dimensions, at this order, ∫Ric² → ½∫C² + R² terms and ∫Riem² → 2∫C² + R² terms. The Weyl form factor per species is then

- scalar: F = ½ f_Ric;
- Dirac (Ω = ¼ R_{μνab}γᵃγᵇ): F = 4·½ f_Ric − f_Ω;
- vector with two ghosts (U = Ricci, Ω = Riemann): F = f_Ric + f/4 − 2f_Ω.

Check: F(0) = 1/120, −1/20, 1/10, the k₂′ column of the proposal's [1], Table 1.

With the proposal's rule (loops cut at s ≥ ℓ²), the C² kernel at Euclidean momentum Q is ∫_{ℓ²}^∞ ds/s F(sQ²) = F(0)[ln(1/(Q²ℓ²)) + κ] + O(Q²ℓ²). Numerically (my script) κ = 2.4893, 1.8229, 0.4886; these are 46/15 − γ, 12/5 − γ and 16/15 − γ to 10⁻³. So c is defined, and

**ln c² = (46/15·N_s + 12/5·3N_w + 16/15·12N_v)/N₂ − γ.**

c = 3.47 for scalars alone, 2.49 for fermions, 1.28 for vectors; **1.78 for the Standard Model**. Not "a pure number": it moves with the content.

## 2. Another covariant regulator
Replace the sharp cut by a weight ρ(s/ℓ²) rising from 0 to 1, a spread of sharp cuts at s = λℓ². The induced 1/G scales with ⟨1/λ⟩ and the logarithm shifts by −⟨ln λ⟩, so c² is multiplied by exp(⟨ln(1/λ)⟩)/⟨1/λ⟩ ≤ 1 (Jensen). The sharp cut gives the largest c. Examples: ρ = (1 − e^{−x})² gives a factor 0.64 in c² (2 ln 2 for 1/G, a shift γ − ln 2 in the logarithm); (1 − e^{−x})³ gives 0.77. So c is 1.4 to 1.8 for the Standard Model across these. It can be pushed lower only by spreading the weight over widely separated scales: the Standard Model's escape, c < 0.31, needs a factor 0.030 in c², which a two-step cut reaches only when the steps differ by about 66 in length. That is no longer "one covariant short-distance cutoff ℓ".

## 3. Does [3] apply with no bare Einstein term?
Its formula does. The induced R and C² terms alone give 1 − (N₂GQ²/120π)[ln(1/(Q²ℓ²)) + κ], with G the induced constant: [3, Eq. 3] with μ² = e^κ/ℓ². It holds for Q²ℓ² ≪ 1. Near the cutoff I used the full kernel: a real Euclidean pole sits where q·L(q) = 10N₁/N₂, q = Q²ℓ², L the species-weighted kernel.

## 4. What survives
With the full kernel (q·L(q) is increasing on 0 < q ≤ 1):

| Content | pole at Qℓ | Q/m_P |
|---|---|---|
| Standard Model | 0.074 | 0.46 |
| with 3 right-handed neutrinos | 0.17 | 0.52 |
| the same with 8 more Weyl fermions | 0.33 | 0.59 |
| the same with 7 more scalars instead | 0.32 | 0.60 |

The Standard Model's tachyon survives, at Q²ℓ² = 0.005 where the logarithm is safe, and for every regulator in section 2. The last two rows are the proposal's stable cases ("none; first poles complex", "Seven more real scalars also work"); both have a real tachyon below the cutoff. No real pole below the cutoff needs 85 more Weyl fermions or 48 more minimal scalars beyond the second row. In the logarithmic formula, A > 1/e needs 83 or 44, and A is bounded by 0.54 (adding fermions) or 0.83 (adding minimal scalars), never π/2.

## How fatal
Needs change, not dead. Kill condition 1's second half ("if c varies by order one … the condition predicts nothing") does not fire for one-scale proper-time regulators. Its first half does: c is computed, and A < 1/e for the known particles. The proposal already says it "needs more light matter or is dead"; the amount is about 50 scalars or 85 fermions, not 7 or 8. Restate the condition with the formula for c, redo the table, drop c = 1.

## Tried
- Sharp and smooth proper-time cutoffs; the full kernel near the cutoff (sections 1–4).
- Not tried: complex poles of the full kernel; regulators that are not positive proper-time weights; the R² sector; graviton loops.
