# 831 饱和门的扩展刚性：830 不能加自由行变成变量编码器

> **2026-11-29 修订**：原证明有一步循环风险（用 $(5a)$ 推 $\operatorname{row}(H_{A,0})\subseteq\operatorname{row}(H_0)$），
> 已改用条件 2，并把结论加强为**充要条件** $(5a)\wedge(5b)\iff\operatorname{row}(RN)\subseteq\operatorname{row}(H_0)$。
> 精确的商空间版本见 [832](832_quotient_extension.md)。

## 目标

830 给了数据分离型 sound 门（$q=r_0$）。自然的问题是：能否加自由行把它变成变量编码器？
本文证明**不能**：在 830 的饱和结构下，任何自由行扩展要么冗余、要么不可行。

## 设定

$L=\begin{bmatrix}L_0\\R\end{bmatrix}$，$H=LN$，$H_A=LAN$，$P(\lambda)=\lambda H-H_A$。
固定行部分记 $H_0=L_0N$、$H_{A,0}=L_0AN$、$P_0(\lambda)=\lambda H_0-H_{A,0}$。

## 引理（饱和扩展刚性，[已证-纸面]）

设在某个门参数上：

1. $\operatorname{rank}H_0=\rho$，且 $\operatorname{rank}P_0(\lambda)=\rho$ 对所有 $\lambda$；
2. $\operatorname{row}(AN)\subseteq\operatorname{row}(H_0)$（$AN$ 的每一行都在 $H_0$ 的行空间中）。

则对任何自由行扩展 $L=[L_0;R]$：

$$\boxed{(5a)\wedge(5b)\iff \operatorname{row}(RN)\subseteq\operatorname{row}(H_0).}$$

即扩展要么在行空间意义下冗余、要么不可行。

**证明.** 记 $S=\operatorname{row}(H_0)$，$\dim S=\rho$。
由条件 2，$\operatorname{row}(H_{A,0})\subseteq\operatorname{row}(AN)\subseteq S$，且 $\operatorname{row}(RAN)\subseteq S$ 对任意 $R$。
又 $P_0(0)=-H_{A,0}$，条件 1 给 $\operatorname{rank}H_{A,0}=\rho$；结合 $\operatorname{row}(H_{A,0})\subseteq S$ 与 $\dim S=\rho$，得
$\operatorname{row}(H_{A,0})=S$。于是对任意 $R$，$\operatorname{row}(H_A)=S$、$\operatorname{rank}H_A=\rho$。

- 若可行：$(5b)$ 在 $\lambda=0$ 给 $\operatorname{rank}H=\operatorname{rank}P(0)=\operatorname{rank}H_A=\rho$。
  而 $H=\begin{bmatrix}H_0\\RN\end{bmatrix}$、$\operatorname{rank}H_0=\rho$，故 $\operatorname{row}(RN)\subseteq S$。
- 反之若 $\operatorname{row}(RN)\subseteq S$：$\operatorname{row}H=S=\operatorname{row}H_A$，故 $(5a)$（行包含）成立；
  又 $P(\lambda)=\begin{bmatrix}P_0(\lambda)\\\lambda RN-RAN\end{bmatrix}$ 的所有行都在 $S$ 中，故
  $\operatorname{rank}P(\lambda)\le\rho$，而 $\ge\operatorname{rank}P_0(\lambda)=\rho$，故 $=\rho=\operatorname{rank}H$，$(5b)$ 成立。$\square$

> **修订说明（2026-11-29）**：原证明用 $(5a)$ 推 $\operatorname{row}(H_{A,0})\subseteq\operatorname{row}(V^{\mathsf T})=\operatorname{row}(H_0)$，
> 其中 $\operatorname{row}(V^{\mathsf T})=\operatorname{row}(H)$ 而非先验等于 $\operatorname{row}(H_0)$，有循环风险。
> 正确做法是直接用条件 2：$\operatorname{row}(H_{A,0})\subseteq\operatorname{row}(AN)\subseteq S$；并利用 $\lambda=0$ 把"$\subseteq$"加强为"$=$"。

## 应用到 830

830 门上：$H_0$ 秩 $\rho=2$，$P_0(\lambda)$ 秩 2 对所有 $\lambda$（已在 830 证明），且

$$AN=\begin{bmatrix}0&0&0\\0&0&0\\0&0&1\\ y&1&1\\0&0&0\\0&0&0\\0&0&0\end{bmatrix},\qquad
\operatorname{row}(AN)=\operatorname{span}\{e_3,\ (y,1,1)\}\subseteq\operatorname{span}\{h_2,h_3\}=\operatorname{row}(H_0).$$

所以 830 满足引理条件（且这里 $\operatorname{row}(AN)=\operatorname{row}(H_0)$，是等式不是包含），故对任意扩展：

$$\boxed{830\text{ 的扩展可行}\iff \operatorname{row}(RN)\subseteq\operatorname{span}\{h_2,h_3\}.}$$

新增行不增加行空间；**830 不能变成变量编码器**。

## 推论：变量编码的必要条件

若门要接受非冗余的自由行，则必须**违反**条件 2：

$$\boxed{\operatorname{row}(AN)\not\subseteq\operatorname{row}(H_0)\ \text{（在门的成立侧）}.}$$

直观上：泄漏方向 $W$ 必须有分量落在门的行空间**之外**，否则自由行在 $\lambda=0$ 处无法提供新的秩。
这只是**必要条件**，不是充分条件：还需要 $rN$ 与 $rAN$ 在 $\operatorname{row}(H_0)$ 之外的方向相容（见 827 的联合行空间判据）。
它解释了：

- 827/829 的 $L_0=0$（$\operatorname{row}(H_0)=0$）为什么 $H$ 完全自由——条件 2 平凡失败；
- 830 为什么刚性——它的 $AN$ 行全落在 $\operatorname{row}(H_0)$ 里；
- 548/530 一类数据分离门为何难以扩展。

## 与 827 判据的关系

827 的联合行空间判据说：自由行 $i$ 可实现 iff $y_i=(u_iV^{\mathsf T},a_iV^{\mathsf T})\in\operatorname{row}(M)$。
本文补充的是**秩层面**的必要条件：在 $\lambda=0$，若 $\operatorname{row}(AN)\subseteq\operatorname{row}(H_0)$，
则新增行不能提高 $\operatorname{rank}P(0)$，从而不能匹配提高后的 $\operatorname{rank}H$。

## 等级与状态

- 引理与推论：**[已证-纸面]**；
- 830 的秩计算沿用其纸面证明；
- 未 Lean。

## 相关文件

- [830](830_rank1_W_gate.md)、[827](827_joint_rowspace_criterion.md)、[829](829_single_leak_H_universal.md)；
- [530](530_p2_realization.md)。
