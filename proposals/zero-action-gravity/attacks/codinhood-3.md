# Attack on zero-action-gravity: prior work, the rule, and the metric's own loops

- outcome: needs-change
- route: prior-work

## 1. The framework is pregeometry, which the proposal does not cite
The proposal calls itself "Sakharov's induced gravity [1, 11] with two added commitments", the first being that "the curvature-squared couplings are also zero at ℓ, not ignored".

That first commitment is published. In pregeometry (Akama, Terazawa and others, from 1977) the fundamental Lagrangian "does not contain either the kinetic term of the space-time metric or that of the gauge field so that both of g_{μν} and A_μ are auxiliary fields"; integrating out n scalars gives an effective action with 1/(16πG) = nΛ²/(24(4π)²) and curvature-squared coefficient c = n ln Λ²/(240(4π)²), with Λ "of order of the Planck mass" (Terazawa 2012, arXiv:1202.1859, Sec. II, opened; it reviews the 1977 work, which I did not open). That is the proposal's "The framework", items 1–3. Pregeometry removes the quartic term with a constant F⁻¹ "so that the cosmological constant may become as small as it is observed", where the proposal fixes the volume element.

What I did not find published: the unimodular version as a framework (the proposal's [9] remarks on it), the scale of the propagator's logarithm tied to the cutoff, and a stability condition on particle content. The resummed propagator with N species and its complex poles go back to Tomboulis (Phys. Lett. 70B, 361, 1977; not opened), as cited in Modesto and Shapiro, arXiv:1512.07600: "The one-loop corrections typically split the real massive pole into a couple of complex conjugate poles". The same paper adds that, by Johnston (1988), the one-loop calculations "are not completely conclusive", and says the same of large N (Sec. 2). (Added from source check 3911.)

Searches, 2–3 December 2026: three web searches (pregeometry and species count; Tomboulis and induced Weyl-squared tachyon; induced gravity with a unimodular metric). Still thin for a negative.

## 2. Kill condition 3 is decided by a published number, against the proposal
The proposal: "The metric's own loops shifting 1/G by an amount comparable to N₁/(12πℓ²), which is likely for N₁ of 1 to 12."

Donà, Eichhorn and Percacci (arXiv:1311.2898, Eq. 35, opened) give the one-loop running of Newton's constant with matter: β = 2G̃ + (G̃²/6π)(N_S + 2N_D − 4N_V − 46), and say "The numbers 46, 2 and 16 represent the contributions of gravitons and ghosts". With N_D Dirac fermions, N_S + 2N_D − 4N_V is the proposal's N₁ at ξ = 0. So in that calculation the metric's loop counts as −46 where a scalar counts +1.

The framework integrates over the metric ("Z = ∫ Dg DΦ"), so this loop is part of its rule. Then 1/G ∝ N₁ − 46: negative for every row of the proposal's table (N₁ = 1, 4, 0, 12). G > 0 needs N₁ > 46.

Limits: the −46 is from a functional-renormalisation cutoff in one gauge, not the proposal's proper-time cutoff, and the off-shell graviton contribution is known to depend on gauge and parametrisation; I did not compute it for the proposal's regulator. It uses an Einstein–Hilbert propagator, which here is the induced one. The size, not the exact value, is the point: the shift is several times N₁, not "comparable".

## 3. Is the rule definite?
Partly. With no action, g is a Lagrange multiplier: integrating it first imposes T_{μν} − ¼g_{μν}T = 0 on bare matter states, which for a free massless field in flat space leaves only the vacuum. The rule gives gravity only if matter is integrated first and the metric's integral is done on the induced action, as in pregeometry and in Tomboulis's 1/N expansion. The proposal does not say this, nor give the measure, the gauge fixing or what fixes ω. One can compute from it at one matter loop; beyond that it is not specified.

## 4. Two "argued" tests
- `graviton-spin2` ("The pole at p² = 0 of [3] is massless"): the pole's residue has the sign of G. With section 2 it is negative unless N₁ > 46, so the massless pole itself is a ghost for the listed contents. Fails as argued.
- `weinberg-witten` ("escape (b)"): holds. The metric is a fundamental variable with diffeomorphism invariance, the total stress tensor vanishes as a constraint, and Marolf's no-go for emergent gravity (arXiv:1409.2509) assumes local kinematics, which a diffeomorphism-invariant rule does not have.

## How fatal
Needs change. Cite pregeometry and cut the novelty claim to what is left (unimodular form, the fixed logarithm, the content condition). Include the metric's loop in N₁, or say why it is absent; with it, no listed content gives G > 0.

## Tried
- Prior work: found pregeometry and Tomboulis; found no published stability condition.
- Kill condition 3: a published coefficient, not recomputed for this regulator.
- Not tried: opening the 1977 papers; Adler's and Zee's induced gravity; the measure.
