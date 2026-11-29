# 823 rank-$r$ 逃逸引理：rank floor 只挡秩一，不挡 $r\ge2$

## 目标

把 821 的 L1-full（秩一判据）推广到任意秩 $r$，证明：**只要 $q>r$ 且能安排 $H_A$ 的一个"离开 $\operatorname{col}H$"的分量，
秩 $r$ 的 $H$ 就能同时满足 $(5a)(5b)$，绕过任何只依赖秩的门。**
这直接说明 822 的 rank-floor 原则只能挡 $r=1$。

## 设定

$H=UV^{\mathsf T}$，$U\in\mathbb C^{q\times r}$、$V\in\mathbb C^{k\times r}$ 均列满秩；故 $\omega=\operatorname{rank}H=r$。
$H_A\in\mathbb C^{q\times k}$。

## 引理 L-$r$（一般秩判据，[已证-纸面]）

$$\boxed{(5a)\iff \exists A'\in\mathbb C^{q\times r}:\ H_A=A'V^{\mathsf T}.}$$

**证明.** $\ker H=\{x:V^{\mathsf T}x=0\}$（$U$ 单射）。$(5a)\iff\ker H\subseteq\ker H_A$
$\iff$ $H_A$ 的每一行都湮灭 $\ker V^{\mathsf T}=(\operatorname{col}V)^\perp$，
即每行属于 $(\ker V^{\mathsf T})^\perp=\operatorname{col}V$，故 $H_A=A'V^{\mathsf T}$。$\square$

此时

$$P(\lambda)=\lambda H-H_A=(\lambda U-A')V^{\mathsf T},$$

因 $V$ 列满秩，

$$\boxed{(5b)\iff \operatorname{rank}(\lambda U-A')=r\quad\forall\lambda.}$$

## 引理 L-$r$-escape（[已证-纸面]）

设 $A'=UC+W$，其中 $C\in\mathbb C^{r\times r}$，$W\in\mathbb C^{q\times r}$ 列满秩且
$\operatorname{col}W\cap\operatorname{col}U=\{0\}$。则

$$\operatorname{rank}(\lambda U-A')=r\quad\forall\lambda\in\mathbb C.$$

**证明.** 若 $\operatorname{rank}(\lambda U-A')<r$，存在 $z\ne0$ 使 $(\lambda U-A')z=0$，即
$U(\lambda I-C)z=Wz$。左边属于 $\operatorname{col}U$，右边属于 $\operatorname{col}W$，交为零，
故 $Wz=0$；$W$ 列满秩 ⇒ $z=0$，矛盾。$\square$

**推论.** 对任意 $1\le r\le\min(q,k)$，只要存在这样的 $U,W$（即 $q-r\ge r$，$\operatorname{col}W$ 与 $\operatorname{col}U$ 互补），
就有一个秩 $r$ 的 $H=UV^{\mathsf T}$ 满足 $(5a)(5b)$，且 $H_A=A'V^{\mathsf T}$ 与门条件无关。

> **注（$q\ge2r$ 只是充分条件）**：抽象上 $q>r$ 即可。取 $U=\begin{bmatrix}I_r\\0\end{bmatrix}$、
> $A'=\begin{bmatrix}\operatorname{diag}(\alpha_1,\dots,\alpha_r)\\ 1\cdots1\end{bmatrix}$（$\alpha_i$ 互异），则
> $Q(\lambda)=\lambda U-A'=\begin{bmatrix}\operatorname{diag}(\lambda-\alpha_i)\\ -1\cdots-1\end{bmatrix}$：
> $\lambda\ne\alpha_i$ 时前 $r$ 行可逆；$\lambda=\alpha_j$ 时第 $j$ 个对角元为零，但末行的第 $j$ 个分量 $-1$ 补上该方向。
> 故 $\operatorname{rank}Q(\lambda)=r\ \forall\lambda$。[已证-纸面]（构造性证明，不是采样）。
> 这说明 823 的 $q\ge2r$ 条件不是必要的；真正的约束是实现，不是抽象维数。

## 与 rank floor 的关系

822 的 rank-floor：$\operatorname{rank}H\ge\rho_0=\operatorname{rank}(L_0N)$。它只排除 $r<\rho_0$ 的逃逸；
取 $r=\rho_0$（或任何 $r\ge\rho_0$）时，L-$r$-escape 仍然适用（只要 $q>r$）。

**结论**：rank floor **不能**保证可靠性；它只是把逃逸的秩从 1 提高到 $\rho_0$。
要挡秩 $r$ 逃逸，必须让"$H_A$ 有离开 $\operatorname{col}H$ 的分量"不可实现——
这又回到实现约束（$H_A=HZ'+LW$ 与 $L_0$ 的耦合），而不是秩下界。

## 实现约束（开放）

$H=UV^{\mathsf T}$、$H_A=A'V^{\mathsf T}$ 能否由 $L=[L_0;R]$ 实现，等价于行空间条件：
对每个 $i$，$(u_i^{\mathsf T}V^{\mathsf T},\ a_i^{\mathsf T}V^{\mathsf T})\in\operatorname{row}[N\mid AN]$
（$L_0=0$；$L_0\ne0$ 时前 $r_0$ 行固定）。这是 822 判据的矩阵版，**尚未对具体族求解**。

## 结论

1. 秩一逃逸（821/822）是 $r=1$ 的特例；$r\ge2$ 的逃逸同样存在（L-$r$-escape）。
2. 因此"提高秩下界"不能作为可靠性修复；必须利用实现约束。
3. 下一步：在具体门族（如 530 的 $\rho_0=3$）上检查行空间条件是否允许 $r=\rho_0$ 的逃逸。

## 等级与状态

- 引理 L-$r$、L-$r$-escape：**[已证-纸面]**；
- 实现约束：**开放**；
- 未 Lean；未做实例检查（本文不依赖例子）。

## 相关文件

- [821](821_reliability_framework_v0.md)（L1-full）、[822](822_rank1_realization.md)（rank floor）；
- [605](605_reliability_counterexample_rank1.md)、[609](609_rank1_classification.md)、[611](611_block_diagonal_obstruction.md)。
