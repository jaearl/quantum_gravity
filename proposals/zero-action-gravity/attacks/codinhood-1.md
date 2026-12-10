# Attack on zero-action-gravity: signs, species counts and the stability condition

- outcome: needs-change
- route: inconsistency

The arithmetic holds and the proposal's sign is right. What fails is the reading of the complex poles: the table's "stable" row is unstable by the proposal's own source.

## 1. Species ratios: hold
The proposal says the coefficients "are in the ratios 1 : 1 : −4 and 1 : 3 : 12 [1, Table 1]". Table 1 of [1] gives k₁ = 1/6, −1/6, −2/3 and k₂′ = 1/120, −1/40, 1/10 for a minimal scalar, a Weyl spinor and a massless spin 1; the supertrace of [1, Eq. 12] flips the fermion sign, giving 1 : 1 : −4 and 1 : 3 : 12. Independent: [3] has N = N_s + 3N_f + 12N_V, 283 for the Standard Model (after Eq. 3); [2] says fermions run with the scalars' sign and gauge bosons the opposite (after Eq. 5). Own check of the vector: tr a₁ is 4R/6 − R = −R/3, less two ghosts at R/6 each: −2R/3.

## 2. The sign: the proposal and [2] are right, [1, Eq. 21] is not
Scalar case, Euclidean, R > 0 on a sphere: W = ½ ln det(−∇²) = −½ ∫_{ℓ²} ds/s (4πs)⁻² ∫√g (1 + sR/6 + …), so the R term is −R/(192π²ℓ²). Against −R/(16πG) this is 1/G = +1/(12πℓ²). [2, Eqs. 9, 14, 15] does the same steps and gets "1/G_ren = 1/G_bare + 1/(12πε²)". Larsen and Wilczek (the proposal's [5]) find a_G = a_S = 1/(12πε²) for a scalar: the same coefficient as the entanglement entropy, which is positive.

[1] defines S_g = −½ ln det (Eq. 3), which is −W, and gets +k₁κ²/(32π²) ∫√−g R (Eq. 18). That agrees. The difference enters at Eq. 19, which writes −Λ − R/(16πG): the −Λ fits S_g = −W; the −R/(16πG) does not, given the curvature sign that makes k₁ = 1/6 − ξ. Eq. 21 and Eq. 29 ("str[k₁] ≈ −1") inherit it. So kill condition 2 does not fire: G > 0 needs N₁ > 0, and the induced C² term then has the tachyonic sign, as the proposal says. The relative sign is safe either way: Eq. 18 gives R and C² the same sign, and a healthy theory needs them opposite.

## 3. A and the table: hold
With 1/(2f²) = −(N₂/3840π²) ln(1/(Q²ℓ²)), the factor 1 + 16πG Q²/f² is 1 − (N₂GQ²/120π) ln(1/(Q²ℓ²)), which is [3, Eq. 3] at μ = 1/ℓ. Then A = 120π m_P²ℓ²/(N₂c²) = 10N₁/(c²N₂). Recomputed with my own script (`numbers.py` read, not run): N₁, N₂, ℓ and A in all rows; tachyons at 0.52 and 0.64 m_P; c below 0.31 and 0.61; 4 × 10⁻²⁹ at 10 TeV. All agree. "Seven more real scalars" passes 1/e by 0.00001 in A.

## 4. The flaw: A > 1/e does not remove the instability
The proposal says "the vacuum is stable against this mode only if N₁/N₂ > c²/(10e)", and its fourth row reads "none; first poles complex, |Q| = 0.61/ℓ".

[3, after Eq. 15]: the equation "has one root in the interval 0 ≤ θ < π/2 if 1/e ≤ A < π/2", on the fundamental sheet. For such a root Re z > 0, so Re p² < 0. For the fourth row (A = 0.380) I get z = 0.364 ± 0.094i, so p² = (−0.364 ∓ 0.094i)/ℓ². At zero spatial momentum the frequency is ±(0.077 − 0.608i)/ℓ and its conjugate: one mode grows as exp(0.61 t/ℓ). The tachyon at A = 1/e grows as exp(0.607 t/ℓ). Crossing 1/e moves the pair off the real axis and leaves the growth rate unchanged.

Re p² becomes positive only for A > π/2 [3, Eq. 15], that is N₁/N₂ > 0.157c². At c = 1 that needs 80 more Weyl fermions or 50 more real scalars beyond the Standard Model with right-handed neutrinos, not 8 or 7. Whether the conjugate pair left on the fundamental sheet is acceptable even then, I have not assessed.

## How fatal
Needs change. The stability condition and prediction 3 must become N₁/N₂ > 0.157c² at the least, the fourth row must be marked unstable, and "seven more real scalars also work" must go. The proposal's conclusion gets stronger: no content near the Standard Model's survives at c = 1.

## Tried
- Ratios, the scalar sign, A and every table entry: hold (sections 1–3).
- Pole positions for A just above 1/e: the flaw.
- Not tried: the spin-0 sector. [1] Table 1 has k₄′ = (1 − 6ξ)²/72 per scalar, so an R² logarithm is induced too, and the pole analysis uses only N₂.
