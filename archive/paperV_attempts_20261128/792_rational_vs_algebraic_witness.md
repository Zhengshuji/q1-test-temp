# 792 "见证是否必须有代数数"：正维层的答案是有理

> 2026-11-28。791 的位长论证依赖"$U$ 有理"。本文把它归位：**正维相容层里，若可行则必有有理 $U$**（于是有理 $R$）；代数数只在**有限层**（$t\le1$ 或 $U$ 被强制）出现。
> 状态：**[已证-纸面]**（开集的稠密性）+ **[构造说明]**（有限层的代数例子）。

## 正维层：有理见证

设相容层 $\mathcal C$ 正维、且可行（即 $\mathcal C\not\subseteq\mathcal B$）。由 788，可行集是 $\mathcal C$ 里的**非空开集**；$\mathcal C$ 是定义在 $\mathbb Q$ 上的（所有数据有理）有理簇，其非空开子集含稠密的有理点。故

$$\boxed{\text{正维层可行}\ \Longrightarrow\ \exists\ U\in\mathcal C(\mathbb Q)\ \text{可行}\ \Longrightarrow\ (\text{由 791})\ \exists\ R\in\mathbb Q^{q\times n}}$$

**所以正维层的 FIND 是纯有理问题**："见证必须有代数数"这个担心在这里不成立。

## 有限层：代数数真的会出现

$t=1$ 时 774 定理 A 说：可行 $\Rightarrow U$ 是 $Z''$ 的**不变子空间**。不变子空间由特征向量张成，而特征向量可以是代数数。

**具体形状**：$k=2$、$d'=1$、$t=1$（$T=\operatorname{span}\{e_1\}$），$Z''=\begin{bmatrix}1&2\\1&1\end{bmatrix}$（特征值 $1\pm\sqrt2$，**无理**）。$U$ 必须是 $Z''$ 的特征线，即 $\operatorname{span}\{(1,\pm\sqrt2{-}1)\}$ 之类——**代数点**。若该层可行，$H$（进而 $R$）就带 $\sqrt2$。

（733 用同一个 $Z''$，但 $d'=k=2$，$U=\mathbb C^2$ 被强制、是合理的，所以不冲突。）

## 结论

$$\boxed{\text{FIND 的"代数性"只在有限层出现；正维层可以要求有理输出}}$$

这与项目早先的经验（350 的"可容许 $v$ 是特征向量"、649/693 的代数特征向量）是同一现象的另一面：**代数数来自"$U$ 被强制进不变子空间"这一类约束**，不是来自纤维本身。

## 对 Paper V 的写法

- 正维层：主张"有理见证 + 多项式位长"（791）；
- 有限层：只能主张"代数见证"，并注明其代数次数可以随 $n$ 增长（$Z''$ 的特征值次数），这正好是 FIND 位复杂度**剩余风险**的唯一来源。

## 相关文件

- [791](791_find_height_bound.md)、[788](788_outer_open_set.md)、[774](774_outer_t_stratification.md)、[350](../../c_stratification/attempts/350_admissible_v_are_eigenvectors.md)、[16 号指针](../../../support/project_management/16_paperV_source_of_truth.md)

## 状态

- 正维层有理见证：**[已证-纸面]**（开集稠密性，标准）；
- 有限层的代数例子：**[构造说明]**（$Z''$ 取 $1\pm\sqrt2$ 的特征值，$U$ 必须是特征线）；
- 未做：把"有限层的代数次数"写成显式界（这是 FIND 位复杂的剩余风险）。
