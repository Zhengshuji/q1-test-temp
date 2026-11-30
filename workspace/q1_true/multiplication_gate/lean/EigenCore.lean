import Mathlib

/-!
# 838 的代数核心：复域上的特征向量与奇异铅笔

两条必要条件（m >= t+1、eta_B >= 1）都归结为同一件事：
复向量空间上的线性自映射必有特征值，故某个 l 使 lI - T 不可逆。

本文件只证这个核心，不涉及 q1 的矩阵/秩约定。
-/

namespace Q1Eigen

open Module

variable {V : Type*} [AddCommGroup V] [Module ℂ V]
  [FiniteDimensional ℂ V] [Nontrivial V]

/-- 复域上有限维非零空间的每个线性自映射都有特征向量。 -/
theorem exists_eigenvector (T : V →ₗ[ℂ] V) :
    ∃ (l : ℂ) (v : V), v ≠ 0 ∧ T v = l • v := by
  obtain ⟨l, hl⟩ := Module.End.exists_eigenvalue T
  obtain ⟨v, hv⟩ := hl.exists_hasEigenvector
  exact ⟨l, v, hv.2, (Module.End.mem_eigenspace_iff).1 hv.1⟩

/-- 存在 l 使 lI - T 有非零核（即铅笔奇异）。 -/
theorem exists_singular_pencil (T : V →ₗ[ℂ] V) :
    ∃ (l : ℂ) (v : V), v ≠ 0 ∧ (l • (1 : V →ₗ[ℂ] V) - T) v = 0 := by
  obtain ⟨l, v, hv, hTv⟩ := exists_eigenvector T
  refine ⟨l, v, hv, ?_⟩
  change l • v - T v = 0
  rw [hTv, sub_self]

/-- 等价说法：存在 l 使 lI - T 不是单射。 -/
theorem exists_not_injective_pencil (T : V →ₗ[ℂ] V) :
    ∃ l : ℂ, ¬ Function.Injective (l • (1 : V →ₗ[ℂ] V) - T) := by
  obtain ⟨l, v, hv, hzero⟩ := exists_singular_pencil T
  refine ⟨l, ?_⟩
  intro hinj
  have h0 : (l • (1 : V →ₗ[ℂ] V) - T) 0 = 0 := by simp
  have : v = 0 := hinj (by rw [hzero, h0])
  exact hv this

end Q1Eigen

#print axioms Q1Eigen.exists_eigenvector
#print axioms Q1Eigen.exists_singular_pencil
#print axioms Q1Eigen.exists_not_injective_pencil
