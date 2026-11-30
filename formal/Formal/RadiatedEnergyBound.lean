import Mathlib.Data.Real.Basic
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic

/-!
# Hawking's bound on radiated energy

Units: G = c = 1. A Schwarzschild black hole of mass `M` has horizon area
`16 * π * M ^ 2`, so the area theorem for two equal black holes of mass `M`
merging into one of mass `Mf` reads `2 * M ^ 2 ≤ Mf ^ 2`.

The statement is fixed. The task is to replace `sorry` with a proof.
-/

namespace Formal

/-- If two equal Schwarzschild black holes of mass `M` merge into one of mass
`Mf`, the area theorem allows at most a fraction `1 - 1/√2` (about 29%) of the
total mass `2 * M` to be radiated. -/
theorem radiated_energy_bound (M Mf : ℝ) (hM : 0 ≤ M) (hf : 0 ≤ Mf)
    (harea : 2 * M ^ 2 ≤ Mf ^ 2) :
    2 * M - Mf ≤ (2 - Real.sqrt 2) * M := by
  sorry

end Formal
