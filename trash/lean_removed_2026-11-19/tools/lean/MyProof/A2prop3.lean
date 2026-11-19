import Mathlib

/-!
# 命题 3 的代数核心（Lean）

$p_u(\lambda)=\sum_{j=0}^{D}\lambda^j f_j(u)$。
1. 若 $f_j(u)=0$（$1\le j\le D$），则 $p_u$ 是常数 $f_0(u)$；
2. 若某个 $f_j(u)\ne0$（$j\ge1$），则 $\deg p_u\ge1$（配合 `A2root` 得根）。
-/

open Polynomial

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- $p_u(\lambda)=\sum_{j=0}^{D}\lambda^j f_j(u)$。 -/
noncomputable def polyOf (D : ℕ) (f : ℕ → V →ₗ[K] K) (u : V) : Polynomial K :=
  ∑ j ∈ Finset.range (D + 1), Polynomial.C (f j u) * Polynomial.X ^ j

/-- 若 $f_j(u)=0$（$1\le j\le D$），则 $p_u$ 是常数 $f_0(u)$。 -/
theorem polyOf_of_vanishing (D : ℕ) (f : ℕ → V →ₗ[K] K) (u : V)
    (h : ∀ j, j ≤ D → j ≠ 0 → f j u = 0) :
    polyOf D f u = Polynomial.C (f 0 u) := by
  rw [polyOf, Finset.sum_range_succ']
  have hsum : (∑ i ∈ Finset.range D, Polynomial.C (f (i + 1) u) * Polynomial.X ^ (i + 1)) = 0 := by
    apply Finset.sum_eq_zero
    intro i hi
    have hi' : i < D := Finset.mem_range.mp hi
    have hvan : f (i + 1) u = 0 := h (i + 1) (by omega) (by omega)
    simp [hvan]
  rw [hsum]
  simp

/-- 若某个 $j\ge1$ 有 $f_j(u)\ne0$，则 $\deg p_u\ge1$。 -/
theorem polyOf_natDegree_pos (D : ℕ) (f : ℕ → V →ₗ[K] K) (u : V)
    (h : ∃ j, j ≤ D ∧ j ≠ 0 ∧ f j u ≠ 0) : 1 ≤ (polyOf D f u).natDegree := by
  obtain ⟨j, hjD, hj0, hj⟩ := h
  have hmem : j ∈ Finset.range (D + 1) := Finset.mem_range.mpr (by omega)
  have hcoeff : (polyOf D f u).coeff j = f j u := by
    rw [polyOf, Polynomial.finsetSum_coeff]
    rw [Finset.sum_eq_single j]
    · simp
    · intro b _ hb
      simp [Polynomial.coeff_C_mul, Polynomial.coeff_X_pow, Ne.symm hb]
    · intro hjnotin
      exact absurd hmem hjnotin
  have hjne : (polyOf D f u).coeff j ≠ 0 := by
    rw [hcoeff]
    exact hj
  have hle : j ≤ (polyOf D f u).natDegree := by
    by_contra hlt
    push_neg at hlt
    exact hjne (Polynomial.coeff_eq_zero_of_natDegree_lt hlt)
  omega
