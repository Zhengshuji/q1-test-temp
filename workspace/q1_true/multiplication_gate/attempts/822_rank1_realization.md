# 822 L1-realization：$W\ne0$ 的秩一逃逸可实现，以及 rank-floor 原则

## 目标

回答 821 留下的开放问题：$W\ne0$ 时，能否选自由行 $L$ 实现 $H_A=av^{\mathsf T}$ 且 $a\notin\operatorname{span}\{u\}$？
答案：**能**，下面给出一个显式 q1 实例；并由此得到一条秩下界（rank floor）原则。

## 构造

$n=4$、$q=2$、$L_0=0$：

$$A=\begin{bmatrix}0&0&0&0\\0&0&0&0\\1&0&0&0\\0&1&0&0\end{bmatrix},\qquad
C=\begin{bmatrix}0&0&1&0\\0&0&0&1\end{bmatrix},\qquad
N=\begin{bmatrix}1&0\\0&1\\0&0\\0&0\end{bmatrix},\qquad
L=\begin{bmatrix}1&1&0&0\\0&0&1&1\end{bmatrix}.$$

则 $K_0=\ker[C;CA]=\operatorname{span}\{e_1,e_2\}=\operatorname{im}N$，
$A e_1=e_3$、$A e_2=e_4$，即 $AN=\begin{bmatrix}0&0\\0&0\\1&0\\0&1\end{bmatrix}$；$Z'=0$，$W=AN\ne0$。

$$H=LN=\begin{bmatrix}1&1\\0&0\end{bmatrix}=uv^{\mathsf T},\quad u=\binom10,\ v=\binom11,$$

$$H_A=LAN=\begin{bmatrix}0&0\\1&1\end{bmatrix}=av^{\mathsf T},\quad a=\binom01\notin\operatorname{span}\{u\}.$$

## 验证

- **$(5a)$**：$\operatorname{rank}[LA;L;CA;C]=4=\operatorname{rank}[L;CA;C]$（脚本输出）。
- **$(5b)$**：$P(\lambda)=\lambda L-LA=\begin{bmatrix}\lambda&\lambda&-1&-1\\0&0&\lambda&\lambda\end{bmatrix}$；
  与 $CA=0$、$C$ 堆叠后秩恒为 $4=\operatorname{rank}[L;CA;C]$（$\lambda=0,\tfrac12,1,2$ 已精确核验；
  一般 $\lambda$ 由下面两行独立得到）。
- **L1-full**：$H=uv^{\mathsf T}$、$H_A=av^{\mathsf T}$ 且 $a\notin\operatorname{span}\{u\}$ ✓。

等级：**[已证-纸面] + [精确验证]**；未 Lean。证书：[verify_822_rank1_realization.py](../verify_822_rank1_realization.py)。

## 结论 1：L1-realization = 是

$W\ne0$ 时秩一逃逸**可实现**。因此：

- "q1 没有秩一逃逸"是**假的**；
- 605 的机制在 $W\ne0$ 下成立（尽管它的 $W=0$ 版本被 821 的 L1-W0 否定）；
- 611 的方向（块对角 $\Rightarrow$ 逃逸）在 $Z'=0$ 这个最简块对角情形下得到正确见证；
  但其原证明经 609 的情形 B 有误，应以本构造为准。

## 结论 2：rank floor 原则

设 $H=\begin{bmatrix}L_0N\\ RN\end{bmatrix}$。因为 $L_0N$ 是固定的前 $r_0$ 行，

$$\operatorname{rank}H\ \ge\ \operatorname{rank}(L_0N)=:\rho_0\quad\text{对一切 }R .$$

**推论.** 若 $\rho_0\ge2$，则任何 $H$ 都不可能秩 1，L1-full 的秩一逃逸被**结构性阻断**。

这解释了：
- 530 免疫秩一逃逸：它的 $L_0$ 秩为 3（$\rho_0=3$）；
- 598/601/613 脆弱：它们 $L_0=0$，$\rho_0=0$，允许秩一 $H$。

**设计原则**：门构造应让 $L_0N$ 的秩 $\ge2$（rank floor），再用自由行编码变量；
但这要求固定行与门条件相容——这是下一步的构造问题。

## 待办

1. 设计"rank floor $\ge2$ + 自由行门"的实例：固定两行不参与门、提供秩下界，其余行编码乘法；
2. 检查 rank floor 对 605–611 的块对角结论的影响（是否可替代 609 的分类）；
3. Lean/证书：本构造的 $(5a)(5b)$ 可写成精确脚本；rank floor 是秩不等式，易形式化。

## 相关文件

- [821](821_reliability_framework_v0.md)（L1-full 与 L1-realization 问题）；
- [605](605_reliability_counterexample_rank1.md)、[609](609_rank1_classification.md)、[611](611_block_diagonal_obstruction.md)；
- [530](530_p2_realization.md)（$\rho_0=3$ 的数据分离门）；
- 证书：[verify_822_rank1_realization.py](../verify_822_rank1_realization.py)。
