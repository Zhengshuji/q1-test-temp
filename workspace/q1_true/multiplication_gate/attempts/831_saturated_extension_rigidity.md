# 831 饱和门的扩展刚性：830 不能加自由行变成变量编码器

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

则对任何自由行扩展 $L=[L_0;R]$：若可行，则 $RN\subseteq\operatorname{row}(H_0)$（即扩展行在行空间意义下冗余）；
否则不可行。

**证明.** 先看 $\lambda=0$：$P(0)=-H_A=-\begin{bmatrix}H_{A,0}\\RAN\end{bmatrix}$。
由 $(5a)$（门的成立侧）有 $\operatorname{row}(H_{A,0})\subseteq\operatorname{row}(V^{\mathsf T})=\operatorname{row}(H_0)$；
由条件 2，$\operatorname{row}(RAN)\subseteq\operatorname{row}(H_0)$。故 $\operatorname{rank}P(0)\le\rho$。
可行性要求 $\operatorname{rank}P(0)=\operatorname{rank}H$。而 $\operatorname{rank}H\ge\rho$，等号成立 iff $RN\subseteq\operatorname{row}(H_0)$。
- 若某自由行使 $RN\not\subseteq\operatorname{row}(H_0)$：$\operatorname{rank}H>\rho\ge\operatorname{rank}P(0)$，矛盾，不可行。
- 若 $RN\subseteq\operatorname{row}(H_0)$：$\operatorname{rank}H=\rho$，且所有新增行不增加行空间（冗余）；此时
  $\operatorname{rank}P(\lambda)\le\rho$ 且 $\ge\operatorname{rank}P_0(\lambda)=\rho$，故 $(5b)$ 仍成立；
  是否可行还需 $(5a)$ 另行检查，但**即使可行也无新行空间**。$\square$

## 应用到 830

830 门上：$H_0$ 秩 $\rho=2$，$P_0(\lambda)$ 秩 2 对所有 $\lambda$（已在 830 证明），且

$$AN=\begin{bmatrix}0&0&0\\0&0&0\\0&0&1\\ y&1&1\\0&0&0\\0&0&0\\0&0&0\end{bmatrix},\qquad
\operatorname{row}(AN)=\operatorname{span}\{e_3,\ (y,1,1)\}\subseteq\operatorname{span}\{h_2,h_3\}=\operatorname{row}(H_0).$$

所以 830 满足引理条件。**任何加自由行的扩展都只能冗余或不可行**；830 不能变成变量编码器。

## 推论：变量编码的必要条件

若门要接受非冗余的自由行，则必须**违反**条件 2：

$$\boxed{\operatorname{row}(AN)\not\subseteq\operatorname{row}(H_0)\ \text{（在门的成立侧）}.}$$

直观上：泄漏方向 $W$ 必须有分量落在门的行空间**之外**，否则自由行在 $\lambda=0$ 处无法提供新的秩。
这解释了：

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
