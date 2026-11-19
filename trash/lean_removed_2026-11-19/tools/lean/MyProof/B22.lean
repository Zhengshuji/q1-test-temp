import Mathlib

/-!
# B.22 的内核：等号障碍的两块基石

专家 2026-11-05 对等号情形 $h=q+r_1$ 的证明用到两件事，本文件机器验证其抽象形式：

1. `B22.det_blockIdentity` —— 块三角矩阵 $\\begin{pmatrix}A&-B\\\\0&1\\end{pmatrix}$ 的行列式等于 $\\det A$；
2. `B22.exists_root_of_pos_natDegree` —— $\\mathbb C$ 上正次数多项式有根（代数基本定理）。

差在哪里（写进 STATEMENT_MAP）：
* "$H_0=[\\mathcal L;B]$ 满行秩 $\\Rightarrow$ 乘积的秩 $=$ 方块的秩"，
* "$K=[K_1\\ K_2]$ 的存在性（由 $(5a)$ 的行空间包含）"，
* 以及"块因子化把 $Q_{\\mathcal L}$ 的秩化为方块 $P(\\lambda)$ 的秩"这三步，
  都是矩阵行空间层面的记账，由纸面证明 + 精确验证（`tools/verification/b22_equality_obstruction.py`）覆盖。
-/

open Polynomial Matrix

namespace B22

variable {q r : ℕ}

/-- **块三角的行列式**：$\\det\\begin{pmatrix}A&-B\\\\0&1\\end{pmatrix}=\\det A$。 -/
theorem det_blockIdentity (A : Matrix (Fin q) (Fin q) ℂ) (B : Matrix (Fin q) (Fin r) ℂ) :
    Matrix.det (Matrix.fromBlocks A (-B) (0 : Matrix (Fin r) (Fin q) ℂ)
      (1 : Matrix (Fin r) (Fin r) ℂ)) = Matrix.det A := by
  rw [Matrix.det_fromBlocks_zero₂₁, Matrix.det_one, mul_one]

/-- **正次数 $\\mathbb C$-多项式必有根**（代数基本定理）。 -/
theorem exists_root_of_pos_natDegree {p : ℂ[X]} (hp : 0 < p.natDegree) :
    ∃ z : ℂ, p.IsRoot z := by
  refine Complex.exists_root ?_
  rwa [← Polynomial.natDegree_pos_iff_degree_pos]

/-- **推论**：首一、正次数的多项式（如 $\\det(\\lambda I_q-K_1)$）有根。 -/
theorem exists_root_of_monic {p : ℂ[X]} (hp : 0 < p.natDegree) (_hmonic : p.Monic) :
    ∃ z : ℂ, p.IsRoot z :=
  exists_root_of_pos_natDegree hp

end B22
