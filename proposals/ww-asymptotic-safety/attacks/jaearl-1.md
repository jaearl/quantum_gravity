# Attack on ww-asymptotic-safety: does the split identity say what the argument needs?

- attacker: jaearl
- outcome: needs-change
- route: inconsistency

## What the proposal says
"If Γ₀ depends on ḡ + h alone, δΓ₀/δḡ = δΓ₀/δh (with assumption 5)." Assumption 5: "Gauge-fixing terms drop out between physical states, and boundary terms in the split transformation do not matter." And: "If the failing background term gave a conserved covariant T with non-zero matrix elements between physical gravitons, it would also conflict with the theorem."

## 1. What the cited section says
Bonanno et al. [1], Sec. III E, displays both equations of motion at h = 0 (Eq. 14) and says the Ward identity of the split transformation "relates these two equations implying that a solution of one is also a solution of the other". That concerns solutions, not δΓ₀/δḡ = δΓ₀/δh as functionals. Sec. III B contradicts the proposal's premise: the action depends on two metric arguments, and "this also holds true for vanishing cutoff scale, k=0, due to the gauge fixing".

Denz, Pawlowski & Reichert [2, Eq. 2] write δΓ/δḡ = δΓ/δh + N for the linear split, where N "carries the information about the non-trivial behaviour under diffeomorphism transformations of the gauge fixing sector and the regularisation". Only the regulator part vanishes for R_k → 0 [2, Sec. III A].

**So "Γ₀ depends on ḡ + h alone" is false in every background-gauge calculation, not only in poor truncations.** Step 4 needs instead that N has no matrix elements between physical states.

## 2. That weaker statement can be shown, given BRST symmetry
With fields g = ḡ + h, c, c̄, B, write the gauge-fixed action as S_tot = S[g] + sΨ, with Ψ = ∫√ḡ c̄_μ(F^μ[ḡ; g − ḡ] + (α/2)B^μ) and s g = L_c g, s c = ½[c, c], s c̄ = B, s B = 0. In the variables (g, ḡ), s does not contain ḡ. Now δ/δḡ at fixed h equals δ/δg at fixed ḡ plus δ/δḡ at fixed g, and δ/δh at fixed ḡ is δ/δg. Hence, at each point x,

**T^{μν}(x) ≡ δS_tot/δḡ_{μν}|_h = δS_tot/δh_{μν} + s(δΨ/δḡ_{μν}|_g).**

The first term is the h field equation, which vanishes between on-shell states up to contact terms. The second is BRST-exact and vanishes between states annihilated by the BRST charge. So ⟨p′|T|p⟩ = 0 for p′ ≠ p: the proposal's conclusion, without split symmetry of Γ₀.

For assumption 5:

- **Gauge-fixing terms:** they drop out if, and only as far as, the k = 0 theory has a nilpotent BRST charge. At k > 0 the cutoff breaks this [2, Sec. III A]. The condition on a truncation is therefore the Slavnov–Taylor identity at k = 0, not [6]'s condition on background couplings.
- **Boundary terms:** the identity is local in x and uses no integration by parts, so none arise.

Limit: this is at the level of the gauge-fixed action; I did not show that a regularisation preserves s.

## 3. The link the proposal keeps does not hold
The proposal describes [6]'s failure as "extra background couplings" G^B and Λ^B leaving a term at k = 0. If that term is a functional of ḡ alone, as the description suggests (not checked by me in [6]), its contribution to T is a field-independent number at each x. Between one-graviton states that is a number times ⟨p′|p⟩, zero for p′ ≠ p. The theorem is blind to it, so a trajectory with 1/G^B(0) ≠ 0 does not conflict with the theorem. The proposal's "doubtful for two reasons rather than one" becomes one reason. A term that could conflict must mix ḡ and h and break BRST symmetry at k = 0.

## How fatal
Needs a stated change, not dead. Escape (b) stands; section 2 strengthens it. Changes:

1. Replace "if Γ₀ is split-symmetric" by the identity of section 2 or [2, Eq. 2]; split symmetry of Γ₀ fails at k = 0 through gauge fixing [1, Sec. III B].
2. Replace the condition on truncations: BRST symmetry at k = 0, not [6]'s G^B condition.
3. Withdraw the link to [6], or show a ḡ–h mixed term in its truncation.

## What I tried that did not work
- A sentence in [1] or [2] that the extra term vanishes on-shell: not found in the parts read. [2, Sec. II] says only "Observables, on the other hand, are background independent."
- The theorem or a graviton stress tensor in [1]: not found.

## Sources
1. Bonanno et al. 2020, arXiv:2004.06810, Secs. III B, III D–E, Eqs. 12–15. **Opened** (ar5iv text; body read).
2. Denz, Pawlowski & Reichert 2016, arXiv:1612.07315, Secs. II–III B, Eq. 2. **Opened** in part.
