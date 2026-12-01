import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic

/-!
# The Hawking temperature falls as mass grows

In units G = c = ħ = k_B = 1 the Hawking temperature of a Schwarzschild black
hole of mass `M` is `T(M) = 1 / (8 * π * M)`. Its derivative is
`-1 / (8 * π * M ^ 2)`, which is negative: the heat capacity `dM/dT` is
negative. `Formal.heavier_is_colder` is the same fact without calculus.

The statement is fixed. The task is to replace `sorry` with a proof.
-/

namespace Formal

/-- The Hawking temperature `1 / (8πM)` has derivative `-1 / (8πM²)` in the
mass, and that derivative is negative. -/
theorem temperature_slope (M : ℝ) (hM : 0 < M) :
    HasDerivAt (fun m : ℝ => 1 / (8 * Real.pi * m)) (-(1 / (8 * Real.pi * M ^ 2))) M ∧
      -(1 / (8 * Real.pi * M ^ 2)) < 0 := by
  have hpi : 0 < Real.pi := Real.pi_pos
  have h8 : 8 * Real.pi * M ≠ 0 := by positivity
  refine ⟨?_, ?_⟩
  · have h : HasDerivAt (fun m : ℝ => 8 * Real.pi * m) (8 * Real.pi) M := by
      simpa using (hasDerivAt_id M).const_mul (8 * Real.pi)
    have h2 : HasDerivAt (fun m : ℝ => 1 / (8 * Real.pi * m))
        (-(8 * Real.pi) / (8 * Real.pi * M) ^ 2) M := by
      simp only [one_div]
      exact h.inv h8
    refine h2.congr_deriv ?_
    have hM' : M ≠ 0 := ne_of_gt hM
    have hpi' : Real.pi ≠ 0 := ne_of_gt hpi
    field_simp
  · have : 0 < 1 / (8 * Real.pi * M ^ 2) := by positivity
    linarith

end Formal
