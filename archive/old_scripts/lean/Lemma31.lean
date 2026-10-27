module

public import Mathlib

/-!
# 引理 3.1：商映射的特征值

设 $S\subseteq V$ 是子空间，$A'$ 保持 $S$（$A'(S)\subseteq S$），$N'$ 的值域落在 $S$ 里。
记 $\bar A'$ 是 $A'$ 在商 $V/S$ 上诱导的映射。

**命题**：若 $\xi\notin S$ 且 $(A'+N')\xi=\lambda\xi$，则 $\lambda$ 是 $\bar A'$ 的特征值
（以 $\pi(\xi)\ne0$ 为特征向量）。

项目中 $B=A'+(\ell_iR_0)_{i\le d}$，$N'=(\ell_iR_0)$ 的行都在 $S$ 中 ⟹ $\operatorname{im}N'\subseteq S$ ✓
$S=V$ 的情形（"$c\perp$ 特征向量"）由它约化到商空间。
-/

open Module

namespace QProof

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- **引理 3.1**（商形式）：$N'$ 的值域包含在 $S$ 中、$A'$ 保持 $S$，
则 $A'+N'$ 的任一本征向量 $\xi\notin S$ 给出商映射的本征向量。 -/
public theorem quotient_eigen_of_eigen
    (A' N' : V →ₗ[K] V) (S : Submodule K V)
    (hAS : ∀ x ∈ S, A' x ∈ S) (hN : ∀ x, N' x ∈ S)
    (ξ : V) (hmem : ξ ∉ S) (lam : K)
    (h : (A' + N') ξ = lam • ξ) :
    ∃ m : V ⧸ S, m ≠ 0 ∧
      Submodule.mapQ S S A' hAS m = lam • m := by
  refine ⟨(Submodule.Quotient.mk ξ : V ⧸ S), ?_, ?_⟩
  · simpa [Submodule.Quotient.mk_eq_zero] using hmem
  · have hq : (Submodule.Quotient.mk ((A' + N') ξ) : V ⧸ S) = Submodule.Quotient.mk (A' ξ) := by
      rw [Submodule.Quotient.eq]
      have hsub : (A' + N') ξ - A' ξ = N' ξ := by simp
      rw [hsub]
      exact hN ξ
    rw [Submodule.mapQ_apply, ← hq, h]
    simp

end QProof
