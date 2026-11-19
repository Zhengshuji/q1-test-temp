import Mathlib

/-!
# Theorem C 的端同态核心（Lean 化）

项目里的 Theorem C：若 $Z\subseteq\mathcal V$、$AZ\subseteq Z$、$A\mathcal V\subseteq\mathcal V+Z$ 且 $t>0$，
则 $T_\lambda=\lambda\iota-\bar A$ 是 $\mathcal V/S$ 的**自同态**，代数闭域上必有特征值，故 $(S)$ 失败。

Lean 化的是它的代数核心：代数闭域上任意端同态 `B`，存在 `lam` 使 `lam • id - B` 不单射。
-/

variable {K U : Type*}

variable [Field K] [AddCommGroup U] [Module K U]

/-- Theorem C（端同态核心）：代数闭域上端同态必有 `lam` 使 `lam • id - B` 不单射。 -/
theorem theoremC_endomorphism [IsAlgClosed K] [FiniteDimensional K U] [Nontrivial U]
    (B : U →ₗ[K] U) :
    ∃ lam : K, ¬ Function.Injective ((lam • (LinearMap.id : U →ₗ[K] U)) - B) := by
  obtain ⟨mu, hmu⟩ := Module.End.exists_eigenvalue B
  obtain ⟨v, hv⟩ := hmu.exists_hasEigenvector
  refine ⟨mu, ?_⟩
  intro hinj
  have hzero : ((mu • (LinearMap.id : U →ₗ[K] U)) - B) v = 0 := by
    rw [LinearMap.sub_apply, LinearMap.smul_apply, LinearMap.id_apply, sub_eq_zero]
    exact (Module.End.mem_eigenspace_iff.mp hv.1).symm
  exact hv.2 (hinj (by rw [hzero, LinearMap.map_zero]))
