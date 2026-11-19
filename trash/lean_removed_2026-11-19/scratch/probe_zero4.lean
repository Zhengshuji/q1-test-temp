import Mathlib
import Q1Paper.Q1Subspace

open Module LinearMap

namespace Probe

variable {K : Type*} [Field K]

theorem rowSpan_fromRows_zero {n m r : Type*} [Fintype n] [Fintype m] [Fintype r]
    (M : Matrix n m K) :
    Q1Subspace.rowSpan (Matrix.fromRows M (0 : Matrix r m K)) = Q1Subspace.rowSpan M := by
  apply le_antisymm
  · rw [Q1Subspace.rowSpan, Submodule.span_le]
    rintro _ ⟨i, rfl⟩
    cases i with
    | inl i => exact Submodule.subset_span ⟨i, rfl⟩
    | inr j =>
        show (0 : m → K) ∈ Q1Subspace.rowSpan M
        exact Submodule.zero_mem _
  · rw [Q1Subspace.rowSpan, Submodule.span_le]
    rintro _ ⟨i, rfl⟩
    exact Submodule.subset_span ⟨Sum.inl i, rfl⟩

theorem rank_fromRows_zero {n m r : Type*} [Fintype n] [Fintype m] [Fintype r]
    (M : Matrix n m K) :
    (Matrix.fromRows M (0 : Matrix r m K)).rank = M.rank := by
  have hspan :
      Submodule.span K (Set.range (Matrix.fromRows M (0 : Matrix r m K)).row)
        = Submodule.span K (Set.range M.row) := by
    simpa [Q1Subspace.rowSpan] using rowSpan_fromRows_zero (K := K) M
  rw [Matrix.rank_eq_finrank_span_row, Matrix.rank_eq_finrank_span_row, hspan]

end Probe
