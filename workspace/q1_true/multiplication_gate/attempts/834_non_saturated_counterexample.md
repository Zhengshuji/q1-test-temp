# 834 反例：非饱和不蕴含"存在违反门的可行扩展"

## 目标

检验上一轮提出的参数无关命题：

> 若 $\operatorname{row}(AN)\not\subseteq\operatorname{row}(H_0)$（非饱和），则对任意非平凡 $H$-门，
> 存在可行的自由行扩展违反该门。

结论：**命题为假**。下面给一个 $n=3$ 的反例：非饱和、固定门可行，但**任何**自由行扩展都不可行。

## 构造（[已证-纸面]，单例反例）

$n=3$、$C=e_3^{\mathsf T}$、$A=\operatorname{diag}(1,1,0)$、$N=[e_1\ e_2]$、$L_0=e_1^{\mathsf T}$。

- $CA=C A=e_3^{\mathsf T}\operatorname{diag}(1,1,0)=0$，故 $K_0=\ker[C;CA]=\operatorname{span}\{e_1,e_2\}=\operatorname{im}N$ ✓。
- $AN=\begin{bmatrix}1&0\\0&1\\0&0\end{bmatrix}$，$\operatorname{row}(AN)=\mathbb C^{1\times2}$，而 $S=\operatorname{row}(H_0)=\operatorname{span}\{e_1\}$。
  故**非饱和**：$\operatorname{row}(AN)\not\subseteq S$。
- $H_0=L_0N=(1,0)$、$H_{A,0}=L_0AN=(1,0)$，且
  $P_0(\lambda)=\lambda H_0-H_{A,0}=(\lambda-1)e_1$，秩恒为 $1$。
  故**固定门（$q=r_0=1$）可行**。

## 任何扩展都不可行

取任意自由行 $\ell\in\mathbb C^{1\times3}$，$L=\begin{bmatrix}L_0\\\ell\end{bmatrix}$。
则 $H=\begin{bmatrix}e_1\\\ell\end{bmatrix}$，$H_A=\begin{bmatrix}e_1\\\ell AN\end{bmatrix}$，且 $\ell AN=(\ell_1,\ell_2)$。

在 $\lambda=1$：

$$P(1)=H-H_A=\begin{bmatrix}0\\ \ell-(\ell_1,\ell_2)\end{bmatrix}=\begin{bmatrix}0\\ (0,0,\ell_3)\end{bmatrix}.$$

所以 $P(1)$ 的行都在 $\operatorname{span}\{e_3\}$ 中；与 $CA=0$、$C=e_3^{\mathsf T}$ 堆叠后
$\operatorname{rank}[P(1);CA;C]\le1$。

另一方面，$\operatorname{rank}[L;CA;C]=\operatorname{rank}H+1\ge2$（$q\ge2$ 时 $H$ 至少秩 1，$e_3$ 独立）。
故 $(5b)$ 在 $\lambda=1$ 必然失败。$\square$

（$q=1$ 是固定门本身，没有自由行；$q\ge2$ 全部不可行。）

## 结论

- "非饱和 ⇒ 存在违反门的可行扩展"**假**；因此"sound $H$-门 ⇒ 饱和"这条路线不能这样证。
- 代数原因：非饱和只保证 $\ell AN$ 有 $S$ 外的分量，但 $(5b)$ 在 $\lambda=1$ 要求 $P(1)$ 的秩等于 $\operatorname{rank}H$；
  这里 $P(1)$ 被压到一维，秩不匹配。
- 结构上，这个门仍然是**数据分离**的：$q=r_0$ 的固定门可行，加行只会破坏它。

## 下一步（参数无关）

需要换一个不依赖"扩展存在"的陈述。候选：

> 若一个 $H$-门在**某个** $q>r_0$ 上可行，则它的可行 $H$ 集合是否包含足够多的元素以违反任意非平凡门？

或者反过来：把"可扩展"作为假设，问在此假设下门是否必然被绕过。这仍需一个参数无关的充分条件（例如 827 的联合行空间判据给出 $H$ 的自由度）。

## 等级与状态

- 反例：**[已证-纸面]**（对手算的每个 $\ell$ 成立；单例足以否定全称命题）；
- 未 Lean；未用采样。

## 相关文件

- [831](831_saturated_extension_rigidity.md)、[832](832_quotient_extension.md)、[827](827_joint_rowspace_criterion.md)。
