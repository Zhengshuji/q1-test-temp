import Mathlib

/-!
# 分支 1 的第一个 Lean 结果：R17 见证的 $(A)$ 条件

**实例**（R17：$n=8$、$p=2$，见 `proof/base_family/README.md` §8）：
$C=[e_1;e_2]$、$L_0=e_3$，$A e_3=e_7,\ A e_4=e_8,\ A e_5=e_5,\ A e_6=e_6,\ A e_7=e_1,\ A e_8=e_2$。

**见证**（`a3_groundcheck_r17.py` 找到的联合可行点）：$S=\operatorname{span}(e_5,e_6)$、$q=3$，
$u=(-1,-1,-1)$ 在 $H/S$ 坐标下，即
$$Z=S\oplus U,\qquad U=\operatorname{span}(-e_4-e_7-e_8).$$

**$(A)$ 条件**：$\operatorname{rank}[Z\mid AZR]=d=3$，其中 $R$ 的列张成 $\ker(CAZ)$。
本例中 $CAZ$ 的核是 $\operatorname{span}(e_1,e_2)$，故 $R=\begin{pmatrix}1&0\\0&1\\0&0\end{pmatrix}$，
而 $AZR=A\cdot(Z_1,Z_2)=(Ae_5,Ae_6)=(e_5,e_6)$ 恰是 $Z$ 的前两列。

本文件把这条**具体矩阵恒等式**机器验证：$A\cdot Z\cdot R=Z\cdot S$（$S$ 为取前两列的系数矩阵）。
这给出 $(A)$ 条件的一个**精确见证**（$AZR\subseteq\operatorname{colspace}Z$）。
-/

/-- R17 的 $A$（$8\times8$，$\mathbb Q$ 系数）。 -/
def A : Matrix (Fin 8) (Fin 8) ℚ :=
  !![0, 0, 0, 0, 0, 0, 1, 0;
     0, 0, 0, 0, 0, 0, 0, 1;
     0, 0, 0, 0, 0, 0, 0, 0;
     0, 0, 0, 0, 0, 0, 0, 0;
     0, 0, 0, 0, 1, 0, 0, 0;
     0, 0, 0, 0, 0, 1, 0, 0;
     0, 0, 1, 0, 0, 0, 0, 0;
     0, 0, 0, 1, 0, 0, 0, 0]

/-- 见证 $Z=S\oplus U=\operatorname{span}(e_5,\ e_6,\ -e_4-e_7-e_8)$（$8\times3$，列基）。 -/
def Z : Matrix (Fin 8) (Fin 3) ℚ :=
  !![0, 0,  0;
     0, 0,  0;
     0, 0,  0;
     0, 0, -1;
     1, 0,  0;
     0, 1,  0;
     0, 0, -1;
     0, 0, -1]

/-- $R$：$\ker(CAZ)$ 的基（$3\times2$）。 -/
def R : Matrix (Fin 3) (Fin 2) ℚ :=
  !![1, 0;
     0, 1;
     0, 0]

/-- 取前两列的系数矩阵（$3\times2$）。 -/
def Sel : Matrix (Fin 3) (Fin 2) ℚ :=
  !![1, 0;
     0, 1;
     0, 0]

/-- **$(A)$ 条件的见证**：$AZR$ 落在 $Z$ 的列空间里（显式系数 = 取前两列）。 -/
theorem R17_A_witness : A * Z * R = Z * Sel := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [A, Z, R, Sel] <;> norm_num

/-- 推论：$Z$ 的三列线性无关（$3\times3$ 子式 $= -1\ne0$），
即 $\operatorname{rank}Z=3=d$。 -/
theorem R17_Z_rank : Z.submatrix (fun i : Fin 3 => ![3, 4, 5] i) (fun j => j) =
    !![0, 0, -1; 1, 0, 0; 0, 1, 0] := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [Z]

theorem R17_det_witness :
    (!![0, 0, -1; 1, 0, 0; 0, 1, 0] : Matrix (Fin 3) (Fin 3) ℚ).det = -1 := by
  simp [Matrix.det_fin_three]
