import Mathlib
import MyProof.Q1Pencil
import MyProof.Q1RowSpace
import MyProof.Q1Projection

/-!
# Step 3, matrix form: `row H_A = row H`

The algebraic condition gives `row H_A ⊆ row H` (file `Q1RowSpace`), and the
spectral condition at `z = 0` gives `rank (H * A) = rank H`, i.e. equal
dimensions (file `Q1Pencil`, up to the sign `-(H * A)`).  Equal dimension plus
inclusion gives equality.

`H_A = LAN = (LN) A = H A`, so `H_A` is written `H * A` throughout.
-/

namespace Q1Subspace

open Module

variable {K : Type*} [Field K]
  {m n : Type*} [Fintype m] [Fintype n]

/-- Negating a matrix does not change the range of its column map. -/
theorem mulVecLin_neg (M : Matrix m n K) :
    Matrix.mulVecLin (-M) = -Matrix.mulVecLin M := by
  ext v
  simp [Matrix.mulVecLin_apply, Matrix.neg_mulVec]

/-- Negating a matrix does not change its rank. -/
theorem matrixRank_neg (M : Matrix m n K) : matrixRank (-M) = matrixRank M := by
  unfold matrixRank
  rw [mulVecLin_neg, LinearMap.range_neg]

/-- At `z = 0` the spectral condition reads `rank (H * A) = rank H`. -/
theorem rank_mul_of_spectralCondition (A : Matrix n n K) (H : Matrix m n K)
    (h : SpectralCondition A H) : Matrix.rank (H * A) = Matrix.rank H := by
  have h0 := h 0
  rw [spectralCondition_zero_eq_zero] at h0
  have : matrixRank (-(H * A)) = matrixRank H := by simpa [Matrix.neg_mul] using h0
  rwa [matrixRank_neg] at this

/-- **Step 3, matrix form**: the algebraic condition and the spectral condition
at zero force `row (H * A) = row H`. -/
theorem rowSpace_mul_eq (A : Matrix n n K) (H : Matrix m n K)
    (halg : Matrix.rank (Matrix.fromRows (H * A) H) = Matrix.rank H)
    (hspec : SpectralCondition A H) : rowSpace (H * A) = rowSpace H := by
  have hle : rowSpace (H * A) ≤ rowSpace H :=
    (rank_fromRows_eq_rank_iff (H * A) H).mp halg
  have hrank : Matrix.rank (H * A) = Matrix.rank H :=
    rank_mul_of_spectralCondition A H hspec
  rw [rank_eq_finrank_rowSpace, rank_eq_finrank_rowSpace] at hrank
  exact Submodule.eq_of_le_of_finrank_eq hle hrank

end Q1Subspace
