import Mathlib

/-!
# 命题 3 的代数核心（Lean）

设 $f_0,\dots,f_D$ 是 $V$ 上的线性泛函，$u\in V$，令
$$p_u(\lambda)=\sum_{j=0}^{D}\lambda^j f_j(u)\in K[\lambda].$$
命題 3 的证明依赖两件事：

1. **若 $f_j(u)=0$ 对一切 $j\ge1$**，则 $p_u$ 是常数 $f_0(u)$，故在 $K$ 上无根当且仅当 $f_0(u)\ne0$；
2. **若某个 $f_j(u)\ne0$（$j\ge1$）**，则 $p_u$ 非常数，由 `A2root` 在代数闭域上有根。

这里给出 (1) 与 (2) 的 Lean 版本。
-/

open Polynomial

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- $p_u(\lambda)=\sum_{j=0}^{D}\lambda^j f_j(u)$。 -/
noncomputable def polyOf (D : ℕ) (f : ℕ → V →ₗ[K] K) (u : V) : Polynomial K :=
  ∑ j in Finset.range (D + 1), Polynomial.C (f j u) * Polynomial.X ^ j

/-- 若 $f_j(u)=0$（$1\le j\le D$），则 $p_u$ 是常数 $f_0(u)$。 -/
theorem polyOf_of_vanishing (D : ℕ) (f : ℕ → V →ₗ[K] K) (u : V)
    (h : ∀ j, j ≤ D → j ≠ 0 → f j u = 0) :
    polyOf D f u = Polynomial.C (f 0 u) := by
  rw [polyOf, Finset.sum_range_succ']
  have hsum : (∑ i in Finset.range D, Polynomial.C (f (i + 1) u) * Polynomial.X ^ (i + 1)) = 0 := by
    apply Finset.sum_eq_zero
    intro i hi
    have hvan : f (i + 1) u = 0 := h (i + 1) (by omega) (by omega)
    simp [hvan]
  rw [hsum, add_zero]
  simp

/-- 若某个 $j\ge1$ 有 $f_j(u)\ne0$，则 $p_u$ 的次数 $\ge1$。 -/
theorem polyOf_natDegree_pos (D : ℕ) (f : ℕ → V →ₗ[K] K) (u : V)
    (h : ∃ j, j ≤ D ∧ j ≠ 0 ∧ f j u ≠ 0) : 1 ≤ (polyOf D f u).natDegree := by
  obtain ⟨j, hjD, hj0, hj⟩ := h
  have hmem : j ∈ Finset.range (D + 1) := Finset.mem_range.mpr (by omega)
  have hcoeff : (polyOf D f u).coeff j = f j u := by
    rw [polyOf, Polynomial.finset_sum_coeff]
    rw [Finset.sum_eq_single j]
    · simp
    · intro b _ hb
      rw [Polynomial.coeff_C_mul, Polynomial.coeff_X_pow]
      simp [hb]
    · intro hjnotin
      exact absurd hmem hjnotin
  have hjne : (polyOf D f u).coeff j ≠ 0 := by
    rw [hcoeff]
    exact hj
  have := Polynomial.le_natDegree_of_coeff_ne_zero hjne
  omega
