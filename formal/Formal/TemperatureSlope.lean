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
  sorry

end Formal
