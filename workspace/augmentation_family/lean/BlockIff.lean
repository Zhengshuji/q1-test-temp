import Mathlib.Basic.Complex.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.Prod

open Module

variable {W W' : Type*} [AddCommGroup W] [Module Complex W] [FiniteDimensional Complex W]
  [AddCommGroup W'] [Module Complex W']

lemma block_kernel_mem (A : W →ₗ[Complex] W) (B : W →ₗ[Complex] W') (lam : Complex) (y : W) :
    LinearMap.prod (lam • (1 : W →ₗ[Complex] W) - A) (-B) y = 0 ↔
      A y = lam • y ∧ B y = 0 := by
  constructor
  · intro h
    have h1 : lam • y - A y = 0 := by
      have := congrArg Prod.fst h
      simpa [LinearMap.prod_apply] using this
    have h2 : -B y = 0 := by
      have := congrArg Prod.snd h
      simpa [LinearMap.prod_apply] using this
    exact ⟨(sub_eq_zero.mp h1).symm, by simpa using h2⟩
  · rintro ⟨h1, h2⟩
    apply Prod.ext
    · show lam • y - A y = 0
      exact sub_eq_zero.mpr h1.symm
    · show -B y = 0
      simpa using h2

theorem block_ker_eq (A : W →ₗ[Complex] W) (B : W →ₗ[Complex] W') (lam : Complex) :
    LinearMap.ker (LinearMap.prod (lam • (1 : W →ₗ[Complex] W) - A) (-B)) =
      (LinearMap.ker (lam • (1 : W →ₗ[Complex] W) - A) ⊓ LinearMap.ker B : Submodule Complex W) := by
  ext y
  rw [Submodule.mem_inf, LinearMap.mem_ker, LinearMap.mem_ker]
  rw [block_kernel_mem]
  constructor
  · rintro ⟨h1, h2⟩
    refine ⟨?_, h2⟩
    simpa [LinearMap.sub_apply, LinearMap.smul_apply] using (sub_eq_zero.mpr h1.symm)
  · rintro ⟨h1, h2⟩
    refine ⟨?_, h2⟩
    have h1' : lam • y - A y = 0 := by
      simpa [LinearMap.sub_apply, LinearMap.smul_apply] using h1
    exact (sub_eq_zero.mp h1').symm

theorem block_rank_eq (A : W →ₗ[Complex] W) (B : W →ₗ[Complex] W') (lam : Complex) :
    finrank Complex (LinearMap.range (LinearMap.prod (lam • (1 : W →ₗ[Complex] W) - A) (-B))) =
      finrank Complex W -
        finrank Complex (LinearMap.ker (lam • (1 : W →ₗ[Complex] W) - A) ⊓ LinearMap.ker B : Submodule Complex W) := by
  have hker := block_ker_eq A B lam
  have h := LinearMap.finrank_range_add_finrank_ker
    (LinearMap.prod (lam • (1 : W →ₗ[Complex] W) - A) (-B))
  rw [hker] at h
  omega

/-- Block criterion (rank form): `rank (λI - A, -B) < dim W ↔ ∃ y ≠ 0, A y = λ y ∧ B y = 0`.

Compiled standalone in the WSL Lean tree (2026-11-08);
`#print axioms block_criterion_iff` = [propext, Classical.choice, Quot.sound].
Not yet added to the `lake build MyProof` aggregation graph. -/
theorem block_criterion_iff (A : W →ₗ[Complex] W) (B : W →ₗ[Complex] W') (lam : Complex) :
    finrank Complex (LinearMap.range (LinearMap.prod (lam • (1 : W →ₗ[Complex] W) - A) (-B))) <
      finrank Complex W ↔
      ∃ y : W, y ≠ 0 ∧ A y = lam • y ∧ B y = 0 := by
  rw [block_rank_eq A B lam]
  have hle : finrank Complex
      (LinearMap.ker (lam • (1 : W →ₗ[Complex] W) - A) ⊓ LinearMap.ker B : Submodule Complex W) ≤
        finrank Complex W := by
    calc finrank Complex (LinearMap.ker (lam • (1 : W →ₗ[Complex] W) - A) ⊓ LinearMap.ker B : Submodule Complex W)
        ≤ finrank Complex (LinearMap.ker (lam • (1 : W →ₗ[Complex] W) - A)) :=
          Submodule.finrank_mono inf_le_left
      _ ≤ finrank Complex W := by
          simpa using (Submodule.finrank_mono
            (le_top : LinearMap.ker (lam • (1 : W →ₗ[Complex] W) - A) ≤ ⊤))
  constructor
  · intro h
    have hdpos : 0 < finrank Complex
        (LinearMap.ker (lam • (1 : W →ₗ[Complex] W) - A) ⊓ LinearMap.ker B : Submodule Complex W) := by
      omega
    have hne : (LinearMap.ker (lam • (1 : W →ₗ[Complex] W) - A) ⊓ LinearMap.ker B : Submodule Complex W) ≠ ⊥ := by
      intro hbot
      rw [hbot] at hdpos
      simp at hdpos
    obtain ⟨y, hy, hyne⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hne
    have hprod : LinearMap.prod (lam • (1 : W →ₗ[Complex] W) - A) (-B) y = 0 := by
      have hy' : y ∈ LinearMap.ker (LinearMap.prod (lam • (1 : W →ₗ[Complex] W) - A) (-B)) := by
        rw [block_ker_eq A B lam]
        exact hy
      simpa using hy'
    obtain ⟨hAy, hBy⟩ := (block_kernel_mem A B lam y).mp hprod
    exact ⟨y, hyne, hAy, hBy⟩
  · rintro ⟨y, hyne, hAy, hBy⟩
    have hprod : LinearMap.prod (lam • (1 : W →ₗ[Complex] W) - A) (-B) y = 0 :=
      (block_kernel_mem A B lam y).mpr ⟨hAy, hBy⟩
    have hmem : y ∈ (LinearMap.ker (lam • (1 : W →ₗ[Complex] W) - A) ⊓ LinearMap.ker B : Submodule Complex W) := by
      rw [← block_ker_eq A B lam]
      exact hprod
    have hne : (LinearMap.ker (lam • (1 : W →ₗ[Complex] W) - A) ⊓ LinearMap.ker B : Submodule Complex W) ≠ ⊥ := by
      intro hbot
      rw [hbot] at hmem
      exact hyne (by simpa using hmem)
    have hdpos : 0 < finrank Complex
        (LinearMap.ker (lam • (1 : W →ₗ[Complex] W) - A) ⊓ LinearMap.ker B : Submodule Complex W) := by
      rcases Nat.eq_zero_or_pos (finrank Complex
          (LinearMap.ker (lam • (1 : W →ₗ[Complex] W) - A) ⊓ LinearMap.ker B : Submodule Complex W)) with h0 | hpos
      · haveI : Subsingleton (LinearMap.ker (lam • (1 : W →ₗ[Complex] W) - A) ⊓ LinearMap.ker B : Submodule Complex W) :=
          Module.finrank_zero_iff.mp h0
        exact absurd Submodule.eq_bot_of_subsingleton hne
      · exact hpos
    omega
