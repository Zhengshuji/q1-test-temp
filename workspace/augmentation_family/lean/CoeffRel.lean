import Mathlib.Basic.Complex.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.LinearAlgebra.Quotient.Basic

open Module

variable {U W X : Type*} [AddCommGroup U] [Module Complex U] [FiniteDimensional Complex U]
  [AddCommGroup W] [Module Complex W] [FiniteDimensional Complex W]
  [AddCommGroup X] [Module Complex X]

/-- Coefficient uniqueness on the line `span {σ}`. -/
theorem coeff_unique (σ : W) (hσ : σ ≠ 0) {x : W}
    (hx : x ∈ Submodule.span Complex {σ}) :
    ∃! a : Complex, x = a • σ := by
  obtain ⟨a, ha⟩ := Submodule.mem_span_singleton.mp hx
  refine ⟨a, ha.symm, ?_⟩
  intro b hb
  have h : b • σ = a • σ := by rw [← hb, ha]
  have hzero : (b - a) • σ = 0 := by rw [sub_smul, h, sub_self]
  have hba : b - a = 0 := by
    rcases smul_eq_zero.mp hzero with h' | h'
    · exact h'
    · exact absurd h' hσ
  exact sub_eq_zero.mp hba

/-- The coefficients `a,b` of `Z1 u`, `Z2 u` on the line `span {σ}`, and the relation
`a • (N σ) + b • (A (N σ)) = 0` coming from `N Z1 + A N Z2 = 0`.

Compiled standalone in the WSL Lean tree (2026-11-08);
`#print axioms coeff_relation` = [propext, Classical.choice, Quot.sound].
Not yet added to the `lake build MyProof` aggregation graph. -/
theorem coeff_relation
    (N : W →ₗ[Complex] X) (A : X →ₗ[Complex] X) (Z1 Z2 : U →ₗ[Complex] W)
    (σ : W) (hσ : σ ≠ 0)
    (hrel : N.comp Z1 + A.comp (N.comp Z2) = 0)
    (u : U)
    (hP : (Submodule.mkQ (Submodule.span Complex {σ})) (Z1 u) = 0)
    (hQ : (Submodule.mkQ (Submodule.span Complex {σ})) (Z2 u) = 0) :
    ∃ a b : Complex,
      Z1 u = a • σ ∧ Z2 u = b • σ ∧ a • (N σ) + b • (A (N σ)) = 0 := by
  have h1 : Z1 u ∈ Submodule.span Complex {σ} := by
    have hmem : Z1 u ∈ LinearMap.ker (Submodule.mkQ (Submodule.span Complex {σ})) := by
      rw [LinearMap.mem_ker]
      exact hP
    rwa [Submodule.ker_mkQ] at hmem
  have h2 : Z2 u ∈ Submodule.span Complex {σ} := by
    have hmem : Z2 u ∈ LinearMap.ker (Submodule.mkQ (Submodule.span Complex {σ})) := by
      rw [LinearMap.mem_ker]
      exact hQ
    rwa [Submodule.ker_mkQ] at hmem
  obtain ⟨a, ha, _⟩ := coeff_unique σ hσ h1
  obtain ⟨b, hb, _⟩ := coeff_unique σ hσ h2
  have hrel_u := LinearMap.congr_fun hrel u
  simp only [LinearMap.add_apply, LinearMap.comp_apply] at hrel_u
  rw [ha, hb] at hrel_u
  simp only [map_smul] at hrel_u
  exact ⟨a, b, ha, hb, hrel_u⟩
