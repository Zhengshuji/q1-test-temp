import Mathlib
import Q1Paper.Q1Subspace

open Module LinearMap

namespace Probe

variable {K : Type*} [Field K]

-- rank is unchanged by appending zero rows
example {n m r : Type*} [Fintype n] [Fintype m] [Fintype r]
    (M : Matrix n m K) :
    (Matrix.fromRows M (0 : Matrix r m K)).rank = M.rank := by
  rw [Matrix.rank_eq_finrank_span_row, Matrix.rank_eq_finrank_span_row]
  congr 1

end Probe
