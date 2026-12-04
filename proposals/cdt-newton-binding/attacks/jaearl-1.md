# Attack: is the observable sound on a causal triangulation?

Target: `cdt-newton-binding`. **Outcome: needs a stated change. Route: inconsistency.** The Euclidean observable is described correctly. The time-slice version drops a term, the factorised control is the ratio's own denominator, and at R = 10–14 the background slope rivals E_b.

## 1. The Euclidean observable

Dai et al., arXiv:2102.04492 (ar5iv text; abstract and Secs. I–IV.A read, the rest not): Eqs. 12–13 define G(r) and G⁽²⁾(r) from L⁻¹ and its element-wise square, and Eqs. 14–18 give F = G⁽²⁾/G² with log F ≃ E_b r + Z − γ log r. The proposal's description matches. One note: the proposal says "[1] argues this does not affect tree-level attraction". In Sec. II.A I found only "Although this is an uncontrolled approximation, we still expect many features of the full theory to be preserved", and no tree-level argument in the sections read.

## 2. A power law without gravity

The proposal: "E_b = lim_T (1/T) ln [C₂(T)/C₁(T)²]", "with both masses' energies cancelling".

Free particles on flat space: Σ_y G = e^{−mT}/(2m), and Σ_y G² = ∫d³p/(2π)³ e^{−2E_p T}/(4E_p²) ≈ e^{−2mT}/(4m²) × (m/(4πT))^{3/2}. So with no interaction C₂/C₁² = (m/(4πT))^{3/2}, and the log has slope −3/(2T). This is the γ log r term of [1, Eq. 18], kept for F(r) and omitted for T.

Adding Newtonian binding (bound states with weights 1/(πa³n³), plus the Coulomb continuum with its Sommerfeld factor; numerical), the slope of ln(C₂/C₁²) is:

| E_b T | 0.5 | 1 | 2 | 3 |
|---|---|---|---|---|
| slope / E_b | −0.14 | 0.65 | 0.92 | 0.98 |

A plateau within 10% needs T ≥ 2/E_b = 8/m⁵: 18 for m = 0.85, 48 for m = 0.7. The proposal's limit is "T ≲ πR", 31–44. So m = 0.7, allowed by its table at R = 14, has no plateau even on flat space.

## 3. On the four-sphere the background slope is as large as E_b

Take the blob as a round four-sphere of radius R (assumption 3) and heavy particles, G ∝ e^{−mσ} times factors smooth in geodesic distance σ. Near the point of the slice closest to x, σ ≈ T + h s²/2, s being distance within the slice. The Gaussian sums give C₂/C₁² = (m h/(4π))^{3/2}; the smooth factors cancel. The spherical law of cosines gives h = sin θ₁/(R sin θ₂ sin(T/R)) for slices at polar angles θ₁, θ₂ (checked numerically). For slices symmetric about the blob's centre, the log's slope is

**−(3/(2R)) cot(T/R)**, with no gravity between the particles.

| T/R | 0.5 | 1 | π/2 | 2 | 2.5 |
|---|---|---|---|---|---|
| slope, R = 14 | −0.20 | −0.07 | 0 | +0.05 | +0.14 |

Compare E_b = m⁵/4 = 0.042 (m = 0.7) and 0.111 (m = 0.85). The slope changes sign at mid-blob and is *positive*, like binding, in the second half. For m = 0.85, R = 14, the window T = 18–28 that section 2 requires has background slope −0.03 to +0.05, a quarter to a half of E_b.

The proposal's fit puts the background as "B/(mR²)". Before the plateau the background does not depend on m and scales as 1/R at fixed T/R, so separation step 2 ("goes as R⁻²") does not remove it.

## 4. The factorised control is the denominator

The proposal: "(ii) factorised averages, G from *different* configurations for the two particles. (ii) has de Sitter and finite-volume effects but no mutual attraction."

Two triangulations share no labelling of points; only the slice label t, or a distance r, is common. So the product can be formed only after the sum over y: it is ⟨Σ_y G⟩⟨Σ_y G⟩ = C₁², or ⟨G⟩(r)² in the distance version. The control ratio is 1 by construction. It lacks the factor (m h/(4π))^{3/2} of section 3, and the kill condition "if the factorised control shows the same 'binding'" cannot occur. Control (i) does carry it.

## How fatal

Not dead. Changes: fit ln(C₂/C₁²) = E_b T − (3/2) ln sin(T/R) + const, or divide by control (i); drop control (ii) and its kill condition; add T ≥ 2/E_b to the table. At R = 10–14 that leaves m ≈ 0.85, where Schwarzschild radius over Bohr radius is 2m ÷ (2/m³) = m⁴ = 0.52: not a weak field.

Limits: sections 2–3 are continuum saddle-point estimates on a fixed sphere, without lattice effects or the reduced spectral dimension.

## Tried, without result

- A fault in the description of [1, Eqs. 8–18]: none.
- A reason quenching fails specifically on de Sitter: none.
- Positivity: ⟨G²⟩ ≥ ⟨G⟩² bounds F(r) ≥ 1 but not its slope.
- [1] Secs. IV.B–V were not opened; the proposal's quoted α and G are unchecked here.
