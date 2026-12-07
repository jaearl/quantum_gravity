# Attack: the observable on a causal triangulation

Target: `cdt-newton-binding`. **Outcome: needs a stated change. Route: inconsistency.** The time-slice version drops the free-pair term, the factorised control is the ratio's own denominator, and for the lighter mass the plateau comes too late. Revised after review 837.

## 1. The Euclidean observable

Dai et al., arXiv:2102.04492 (Secs. I–IV.A read): Eqs. 12–13 define G(r) and G⁽²⁾(r), and Eqs. 14–18 give F = G⁽²⁾/G² with log F ≃ E_b r + Z − γ log r. The proposal's description matches. The proposal says "[1] argues this does not affect tree-level attraction". Sec. II.A says only "Although this is an uncontrolled approximation, we still expect many features of the full theory to be preserved".

## 2. A power law without gravity

The proposal: "E_b = lim_T (1/T) ln [C₂(T)/C₁(T)²]".

Free particles on flat space: Σ_y G = e^{−mT}/(2m), and Σ_y G² ≈ e^{−2mT}/(4m²) × (m/(4πT))^{3/2}. So with no interaction the log of C₂/C₁² has slope −3/(2T). This is the γ log r term of [1, Eq. 18], omitted for T.

With Newtonian binding the spectral sum is additive: bound poles with weights e^{E_b T/n²}/n³, plus the Coulomb continuum with its Sommerfeld factor. Slope of ln(C₂/C₁²):

| E_b T | 0.5 | 1 | 2 | 3 |
|---|---|---|---|---|
| slope / E_b | −0.14 | 0.65 | 0.92 | 0.98 |

A plateau within 10% needs T ≥ 2/E_b = 8/m⁵: 18 for m = 0.85, 48 for m = 0.7. The proposal's limit is "T ≲ πR", 31–44, so m = 0.7 has no plateau even on flat space.

## 3. On the four-sphere the free-pair term changes sign

Take a round four-sphere (assumption 3) and heavy particles, G ∝ e^{−mσ} times factors smooth in geodesic distance σ. Near the slice point closest to x, σ ≈ T + h s²/2. The Gaussian sums give, with no gravity, C₂/C₁² = (m h/(4π))^{3/2}, where h = sin θ₁/(R sin θ₂ sin(T/R)) for slices at polar angles θ₁, θ₂. For slices symmetric about the centre the log's slope is **−(3/(2R)) cot(T/R)**: at R = 14, zero at mid-blob, +0.05 at T/R = 2, +0.14 at 2.5. Compare E_b = m⁵/4: 0.042 (m = 0.7), 0.111 (m = 0.85). It is positive, like binding, in the second half, and scales as 1/R, not the proposal's "B/(mR²)".

**Effect on the full ratio (a model).** Treat the bound pair as one particle of mass 2m − E_b (Bohr radius ≪ R). Its slice sum has the form of C₁: between symmetric slices h^{3/2} cancels the propagator's sin(σ/R)^{−3/2}, so each pole gives e^{E_n T} with no power of sin(T/R). Only the continuum carries h^{3/2}. Multiplying section 2's continuum by (T/(R sin(T/R)))^{3/2} gives slope / E_b, flat → sphere:

| T/R | π/2 | 2 | 2.5 |
|---|---|---|---|
| m = 0.85, R = 14 | 0.95 → 0.95 | 0.98 → 0.98 | 0.99 → 1.00 |
| m = 0.7, R = 14 | 0.60 → 0.82 | 0.75 → 1.13 | 0.84 → 2.03 |

For m = 0.7 the slope passes through E_b and overshoots: an apparent plateau there is the free-pair term, not binding.

## 4. The factorised control is the denominator

The proposal: "(ii) factorised averages, G from *different* configurations for the two particles. (ii) has de Sitter and finite-volume effects but no mutual attraction."

Two triangulations share no labelling of points, only the slice label t. So the product can be formed only after summing over y: ⟨Σ_y G⟩⟨Σ_y G⟩ = C₁². The control ratio is 1 by construction, and the kill condition "if the factorised control shows the same 'binding'" cannot occur. Control (i) does carry section 3's factor.

## How fatal

Not dead. Changes: drop control (ii) and its kill condition; add T ≥ 2/E_b to the table; state the free-pair term and measure it with control (i). That leaves m ≈ 0.85, where Schwarzschild over Bohr radius is m⁴ = 0.52: not weak field.

**Withdrawn.** The first version asked for the fit E_b T − (3/2) ln sin(T/R), or division by control (i). Both are wrong where a bound pole dominates: as R → ∞ the fit gives slope/E_b = 0.25 at E_b T = 2, against 0.92 above, and dividing by the free control adds +3/(2T). A fit must be additive, A e^{E_b T} + B × (control (i) ratio), and is exploratory until checked on the sphere.

Limits: continuum saddle-point estimates; no lattice effects.

## Tried, without result

- A fault in the description of [1, Eqs. 8–18]: none.
- A reason quenching fails on de Sitter: none.
- Positivity: ⟨G²⟩ ≥ ⟨G⟩² bounds F(r) ≥ 1, not its slope.
- [1] Secs. IV.B–V not opened; the proposal's α and G are unchecked.
