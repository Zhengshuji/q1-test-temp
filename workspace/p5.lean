import Mathlib
variable {K W : Type*} [Field K] [AddCommGroup W] [Module K W] [FiniteDimensional K W]
example (T B : Submodule K W) : Module.finrank K ↥(Submodule.comap T.subtype B) = Module.finrank K ↥(T ⊓ B) := by
  have h : Submodule.comap T.subtype B = Submodule.map (Submodule.subtype (T ⊓ B)) ⊤ := by
    ext x
    constructor
    · intro hx
      simp only [Submodule.mem_comap] at hx
      exact ⟨⟨(x : W), hx⟩, trivial, rfl⟩
    · rintro ⟨y, -, rfl⟩
      simp only [Submodule.mem_comap]
      exact y.2.2
  rw [h]
  exact Submodule.finrank_map_subtype_eq (T ⊓ B) ⊤
