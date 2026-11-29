# 822 L1-realization：$W\ne0$ 的秩一逃逸可实现，以及 rank-floor 原则

> **2026-11-29 更正（重要）**：原来的 $n=4$ 实例**不满足** $K_0=\operatorname{im}N$——那里 $[C;CA]$ 满秩，
> $K_0=0$，所以它不是合法 q1 实例，原脚本的秩检查是平凡通过。**修正实例见下文 §"修正实例（$n=6$）"**。
> 822 的**判据**与 **rank-floor 不等式**不受影响；失效的只是那个实例与脚本。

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

## 验证（初步验证）

- **$(5a)$**：$\operatorname{rank}[LA;L;CA;C]=4=\operatorname{rank}[L;CA;C]$（脚本输出）。
- **$(5b)$**：$P(\lambda)=\lambda L-LA=\begin{bmatrix}\lambda&\lambda&-1&-1\\0&0&\lambda&\lambda\end{bmatrix}$；
  由于 $CA=e_1,e_2$、$C=e_3,e_4$ 都是堆叠矩阵的行，$\operatorname{rank}[P(\lambda);CA;C]=4$ 对**所有** $\lambda$（纸面一步）；
  脚本只抽查了 $\lambda=0,\tfrac12,1,2$，属**[初步验证]**。
- **L1-full**：$H=uv^{\mathsf T}$、$H_A=av^{\mathsf T}$ 且 $a\notin\operatorname{span}\{u\}$ ✓。

等级：**[初步验证]**（单个实例；脚本仅作检查，不作可靠依据）。可靠内容见下面的判据（[已证-纸面]）。

## 一般判据（[已证-纸面]）

设 $L_0=0$，$M=[N\mid AN]\in\mathbb C^{n\times2k}$。给定 $u,a\in\mathbb C^q$、$v\in\mathbb C^k$，秩一目标
$[H\mid H_A]=[uv^{\mathsf T}\mid av^{\mathsf T}]$ 可由某个 $L$ 实现，当且仅当对每个 $i=1,\dots,q$，

$$\big(u_i v^{\mathsf T},\ a_i v^{\mathsf T}\big)\in\operatorname{row}(M)\subset\mathbb C^{1\times2k}.$$

**证明.** $LM$ 的第 $i$ 行是 $l_iM\in\operatorname{row}(M)$，故必要性；反之若每行 $y_i\in\operatorname{row}(M)$，
写 $y_i=x_i^{\mathsf T}M$，取 $L$ 的第 $i$ 行为 $x_i^{\mathsf T}$，则 $LM=[uv^{\mathsf T}\mid av^{\mathsf T}]$。$\square$

$L_0\ne0$ 时前 $r_0$ 行固定为 $L_0$，还需前 $r_0$ 个目标行等于 $L_0M$。

> **范围**：本实例只是判据可满足的一个检查（[初步验证]）；它**不**证明"所有 $W\ne0$ 的 q1 实例都能实现秩一逃逸"。

## 修正实例（$n=6$，[已证-纸面]）

$n=6$，$A e_1=e_3$、$A e_2=e_4$、$A e_3=e_5$、$A e_4=e_6$，其余为 $0$；
$C=\begin{bmatrix}e_5^{\mathsf T}\\e_6^{\mathsf T}\end{bmatrix}$，$N=[e_1\ e_2]$。
则 $CA=\begin{bmatrix}e_3^{\mathsf T}\\e_4^{\mathsf T}\end{bmatrix}$，故
$$K_0=\ker[C;CA]=\operatorname{span}\{e_1,e_2\}=\operatorname{im}N\ \checkmark .$$
取 $L=\begin{bmatrix}1&1&0&0&0&0\\0&0&1&1&0&0\end{bmatrix}$，则
$$H=LN=\begin{bmatrix}1&1\\0&0\end{bmatrix}=uv^{\mathsf T},\qquad
H_A=LAN=\begin{bmatrix}0&0\\1&1\end{bmatrix}=av^{\mathsf T},$$
其中 $u=(1,0)$、$a=(0,1)$、$v=(1,1)$，$a\notin\operatorname{span}\{u\}$。
$(5a)$：$\operatorname{rank}[LA;L;CA;C]=\operatorname{rank}[L;CA;C]=5$；
$(5b)$：$CA,C$ 给出 $e_3,e_4,e_5,e_6$，$P(\lambda)$ 的两行补 $e_1+e_2$ 方向，故秩恒为 $5$（纸面）。
该实例仍是[初步验证]级（单例），但 $K_0=\operatorname{im}N$ 已按定义检查。

## 结论 1：L1-realization 有判据；实例上为 YES（初步验证）

**在本实例上**，$W\ne0$ 的秩一逃逸满足 L1-full 且 $(5a)(5b)$ 成立（[初步验证]）。因此：

- "q1 在所有情形都没有秩一逃逸"是**假的**（已有一个反例实例）；
- 605 的机制在 $W\ne0$ 下可能成立（其 $W=0$ 版本被 821 的 L1-W0 否定）；
- 611 的方向（块对角 $\Rightarrow$ 逃逸）在 $Z'=0$ 这个最简块对角情形下有一个正确见证；
  但其原证明经 609 的情形 B 有误，不能直接引用。

## 结论 2：rank floor 原则（[已证-纸面]）

设 $H=\begin{bmatrix}L_0N\\ RN\end{bmatrix}$。因为 $L_0N$ 是固定的前 $r_0$ 行，

$$\operatorname{rank}H\ \ge\ \operatorname{rank}(L_0N)=:\rho_0\quad\text{对一切 }R .$$

**推论.** 若 $\rho_0\ge2$，则任何 $H$ 都不可能秩 1，L1-full 的秩一逃逸被**结构性阻断**。

这解释了：
- 530 的 $\rho_0=\operatorname{rank}(L_0N)$ 在门上为 2、门外为 3；且 [824](824_rank_ceiling_530.md) 给出
  $\rho_{\rm cap}=\min_\lambda\operatorname{rank}(\lambda N-AN)=2$——门外直接不可行、门上秩被钉为 2
  （不是"$\rho_0=3$ 免疫"）；
- 598/601/613 脆弱：它们 $L_0=0$，$\rho_0=0$，允许秩一 $H$。

**设计原则**：门构造应让 $L_0N$ 的秩 $\ge2$（rank floor），再用自由行编码变量；
但这要求固定行与门条件相容——这是下一步的构造问题。

> **2026-11-29 追加（823）**：rank floor **只挡 $r=1$**。对任意 $r\ge\rho_0$，L-$r$-escape 仍给出秩 $r$ 的可行 $H$，
> 绕过门。故 rank floor 不是可靠性修复，只是把逃逸的秩抬高。

## 待办

1. 设计"rank floor $\ge2$ + 自由行门"的实例：固定两行不参与门、提供秩下界，其余行编码乘法；
2. 检查 rank floor 对 605–611 的块对角结论的影响（是否可替代 609 的分类）；
3. Lean/证书：本构造的 $(5a)(5b)$ 可写成精确脚本；rank floor 是秩不等式，易形式化。

## 相关文件

- [821](821_reliability_framework_v0.md)（L1-full 与 L1-realization 问题）；
- [605](605_reliability_counterexample_rank1.md)、[609](609_rank1_classification.md)、[611](611_block_diagonal_obstruction.md)；
- [530](530_p2_realization.md)（$\rho_0=3$ 的数据分离门）；
- 证书：[verify_822_rank1_realization.py](../verify_822_rank1_realization.py)。
