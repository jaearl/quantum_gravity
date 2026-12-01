import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic

/-!
# Radiated energy in a merger of unequal black holes

Two Schwarzschild black holes of masses `M₁` and `M₂` merge into one of mass
`Mf`. Horizon area is proportional to mass squared, so Hawking's area theorem
gives `M₁ ^ 2 + M₂ ^ 2 ≤ Mf ^ 2`. The energy radiated, `M₁ + M₂ - Mf`, is then
at most a fraction `1 - √2 / 2` (about 29%) of the total mass, whatever the
mass ratio. `Formal.radiated_energy_bound` is the equal-mass case.

The statement is fixed. The task is to replace `sorry` with a proof.
-/

namespace Formal

/-- For any two initial masses, the area theorem limits the radiated energy to
`1 - √2 / 2` of the total mass. -/
theorem unequal_merger_bound (M₁ M₂ Mf : ℝ) (h₁ : 0 ≤ M₁) (h₂ : 0 ≤ M₂) (hf : 0 ≤ Mf)
    (harea : M₁ ^ 2 + M₂ ^ 2 ≤ Mf ^ 2) :
    M₁ + M₂ - Mf ≤ (1 - Real.sqrt 2 / 2) * (M₁ + M₂) := by
  have hs2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have e : (Real.sqrt 2 / 2 * (M₁ + M₂)) * (Real.sqrt 2 / 2 * (M₁ + M₂)) =
      (M₁ + M₂) ^ 2 / 2 := by
    calc (Real.sqrt 2 / 2 * (M₁ + M₂)) * (Real.sqrt 2 / 2 * (M₁ + M₂))
        = Real.sqrt 2 ^ 2 * (M₁ + M₂) ^ 2 / 4 := by ring
      _ = (M₁ + M₂) ^ 2 / 2 := by rw [hs2]; ring
  have key : Real.sqrt 2 / 2 * (M₁ + M₂) ≤ Mf := by
    by_contra hlt
    have hlt' := lt_of_not_ge hlt
    have hsq := mul_self_lt_mul_self hf hlt'
    nlinarith [hsq, e, harea, sq_nonneg (M₁ - M₂)]
  linarith

end Formal
