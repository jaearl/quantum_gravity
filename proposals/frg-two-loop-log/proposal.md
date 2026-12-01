# The two-loop term in asymptotic safety: what to look for, and why it has not been seen

- id: frg-two-loop-log
- status: speculative

## The idea
Perturbative gravity needs a new counterterm at two loops. Asymptotic safety says the coupling of that term is fixed by the fixed point, so nothing is undetermined. A cleaner question is about long distances: the two-loop amplitude contains a logarithm whose coefficient low-energy physics fixes. Any approach that gives general relativity must reproduce it. I set out how the flow should produce it, and why present calculations cannot.

## Assumptions
1. Γ_k obeys the exact flow equation ∂_tΓ_k = ½ STr[(Γ_k⁽²⁾ + R_k)⁻¹∂_tR_k].
2. For k well below the Planck scale the trajectory is close to Einstein–Hilbert, with G₀ and negligible Λ. Pure gravity.
3. Ward identities hold at k = 0.

## Mathematical structure
**The target** (library entry, from its sources). The divergence's coefficient 209/1440 isn't physical. It changes with non-propagating three-forms. The robust quantity is the identical-helicity four-graviton amplitude's dependence on ln μ², −K(N_b − N_f)/8 = **−K/4** for pure gravity, with K the entry's kinematic factor.

**Where it sits in the flow (shown here).** Let c be the dimensionful coefficient of the essential operator, R³ on shell (equivalently Weyl cubed, as [1] writes it). At k = 0 the on-shell amplitude at energy E has the form A = c₀·P + K·b·G³-type term × ln(E²/μ²) + …, where P is the tree-level R³ amplitude. Physics can't depend on μ, so c₀ carries the compensating ln μ². Suppose instead the infrared cutoff k sits at E ≪ k ≪ M_P. Modes below k are screened, so all logarithms of E are replaced by logarithms of k, and the same coefficient appears as

**∂c_k/∂ln k = β, a universal number times G₀², up to corrections of relative order G₀k².**

That is, between the Planck scale and E, c_k must drift logarithmically by an amount fixed by the −1/4. In dimensionless form σ = c k² gives ∂_tσ = 2σ + β̂ g² with g = Gk², in a convention where the operator's coefficient isn't rescaled by 1/G. This is a matching argument from the statement that A is independent of how the cutoff is moved. It isn't a computation of β̂, and the conversion between −K/4 and β̂ has to be done on shell, in one scheme.

**What replaces the divergence.** In perturbation theory c₀ is a free input. In asymptotic safety c_k at the Planck scale is an output if the operator is irrelevant at the fixed point. Then c₀ = c(M_P) + β ln(E/M_P) is predicted. So the logarithm survives, and the arbitrary constant goes. (Derived from the two statements above; conditional on irrelevance.)

## What has been calculated
[1] adds σ to the Einstein–Hilbert flow. Read there:
- The operator is irrelevant at its fixed point, with stability coefficient −79.39 (and −2 without feedback). So "what replaces it" is answered in that truncation.
- At g = λ = 0 the flow has a fixed point at a *non-zero* σ, −7/(128π²) up to layout uncertainty in my text copy [1, Eq. 16]. So the inhomogeneous term in the σ flow is independent of g in its normalisation, i.e. of **one-loop type**.
- [1] notes that perturbation theory suggests the coupling diverges at least as ln k, and calls the two-loop divergence a perturbative artefact. I found no statement there that the 209, or a logarithm with the universal coefficient, is recovered.

## Why it cannot yet be done (argument)
1. **Loop order.** A flow with the one-loop trace and only G, Λ, σ on the right-hand side produces, at order g⁰ in σ's equation, a one-loop trace. On shell pure gravity is one-loop finite, so in a regulator-independent quantity that piece must be a threshold effect. It cannot be the universal two-loop number. The genuine two-loop part arises when the *non-local*, momentum-dependent one-loop corrections to the propagator and vertices feed back into the trace. Truncations to a few local operators drop these.
2. **Operators needed.** To get a two-loop coefficient one must keep, on the right-hand side, the one-loop-generated form factors of R² and R_{μν}², and the three- and four-point vertex functions with full momentum dependence. Form factors of the first kind are known at one loop [2]; [2] calls going beyond one loop a difficult and open question. [3] says first-principles flows had not reached gauge-invariant amplitudes.
3. **Power-law running.** β̂ must be separated from large k²-power terms that are regulator-dependent. Only the logarithm is universal.
4. **Gauge and field redefinition.** σ is essential, but R² and R_{μν}² are not. The flow must be projected on shell or in an essential scheme.

## The concrete route
1. Flat background, Λ = 0, Lorentzian or continued. Define c_k by the on-shell identical-helicity four-point function at symmetric momenta of order k.
2. Solve the flow to first order: gives one-loop n-point functions at scale k, with momentum dependence. Check: on shell, no divergence, and 't Hooft–Veltman's off-shell one-loop terms.
3. Insert these into the trace and expand to second order in G₀. Equivalent to the two-loop expansion of the exact equation, whose iteration reproduces perturbation theory since the equation is exact.
4. Extract ∂c/∂ln k for E ≪ k ≪ M_P; convert to the amplitude; compare with −1/4 via the entry's N_b − N_f.
5. Test with minimally coupled matter: the coefficient must change as (N_b − N_f).

## What it has been checked against
- `two-loop-divergence`: "passes as a completion" holds in [1]'s truncation; "agrees at low energy" not shown.
- `one-loop-gravity`: needed at step 2, not done. Others: not yet checked.

## How it differs from existing approaches
[1] asks whether the fixed point survives. [2] recovers the one-loop effective action from the flow. This proposal joins them at the next order. I ran one web search on the two-loop term in this approach (for the review of the survey cell) and saw follow-up work on essential couplings (Baldazzi, Falls, Kluth & Knorr) that I have not opened; it is the place to check first for a calculation of β̂.

## What it predicts
The flow's logarithmic coefficient equals general relativity's. If the operator is irrelevant, the R³ amplitude's constant part is fixed, though far too small to measure.

## What would kill it
- A converged flow in which ∂c/∂ln k ≠ the universal value: then the approach's infrared limit isn't general relativity.
- The operator becoming relevant in better truncations: one more free parameter, and if this repeats for higher operators the completion claim fails.
- A published calculation that already does this, or shows the matching argument wrong, for instance through infrared divergences of the four-graviton amplitude, which I have not treated.
- My point 1 being wrong: if the local truncation's inhomogeneous term could be shown to contain the two-loop number.

## Derived, argued, assumed
- **From sources:** the target; [1]'s numbers; [2]'s scope.
- **Argued here:** the matching, the loop-order objection.
- **Assumed:** 1–3.
- **Not computed:** β̂.

## Sources
1. Gies, Knorr, Lippoldt & Saueressig 2016, arXiv:1601.01800, abstract, text around Eqs. 5, 14–18, conclusions. **Opened** in part.
2. Satz, Codello & Mazzitelli 2010, arXiv:1006.3808v2, abstract, conclusions. **Opened** in part.
3. Draper, Knorr, Ripken & Saueressig 2020, arXiv:2007.04396v1, Secs. 5.1, 5.4, as read for an earlier cell. **Opened** in part.
4. Library entry `two-loop-divergence` and its sources (arXiv:1507.06118, 1701.02422), as quoted there.
