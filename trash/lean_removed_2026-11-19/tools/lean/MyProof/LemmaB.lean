/-
# Lemma B 的 Lean 内核：直和下秩可加

背景：B.15 里"块对角增广的 $(5a)$、$(5b)$ 逐块成立即整体成立"依赖一条初等事实：
**直和映射的秩 = 秩之和**。本文件把它作为抽象线性代数命题证出。

（矩阵层面的 `fromBlocks` 版本需要额外的矩阵↔线性映射桥；Mathlib 里没有现成的
`Matrix.rank_fromBlocks`，故此处只证线性映射层面的核——差异写进 STATEMENT_MAP。）
-/

import Mathlib

namespace LemmaB

open Module

variable {K : Type*} [Field K]
  {E₁ E₂ F₁ F₂ : Type*}
  [AddCommGroup E₁] [Module K E₁] [AddCommGroup E₂] [Module K E₂]
  [AddCommGroup F₁] [Module K F₁] [AddCommGroup F₂] [Module K F₂]

/-- **直和下秩可加**：$(f \oplus g)$ 的像的维数 $=$ 两者之积维数之和。 -/
theorem finrank_range_prodMap
    [FiniteDimensional K E₁] [FiniteDimensional K E₂]
    [FiniteDimensional K F₁] [FiniteDimensional K F₂]
    (f : E₁ →ₗ[K] F₁) (g : E₂ →ₗ[K] F₂) :
    finrank K ↥(LinearMap.range (f.prodMap g)) =
      finrank K ↥(LinearMap.range f) + finrank K ↥(LinearMap.range g) := by
  -- 像是两个像的乘积
  have hrange : LinearMap.range (f.prodMap g)
      = (LinearMap.range f).prod (LinearMap.range g) := LinearMap.range_prodMap f g
  rw [hrange]
  -- 乘积子空间与乘积空间的维数：先线性同构，再用 `Module.finrank_prod`
  calc finrank K ↥((LinearMap.range f).prod (LinearMap.range g))
      = finrank K (↥(LinearMap.range f) × ↥(LinearMap.range g)) :=
        LinearEquiv.finrank_eq (Submodule.prodEquiv (LinearMap.range f) (LinearMap.range g))
    _ = finrank K ↥(LinearMap.range f) + finrank K ↥(LinearMap.range g) :=
        Module.finrank_prod

/-- 推论：直和映射的秩（= 像的维数）不会超过两边的和，等号在有限维时成立。 -/
theorem finrank_range_prodMap_le
    [FiniteDimensional K E₁] [FiniteDimensional K E₂]
    [FiniteDimensional K F₁] [FiniteDimensional K F₂]
    (f : E₁ →ₗ[K] F₁) (g : E₂ →ₗ[K] F₂) :
    finrank K ↥(LinearMap.range (f.prodMap g)) ≤
      finrank K ↥(LinearMap.range f) + finrank K ↥(LinearMap.range g) :=
  le_of_eq (finrank_range_prodMap f g)

end LemmaB
