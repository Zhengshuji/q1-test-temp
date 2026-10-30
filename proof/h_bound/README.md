# 方阵情形：$h=n-p$ 时 $(S)$ 必失败（**更正版 2026-10-30**）

> 本文件原先把结论写成"若 $h=n-p$ 则 $(S)$ 失败"（无条件），并推出"可行 $\Rightarrow h<n-p$"。
> **那是错的**：只对**方阵情形**（铅笔列数 $=(n-r_1)+d=h$）成立。
> 宽矩阵情形 [$h=n-p$ 但列数更多] 有反例：[c217_wide_counterexample.py](../layer_program/c217_wide_counterexample.py)（$n=5,p=1,q=2$，$h=4=n-p$、列数 5，精确 $(S)$ 成立）。
> 反例登记：[proof/refuted/README.md](../refuted/README.md) **R13**。

## 记号

$L$ 为 $q$ 行的增广、$\operatorname{rank}[C;L]=p+q$（P2 的假设，[../l0_reduction/README.md](../l0_reduction/README.md) 可保证），
$d=n-p-q$，$Z$ 的列张成 $\ker[C;L]$，$V$ 的列张成 $\ker[C;CA]$（$\dim=n-r_1$），
$h=\operatorname{rank}[V\mid Z]$，$P(\lambda)=[(\lambda I-A)V\mid Z]$，列数 $N_c=(n-r_1)+d$。

## 定理（方阵情形）

**若 $N_c=h=n-p$ 且 $\dim V\ge1$，则 $(S)$ 失败**（对任意满足 $(A)$ 的 $Z$）。

*证明*：
1. $P(\lambda)$ 的列全在 $\ker C$ 里：$C(\lambda I-A)V=\lambda CV-CAV=0$、$CZ=0$ ⟹ $\operatorname{col}P\subseteq\ker C$，$\dim\ker C=n-p=h$。
2. 取坐标使 $\ker C=\operatorname{span}\{e_1,\dots,e_h\}$：$P$ 的后 $p$ 行全零 ⟹ 非零的 $h\times h$ 子式只能取前 $h$ 行。
3. 由 $N_c=h$，$P$ 在 $\ker C$ 基下是**方阵** $\tilde P(\lambda)$，唯一的极大子式是 $\det\tilde P(\lambda)$。
4. $\det\tilde P$ 的 $\lambda$-次数 $=n-r_1=\dim V\ge1$（$\lambda$ 只在前 $n-r_1$ 列），
   首项系数 $=\det[V\mid Z]\ne0$（$h=\operatorname{rank}[V\mid Z]=N_c$）⟹ **非常数** ⟹ 有复根 ⟹ 秩降 ⟹ $(S)$ 失败 ✓。∎

**推论（仅限方阵情形）**：在该情形下可行 $\Rightarrow$ 不可能；即该阶恒不可行。

## 为什么宽矩阵情形失效

当 $N_c>h$ 时，极大子式是 $h\times h$ 的**子矩阵**行列式（可能多个、次数更低），
它们的 gcd 可以是常数 —— 于是 $(S)$ 能成立。反例见 R13。

## 实例

- **P2 例子 $q=4$**：$n=8,p=2,q=4$，$n-r_1=4$，$d=2$ ⟹ $N_c=6=h=n-p$ ✓ **方阵** ⟹ 定理适用 ⟹ $(S)$ 必失败；
  配合 [c216_rdivisor.py](../layer_program/c216_rdivisor.py)（$r<d$ 除子上 $(A)$ 0/240），得 $q=4$ 的 all-bad 是确定的 ✓。
- **P2 例子 $q=5$**：$N_c=5=h<6$ ⟹ 非方阵，不受限（且确实可行）✓。
- **宽矩阵反例**（R13）：$n=5,p=1,q=2$，$h=4=n-p$、$N_c=5$ ⟹ $(S)$ 成立 ✓ 与定理不矛盾（$N_c\ne h$）。

## 状态

- 定理：**[已证-纸面]**（方阵情形，本文件 §定理）。
- 反例：**[精确验证]**（R13，[c217](../layer_program/c217_wide_counterexample.py)）。
- "可行 $\Rightarrow h<n-p$"：**已推翻**（宽矩阵情形），登记 R13。
- P2 例子 $q=4$ 的 all-bad：**[精确验证]**（方阵定理 + $r<d$ 除子扫描）。
