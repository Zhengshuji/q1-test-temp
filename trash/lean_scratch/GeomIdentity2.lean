import Mathlib

/-!
# 望远镜恒等式（Lean）：$\big(\sum_{i<t}x^{t-1-i}y^i\big)(x-y)=x^t-y^t$（$xy=yx$）

Mathlib 只有单元素版 `geom_sum_mul`；这里是双元素版，用归纳：
$f(t+1)=f(t)\cdot x+y^t$，再代入归纳假设并用 $y^tx=xy^t$ 消项。
-/

open Finset
open scoped BigOperators

variable {α : Type*} [Ring α]

/-- 望远镜恒等式（双元素、带 `Commute` 假设）。 -/
theorem geom_identity (n : ℕ) (x y : α) (h : Commute x y) :
    (∑ i ∈ range n, x ^ (n - 1 - i) * y ^ i) * (x - y) = x ^ n - y ^ n := by
  induction n with
  | zero => simp
  | succ m ih =>
    have hstep : (∑ i ∈ range (m + 1), x ^ (m + 1 - 1 - i) * y ^ i)
        = (∑ i ∈ range m, x ^ (m - 1 - i) * y ^ i) * x + y ^ m := by
      rw [sum_range_succ]
      congr 1
      · rw [← Finset.sum_mul]
        apply Finset.sum_congr rfl
        intro i hi
        have hi' : i < m := mem_range.mp hi
        have h1 : m + 1 - 1 - i = (m - 1 - i) + 1 := by omega
        rw [h1, pow_succ]
      · have h1 : m + 1 - 1 - m = 0 := by omega
        rw [h1, pow_zero, one_mul]
    rw [hstep, add_mul, ih, mul_sub, sub_mul]
    have hx : y ^ m * x = x * y ^ m := (h.symm.pow_left m).eq
    rw [pow_succ y m]
    abel
