/-
Q1Paper/G5GramRank.lean

Item 2 of the expert reply, first half: the augmented matrix `D = [M  c]` satisfies
`D Dᵀ = M Mᵀ + c cᵀ`.  With `Matrix.rank_self_mul_transpose` this reduces the rank-consistency
criterion to the augmented-matrix rank test of the second half.
-/

import Mathlib.Data.Matrix.ColumnRowPartitioned
import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Matrix.Rank

open Matrix

namespace Q1Paper

/-- The column vector `c` as an `m × 1` matrix. -/
def colMatrix {m : ℕ} (c : Fin m → ℝ) : Matrix (Fin m) (Fin 1) ℝ :=
  Matrix.vecMulVec c (fun _ : Fin 1 => (1 : ℝ))

/-- `M` with the column `c` appended. -/
def augment {m n : ℕ} (M : Matrix (Fin m) (Fin n) ℝ) (c : Fin m → ℝ) :
    Matrix (Fin m) (Fin n ⊕ Fin 1) ℝ :=
  M.fromCols (colMatrix c)

/-- `c cᵀ` as a matrix product of the column with its transpose. -/
theorem colMatrix_mul_transpose {m : ℕ} (c : Fin m → ℝ) :
    colMatrix c * (colMatrix c)ᵀ = Matrix.vecMulVec (m := Fin m) (n := Fin m) c c := by
  ext i j
  simp [colMatrix, Matrix.mul_apply, Matrix.vecMulVec, Matrix.transpose_apply]

/-- The augmented matrix has the expected Gram matrix. -/
theorem augment_mul_transpose {m n : ℕ} (M : Matrix (Fin m) (Fin n) ℝ) (c : Fin m → ℝ) :
    augment M c * (augment M c)ᵀ = M * Mᵀ + Matrix.vecMulVec (m := Fin m) (n := Fin m) c c := by
  rw [augment, Matrix.transpose_fromCols, Matrix.fromCols_mul_fromRows,
    colMatrix_mul_transpose]



/-- Multiplication of the augmented matrix by a vector, split along the two column blocks. -/
theorem augment_mulVec {m n : ℕ} (M : Matrix (Fin m) (Fin n) ℝ) (c : Fin m → ℝ)
    (u : Fin n → ℝ) (v : Fin 1 → ℝ) :
    (augment M c).mulVec (Sum.elim u v) = M.mulVec u + (colMatrix c).mulVec v := by
  rw [augment, Matrix.fromCols_mulVec]
  simp

end Q1Paper
