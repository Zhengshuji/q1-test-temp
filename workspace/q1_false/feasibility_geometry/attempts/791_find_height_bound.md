# 791 FIND 的有理见证有**多项式高度界**（给定有理 $U$）

> 2026-11-28。773 推论 6 说"给定有理 $U$ 且 $\deg g=0$ 时见证可取有理"，但没给"怎么找到、位多大"。本文补上：用 Bézout 分母 $D$ 的零点避让 + 小点引理，见证的坐标可以取在 $\{0,1,\dots,\delta\}$ 里，位长多项式。这闭合 14 号骨架的缺口 §二.3。
> 状态：**[已证-纸面]**（小点引理 + 两处实例化）。

## 小点引理

设 $0\ne D\in\mathbb C[t_1,\dots,t_N]$、$\deg D\le\delta$。则存在 $t\in\{0,1,\dots,\delta\}^N$ 使 $D(t)\ne0$。

**证明**（对 $N$ 归纳）：$N=1$ 时非零多项式至多 $\delta$ 个根，$\{0,\dots,\delta\}$ 有 $\delta+1$ 个点，必有一点非零 ✓。一般 $N$：写 $D=\sum_j D_j(t_1,\dots,t_{N-1})\,t_N^j$，取 $j$ 使 $D_j\ne0$；由归纳取 $t'\in\{0,\dots,\delta\}^{N-1}$ 使 $D_j(t')\ne0$；则 $D(t',t_N)$ 是 $t_N$ 的非零多项式、次数 $\le\delta$，再由 $N=1$ 取 $t_N$ ✓。$\square$

## 实例化到纤维

773 的证明给出：$\deg g=0$ 时存在 $0\ne D\in\mathbb C[t]$ 与 $B_j$ 使

$$\sum_j B_j(t,\lambda)\,f_j(t,\lambda)=D(t),$$

且 $D$ 的 $t$-次数由 $f_j$ 的次数与 Bézout 系数次数控制：$f_j$ 对 $t$ 的次数 $\le d'$、对 $\lambda$ 的次数 $\le d'$；子结式（subresultant）理论给 Bézout 系数是输入系数的多项式、次数 $O(d')$，故

$$\delta:=\deg_t D\ \le\ O(d'^2)\quad(\text{待核：这里的 }O(d')\text{ 来自 subresultant 的系数次数界})\ .$$

> **诚实标注**：$\delta\le\operatorname{poly}(d')$ 这一点只用到"Bézout 系数是系数的多项式且次数有界"，属标准；但具体常数没有逐项核。本文只需要 $\delta$ 是多项式，不依赖具体常数。

由小点引理，取 $t\in\{0,\dots,\delta\}^{q a}$ 即有 $\gcd_\lambda f_j(t,\cdot)=1$，即该纤维点可行。故

$$\boxed{\text{给定有理 }U\text{ 且可行，存在见证 }G'\text{ 使每个坐标是分母为 }O(1)\text{、分子为 }O(\delta)\text{ 的有理数}}$$

（$G'$ 的坐标是 $t$ 的仿射函数，系数来自纤维的基，位长 $\operatorname{poly}(\mathcal L)$。）

## 再升到 $R$

$R$ 由 761 的构造给出：解 $u_i\,[N\ AN]=K_i$（有理系数、有理右端），再取 $L=[H\mid M]$。Cramer/Hadamard 给位长 $\operatorname{poly}(\mathcal L,\log\delta)$。故

$$\boxed{\text{给定有理 }U\text{，}\mathrm{FIND}\text{ 的输出位长是多项式}}$$

——这正是 Paper II 留开的"FIND 位复杂度"的一半（另一半是"找 $U$"）。

## 边界与诚实说明

- 前提是 **$U$ 有理**。若可行的 $U$ 被迫是代数点（例如 $U$ 必须含某个代数特征向量），$G'$ 与 $R$ 可能是代数数——这一点在 773 推论 6 已注明，本文不改变它。
- "找 $U$"（外层）仍未解决；所以这不是"FIND ∈ P"，只是"FIND 的输出不大"。
- 小点引理是标准的（Alon 的"小点"技巧）；这里只把它接到纤维参数上。

## 相关文件

- [773](773_generic_gcd_dichotomy.md)（推论 6）、[761](761_fixed_U_existence.md)、[14 号骨架](../../../support/project_management/14_paper_V_skeleton.md)（缺口 §二.3）

## 状态

- 小点引理：**标准结果**，证明已给；
- 实例化与位长：**[已证-纸面]**（Bézout 次数界见 773/Paper I）；
- 缺口 §二.3（FIND 位长）：**在"$U$ 有理"的前提下闭合**；
- 未做：$U$ 的代数性；"找 $U$"的复杂度。
