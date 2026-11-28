# 784 均匀性观察：整族坏时 $\gcd$ 与纤维参数无关（$h\in\mathbb C[\lambda]$）

> 2026-11-28。783 把"整族坏"分成两类：公共因子与纤维参数无关（统一 $\lambda_0$）／有关（移动根）。本文报告：在两批随机实例里，**所有**整族坏的情形都是统一型；并提出可判死的猜想 (U)。
> 状态：**[精确验证]**（215 个实例的符号 gcd）+ **[猜想]**（U）。

## 做法

$(k,q,d')=(3,3,2)$、$t=2$、$T=\operatorname{span}\{e_1,e_2\}$、$a=1$。随机整数 $Z''$，图卡 $U=\operatorname{row}\begin{bmatrix}1&0&a\\0&1&b\end{bmatrix}$ 的 5 个点。对每个实例，在纤维自己的坐标 $p=(p_0,p_1,p_2)$ 上算

$$g=\gcd_{\mathbb C(p)[\lambda]}(\text{全部 }2\times2\text{ 子式}),$$

然后分类：$\deg g=0$（好）；$\deg g\ge1$ 且 $g$ 不含 $p$（**统一型**）；$\deg g\ge1$ 且 $g$ 含 $p$（**移动根型**）。

## 数据

| 批次 | 种子 | 实例数 | 好 | 统一型坏 | 移动根型坏 |
|---|---|---|---|---|---|
| 1 | 7 | 125 | 113 | 12 | **0** |
| 2 | 99 | 90 | 78 | 12 | **0** |
| 合计 | | 215 | 191 | 24 | **0** |

另：$q=4$ 的 12 个实例全为好（自由行更多，坏例更少），没有可用的坏例。

## 猜想 (U)

$$\boxed{\text{纤维整族坏}\ \Longrightarrow\ g\in\mathbb C[\lambda]\ \ (\text{公共因子与纤维参数无关}).}$$

**更正（同日，ChatGPT 给出反例）：(U) 按原表述是假的。** 取 $k=3$、$q=d'=2$、$T=\operatorname{span}\{e_1,e_2\}$、$U=\operatorname{span}\{e_1,e_3\}$、$H=\begin{bmatrix}1&0&0\\0&0&1\end{bmatrix}$、$Z''=\begin{bmatrix}0&0&1\\0&0&0\\1&0&0\end{bmatrix}$、$G'=\begin{bmatrix}p_0&0&0\\p_1&0&0\end{bmatrix}$，则

$$P=\begin{bmatrix}\lambda-p_0&0&-1\\-1-p_1&0&\lambda\end{bmatrix},\qquad g=\lambda^2-p_0\lambda-(1+p_1),$$

**$g$ 依赖 $p$**（移动根），且没有固定的 $\lambda_0$ 使 $P(\lambda_0)$ 恒降秩。注意这里 $q=d'=2$——正是 586/779 说的"方阵铅笔必有害"的情形。

### 修正后的猜想 (U′)（ChatGPT 给的证明）

设纤维扰动是**秩一**的：$P(p,\lambda)=\lambda X-B_0-p\,w^{\mathsf T}$，$X\in\mathbb C^{q\times d'}$ 列满秩、$w\in\mathbb C^{d'}\setminus\{0\}$、$p_0,\dots,p_{q-1}$ 代数独立。则

$$\boxed{q>d'\ \Longrightarrow\ \bigl(\deg_\lambda g\ge1\ \Rightarrow\ g\in\mathbb C[\lambda]\bigr).}$$

**证明**（维数）：设 $\alpha$ 是公共根、$v\ne0$ 满足 $(\alpha X-B_0-pw^{\mathsf T})v=0$。

- 若 $w^{\mathsf T}v\ne0$，则 $p=\dfrac{(\alpha X-B_0)v}{w^{\mathsf T}v}$——对固定的 $(\alpha,[v])\in\mathbb P^1\times\mathbb P^{d'-1}$，$p$ **被唯一确定**。于是坏集在 $p$-方向的维数 $\le d'<q$，不可能投影满 $q$ 维的 $p$-空间（$p_i$ 代数独立）。
- 故只能 $w^{\mathsf T}v=0$ 且 $(\alpha X-B_0)v=0$——这两个条件不含 $p$，给出固定的 $\lambda_0$ 与 $v_0$，使 $P(p,\lambda_0)v_0=0$ 对所有 $p$ 成立。

即坏集含柱面 $\{\lambda=\lambda_0\}$，故公共根都是常数，$g\in\mathbb C[\lambda]$。$\square$

### 与本轮 215 例数据的关系

我的纤维参数化把 $p_i$ 放在**同一列**（第 1 列）上，所以确实满足"秩一扰动"假设，且 $q=3>d'=2$。于是 24/24 全为统一型**不是数值巧合，而是 (U′) 的推论** ✓。

## 为什么这条重要

若 (U) 成立，外层就分成两块互不纠缠的条件：

$$\mathrm{DEC}\iff\exists U:\ \underbrace{\text{避开"统一 }\lambda_0\text{ 的列依赖"}}_{\text{代数条件，可分类}}\ \wedge\ \underbrace{\deg_\lambda g_U=0}_{\text{泛点判据（773）}} .$$

第一块是**闭条件**（列依赖是行列式条件），第二块是**开条件**（$g=1$ 是开集）。这正好是"闭 × 开 = 构造集"的标准形状，可以用有限个图卡上的线性代数处理——而不是原来那种"$\exists U$ + 符号 gcd"的整体。

## 尝试证明 (U)（已被 (U′) 取代）

原思路（失败）：若 $\lambda^*(p)$ 随 $p$ 移动，则 $B=\{(p,\lambda):\operatorname{rank}P<d'\}$ 在 $p$-方向的纤维是"移动的点"，需要 $\dim B\ge\dim p$ 且投影主导——当时没找到矛盾。

现在的结论：矛盾的钥匙是**秩一扰动 + $q>d'$**。(U′) 的维数论证说明：秩一情形下移动根不可能存活；而 $q=d'$（方阵）时移动根可以存活（上面的 $g=\lambda^2-p_0\lambda-1-p_1$）。

**剩下的开放**：$a\ge2$（每行的纤维方向不止一个坐标，扰动不再是秩一）时，(U′) 的类比是否成立？这是下一步该判的。

## 相关文件

- [783](783_column_drop_criterion.md)、[782](782_g2_refuted_observer_level.md)、[773](773_generic_gcd_dichotomy.md)

## 状态

- 数据：**[精确验证]**（215 例，两批独立种子）；
- (U)：**[猜想]**，判死条件已写；
- 证明：**未成**（已记录卡点：坏集可以是一个投影主导的 $\dim p$ 维簇）。
