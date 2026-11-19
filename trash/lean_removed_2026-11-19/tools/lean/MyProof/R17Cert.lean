import Mathlib

/-!
# R17 左逆证书（Lean 版）

两个例子的 $X(\lambda)T_\lambda=I_t$，其中 $X=\sum_j \lambda^j X_j$、$T=\sum_j\lambda^j T_j$。

例 1（$t=2$）：$T_0=\begin{pmatrix}0&0\\-1&0\\0&1\end{pmatrix}$、$T_1=\begin{pmatrix}-1&0\\0&-1\\0&0\end{pmatrix}$，
$X_0=\begin{pmatrix}0&-1&0\\0&0&1\end{pmatrix}$、$X_1=\begin{pmatrix}0&0&-1\\0&0&0\end{pmatrix}$。

例 2（$t=1$）：$T_0=\binom{0}{1}$、$T_1=\binom{-1}{0}$，$X=(0\ \ 1)$（常数）。
-/

open Matrix

/-- 例 1 的常数项。 -/
def T0 : Matrix (Fin 3) (Fin 2) ℚ := !![0, 0; -1, 0; 0, 1]

/-- 例 1 的 $\\lambda$ 项。 -/
def T1 : Matrix (Fin 3) (Fin 2) ℚ := !![(-1 : ℚ), 0; 0, -1; 0, 0]

/-- 例 1 左逆的常数项。 -/
def X0 : Matrix (Fin 2) (Fin 3) ℚ := !![0, -1, 0; 0, 0, 1]

/-- 例 1 左逆的 $\\lambda$ 项。 -/
def X1 : Matrix (Fin 2) (Fin 3) ℚ := !![0, 0, -1; 0, 0, 0]

/-- **例 1 证书**：对每个 $\\lambda\\in\\mathbb Q$，$(X_0+\\lambda X_1)(T_0+\\lambda T_1)=I$。 -/
theorem cert_t2 (lam : ℚ) : (X0 + lam • X1) * (T0 + lam • T1) = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.mul_apply, Matrix.add_apply, Matrix.smul_apply, Matrix.one_apply,
      T0, T1, X0, X1, Fin.sum_univ_three] <;>
    ring

/-- 例 2 的常数项。 -/
def U0 : Matrix (Fin 2) (Fin 1) ℚ := !![0; 1]

/-- 例 2 的 $\\lambda$ 项。 -/
def U1 : Matrix (Fin 2) (Fin 1) ℚ := !![(-1 : ℚ); 0]

/-- 例 2 的常数左逆。 -/
def Y0 : Matrix (Fin 1) (Fin 2) ℚ := !![0, 1]

/-- 例 2：左逆无 $\\lambda$ 项。 -/
def Y1 : Matrix (Fin 1) (Fin 2) ℚ := !![0, 0]

/-- **例 2 证书**：$(Y_0+\\lambda Y_1)(U_0+\\lambda U_1)=I$（$Y_1=0$，故其实是常数左逆）。 -/
theorem cert_t1 (lam : ℚ) : (Y0 + lam • Y1) * (U0 + lam • U1) = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.mul_apply, Matrix.add_apply, Matrix.smul_apply, Matrix.one_apply,
      U0, U1, Y0, Y1, Fin.sum_univ_two] <;>
    ring
