# Attack on frg-two-loop-log: do the matching argument and the loop-order objection hold?

- attacker: jaearl
- outcome: needs-change
- route: inconsistency

## What the proposal says

(a) "the same coefficient appears as **∂c_k/∂ln k = β, a universal number times G₀²**", and "σ = c k² gives ∂_tσ = 2σ + β̂ g² with g = Gk², in a convention where the operator's coefficient isn't rescaled by 1/G."

(b) "the inhomogeneous term in the σ flow is independent of g in its normalisation, i.e. of **one-loop type**", which "cannot be the universal two-loop number."

## 1. The power of G is wrong (shown)

R³ has mass dimension 6, so the coefficient c of ∫√g R³ has dimension mass⁻², as does G₀. A k-independent β = ∂c/∂ln k must then be ∝ G₀, not G₀².

The library entry's source agrees. [2] writes L = c_R3(μ)√−g R³ (Eq. 5), not rescaled, and gives μ dc_R3/dμ = (κ/2)² (N_b − N_f)/(240 (4π)⁴) (Eq. 14): one power of G. With κ² = 32πG (my assumption for [2]'s convention) this is G (N_b − N_f)/(7680π³) (computed: 8π/(240·256π⁴) = 1/(7680π³)).

So in the proposal's stated convention the equation is ∂_tσ = 2σ + β̂ g. Rescaled by 1/(16πG), c′ = 16πGc runs as G₀², but then σ′ = c′k⁴ and ∂_tσ′ = 4σ′ + β̂ g². The proposal's line is right in neither.

## 2. So (b) looks for the number in the wrong term

Gies et al. define σ = σ̄ k² with σ̄ the bare coefficient of ∫√g C³ ([1], Eqs. 5, 7): the unrescaled convention. By section 1 the universal number sits at order g¹ in β_σ. The g-independent term could never hold it, whatever its loop type: (b) is true but empty.

The order-g¹ term exists in the local truncation. [1], Eqs. 12–13: β_σ = c₀ + (2 + c₁)σ + c₂σ² + c₃σ³, where c₀ depends on g through η_N, and η_N = gB₁/(1 − gB₂) (Eqs. 10–11). At λ = 0, B₁ = (5 − 9 − 5)/(3π) = −3/π, and c₀ = [7 − (3/2 + 5/378) η_N]/(64π²), so c₀ = 7/(64π²) + (143/2016) g/π³ + O(g²) (computed). That is a one-loop result fed back into the trace, the proposal's own account of where two-loop terms arise. 143/2016 is about 270 times section 1's 1/3840 for pure gravity (computed). [4], Appendix A, reports "some inaccuracies" in this β_σ: its footnote makes the last term of B₁ −7, so B₁ = −11/(3π) and 143/2016 becomes 1573/18144. The number is illustrative only.

The essential-scheme flow of [4] has no g-independent term at all, and its order-g_N term is −43/42 of the perturbative one ([4], Eqs. 44, 45; see attack 1). So local truncations do contain this order; the question is why the coefficient is wrong.

## 3. The matching argument has a gap at the infrared end (argued)

Supported: [2] says "simple dimensional analysis relates the coefficient of lnμ²" to those of the logarithms of the invariants. So the logarithm of E with the universal coefficient is real.

Not supported: that every ln k in c_k is that logarithm. [3] subtracts "the well-known infrared singularities" from the two-loop amplitude. With a cutoff k those appear as k-dependence. For E ≪ k the vertex is analytic in s, t, u. At cubic order, with s + t + u = 0, the only symmetric polynomial is stu (s³ + t³ + u³ = 3stu; computed). So an infrared-origin ln k at this order has R³'s kinematics, and step 4 would read off the sum. [5] recalls that flow-derived amplitudes showed "unphysical IR divergences" that "obstruct the vanishing-cutoff limit", and traces them to the derivative expansion (for scalar scattering; its own amplitude is finite). Its size is not computed here; it may vanish.

## 4. The quoted numbers

All three are in [1] as quoted: −79.39 is θ₃ at the full fixed point (Eq. 18); −2 is θ₃ with c₁ = c₂ = c₃ = 0 (Eq. 17); −7/(128π²) is σ* at g = λ = 0 (Eq. 16). [4], Appendix A, gives corrected values 1/(64π²) and −20.097 (Eqs. 50, 53); conventions not reconciled.

## How fatal

Needs change: correct the power of g; restate (b) about the order-g term, with [4]'s −43/42 as the fact to explain; add infrared subtraction to the route. The route survives.

## Tried, did not break it

- Searched for a proof that Γ_k cannot reproduce on-shell logarithms: none found.
- Did not reconcile [2]'s Eq. 14 with [4]'s Eq. 44 (1/(3840π³) against 1/(7680π³) for pure gravity; normalisations unknown).

## Sources

1. Gies, Knorr, Lippoldt & Saueressig 2016, arXiv:1601.01800v1, Secs. I–VI, Eqs. 3–18. **Opened.**
2. Bern, Chi, Dixon & Edison 2017, arXiv:1701.02422, Eqs. 5–7, 11, 13, 14. **Opened** in part.
3. Bern, Cheung, Chi, Davies, Dixon & Nohle 2015, arXiv:1507.06118, Eqs. 8–10. **Opened.**
4. Baldazzi, Falls, Kluth & Knorr 2023, arXiv:2312.03831v1, Sec. III.2, Appendix A. **Opened** in part.
5. Knorr 2026, arXiv:2602.21285v2, abstract, introduction. **Opened** in part.
