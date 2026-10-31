import Mathlib

variable {K W : Type*} [Field K] [AddCommGroup W] [Module K W] [FiniteDimensional K W]

/-- (k,l) 恒等式的 Lean 形式：dim(T∩B) + dim((T+B)/B) = dim T. -/
theorem finrank_inter_add_finrank_quotient (T B : Submodule K W) :
    Module.finrank K ↥(T ⊓ B) + Module.finrank K ↥(Submodule.map (Submodule.mkQ B) T)
      = Module.finrank K ↥T := by
  have h := LinearMap.finrank_range_add_finrank_ker (Submodule.mkQ B ∘ₗ T.subtype)
  rw [LinearMap.range_comp, Submodule.map_subtype_range] at h
  sorry
