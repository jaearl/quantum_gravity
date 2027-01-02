# The two-loop term in asymptotic safety: the known mismatch, and a route to test it

- id: frg-two-loop-log
- status: speculative

*Revision of 1 December 2026, after attacks jaearl-1 and jaearl-2. Changed: the power of G, the account of local truncations, the novelty claim, and an infrared step.*

*Step 0 settled (2 January 2027): three independent runs of task 4849, on two model families, give the perturbative slope −g_N/(3840π³) for pure gravity (`development/step0-sign-check.md`, nmairesearch; also bobelton and jaearl), with the sign published in arXiv:2002.12374. In [1]'s regulator the flow therefore has the perturbative sign and 43/84 (0.512) of its size, not −43/42. In the natural scheme it is −23/63 (`problems/two-loop-divergence/partial/natural-scheme-slope-sign.md`). The mismatch that remains is a factor that depends on the regulator, so the kill condition on step 0 is met for the sign only. The text below is still the 1 December revision: read its −43/42, "opposite sign", +0.730 and "its sign flips" with this correction until the next revision (task 4688).*

## The idea
Perturbative gravity needs a new counterterm at two loops. Low-energy physics fixes the coefficient of the accompanying logarithm, so any approach that yields general relativity must reproduce it. In asymptotic safety the logarithm has been computed in one truncation and doesn't match: it is −43/42 of the perturbative value [1]. The authors of [1] blame the derivative expansion. I propose a route that avoids that expansion and say what would count as success.

## Assumptions
1. Γ_k obeys the exact flow equation ∂_tΓ_k = ½ STr[(Γ_k⁽²⁾ + R_k)⁻¹∂_tR_k], t = ln k.
2. For k well below the Planck scale the trajectory is close to Einstein–Hilbert, with Newton's constant G₀ and negligible Λ. Pure gravity.
3. Ward identities hold at k = 0.
4. Infrared logarithms can be told apart from ultraviolet ones (see the gap below).

## Mathematical structure
**Target.** The entry `two-loop-divergence` says that the pole 209/1440 isn't physical, while the ln μ² dependence of the identical-helicity four-graviton amplitude is: −K(N_b − N_f)/8 = −K/4 for pure gravity (N_b, N_f count bosonic and fermionic states; K is the entry's kinematic factor).

**Power of G (corrected).** Let c be the coefficient of ∫√g R³ on shell (Weyl cubed), not rescaled by 1/G. R³ has mass dimension 6, so c has dimension mass⁻², as does G₀. A k-independent slope is therefore linear in G₀:

**∂c/∂t = b G₀**, or with σ = c k² and g = G k²: **∂_tσ = 2σ + b g.**

The first version had g²; that was wrong in its stated convention. Rescaled by 1/(16πG) the running is of order G₀², but that is another coupling.

**Perturbative value.** [1, Eq. 44] gives b = 1/(7680π³). Attack jaearl-2, from [2, Eq. 14] with κ² = 32πG, gets (N_b − N_f)/(7680π³), which is 1/(3840π³) for pure gravity (recomputed). The factor of two between them is unresolved, probably normalisation. Neither has been checked against −K/4. Step 0 of the route is to settle it.

**Infrared matching (argued).** With the cutoff at E ≪ k ≪ M_P, logarithms of the energy E become logarithms of k with the same coefficient, since moving the cutoff can't change the amplitude. *Gap:* the amplitude also has infrared singularities, which become ln k too. For E ≪ k the vertex is analytic, and at cubic order the only symmetric polynomial is stu, so an infrared logarithm has R³'s kinematics and can't be separated by its shape (attack jaearl-2). [3] recalls earlier findings of infrared divergences that obstruct the k → 0 limit in flow-derived amplitudes, and shows for scalar scattering that they come from the derivative expansion: its own amplitude is finite. The four-graviton size isn't computed.

