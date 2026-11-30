import Mathlib

/-!
# The quotient form of `A_Q(E) ⊆ R_T + E`

First linear step of the `R_T`-relative parametrization
(`workspace/q1_false/feasibility_geometry/attempts/845_outer_parametrization.md`):

`x ∈ R ⊔ E` iff the class of `x` modulo `R` lies in the image of `E` in `W ⧸ R`.
Consequently `T(E) ⊆ R + E` iff for every `e ∈ E` the class of `T e` modulo `R`
lies in the image of `E`.
-/

namespace RelativeChart

variable {K : Type*} [Field K]
  {W : Type*} [AddCommGroup W] [Module K W]

/-- `x ∈ R ⊔ E` iff its class modulo `R` lies in the image of `E`. -/
theorem mem_sup_iff_mkQ_mem_map {R E : Submodule K W} {x : W} :
    x ∈ R ⊔ E ↔ (Submodule.mkQ R) x ∈ E.map (Submodule.mkQ R) := by
  constructor
  · intro hx
    rcases Submodule.mem_sup.mp hx with ⟨r, hr, e, he, rfl⟩
    have hzero : (Submodule.mkQ R) r = 0 := by
      rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
      exact hr
    rw [map_add, hzero, zero_add]
    exact Submodule.mem_map.mpr ⟨e, he, rfl⟩
  · intro hx
    rcases Submodule.mem_map.mp hx with ⟨e, he, hxe⟩
    have hmem : x - e ∈ R := by
      have h0 : (Submodule.mkQ R) (x - e) = 0 := by
        rw [map_sub, hxe, sub_self]
      rwa [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero] at h0
    exact Submodule.mem_sup.mpr ⟨x - e, hmem, e, he, by abel⟩

/-- Compatibility in quotient form: `T(E) ⊆ R + E` iff every `T e` (`e ∈ E`)
has its class modulo `R` inside the image of `E`. -/
theorem map_le_sup_iff {R E : Submodule K W} (T : W →ₗ[K] W) :
    E.map T ≤ R ⊔ E ↔
      ∀ e ∈ E, (Submodule.mkQ R) (T e) ∈ E.map (Submodule.mkQ R) := by
  constructor
  · intro h e he
    exact mem_sup_iff_mkQ_mem_map.mp (h (Submodule.mem_map.mpr ⟨e, he, rfl⟩))
  · intro h x hx
    rcases Submodule.mem_map.mp hx with ⟨e, he, rfl⟩
    exact mem_sup_iff_mkQ_mem_map.mpr (h e he)

end RelativeChart

#print axioms RelativeChart.mem_sup_iff_mkQ_mem_map
#print axioms RelativeChart.map_le_sup_iff
