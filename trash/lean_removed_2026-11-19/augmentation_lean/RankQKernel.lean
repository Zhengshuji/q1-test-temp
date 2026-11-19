import Mathlib.Basic.Complex.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.Span.Basic

open Module

variable {U W : Type*} [AddCommGroup U] [Module Complex U]
  [AddCommGroup W] [Module Complex W] [FiniteDimensional Complex W]

/-- If `v ≠ 0` lies in `range Z`, then `span {v} ⊓ range Z` is one-dimensional.

Compiled standalone in the WSL Lean tree (2026-11-08);
`#print axioms finrank_span_inf_range_of_mem` = [propext, Classical.choice, Quot.sound].
Not yet added to the `lake build MyProof` aggregation graph. -/
theorem finrank_span_inf_range_of_mem (Z : U →ₗ[Complex] W) (v : W) (hv : v ≠ 0)
    (h : v ∈ LinearMap.range Z) :
    finrank Complex (Submodule.span Complex {v} ⊓ LinearMap.range Z : Submodule Complex W) = 1 := by
  have hle : Submodule.span Complex {v} ≤ LinearMap.range Z := by
    rw [Submodule.span_le]
    simpa using h
  rw [inf_eq_left.mpr hle]
  rw [finrank_span_singleton]
  exact hv

/-- If `v ∉ range Z`, then `span {v} ⊓ range Z` is zero-dimensional. -/
theorem finrank_span_inf_range_of_not_mem (Z : U →ₗ[Complex] W) (v : W)
    (h : v ∉ LinearMap.range Z) :
    finrank Complex (Submodule.span Complex {v} ⊓ LinearMap.range Z : Submodule Complex W) = 0 := by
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
