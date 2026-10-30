import Mathlib

/-!
# 左逆证书的**多项式恒等式**（Lean）

左逆次数界的核心恒等式（对任意 $k$）：
$$B^k = \lambda^k - (\lambda - B)\Big(\sum_{i<k}\lambda^{k-1-i}B^i\Big),$$
即 $\big(\sum_{i<k}\lambda^{k-1-i}B^i\big)(\lambda - B)=\lambda^k-B^k$（望远镜求和）。

这里在矩阵环 $M_t(K[\lambda])$ 中验证它（$\lambda\cdot I$ 是中心元，故可用 `geom_sum_mul`）。
-/

variable {K : Type*} [Field K]

open Finset
open scoped BigOperators

/-- 望远镜恒等式：$\big(\sum_{i<t}\lambda^{t-1-i}B^i\big)(\lambda I - B)=(\lambda I)^t-B^t$。 -/
theorem geom_identity (t : ℕ) {α : Type*} [Ring α] (x y : α) (hxy : Commute x y) :
    (∑ i ∈ Finset.range t, x ^ (t - 1 - i) * y ^ i) * (x - y) = x ^ t - y ^ t :=
  hxy.geom_sum_mul
