import Mathlib.Algebra.QuadraticDiscriminant
import Mathlib.FieldTheory.IsAlgClosed.Basic
import Mathlib.Basic.Complex.Basic

/-!
# Theorem B 的取根一步（抽象形式）

非平凡二次多项式在代数闭域上必有根：

  `a ≠ 0 → ∃ x, a * (x*x) + b * x + c = 0`

论文里的用法：临界档中约简铅笔是方阵 $\lambda X' - G'$、$X'$ 可逆，
故 $\det(\lambda X' - G')$ 是首项系数 $\det X' \ne 0$ 的二次多项式，于是在 $\mathbb C$ 上有根
（该 $\lambda$ 处铅笔降秩）。

矩阵层的"$\det(\lambda X-G)$ 确实是这样的二次多项式"（展开与次数记账）**未在此形式化**。
-/

/-- 代数闭域上每个元素都是完全平方。 -/
lemma exists_sq_eq_of_isAlgClosed {k : Type*} [Field k] [IsAlgClosed k] (d : k) :
    ∃ s, d = s * s := by
  obtain ⟨s, hs⟩ := IsAlgClosed.exists_pow_nat_eq d (n := 2) (by norm_num)
  exact ⟨s, by rw [← hs]; ring⟩

/-- **非平凡二次在代数闭域上必有根。** -/
theorem quadratic_has_root {k : Type*} [Field k] [NeZero (2 : k)] [IsAlgClosed k]
    (a b c : k) (ha : a ≠ 0) :
    ∃ x, a * (x * x) + b * x + c = 0 := by
  refine exists_quadratic_eq_zero ha ?_
  obtain ⟨s, hs⟩ := exists_sq_eq_of_isAlgClosed (discrim a b c)
  exact ⟨s, hs⟩
