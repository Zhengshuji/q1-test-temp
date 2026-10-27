module

public import Mathlib

/-!
# 行向量 / 矩阵 / 列向量的结合律

本文件证明 [proof/S](../../proof/S_维数下界定理_2026-10-21.md) §1.5 用到的核心恒等式：

$$(vA')\cdot w = v\cdot(A'w)$$

它把"$A'w\perp\mathcal A$"与"$w\perp\mathcal A\mathcal A'$"联系起来，
是"非饱和 ⟹ (L-1) 失效"那一步的唯一代数内容。
-/

open Matrix
open scoped BigOperators

namespace QProof

variable {m n : Type*} [Fintype m] [Fintype n]
variable {K : Type*} [CommSemiring K]

/-- **核心恒等式**：`(v ᵥ* A) ⬝ᵥ w = v ⬝ᵥ (A *ᵥ w)`。 -/
public theorem dotProduct_vecMul_eq (v : m → K) (A : Matrix m n K) (w : n → K) :
    dotProduct (v ᵥ* A) w = dotProduct v (A *ᵥ w) := by
  simp only [dotProduct, vecMul, mulVec, Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl ?_
  intro i _
  refine Finset.sum_congr rfl ?_
  intro j _
  ring

/-- 正交形式的推论：`A'w ⊥ v` 等价于 `w ⊥ vA'`（对固定 `v`）。 -/
public theorem orthogonal_iff (v : m → K) (A : Matrix m n K) (w : n → K) :
    dotProduct v (A *ᵥ w) = 0 ↔ dotProduct (v ᵥ* A) w = 0 := by
  rw [dotProduct_vecMul_eq]

end QProof
