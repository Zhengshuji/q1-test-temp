import Mathlib

variable {K W : Type*} [Field K] [AddCommGroup W] [Module K W] [FiniteDimensional K W]

/-- 复合投影 $T\hookrightarrow W\twoheadrightarrow W/B$ 的 range 是 $T$ 在 $W/B$ 中的像. -/
lemma range_mkQ_comp (T B : Submodule K W) :
    LinearMap.range (Submodule.mkQ B ∘ₗ T.subtype) = Submodule.map (Submodule.mkQ B) T := by
  ext x
  constructor
  · rintro ⟨y, rfl⟩
    exact ⟨(y : W), y.2, rfl⟩
  · rintro ⟨y, hy, rfl⟩
    exact ⟨⟨y, hy⟩, rfl⟩

/-- 同一复合投影的核. -/
lemma ker_mkQ_comp (T B : Submodule K W) :
    LinearMap.ker (Submodule.mkQ B ∘ₗ T.subtype) = Submodule.comap T.subtype B := by
  rw [LinearMap.ker_comp, Submodule.ker_mkQ]

/-- $\mathrm{comap}$ 与交的维数相等. -/
lemma finrank_comap_subtype (T B : Submodule K W) :
    Module.finrank K ↥(Submodule.comap (Submodule.subtype T) B) = Module.finrank K ↥(T ⊓ B) := by
  have e : ↥(Submodule.comap (Submodule.subtype T) B) ≃ₗ[K] ↥(T ⊓ B) :=
    { toFun := fun x => ⟨(x.1 : W), ⟨x.1.2, x.2⟩⟩
      invFun := fun y => ⟨⟨(y : W), y.2.1⟩, y.2.2⟩
      map_add' := by intro x y; ext; rfl
      map_smul' := by intro a x; ext; rfl
      left_inv := by intro x; ext; rfl
      right_inv := by intro y; ext; rfl }
  exact LinearEquiv.finrank_eq e

/-- $(k,\ell)$ 恒等式的维数核心：$\dim(T\cap B)+\dim(T \text{ 在 } W/B \text{ 中的像}) = \dim T$. -/
theorem finrank_inter_add_finrank_map_mkQ (T B : Submodule K W) :
    Module.finrank K ↥(T ⊓ B) + Module.finrank K ↥(Submodule.map (Submodule.mkQ B) T)
      = Module.finrank K ↥T := by
  have h := LinearMap.finrank_range_add_finrank_ker (Submodule.mkQ B ∘ₗ T.subtype)
  rw [range_mkQ_comp, ker_mkQ_comp, finrank_comap_subtype] at h
  omega
