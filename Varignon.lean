import Mathlib

-- A point is represented by two real coordinates.
-- ℝ × ℝ is a product type.

-- Function (definition): calculates the midpoint.
def midpoint (P Q : ℝ × ℝ) : ℝ × ℝ :=
  ((P.1 + Q.1) / 2, (P.2 + Q.2) / 2)

-- Predicate (definition): vector characterization
-- of a parallelogram.
def isParallelogramByVectors
    (E F G H : ℝ × ℝ) : Prop :=
  F - E = G - H

-- Varignon's theorem in its vector-coordinate form.
theorem varignon
    (A B C D : ℝ × ℝ) :
    isParallelogramByVectors
      (midpoint A B)
      (midpoint B C)
      (midpoint C D)
      (midpoint D A) := by
  change midpoint B C - midpoint A B =
      midpoint C D - midpoint D A
  ext <;> simp [midpoint] <;> ring
