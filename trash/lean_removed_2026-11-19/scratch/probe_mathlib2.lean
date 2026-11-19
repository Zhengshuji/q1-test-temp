import Mathlib
import Q1Paper.Q1Projection
import Q1Paper.Q1RankInclusion
import Q1Paper.Q1Subspace

open Module LinearMap

namespace Probe

variable {K E F : Type*} [Field K]
  [AddCommGroup E] [Module K E] [AddCommGroup F] [Module K F]

-- 3'. sup form, with eq_comm
example (T : E →ₗ[K] F) (c : F) :
    (∃ b : E, T b = c) ↔
      LinearMap.range T = LinearMap.range T ⊔ Submodule.span K ({c} : Set F) := by
  rw [eq_comm, sup_eq_left, Submodule.span_singleton_le_iff_mem]
  exact LinearMap.mem_range.symm

-- 6. realizability, from the range description
example {n m : Type*} [Fintype n] [Fintype m] [DecidableEq n]
    (M : Matrix n m K) (w : m → K) :
    w ∈ Q1Subspace.rowSpan M ↔ ∃ u : n → K, Matrix.vecMul u M = w := by
  rw [← Q1Subspace.range_eq_rowSpan]
  exact LinearMap.mem_range.symm

-- 10. contrapositive of the rank-inclusion criterion
example [FiniteDimensional K E] (S T : Submodule K E) :
    finrank K ↥(S ⊔ T) ≠ finrank K ↥S ↔ ¬ T ≤ S :=
  not_congr (Q1Subspace.finrank_sup_eq_iff_le S T)

-- 11. structural bound, upper half, step 1: dim W ≤ dim (pi1 W) + dim (pi2 W)
example [FiniteDimensional K F] (W : Submodule K (F × F)) :
    finrank K ↥W ≤ finrank K ↥(Q1Subspace.pi1 W) + finrank K ↥(Q1Subspace.pi2 W) := by
  have hle : W ≤ (Q1Subspace.pi1 W).prod (Q1Subspace.pi2 W) := by
    rintro ⟨x, y⟩ hxy
    exact ⟨⟨y, hxy⟩, ⟨x, hxy⟩⟩
  calc finrank K ↥W
      ≤ finrank K ↥((Q1Subspace.pi1 W).prod (Q1Subspace.pi2 W)) :=
        Submodule.finrank_mono hle
    _ = finrank K ↥(Q1Subspace.pi1 W) + finrank K ↥(Q1Subspace.pi2 W) :=
        Submodule.finrank_prod

end Probe
