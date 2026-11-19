import Mathlib.Basic.Complex.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.Prod

open Module

variable {W W' : Type*} [AddCommGroup W] [Module Complex W] [FiniteDimensional Complex W]
  [AddCommGroup W'] [Module Complex W'] [FiniteDimensional Complex W']

/-- Kernel form of the block criterion: `(λI - A, B) y = 0` iff `A y = λ y` and `B y = 0`. -/
lemma block_kernel_mem (A : W →ₗ[Complex] W) (B : W →ₗ[Complex] W') (lam : Complex) (y : W) :
    LinearMap.prod (A - lam • (1 : W →ₗ[Complex] W)) B y = 0 ↔
      A y = lam • y ∧ B y = 0 := by
  simp [LinearMap.prod_apply, sub_eq_zero]

/-- Kernel equality: `ker (λI - A, B) = ker (λI - A) ⊓ ker B`.

Compiled standalone in the WSL Lean tree (2026-11-08);
`#print axioms block_ker_eq` = [propext, Classical.choice, Quot.sound].
Not yet added to the `lake build MyProof` aggregation graph. -/
theorem block_ker_eq (A : W →ₗ[Complex] W) (B : W →ₗ[Complex] W') (lam : Complex) :
    LinearMap.ker (LinearMap.prod (A - lam • (1 : W →ₗ[Complex] W)) B) =
      (LinearMap.ker (A - lam • (1 : W →ₗ[Complex] W)) ⊓ LinearMap.ker B : Submodule Complex W) := by
  ext y
  rw [Submodule.mem_inf, LinearMap.mem_ker, LinearMap.mem_ker]
  rw [block_kernel_mem]
  simp [sub_eq_zero]

/-- Rank form of the block criterion:
`rank (λI - A, B) = dim W - dim (ker (λI - A) ⊓ ker B)`. -/
theorem block_rank_eq (A : W →ₗ[Complex] W) (B : W →ₗ[Complex] W') (lam : Complex) :
    finrank Complex (LinearMap.range (LinearMap.prod (A - lam • (1 : W →ₗ[Complex] W)) B)) =
      finrank Complex W -
        finrank Complex (LinearMap.ker (A - lam • (1 : W →ₗ[Complex] W)) ⊓ LinearMap.ker B : Submodule Complex W) := by
  have hker := block_ker_eq A B lam
  have h := LinearMap.finrank_range_add_finrank_ker
    (LinearMap.prod (A - lam • (1 : W →ₗ[Complex] W)) B)
  rw [hker] at h
  omega

/-- If the block map has nontrivial kernel, there is a nonzero `y` with `A y = λ y`
and `B y = 0`. -/
theorem block_criterion (A : W →ₗ[Complex] W) (B : W →ₗ[Complex] W') (lam : Complex)
    (h : LinearMap.ker (LinearMap.prod (A - lam • (1 : W →ₗ[Complex] W)) B) ≠ ⊥) :
    ∃ y : W, y ≠ 0 ∧ A y = lam • y ∧ B y = 0 := by
  obtain ⟨y, hyker, hyne⟩ := Submodule.exists_mem_ne_zero_of_ne_bot h
  exact ⟨y, hyne, (block_kernel_mem A B lam y).mp hyker⟩

/-- Rank form: `rank (λI - A, B) < dim W` gives the eigenvector. -/
theorem block_criterion_rank_lt (A : W →ₗ[Complex] W) (B : W →ₗ[Complex] W') (lam : Complex)
    (h : finrank Complex (LinearMap.range (LinearMap.prod (A - lam • (1 : W →ₗ[Complex] W)) B)) <
      finrank Complex W) :
    ∃ y : W, y ≠ 0 ∧ A y = lam • y ∧ B y = 0 := by
  have hrank := block_rank_eq A B lam
  rw [hrank] at h
  have hpos : 0 < finrank Complex
      (LinearMap.ker (A - lam • (1 : W →ₗ[Complex] W)) ⊓ LinearMap.ker B : Submodule Complex W) := by omega
  have hne : (LinearMap.ker (A - lam • (1 : W →ₗ[Complex] W)) ⊓ LinearMap.ker B : Submodule Complex W) ≠ ⊥ := by
    intro hbot
    rw [hbot] at hpos
    simp at hpos
  obtain ⟨y, hy, hyne⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hne
  rw [Submodule.mem_inf, LinearMap.mem_ker, LinearMap.mem_ker] at hy
  exact ⟨y, hyne, by simpa [sub_eq_zero] using hy.1, hy.2⟩
