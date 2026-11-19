module

public import Mathlib
public import MyProof.Closure

/-!
# 下界 $q\ge\dim V+1$ —— 核心引理的形式化

项目的记号：$V=\langle S\rangle_{A'}$（含 $S$ 的最小 $A'$-不变子空间），
$\mathcal A$ 是 admissible 的（$S\subseteq\mathcal A$ 且 $\mathcal AA'\subseteq\mathcal A+S$）。

本文件形式化**下界证明的核心**：

$$\mathcal A\ \text{admissible}\ \Longrightarrow\ V\subseteq\mathcal A\ \Longrightarrow\ \dim V\le\dim\mathcal A=\rho$$

（$\rho=\operatorname{rank}(\mathcal LN)=\dim\operatorname{row}(\mathcal LN)=\dim\mathcal A$，再接 $q\ge\rho+1$ 即得 $q\ge\dim V+1$。）

注意：这一步**不**需要 $(5b)$，也不需要任何构造——它是**无条件**的。
-/

open Module

namespace QProof

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- **admissibility ⟹ $V\subseteq\mathcal A$**：
若 $S\le\mathcal A$ 且 $\forall x\in\mathcal A,\ f x\in\mathcal A+S$，则 $f$ 保持 $\mathcal A$（因 $S\le\mathcal A$），
故 $\mathcal A$ 含 $S$ 的 $f$-闭包。 -/
public theorem closure_le_of_admissible (f : V →ₗ[K] V) (S A : Submodule K V)
    (hS : S ≤ A) (h : ∀ x ∈ A, f x ∈ A ⊔ S) : closure f S ≤ A := by
  apply closure_le_of_invariant f S A hS
  intro x hx
  have h1 : f x ∈ A ⊔ S := h x hx
  have h2 : A ⊔ S ≤ A := sup_le le_rfl hS
  exact h2 h1

/-- **下界的维数形式**：$\dim V\le\dim\mathcal A=\rho$ -/
public theorem finrank_closure_le_of_admissible
    {K V : Type*} [Field K] [AddCommGroup V] [Module K V]
    [FiniteDimensional K V]
    (f : V →ₗ[K] V) (S A : Submodule K V) (hS : S ≤ A)
    (h : ∀ x ∈ A, f x ∈ A ⊔ S) :
    Module.finrank K ↥(closure f S) ≤ Module.finrank K ↥A :=
  Submodule.finrank_mono (closure_le_of_admissible f S A hS h)

end QProof