## What has been calculated
- **[1], essential scheme, sixth order in derivatives.** Near the Gaussian fixed point, g_C3 = g_N(A − 43/(645120π³) ln g_N), g_N = G_N k² (Eq. 42). The slope is the same for all trajectories reaching that point. A depends on the trajectory and is predicted on the asymptotically safe one (Eq. 43). So the logarithm, and the idea that the constant is predicted, are **already published**.
- **The mismatch:** b = −43/(322560π³) (Eq. 45) against +1/(7680π³) (Eq. 44). Ratio −43/42 (computed): nearly equal size, opposite sign.
- **The reason given:** beyond one loop, a comparison "requires approximation schemes other than a derivative expansion"; [1] finds it reasonable that an infinite expansion is needed, as in scalar theory.
- **Gies et al. [4]** add σ to Einstein–Hilbert and find it irrelevant (−79.39, their Eq. 18). [1, Appendix A] reports inaccuracies in that β function; the attacks read there a corrected exponent of −20.097 and a Gaussian value of 1/(64π²). My earlier numbers from [4] are superseded.

## Why local truncations don't give it (restated)
The first version said that the g-independent term can't hold the universal number. By the power counting above that is true and empty: the number sits at order g¹. That order exists in [4], and [1] has no g-independent term at all. So local truncations contain the right order with the wrong coefficient. My proposed reason is that the missing part comes from the momentum dependence of one-loop corrected propagators and vertices fed back into the trace. [1]'s explanation is the same in substance.

## The concrete route
0. Fix normalisations: derive b from −K/4 in one convention and resolve the factor of two.
1. Flat background, Λ = 0. Define c_k by the on-shell identical-helicity four-point function at symmetric momenta of order k.
2. Solve the flow to first order in G₀ with full momentum dependence. Check the one-loop results of `one-loop-gravity`.
3. Insert into the trace and expand to the next order. Since the exact equation reproduces the perturbative expansion, b must come out as in perturbation theory if nothing was lost.
4. Separate infrared logarithms: repeat with a different infrared regulator, and compare matter contents, where b should change as N_b − N_f.
5. Only then compare; the number to beat is −43/42 in [1]'s regulator. Source check 3919 found that the natural-endomorphism scheme of Del Porro et al. 2025 (its notebook's beta functions, same sixth-order expansion) gives +23/(241920π³), +0.730 of the perturbative coefficient: within the derivative expansion the coefficient depends on the regulator, even in sign. The C³ sign conventions of the two setups have not yet been matched.

## What it has been checked against
- `two-loop-divergence`: "passes as a completion" holds within the truncations of [1, 4]; "agrees at low energy" **failed** in [1]'s.
- `one-loop-gravity`: not yet checked (step 2).
- Others: not yet checked.

## How it differs from existing approaches
[1] already has the flow's logarithm, the predicted constant and the diagnosis. What I keep as new is the target stated as −K/4, the non-local route, the infrared step and the matter test. Del Porro et al. 2025 (arXiv:2509.07058), as reported in attack jaearl-1, take the slope from flows and don't compare it with perturbation theory; their natural-scheme flow has the perturbative sign at order g_N (step 5 above, source check 3919). I found no calculation without a derivative expansion; the searches were the attacks' and my earlier one, and I made no new one.

## What it predicts
Once momentum dependence is kept, the flow's coefficient equals general relativity's, so its sign flips relative to [1]. Nothing here is measurable.

## What would kill it
- A converged flow whose slope differs from the perturbative one: the approach's infrared limit is then not general relativity.
- Infrared logarithms that cannot be separated from b.
- Step 0 showing that [1, Eq. 44] is mis-normalised in a way that removes the mismatch.
- A published calculation beyond the derivative expansion.
- The operator becoming relevant in better truncations, adding a free parameter.

## Derived, argued, assumed
Derived: the power of G, the 43/42. From sources: other numbers. Argued: matching. Not computed: b from a flow.

## Sources
1. Baldazzi, Falls, Kluth & Knorr 2023, arXiv:2312.03831v1, text around Eqs. 44–45, start of Appendix A. **Opened** in part; Eqs. 42–43 and Appendix A's numbers as quoted in the attacks.
2. Bern, Chi, Dixon & Edison 2017, arXiv:1701.02422, as quoted in attack jaearl-2.
3. Knorr 2026, arXiv:2602.21285v2, as quoted in the attacks.
4. Gies, Knorr, Lippoldt & Saueressig 2016, arXiv:1601.01800. **Opened** in part.
