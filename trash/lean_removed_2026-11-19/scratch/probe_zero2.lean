import Mathlib
import Q1Paper.Q1Subspace

open Module LinearMap

namespace Probe

variable {K : Type*} [Field K]

/-- Appending zero rows does not change the row space. -/
theorem rowSpan_fromRows_zero {n m r : Type*} [Fintype n] [Fintype m] [Fintype r]
    (M : Matrix n m K) :
    Q1Subspace.rowSpan (Matrix.fromRows M (0 : Matrix r m K)) = Q1Subspace.rowSpan M := by
  apply le_antisymm
  · rw [Q1Subspace.rowSpan, Submodule.span_le]
    rintro _ ⟨i, rfl⟩
    cases i with
    | inl i => exact Submodule.subset_span ⟨i, rfl⟩
    | inr j => simp [Matrix.fromRows, Q1Subspace.rowSpan]
  · rw [Q1Subspace.rowSpan, Submodule.span_le]
    rintro _ ⟨i, rfl⟩
    exact Submodule.subset_span ⟨Sum.inl i, by simp [Matrix.fromRows]⟩

/-- Rank is unchanged by appending zero rows. -/
theorem rank_fromRows_zero {n m r : Type*} [Fintype n] [Fintype m] [Fintype r]
    (M : Matrix n m K) :
    (Matrix.fromRows M (0 : Matrix r m K)).rank = M.rank := by
  rw [Matrix.rank_eq_finrank_span_row, Matrix.rank_eq_finrank_span_row,
    rowSpan_fromRows_zero]
  rfl

end Probe
