import Mathlib.Basic.Complex.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.LinearAlgebra.Quotient.Basic

open Module

variable {U W : Type*} [AddCommGroup U] [Module Complex U] [FiniteDimensional Complex U]
  [AddCommGroup W] [Module Complex W] [FiniteDimensional Complex W]

/-- `dim (comap Z S) = dim (S ⊓ range Z)` for injective `Z`.

Compiled standalone in the WSL Lean tree (2026-11-08);
`#print axioms finrank_comap_eq` = [propext, Classical.choice, Quot.sound].
Not yet added to the `lake build MyProof` aggregation graph. -/
theorem finrank_comap_eq (Z : U →ₗ[Complex] W) (hZ : Function.Injective Z)
    (S : Submodule Complex W) :
    finrank Complex (Submodule.comap Z S) =
      finrank Complex (S ⊓ LinearMap.range Z : Submodule Complex W) := by
  have hrange : LinearMap.range (Z.comp (Submodule.comap Z S).subtype) =
      (S ⊓ LinearMap.range Z : Submodule Complex W) := by
    ext w
    constructor
    · rintro ⟨u, rfl⟩
      exact ⟨u.2, ⟨u.1, rfl⟩⟩
    · rintro ⟨hw, ⟨u, rfl⟩⟩
      exact ⟨⟨u, hw⟩, rfl⟩
  have hinj : Function.Injective (Z.comp (Submodule.comap Z S).subtype) := by
    intro x y h
    apply Subtype.ext
    apply hZ
    simpa using h
  have h := LinearMap.finrank_range_of_inj hinj
  rw [hrange] at h
  exact h.symm

/-- `rank (W/span{v}) ∘ Z = dim U - 1` if `v ∈ range Z`, `v ≠ 0`:
the `rank Q = δ - 1` case (`v ∈ D_A`). -/
theorem rank_mkQ_comp_of_mem (Z : U →ₗ[Complex] W) (hZ : Function.Injective Z) (v : W) (hv : v ≠ 0)
    (h : v ∈ LinearMap.range Z) :
    finrank Complex (LinearMap.range ((Submodule.mkQ (Submodule.span Complex {v})).comp Z)) =
      finrank Complex U - 1 := by
  have hker : LinearMap.ker ((Submodule.mkQ (Submodule.span Complex {v})).comp Z) =
      Submodule.comap Z (Submodule.span Complex {v}) := by
    rw [LinearMap.ker_comp, Submodule.ker_mkQ]
  have hrank := LinearMap.finrank_range_add_finrank_ker
    ((Submodule.mkQ (Submodule.span Complex {v})).comp Z)
  rw [hker, finrank_comap_eq Z hZ] at hrank
  have hdim : finrank Complex (Submodule.span Complex {v} ⊓ LinearMap.range Z : Submodule Complex W) = 1 := by
    have hle : Submodule.span Complex {v} ≤ LinearMap.range Z := by
      rw [Submodule.span_le]
      simpa using h
    rw [inf_eq_left.mpr hle, finrank_span_singleton]
    exact hv
  rw [hdim] at hrank
  omega

/-- `rank (W/span{v}) ∘ Z = dim U` if `v ∉ range Z`: the `rank Q = δ` case. -/
theorem rank_mkQ_comp_of_not_mem (Z : U →ₗ[Complex] W) (hZ : Function.Injective Z) (v : W)
    (h : v ∉ LinearMap.range Z) :
    finrank Complex (LinearMap.range ((Submodule.mkQ (Submodule.span Complex {v})).comp Z)) =
      finrank Complex U := by
  have hker : LinearMap.ker ((Submodule.mkQ (Submodule.span Complex {v})).comp Z) =
      Submodule.comap Z (Submodule.span Complex {v}) := by
    rw [LinearMap.ker_comp, Submodule.ker_mkQ]
  have hrank := LinearMap.finrank_range_add_finrank_ker
    ((Submodule.mkQ (Submodule.span Complex {v})).comp Z)
  rw [hker, finrank_comap_eq Z hZ] at hrank
  have hdim : finrank Complex (Submodule.span Complex {v} ⊓ LinearMap.range Z : Submodule Complex W) = 0 := by
    have hbot : (Submodule.span Complex {v} ⊓ LinearMap.range Z : Submodule Complex W) = ⊥ := by
      rw [eq_bot_iff]
      intro x hx
      rw [Submodule.mem_inf, Submodule.mem_span_singleton] at hx
      obtain ⟨c, rfl⟩ := hx.1
      have hx2 : c • v ∈ LinearMap.range Z := hx.2
      by_cases hc : c = 0
      · simp [hc]
      · exfalso
        apply h
        have hvc : v = c⁻¹ • (c • v) := by
          rw [smul_smul, inv_mul_cancel₀ hc, one_smul]
        rw [hvc]
        exact Submodule.smul_mem _ _ hx2
    rw [hbot]
    simp
  rw [hdim] at hrank
  omega
