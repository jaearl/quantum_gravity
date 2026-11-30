import Mathlib.Data.Real.Basic
import Mathlib.Tactic

/-!
# Entropy of merging black holes

Units: G = c = ħ = k_B = 1, so a Schwarzschild black hole of mass `M` has
entropy `4 * π * M ^ 2`. The common factor `4 * π` is dropped.

The statement is fixed. The task is to replace `sorry` with a proof.
-/

namespace Formal

/-- Schwarzschild entropy grows as the square of the mass, so two black holes
that merge without radiating have at least the entropy they started with. -/
theorem entropy_superadditive (M₁ M₂ : ℝ) (h₁ : 0 ≤ M₁) (h₂ : 0 ≤ M₂) :
    M₁ ^ 2 + M₂ ^ 2 ≤ (M₁ + M₂) ^ 2 := by
  nlinarith [mul_nonneg h₁ h₂]

end Formal
