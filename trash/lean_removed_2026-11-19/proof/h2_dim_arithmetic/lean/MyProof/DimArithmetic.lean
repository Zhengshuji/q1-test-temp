import Mathlib

/-!
# H.2：维数算术（Lean 化，2026-11-01）

纸面（`docs/02` H.2）：

$$r+t=w-q+v-2s,\qquad (r+t=w_m)\iff(q=t),\qquad (m=r+t)\iff(h=w)\ \text{（在 } q=t \text{ 下）}.$$

记号（全部是维数）：$w=n-p$、$q=\dim\mathcal L$、$v=\dim V$、$s=\dim S$、$d=w-q$、$r=d-s$、
$t=v-s$、$m=h-s$、$w_m=w-s$。

**写法说明**：主恒等式用 $\mathbb Z$ 陈述（$\mathbb Z$ 上减法不截断，故无隐藏情形）；
$\mathbb N$ 读法成立需要 $s+q\le w$、$s\le v$，这正是 `no_truncation` 一条。
它值得单独成文，因为在 2026-11-01 之前，项目的报告把铅笔的秩写成 $h-s$（$=m$，参数空间维数），
而不是 $r+t$（铅笔底空间维数），58 个实例全部踩中。
-/

/-- **无截断**：$s+q\le w$、$s\le v$ 时 $(w-q-s)+(v-s)+2s=w-q+v$。
（这条保证 $\mathbb N$ 上的减法与 $\mathbb Z$ 的减法一致。） -/
theorem no_truncation (q v w s : ℕ) (h1 : s + q ≤ w) (h2 : s ≤ v) :
    (w - q - s) + (v - s) + 2 * s = w - q + v := by omega

/-- **$r+t=w-q+v-2s$**（整数形式）。 -/
theorem r_add_t (q v w s : ℤ) :
    (w - q - s) + (v - s) = w - q + v - 2 * s := by ring

/-- **方阵条件**：$r+t=w_m\iff q=t$（$t=v-s$）。 -/
theorem square_iff (q v w s : ℤ) :
    (w - q - s) + (v - s) = w - s ↔ q = v - s := by
  constructor <;> intro h <;> linarith

/-- 方阵情形下：$m=r+t\iff h=w$。 -/
theorem m_iff_h (q v w h s : ℤ) (hq : q = v - s) :
    h - s = (w - q - s) + (v - s) ↔ h = w := by
  constructor <;> intro h <;> linarith
