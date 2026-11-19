module

public import Mathlib

/-!
# A20 关键步的形式化：等维包含 ⟹ 传递包含

`criterion_core`：本会话 §7.5.18（A20，判据必要性）第 5 步的核心。

$$X\le Y,\quad X\le Z,\quad \dim X=\dim Y\ \Longrightarrow\ Y\le Z$$

它是如下链条的形式化：

* (5a) ⟹ `range Fᵀ ≤ range Mᵀ`            （`h1`）
* (5b) ⟹ `range Fᵀ ≤ Ṽ`                   （`h2`）
* dim `range Fᵀ` = dim `range Mᵀ` = ρ      （`h3`）
* ⟹ `range Mᵀ ≤ Ṽ`                        （本引理）
* ⟹ `α₀ = Mᵀ e₁ ∈ range Mᵀ ⊆ Ṽ = V`      （判据必要性）
-/

open Module

namespace QProof

variable {K E : Type*} [Field K] [AddCommGroup E] [Module K E] [FiniteDimensional K E]

/-- 等维包含的传递性：`X ≤ Y`、`X ≤ Z` 且 `dim X = dim Y` ⟹ `Y ≤ Z`。 -/
theorem le_trans_of_le_of_finrank_eq
    {X Y Z : Submodule K E} (h1 : X ≤ Y) (h2 : X ≤ Z)
    (h3 : finrank K X = finrank K Y) : Y ≤ Z := by
  have hXY : X = Y := Submodule.eq_of_le_of_finrank_eq h1 h3
  exact hXY ▸ h2

/-- 逆否形式：若 `X ≤ Y`、`dim X = dim Y` 而 `Y ⊄ Z`，则 `X ⊄ Z`。 -/
theorem not_le_of_not_le_of_le_of_finrank_eq
    {X Y Z : Submodule K E} (h1 : X ≤ Y) (h3 : finrank K X = finrank K Y)
    (hYZ : ¬ Y ≤ Z) : ¬ X ≤ Z := by
  intro hXZ
  exact hYZ (le_trans_of_le_of_finrank_eq h1 hXZ h3)

/-- 判据必要性的最终一步（子空间版）：
若 `a ∈ Y`、`Y ≤ Z`，则 `a ∈ Z`。 -/
theorem mem_of_mem_of_le {Y Z : Submodule K E} {a : E} (ha : a ∈ Y) (h : Y ≤ Z) : a ∈ Z :=
  h ha

end QProof
