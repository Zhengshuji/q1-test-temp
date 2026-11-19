import Mathlib
import Q1Paper.FreeRows
import Q1Paper.Q1Projection
import Q1Paper.Q1Subspace

open Module LinearMap

namespace Probe

variable {K E F : Type*} [Field K]
  [AddCommGroup E] [Module K E] [AddCommGroup F] [Module K F]

-- 1. consistency = membership in the range
example (T : E →ₗ[K] F) (c : F) :
    (∃ b : E, T b = c) ↔ c ∈ LinearMap.range T :=
  LinearMap.mem_range.symm

-- 2. span form
example (T : E →ₗ[K] F) (c : F) :
    (∃ b : E, T b = c) ↔ Submodule.span K ({c} : Set F) ≤ LinearMap.range T := by
  rw [Submodule.span_singleton_le_iff_mem]
  exact LinearMap.mem_range.symm

-- 3. sup form
example (T : E →ₗ[K] F) (c : F) :
    (∃ b : E, T b = c) ↔
      LinearMap.range T = LinearMap.range T ⊔ Submodule.span K ({c} : Set F) := by
  rw [sup_eq_left, Submodule.span_singleton_le_iff_mem]
  exact LinearMap.mem_range.symm

-- 4. free-pair space membership is definitional
example (f g : E →ₗ[K] F) (y : F × F) :
    y ∈ Q1Paper.freePairSpace f g ↔ ∃ x : E, (f x, g x) = y :=
  Iff.rfl

-- 5. projections of a product: membership by simp
example {K F G : Type*} [Field K] [AddCommGroup F] [Module K F]
    [AddCommGroup G] [Module K G] {W : Submodule K (F × G)} {x : F} :
    x ∈ Q1Subspace.pi1 W ↔ ∃ y : G, (x, y) ∈ W := by
  simp [Q1Subspace.pi1, Submodule.mem_map]

end Probe
