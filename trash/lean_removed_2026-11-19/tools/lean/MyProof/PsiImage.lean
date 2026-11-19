import Mathlib

/-!
# B.18e 第 3 条的内核：$P_w$ 的次数与根的存在

类 I（$p=r=1$）在标准（伴矩阵）坐标下，对 $w\in\ker c$（$w_2\ne0$）定义递归
$$x_3=-w_2,\qquad x_{k+1}=\lambda x_k-w_k,$$
并令 $P_w(\lambda)=\lambda x_n(\lambda)+\sum_{k\ge3}a_{k-1}x_k(\lambda)-w_n$。
本文件机器验证三件事：

1. `recX_natDegree_and_ne`：递归多项式的次数恰为 $k$（即 $x_k$ 的次数为 $k-3$），且非零；
2. `natDegree_X_mul_add_of_lt`：给次数最高的项 $X\cdot x_n$ 加上低次项不改变次数；
3. `exists_root_of_natDegree_eq_two`：$\mathbb C$ 上次数为 $n-2$（$n\ge3$）的多项式必有根。

合起来：$w_2\ne0\Rightarrow\deg P_w=n-2\ge1\Rightarrow P_w$ 有根 $\Rightarrow w\in\operatorname{im}\psi$。
（"$P_w$ 的显式组装"仍由纸面 + 精确验证覆盖，见 docs/02 B.18d/B.18e。）
-/

open Polynomial

namespace PsiImage

/-- 递归序列：`recX c w k` 是 $x_{k+3}$，即 $x_3=-c$、$x_{k+4}=X\cdot x_{k+3}-w_k$。 -/
noncomputable def recX (c : ℂ) (w : ℕ → ℂ) : ℕ → ℂ[X]
  | 0 => C (-c)
  | k + 1 => X * recX c w k - C (w k)

/-- **次数与不消失性**：$c\ne0$ 时 `recX c w k` 非零且次数为 $k$（对应 $x_{k+3}$ 次数 $k$）。 -/
theorem recX_natDegree_and_ne (c : ℂ) (hc : c ≠ 0) (w : ℕ → ℂ) :
    ∀ k, recX c w k ≠ 0 ∧ (recX c w k).natDegree = k := by
  intro k
  induction k with
  | zero =>
    constructor
    · simp only [recX]
      exact fun h => hc (neg_eq_zero.mp (C_eq_zero.mp h))
    · simp [recX]
  | succ k ih =>
    obtain ⟨hne, hdeg⟩ := ih
    have hXdeg : (X * recX c w k).natDegree = k + 1 := by
      rw [natDegree_X_mul hne, hdeg]
    have hlt : (C (w k) : ℂ[X]).natDegree < (X * recX c w k).natDegree := by
      rw [natDegree_C, hXdeg]
      omega
    have hdef : recX c w (k + 1) = X * recX c w k - C (w k) := rfl
    constructor
    · rw [hdef]
      intro hzero
      have hz : (X * recX c w k - C (w k)).natDegree = 0 := by
        rw [hzero]
        simp only [natDegree_zero]
      rw [natDegree_sub_eq_left_of_natDegree_lt hlt] at hz
      omega
    · rw [hdef]
      rw [natDegree_sub_eq_left_of_natDegree_lt hlt, hXdeg]

/-- **低次项不改变最高次数**：若 $r$ 的次数严格小于 $Xq$ 的次数，则 $Xq+r$ 的次数等于 $Xq$ 的次数。 -/
theorem natDegree_X_mul_add_of_lt {q r : ℂ[X]} (hq : q ≠ 0)
    (hr : r.natDegree < q.natDegree + 1) : (X * q + r).natDegree = q.natDegree + 1 := by
  have hXdeg : (X * q).natDegree = q.natDegree + 1 := natDegree_X_mul hq
  rw [natDegree_add_eq_left_of_natDegree_lt (by rw [hXdeg]; exact hr), hXdeg]

/-- **$\mathbb C$ 上正次数多项式必有根**：次数恰为 $n-2$（$n\ge3$）⟹ 有根。 -/
theorem exists_root_of_natDegree_eq_two (n : ℕ) (hn : 3 ≤ n) (p : ℂ[X])
    (h : p.natDegree = n - 2) : ∃ z, p.IsRoot z := by
  apply Complex.exists_root
  rw [← natDegree_pos_iff_degree_pos, h]
  omega

end PsiImage
