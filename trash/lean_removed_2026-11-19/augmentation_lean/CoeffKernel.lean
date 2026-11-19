import Mathlib.Basic.Complex.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.Span.Basic

open Module

variable {W : Type*} [AddCommGroup W] [Module Complex W]

/-- A nonzero vector spans a line on which the coefficient is unique: if `x ∈ span {σ}`
and `σ ≠ 0`, there is a unique `a` with `x = a • σ`.

Compiled standalone in the WSL Lean tree (2026-11-08);
`#print axioms coeff_unique` = [propext, Classical.choice, Quot.sound].
Not yet added to the `lake build MyProof` aggregation graph.

This is the coefficient-uniqueness building block for the map
`ker [P;Q] → ker [v,Av]` of the hyperplane rank identity. -/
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
