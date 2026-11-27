module

public import Mathlib

/-!
# 论文核心引理的形式化（Krylov 归纳 + 维数挤压）

本文件形式化论文 §4 中两个**真正的线性代数引擎**。

## 1. `krylov_image_le`（A19 的归纳核心）

设
* `Phi : V →ₗ W`   —— 扮演 `Fᵀ`
* `S : V →ₗ V`     —— 扮演 `Λᵀ`
* `A : W →ₗ W`     —— 扮演 `A'ᵀ`
* `NN : Submodule K V` —— 扮演 `ker Mᵀ`
* `VV : Submodule K W` —— 扮演 `Ṽ = Σ_t (A'ᵀ)^t (row R)`

假设
* `hN : ∀ v ∈ NN, Phi v ∈ VV`                （基础：`Phi` 在 `NN` 上落在 `VV` 内）
* `hA : ∀ v ∈ VV, A v ∈ VV`                  （`VV` 是 `A`-不变的）
* `hcomm : ∀ v, Phi (S v) - A (Phi v) ∈ VV`  （**递推关系**）
* `KK` 是包含 `NN` 的 `S`-不变子空间，且是**最小**的

结论：`∀ v ∈ KK, Phi v ∈ VV`。

## 2. `le_trans_of_le_of_finrank_eq`（A20 的维数挤压）

`X ≤ Y`、`X ≤ Z`、`finrank X = finrank Y` ⟹ `Y ≤ Z`。
-/

open Module

namespace QProof

variable {K : Type*} [Field K]

/-! ## 1. Krylov 归纳 -/

section Krylov

variable {V : Type*} [AddCommGroup V] [Module K V]
variable {W : Type*} [AddCommGroup W] [Module K W]

/-- **核心引理（Krylov 归纳）**。

若递推 `Phi (S v) - A (Phi v) ∈ VV` 成立、`VV` 是 `A`-不变的、
且 `Phi` 在 `NN` 上落进 `VV`，则在包含 `NN` 的最小 `S`-不变子空间 `KK` 上
`Phi` 落进 `VV`。 -/
theorem krylov_image_le
    (Phi : V →ₗ[K] W) (S : V →ₗ[K] V) (A : W →ₗ[K] W)
    (NN : Submodule K V) (VV : Submodule K W)
    (hN : ∀ v ∈ NN, Phi v ∈ VV)
    (hA : ∀ v ∈ VV, A v ∈ VV)
    (hcomm : ∀ v : V, Phi (S v) - A (Phi v) ∈ VV)
    (KK : Submodule K V) (hNN : NN ≤ KK)
    (hS : ∀ v ∈ KK, S v ∈ KK)
    (hmin : ∀ KK' : Submodule K V, NN ≤ KK' → (∀ v ∈ KK', S v ∈ KK') → KK ≤ KK') :
    ∀ v ∈ KK, Phi v ∈ VV := by
  have hNN' : NN ≤ VV.comap Phi := by
    intro v hv
    exact hN v hv
  have hS' : ∀ v ∈ VV.comap Phi, S v ∈ VV.comap Phi := by
    intro v hv
    have h1 : A (Phi v) ∈ VV := hA _ hv
    have h2 : Phi (S v) - A (Phi v) ∈ VV := hcomm v
    have h3 : Phi (S v) ∈ VV := by
      have hadd := add_mem h1 h2
      simpa using hadd
    exact h3
  have hle : KK ≤ VV.comap Phi := hmin _ hNN' hS'
  intro v hv
  exact hle hv

/-- 推论：若 `NN` 在 `S` 下生成整个空间（即 `⊤` 是包含 `NN` 的最小 `S`-不变子空间），
则 `range Phi ≤ VV`。 -/
theorem range_le_of_krylov_eq_top
    (Phi : V →ₗ[K] W) (S : V →ₗ[K] V) (A : W →ₗ[K] W)
    (NN : Submodule K V) (VV : Submodule K W)
    (hN : ∀ v ∈ NN, Phi v ∈ VV)
    (hA : ∀ v ∈ VV, A v ∈ VV)
    (hcomm : ∀ v : V, Phi (S v) - A (Phi v) ∈ VV)
    (htop : ∀ KK' : Submodule K V, NN ≤ KK' → (∀ v ∈ KK', S v ∈ KK') →
      (⊤ : Submodule K V) ≤ KK') :
    ∀ v : V, Phi v ∈ VV := by
  intro v
  exact krylov_image_le Phi S A NN VV hN hA hcomm ⊤ le_top
    (fun w _ => Submodule.mem_top) htop v (Submodule.mem_top)

end Krylov

/-! ## 2. 维数挤压（A20） -/

section Squeeze

variable {E : Type*} [AddCommGroup E] [Module K E] [FiniteDimensional K E]

/-- **等维包含的传递性**：`X ≤ Y`、`X ≤ Z`、`dim X = dim Y` ⟹ `Y ≤ Z`。

这是 A20 第 4 步的形式化：
`im Fᵀ ≤ im Mᵀ`、`im Fᵀ ≤ VV`、`dim im Fᵀ = dim im Mᵀ` ⟹ `im Mᵀ ≤ VV`。 -/
theorem le_trans_of_le_of_finrank_eq
    {X Y Z : Submodule K E} (h1 : X ≤ Y) (h2 : X ≤ Z)
    (h3 : finrank K X = finrank K Y) : Y ≤ Z := by
  have hXY : X = Y := Submodule.eq_of_le_of_finrank_eq h1 h3
  exact hXY ▸ h2

/-- 逆否形式。 -/
theorem not_le_of_not_le_of_le_of_finrank_eq
    {X Y Z : Submodule K E} (h1 : X ≤ Y) (h3 : finrank K X = finrank K Y)
    (hYZ : ¬ Y ≤ Z) : ¬ X ≤ Z := by
  intro hXZ
  exact hYZ (le_trans_of_le_of_finrank_eq h1 hXZ h3)

/-- 元素形式：`a ∈ X`、`X ≤ Z` ⟹ `a ∈ Z`。 -/
theorem mem_of_mem_of_le {X Z : Submodule K E} {a : E} (ha : a ∈ X) (h : X ≤ Z) : a ∈ Z :=
  h ha

end Squeeze

end QProof
