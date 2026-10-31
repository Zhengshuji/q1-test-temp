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

/-- 同一复合投影的核是 $T\cap B$（作为 $\hookrightarrow T$ 的子模）. -/
lemma ker_mkQ_comp (T B : Submodule K W) :
    LinearMap.ker (Submodule.mkQ B ∘ₗ T.subtype) = Submodule.comap T.subtype B := by
  rw [LinearMap.ker_comp, Submodule.ker_mkQ]
