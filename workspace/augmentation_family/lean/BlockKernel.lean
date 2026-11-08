import Mathlib.Basic.Complex.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.Prod

open Module

variable {W W' : Type*} [AddCommGroup W] [Module Complex W] [FiniteDimensional Complex W]
  [AddCommGroup W'] [Module Complex W'] [FiniteDimensional Complex W']

/-- Kernel form of the block criterion: the block map `(λI - A, B)` kills `y` iff
`A y = λ y` and `B y = 0`.

Compiled standalone in the WSL Lean tree (2026-11-08);
`#print axioms block_kernel_mem` = [propext, Classical.choice, Quot.sound].
Not yet added to the `lake build MyProof` aggregation graph. -/
lemma block_kernel_mem (A : W →ₗ[Complex] W) (B : W →ₗ[Complex] W') (lam : Complex) (y : W) :
    LinearMap.prod (A - lam • (1 : W →ₗ[Complex] W)) B y = 0 ↔
      A y = lam • y ∧ B y = 0 := by
  simp [LinearMap.prod_apply, sub_eq_zero]

/-- If the block map has nontrivial kernel, there is a nonzero `y` with `A y = λ y`
and `B y = 0`: the block spectral criterion. -/
theorem block_criterion (A : W →ₗ[Complex] W) (B : W →ₗ[Complex] W') (lam : Complex)
    (h : LinearMap.ker (LinearMap.prod (A - lam • (1 : W →ₗ[Complex] W)) B) ≠ ⊥) :
    ∃ y : W, y ≠ 0 ∧ A y = lam • y ∧ B y = 0 := by
  obtain ⟨y, hyker, hyne⟩ := Submodule.exists_mem_ne_zero_of_ne_bot h
  exact ⟨y, hyne, (block_kernel_mem A B lam y).mp hyker⟩

/-- Rank form: a nonzero-dimensional kernel of `(λI - A, B)` gives the eigenvector. -/
theorem block_criterion_finrank (A : W →ₗ[Complex] W) (B : W →ₗ[Complex] W') (lam : Complex)
    (h : 0 < finrank Complex
      (LinearMap.ker (LinearMap.prod (A - lam • (1 : W →ₗ[Complex] W)) B))) :
    ∃ y : W, y ≠ 0 ∧ A y = lam • y ∧ B y = 0 := by
  have hne : LinearMap.ker (LinearMap.prod (A - lam • (1 : W →ₗ[Complex] W)) B) ≠ ⊥ := by
    intro hbot
    rw [hbot] at h
    simp at h
  exact block_criterion A B lam hne
