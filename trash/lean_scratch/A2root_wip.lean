import Mathlib

/-!
# A2 命题 3 的代数核心：非平凡多项式在代数闭域上必有根

命题 3 的"⟹"方向依赖这个事实：$u\notin L$ 时 $p_u(\lambda)=\sum_j\lambda^jf_j(u)$ 是次数 $\ge1$ 的多项式，
在 $\mathbb C$ 上必有根，于是 $u$ 坏。
-/

variable {K : Type*} [Field K] [IsAlgClosed K]

/-- 代数闭域上，次数 $\ge1$ 的多项式有根。 -/
theorem exists_eval_eq_zero (p : Polynomial K) (hp : 1 ≤ p.natDegree) :
    ∃ x : K, p.eval x = 0 := by
  have hne : p ≠ 0 := by
    intro h0
    rw [h0] at hp
    simp at hp
  have hdeg : p.degree ≠ 0 := by
    rw [Polynomial.degree_eq_natDegree hne]
    simp only [ne_eq, WithBot.coe_eq_zero]
    omega
  exact IsAlgClosed.exists_root p hdeg
