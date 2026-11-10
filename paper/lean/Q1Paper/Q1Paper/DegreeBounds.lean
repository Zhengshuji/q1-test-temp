/-
Q1Paper/DegreeBounds.lean

Degree estimates for determinants over `K[X]` (G3b).

If every entry of an `n × n` matrix has `natDegree ≤ d`, then `(det M).natDegree ≤ n * d`.
The proof expands the determinant along the first row (`Matrix.det_succ_row_zero`) and
inducts on `n`, avoiding the permutation sum of the Leibniz formula.
-/

import Mathlib.LinearAlgebra.Matrix.Adjugate

open Matrix Polynomial

namespace Q1Paper

variable {K : Type*} [Field K]

/-- An integer cast into `K[X]` has degree at most zero. -/
theorem natDegree_intCast_le (c : ℤ) : ((c : K[X])).natDegree ≤ 0 := by
  have h : ((c : K[X])) = C ((c : K)) := by push_cast; rfl
  rw [h, natDegree_C]

/-- A power of `-1` is a unit, hence of degree zero. -/
theorem natDegree_neg_one_pow (j : ℕ) : ((-1 : K[X]) ^ j).natDegree = 0 := by
  have h : (-1 : K[X]) = C (-1 : K) := by
    simpa using (map_neg (C : K →+* K[X]) (1 : K)).symm
  rw [h, ← C_pow, natDegree_C]

/-- Determinant degree bound by row expansion and induction on the size. -/
theorem natDegree_det_le : ∀ {n : ℕ} (M : Matrix (Fin n) (Fin n) K[X]) (d : ℕ),
    (∀ i j, (M i j).natDegree ≤ d) → (Matrix.det M).natDegree ≤ n * d
  | 0, M, d, _ => by
      have h1 : Matrix.det M = 1 := by
        ext
        simp [Matrix.det_fin_zero]
      rw [h1, natDegree_one]
      simp
  | n + 1, M, d, h => by
      classical
      rw [Matrix.det_succ_row_zero]
      refine le_trans (Polynomial.natDegree_sum_le _ _) ?_
      refine Finset.sup_le ?_
      intro j _
      have hsign : (((-1 : K[X]) ^ (j : ℕ)).natDegree) ≤ 0 := by
        rw [natDegree_neg_one_pow]
      have hrow : (M 0 j).natDegree ≤ d := h 0 j
      have hmin : (Matrix.det (M.submatrix Fin.succ (Fin.succAbove j))).natDegree
          ≤ n * d := by
        refine natDegree_det_le _ d ?_
        intro i k
        exact h i.succ (Fin.succAbove j k)
      calc (((-1 : K[X]) ^ (j : ℕ)) * M 0 j
            * Matrix.det (M.submatrix Fin.succ (Fin.succAbove j))).natDegree
          ≤ (((-1 : K[X]) ^ (j : ℕ)).natDegree)
            + ((M 0 j * Matrix.det (M.submatrix Fin.succ (Fin.succAbove j))).natDegree) := by
            rw [mul_assoc]
            exact Polynomial.natDegree_mul_le
        _ ≤ 0 + (d + n * d) := by
            have h2 : (M 0 j * Matrix.det (M.submatrix Fin.succ (Fin.succAbove j))).natDegree
                ≤ d + n * d := by
              calc _ ≤ (M 0 j).natDegree
                    + (Matrix.det (M.submatrix Fin.succ (Fin.succAbove j))).natDegree :=
                      Polynomial.natDegree_mul_le
                _ ≤ d + n * d := Nat.add_le_add hrow hmin
            omega
        _ = (n + 1) * d := by ring

end Q1Paper
