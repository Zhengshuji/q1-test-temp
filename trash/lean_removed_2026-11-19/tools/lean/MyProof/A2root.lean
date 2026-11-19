import Mathlib

/-!
# A2 命题 3 的代数核心：代数闭域上次数 >=1 的多项式有根
-/

variable {K : Type*} [Field K] [IsAlgClosed K]

theorem exists_eval_eq_zero (p : Polynomial K) (hp : 1 ≤ p.natDegree) :
    ∃ x : K, p.eval x = 0 := by
  have hne : p ≠ 0 := by
    intro h0
    rw [h0] at hp
    simp at hp
  have hdeg : p.degree ≠ 0 := by
    rw [Polynomial.degree_eq_natDegree hne]
    exact_mod_cast (by omega : p.natDegree ≠ 0)
  exact IsAlgClosed.exists_root p hdeg
