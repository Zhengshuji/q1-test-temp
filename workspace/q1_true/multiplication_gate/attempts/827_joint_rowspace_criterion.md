# 827 一般 rank-$r$ 联合行空间判据（822 的矩阵化）

## 目标

把 822 的秩一行空间判据推广到任意秩 $r$，给出"$H=UV^{\mathsf T}$、$H_A=A'V^{\mathsf T}$ 能否由同一个
$L=[L_0;R]$ 实现"的充要条件，以及两个可直接用的判死条件。纸面，不用例子。

## 设定

$M=[N\mid AN]\in\mathbb C^{n\times2k}$；$L=\begin{bmatrix}L_0\\R\end{bmatrix}$，前 $r_0$ 行固定。
$H=LN$，$H_A=LAN$，故

$$\boxed{L M=[H\mid H_A].}$$

目标：$H=UV^{\mathsf T}$、$H_A=A'V^{\mathsf T}$，$U,A'\in\mathbb C^{q\times r}$，$V\in\mathbb C^{k\times r}$ 列满秩。
记 $u_i^{\mathsf T},a_i^{\mathsf T}$ 为第 $i$ 行，目标行 $y_i:=(u_i^{\mathsf T}V^{\mathsf T},\ a_i^{\mathsf T}V^{\mathsf T})\in\mathbb C^{1\times2k}$。

## 判据（[已证-纸面]）

存在 $L$（前 $r_0$ 行 $=L_0$）使 $LM=[UV^{\mathsf T}\mid A'V^{\mathsf T}]$，当且仅当

1. **固定行匹配**：对 $i\le r_0$，$\ (L_0)_{i,*}M=y_i$；
2. **自由行行空间**：对 $i>r_0$，$\ y_i\in\operatorname{row}(M)$。

**证明.** $LM$ 的第 $i$ 行是 $l_iM$。必要性显然。反之，固定行已匹配；对每个自由行 $i$，
$y_i\in\operatorname{row}(M)$ 意味着存在 $x_i$ 使 $y_i=x_i^{\mathsf T}M$，取 $l_i=x_i^{\mathsf T}$ 即可。$\square$

> 秩一情形 $r=1$ 就是 822 的判据（此时 $u_i,a_i$ 是标量，$y_i=(u_iv^{\mathsf T},a_iv^{\mathsf T})$）。

## 判死条件

**K1（维数）.** 由 1、2，$y_i$ 的全部行张成 $\operatorname{row}(V^{\mathsf T})$ 的一个子空间，且固定行部分
$$\mathcal S_0:=\operatorname{row}(L_0N)+\operatorname{row}(L_0AN)\subseteq\operatorname{row}(V^{\mathsf T}),$$
故 $s_0:=\dim\mathcal S_0\le r$。若 $s_0>r$：**无实现**。

**K2（线性相容）.** 固定行匹配是 $r_0$ 个线性方程（在 $U,A',V$ 的条目上）；自由行条件是行空间包含。
两者联立后若不相容（例如某个 $y_i$ 的固定分量要求 $V$ 同时落在两个不同子空间），**无实现**。

把 K1、K2 与 824 的秩上界合起来，得到一个三层筛：

$$s_0\le r\le\rho_{\rm cap},\qquad \text{且 }(U,A',V)\text{ 满足固定行匹配与行空间包含}.$$

## 值得先算的族

1. **$r_0=0$ 的族**（598/601/613）：固定行条件消失，只剩 $y_i\in\operatorname{row}(M)$。这解释了为什么它们
   能"看起来实现"——行空间条件最松；真正卡住它们的是 $(5a)$（820），不是实现。
2. **$r_0\ge2$ + 一条自由行的族**：固定行给出 $s_0$，自由度只有一行。先算 $s_0$ 与 $\rho_{\rm cap}$；
   若 $s_0=\rho_{\rm cap}=r$，则自由行必须落在固定行张成里（K2 退化），可望得到 no-go。

## 与已有结果的关系

- 822：$r=1$ 的判据与一个实例（初步验证）；
- 823：$(5a)\iff H_A=A'V^{\mathsf T}$、$(5b)\iff\operatorname{rank}(\lambda U-A')=r$；
- 824：$s_0\le r\le\rho_{\rm cap}$ 的较弱版本（只用 $\operatorname{rank}(L_0N)$）；
- 827：把三者统一为一个**实现判据**，并给出 K1/K2。

## 等级与状态

- 判据与 K1：**[已证-纸面]**；
- K2 的"具体族不相容"需要逐族计算，本文不展开；
- 未 Lean；未用例子。

## 相关文件

- [822](822_rank1_realization.md)、[823](823_rank_r_escape.md)、[824](824_rank_ceiling_530.md)；
- [530](530_p2_realization.md)、[598](../../../q1_false/feasibility_geometry/attempts/598_right_pencil_product_gate.md)。
