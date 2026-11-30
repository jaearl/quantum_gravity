import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

/-!
# Build check

A trivial statement that uses Mathlib, so the repository's Lean check proves the
project builds against it. Real results go in their own files, one per task.
-/

namespace Formal

/-- Sanity check: the binomial square over the reals. -/
theorem sanity (a b : ℝ) : (a + b) ^ 2 = a ^ 2 + 2 * a * b + b ^ 2 := by
  ring

end Formal
