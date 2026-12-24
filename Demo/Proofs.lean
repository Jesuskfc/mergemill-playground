import Demo.Spec

namespace Demo

theorem clamp_meets_spec : ClampSpec clamp := by
  intro lo hi x h
  unfold clamp
  rw [Nat.min_eq_left h, Nat.max_eq_right h]
  refine ⟨Nat.le_max_left _ _, ?_, ?_⟩
  · exact Nat.max_le.mpr ⟨h, Nat.min_le_left _ _⟩
  · intro h1 h2
    rw [Nat.min_eq_right h2, Nat.max_eq_right h1]

-- Swapped bounds (lo > hi) behave like the sorted bounds.
example : clamp 5 2 7 = 5 := by decide
example : clamp 5 2 1 = 2 := by decide
example : clamp 5 2 3 = clamp 2 5 3 := by decide

end Demo
