import Mathlib

/-!
# 望远镜恒等式的小 $t$ 情形（Lean，显式重写版）

$t=2,3$ 直接用 `mul_sub`/`sub_mul` 展开，用 $xy=yx$ 与 $xy^k=y^kx$ 归一，再 `abel`。
-/

variable {α : Type*} [Ring α]

/-- $t=2$：$(x+y)(x-y)=x^2-y^2$。 -/
theorem geom_two (x y : α) (h : Commute x y) : (x + y) * (x - y) = x ^ 2 - y ^ 2 := by
  rw [add_mul, mul_sub, mul_sub, pow_two, pow_two, h.eq]
  abel

/-- $t=3$：$(x^2+xy+y^2)(x-y)=x^3-y^3$。 -/
theorem geom_three (x y : α) (h : Commute x y) :
    (x ^ 2 + x * y + y ^ 2) * (x - y) = x ^ 3 - y ^ 3 := by
  have h1 : x * y = y * x := h.eq
  have h2 : x * (y * y) = (y * y) * x := (h.symm.pow_left 2).eq
  have h3 : x * (x * y) = (x * x) * y := by rw [h1, mul_assoc, mul_assoc]
  rw [add_mul, add_mul, mul_sub, mul_sub, mul_sub]
  rw [pow_two, pow_two, pow_two]
  rw [h1, h2, h3]
  have h4 : x * x * x = x ^ 3 := by ring
  rw [h4]
  rw [show x * x * y = x ^ 2 * y from by rw [pow_two]]
  rw [show y * y * x = x * y ^ 2 from by rw [pow_two]; exact h2.symm]
  rw [show y * y * y = y ^ 3 from by ring]
  rw [pow_two]
  abel
