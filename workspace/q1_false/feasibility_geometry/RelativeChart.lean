import Mathlib

/-!
# The quotient form of `A_Q(E) ⊆ R_T + E`

First linear steps of the `R_T`-relative parametrization
(`workspace/q1_false/feasibility_geometry/attempts/845_outer_parametrization.md`):

* `x ∈ R ⊔ E` iff the class of `x` modulo `R` lies in the image of `E` in `W ⧸ R`;
* consequently `T(E) ⊆ R + E` iff for every `e ∈ E` the class of `T e` modulo `R`
  lies in the image of `E`;
* the kernel of `ρ` restricted to `E` is `E ∩ R`;
* every `e ∈ E` splits as `k + σ(ρ e)` with `k ∈ E ∩ R`, for a section `σ`
  of `ρ` restricted to `E` — the element-wise form of the graph decomposition.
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

/-- The kernel of `ρ` restricted to `E` is `E ∩ R`. -/
theorem ker_restrict_mkQ (R E : Submodule K W) :
    LinearMap.ker ((Submodule.mkQ R).comp E.subtype) = (E ⊓ R).comap E.subtype := by
  ext x
  constructor
  · intro hx
    have h : (Submodule.mkQ R) (x : W) = 0 := hx
    rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero] at h
    show (x : W) ∈ E ⊓ R
    exact ⟨x.2, h⟩
  · intro hx
    have h : (x : W) ∈ R := hx.2
    show (Submodule.mkQ R) (x : W) = 0
    rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
    exact h

/-- Element-wise graph decomposition: every `e ∈ E` is `σ(ρ e)` plus an element
of `E ∩ R`, where `σ` is a section of `ρ` restricted to `E`. -/
theorem decompose {R E : Submodule K W}
    (σ : (E.map (Submodule.mkQ R)) →ₗ[K] E)
    (hσ : ∀ h : E.map (Submodule.mkQ R),
      (Submodule.mkQ R) ((σ h : E) : W) = (h : W ⧸ R))
    (e : E) :
    ∃ k ∈ (E ⊓ R).comap E.subtype,
      σ ⟨(Submodule.mkQ R) (e : W), Submodule.mem_map.mpr ⟨e, e.2, rfl⟩⟩ + k = e := by
  let h0 : E.map (Submodule.mkQ R) :=
    ⟨(Submodule.mkQ R) (e : W), Submodule.mem_map.mpr ⟨e, e.2, rfl⟩⟩
  refine ⟨e - σ h0, ?_, by abel⟩
  have hker := ker_restrict_mkQ (R := R) (E := E)
  have hmem : e - σ h0 ∈ LinearMap.ker ((Submodule.mkQ R).comp E.subtype) := by
    rw [LinearMap.mem_ker]
    show (Submodule.mkQ R) ((e : W) - (σ h0 : W)) = 0
    rw [map_sub]
    rw [show (Submodule.mkQ R) ((σ h0 : E) : W) = (h0 : W ⧸ R) from hσ h0]
    abel
  rwa [hker] at hmem

end RelativeChart

#print axioms RelativeChart.mem_sup_iff_mkQ_mem_map
#print axioms RelativeChart.map_le_sup_iff
#print axioms RelativeChart.ker_restrict_mkQ
#print axioms RelativeChart.decompose
