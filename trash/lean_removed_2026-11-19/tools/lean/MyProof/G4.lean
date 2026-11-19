import Mathlib

/-!
# 反例 G4（实点）的代数核心

$Q|_L=\tfrac14(x^2+y^2+z^2)$（见 `c280` 的精确计算）。本文件形式化它的两个关键性质：

1. **实**：$x^2+y^2+z^2=0$ 在 $\mathbb R$ 上只有零解 ⟹ $X(\mathbb R)=\varnothing$（射影意义下）；
2. **复**：存在**非零**的 $(x,y,z)\in\mathbb C^3$ 使 $x^2+y^2+z^2=0$ ⟹ $X(\mathbb C)\ne\varnothing$。

于是"复非空"**不能**推出"实可行"——G4。
-/

/-- 实情形：平方和为零 ⟹ 全为零。 -/
theorem g4_real_zero (x y z : ℝ) (h : x ^ 2 + y ^ 2 + z ^ 2 = 0) :
    x = 0 ∧ y = 0 ∧ z = 0 := by
  have hx : x ^ 2 = 0 := by nlinarith [sq_nonneg y, sq_nonneg z]
  have hy : y ^ 2 = 0 := by nlinarith [sq_nonneg x, sq_nonneg z]
  have hz : z ^ 2 = 0 := by nlinarith [sq_nonneg x, sq_nonneg y]
  exact ⟨sq_eq_zero_iff.mp hx, sq_eq_zero_iff.mp hy, sq_eq_zero_iff.mp hz⟩

/-- 复情形：$\mathrm{i}^2+1^2+0^2=0$，且 $(\mathrm{i},1,0)\ne(0,0,0)$。 -/
theorem g4_complex_nonzero_witness :
    Complex.I ^ 2 + (1 : ℂ) ^ 2 + (0 : ℂ) ^ 2 = 0 := by
  simp [Complex.I_mul_I]

/-- G4 的合并陈述：实零点集是单点，复零点集非平凡。 -/
theorem g4_counterexample :
    (∀ x y z : ℝ, x ^ 2 + y ^ 2 + z ^ 2 = 0 → x = 0 ∧ y = 0 ∧ z = 0) ∧
    (∃ x y z : ℂ, x ^ 2 + y ^ 2 + z ^ 2 = 0 ∧ x ≠ 0) := by
  refine ⟨g4_real_zero, ⟨Complex.I, 1, 0, ?_, ?_⟩⟩
  · exact g4_complex_nonzero_witness
  · exact Complex.I_ne_zero
