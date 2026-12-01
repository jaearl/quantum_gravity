import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic

/-!
# First law for a Schwarzschild black hole

In units G = c = ħ = k_B = 1 a Schwarzschild black hole of mass `M` has
Bekenstein–Hawking entropy `S(M) = 4 * π * M ^ 2` and Hawking temperature
`T(M) = 1 / (8 * π * M)`. The first law `dM = T dS` says `T * dS/dM = 1`.

The statement is fixed. The task is to replace `sorry` with a proof.
-/

namespace Formal

/-- The entropy `4πM²` has derivative `8πM`, and the Hawking temperature times
that derivative is one: `dM = T dS`. -/
theorem first_law (M : ℝ) (hM : 0 < M) :
    HasDerivAt (fun m : ℝ => 4 * Real.pi * m ^ 2) (8 * Real.pi * M) M ∧
      1 / (8 * Real.pi * M) * (8 * Real.pi * M) = 1 := by
  refine ⟨?_, ?_⟩
  · have h := (hasDerivAt_pow 2 M).const_mul (4 * Real.pi)
    refine h.congr_deriv ?_
    norm_num
    ring
  · exact one_div_mul_cancel (by positivity)

end Formal
