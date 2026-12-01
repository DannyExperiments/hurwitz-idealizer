import Std

namespace Hurwitz

theorem adjacentShift (weight coefficient : Nat → Int) (r : Int) (i : Nat) :
    weight (2 * (i + 1)) * (r * coefficient (i + 1) + coefficient i) =
      r * (weight (2 * (i + 1)) * coefficient (i + 1)) +
        weight (2 + 2 * i) * coefficient i := by
  have indices : 2 * (i + 1) = 2 + 2 * i := by omega
  rw [Int.mul_add, ← Int.mul_assoc, Int.mul_comm (weight _) r, Int.mul_assoc, indices]

#print axioms adjacentShift

end Hurwitz
