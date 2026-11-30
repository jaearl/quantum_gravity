import Mathlib.Data.Real.Basic
import Mathlib.Tactic

/-!
# Negative heat capacity of a Schwarzschild black hole

The Hawking temperature of a Schwarzschild black hole of mass `M` is `k / M`
for a positive constant `k` (in units G = c = ħ = k_B = 1, `k = 1 / (8 * π)`).

The statement is fixed. The task is to replace `sorry` with a proof.
-/

namespace Formal

/-- The heavier black hole is colder, so losing energy makes a black hole
hotter: its heat capacity is negative. -/
theorem heavier_is_colder (k M₁ M₂ : ℝ) (hk : 0 < k) (h₁ : 0 < M₁) (h : M₁ < M₂) :
    k / M₂ < k / M₁ := by
  have h₂ : 0 < M₂ := lt_trans h₁ h
  rw [div_lt_div_iff₀ h₂ h₁]
  nlinarith [mul_pos hk h₁]

end Formal
