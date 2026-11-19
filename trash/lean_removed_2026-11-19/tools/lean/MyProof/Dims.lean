import Mathlib

/-!
# 维数与结构记账的 Lean 内核（B.11c、B.18c）

1. `Dims.b11c_modular` —— 模格恒等式：$C_0\le S\Rightarrow C_0\sqcup(R\sqcap S)=(C_0\sqcup R)\sqcap S$
   （B.11c 证明中"$\mathcal Z^\perp\cap S=C\oplus(R\cap S)$"这一步）；
2. `Dims.b11c_add` —— 若 $C_0\sqcap(R\sqcap S)=\bot$，则 $\dim(C_0\sqcup(R\sqcap S))=\dim C_0+\dim(R\sqcap S)$
   （B.11c 的维数相加）；
3. `Dims.b18c_annihilate` —— B.18c 第 1 条：$Cx=0$、$C(Ax)=0$ ⟹ $C((cI-A)x)=0$（坏像落在 $\ker C$ 内）。

差异：这里是子空间/线性映射层面的抽象内核；$p,q,s_0,h$ 的具体记号与
"$\mathcal Z^\perp=\operatorname{row}C\sqcup R$" 等实例化由纸面 + 精确验证覆盖。
-/

open Module

variable {Φ X : Type*}
variable [Field Φ]
variable [AddCommGroup X] [Module Φ X]

namespace Dims

/-- **B.11c 的模格一步**：$C_0\le S$ 时 $C_0\sqcup(R\sqcap S)=(C_0\sqcup R)\sqcap S$。 -/
theorem b11c_modular {C₀ R S : Submodule Φ X} (h : C₀ ≤ S) :
    C₀ ⊔ (R ⊓ S) = (C₀ ⊔ R) ⊓ S :=
  (sup_inf_assoc_of_le R h).symm

/-- **B.11c 的维数相加**：若 $C_0\sqcap(R\sqcap S)=\bot$ 则维数相加。 -/
theorem b11c_add [FiniteDimensional Φ X] {C₀ R S : Submodule Φ X}
    (hdisj : C₀ ⊓ (R ⊓ S) = ⊥) :
    finrank Φ ↥(C₀ ⊔ (R ⊓ S)) = finrank Φ ↥C₀ + finrank Φ ↥(R ⊓ S) := by
  have h : finrank Φ ↥(C₀ ⊔ (R ⊓ S)) + finrank Φ ↥(C₀ ⊓ (R ⊓ S))
      = finrank Φ ↥C₀ + finrank Φ ↥(R ⊓ S) :=
    Submodule.finrank_sup_add_finrank_inf_eq C₀ (R ⊓ S)
  rw [hdisj] at h
  simp only [finrank_bot, add_zero] at h
  exact h

/-- **B.18c 第 1 条**：$x\in\ker C\cap\ker(CA)$ 时 $(cI-A)x\in\ker C$。 -/
theorem b18c_annihilate (C : X →ₗ[Φ] Φ) (A : X →ₗ[Φ] X) (x : X)
    (h1 : C x = 0) (h2 : C (A x) = 0) (c : Φ) :
    C ((c • (LinearMap.id : X →ₗ[Φ] X) - A) x) = 0 := by
  simp only [LinearMap.sub_apply, LinearMap.smul_apply, LinearMap.id_apply, map_sub, map_smul,
    h1, h2, smul_zero, sub_zero]

end Dims
