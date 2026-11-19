import Mathlib
import MyProof.Prelude

/-!
# B.13a 的纤维二分：线性代数内核（辅助引理，F1）

B.13a 的引理 2/3 讲的是入射簇 $\mathfrak I$ 的纤维。其**线性代数内核**只有两条：

1. **比例唯一性**：若 $w\ne0$ 且 $w=c\,z=d\,z$，则 $c=d$（两端之差 $(c-d)z=0$ 迫使 $z\ne0$ 且 $c=d$）；
   于是"$z$ 与 $w$ 成比例"在 $w\ne0$ 时至多一个比例系数 —— 这正是"$\mathcal B$ 之外纤维至多一点"。
2. **零向量退化**：$w=0$ 时对**任意** $z$ 都有 $0\wedge z=0$ —— 这正是"$\mathcal B$ 之上纤维是整个 $\mathbb P(K)$"。

这两条是 B.13a 纤维二分的全部代数内容；维数与闭性的部分见卷宗的分解表（需射影簇基础设施）。
-/

variable {K E : Type*} [Field K] [AddCommGroup E] [Module K E]

/-- **比例唯一性**：$w\ne0$ 时，"$w=c\,z$"的 $c$ 唯一。 -/
theorem scalar_unique_of_ne_zero {z w : E} (hw : w ≠ 0) {c d : K}
    (h1 : w = c • z) (h2 : w = d • z) : c = d := by
  have h : (c - d) • z = 0 := by
    rw [sub_smul, ← h1, ← h2, sub_self]
  rcases smul_eq_zero.mp h with hc | hz
  · exact sub_eq_zero.mp hc
  · -- z = 0 迫使 w = 0，与假设矛盾
    exact absurd (by rw [h1, hz, smul_zero]) hw

/-- **零向量的退化**：$w=0$ 时对任意 $z$ 都成比例（对应基轨迹 $\mathcal B$ 上的整条纤维）。 -/
theorem zero_vec_proportional (z : E) : (0 : E) = (0 : K) • z := by
  simp

/-- **非零向量的比例集至多一维**：$\{c : w = c\,z\}$ 在 $w\ne0$ 时至多一个元素。 -/
theorem proportional_set_subsingleton {z w : E} (hw : w ≠ 0) :
    {c : K | w = c • z}.Subsingleton := by
  intro c hc d hd
  exact scalar_unique_of_ne_zero hw hc hd
