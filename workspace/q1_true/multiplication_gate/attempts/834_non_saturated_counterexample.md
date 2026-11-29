# 834 反例（修正版）：非饱和不蕴含"存在违反门的可行扩展"

## 目标

检验命题：

> 若 $\operatorname{row}(AN)\not\subseteq\operatorname{row}(H_0)$（非饱和），则存在可行自由行扩展违反任意非平凡 $H$-门。

结论：**命题为假**。下面给 $n=3$ 的反例。本文替换 2026-11-29 早先的错误版本（那里 $L_0=e_1^{\mathsf T}$ 使 $P_0(1)=0$，固定门根本不可行）。

## 构造（[已证-纸面]，单例反例）

$n=3$、$C=e_3^{\mathsf T}$、$A=\operatorname{diag}(1,1,0)$、$N=[e_1\ e_2]$、$L_0=e_3^{\mathsf T}$。

- $CA=C A=e_3^{\mathsf T}\operatorname{diag}(1,1,0)=0$，故 $K_0=\ker[C;CA]=\operatorname{span}\{e_1,e_2\}=\operatorname{im}N$ ✓。
- $AN=N$，$\operatorname{row}(AN)=\mathbb C^{1\times2}$，而
  $$S=\operatorname{row}(H_0)=\operatorname{row}(L_0N)=\operatorname{row}(0)=0 .$$
  故**非饱和**：$\operatorname{row}(AN)\not\subseteq S$。
- $H_0=L_0N=0$、$H_{A,0}=L_0AN=0$，$P_0(\lambda)=0$。
  固定门 $q=r_0=1$（$L=L_0=e_3^{\mathsf T}$）：
  $\operatorname{rank}[L;CA;C]=\operatorname{rank}[e_3]=1$，
  $\operatorname{rank}[P_0(\lambda);CA;C]=\operatorname{rank}[e_3]=1$，$(5a)(5b)$ 都成立。故**固定门可行**（$\operatorname{rank}H=0$）。

## 任何行满秩扩展都不可行

取 $q\ge2$、$L=[L_0;\ell_2;\dots;\ell_q]$ **行满秩**（q1 的定义，见 docs/00）。
于是至少一个 $\ell_i$ 不在 $\operatorname{span}\{e_3\}$ 中，故
$$H=LN\neq0 .$$
又 $AN=N$，所以 $H_A=LAN=L N=H$，从而
$$P(1)=H-H_A=0 .$$
而 $CA=0$、$C=e_3^{\mathsf T}$，故 $\operatorname{rank}[P(1);CA;C]=1$；
另一方面 $L$ 行满秩且含 $e_3$，$\operatorname{rank}[L;CA;C]\ge\operatorname{rank}L=q\ge2$。
于是 $(5b)$ 在 $\lambda=1$ 失败。$\square$

## 说明

- 早先版本（$L_0=e_1^{\mathsf T}$）错误：那里 $P_0(\lambda)=(\lambda-1)e_1$，$P_0(1)=0$，固定门就不可行；不能用来做反例。
- 本反例依赖 **行满秩模型**（docs/00 §0.1）；若允许零行/重复行（行槽模型），$H$ 可保持 0，结论不成立。
- 结论：**非饱和不蕴含可行扩展**；因此"sound $H$-门 ⇒ 饱和"不能由这条命题推出。

## 等级与状态

- 反例：**[已证-纸面]**（对所有 $q\ge2$ 的行满秩扩展成立；单例足以否定全称命题）；
- 未 Lean；未用采样。

## 相关文件

- [831](831_saturated_extension_rigidity.md)、[832](832_quotient_extension.md)、[827](827_joint_rowspace_criterion.md)。
