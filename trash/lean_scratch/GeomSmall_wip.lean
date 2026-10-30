import Mathlib

/-!
# 望远镜恒等式的小 $t$ 情形（Lean）

$$\Big(\sum_{i<t}x^{t-1-i}y^i\Big)(x-y)=x^t-y^t\quad(xy=yx).$$

Mathlib 只有单元素版 `geom_sum_mul`，双元素版需归纳；这里先用 `noncomm_ring` 验证 $t=1,2,3$。
-/

variable {α : Type*} [Ring α]

/-- $t=1$：$(1)(x-y)=x-y$。 -/
theorem geom_one (x y : α) (h : Commute x y) : (1 : α) * (x - y) = x ^ 1 - y ^ 1 := by
  simp

/-- $t=2$：$(x+y)(x-y)=x^2-y^2$。 -/
theorem geom_two (x y : α) (h : Commute x y) : (x + y) * (x - y) = x ^ 2 - y ^ 2 := by
  have hxy : x * y = y * x := h.eq
  noncomm_ring

/-- $t=3$：$(x^2+xy+y^2)(x-y)=x^3-y^3$。 -/
theorem geom_three (x y : α) (h : Commute x y) :
    (x ^ 2 + x * y + y ^ 2) * (x - y) = x ^ 3 - y ^ 3 := by
  have hxy : x * y = y * x := h.eq
  noncomm_ring
