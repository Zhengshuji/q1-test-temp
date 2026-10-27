# MIN-ROWS：成果、反例、瓶颈与具体问题（第三版）

> 本版按第二轮专家审阅修正：改写定理 8（限定在 $\dim(\mathcal V\cap\mathcal J)=m$ 的层上）；把 $(5b)$ 的表述换成商空间矩阵铅笔；采纳 $\rho^*=0$ 的简化判据；补入专家给出的两个反例（$q=d,c\ge1$ 可行；$\rho<d$ 且 $A\ne0$）。

## 0. 问题与记号

给定 $A\in\mathbb C^{n\times n}$、$C\in\mathbb C^{p\times n}$（$\operatorname{rank}C=p$）、$L_0\in\mathbb C^{r\times n}$（$\operatorname{rank}L_0=r$）。**求未知矩阵 $R$**，令

$$L=\binom{L_0}{R},\quad q=\operatorname{rank}L,\quad \mathcal V=\operatorname{row}(L),\quad \mathcal J=\operatorname{row}[C;CA],\quad j=\dim\mathcal J,\quad d=n-j,$$

满足

$$\text{(5a)}\ \operatorname{rank}[\mathcal LA;\mathcal L;CA;C]=\operatorname{rank}[\mathcal L;CA;C],\qquad \text{(5b)}\ \operatorname{rank}[\lambda\mathcal L-\mathcal LA;CA;C]=\operatorname{rank}[\mathcal L;CA;C]\ \ \forall\lambda\in\mathbb C,$$

并使 $q$ 最小。记

$$c=\dim(\mathcal V\cap\mathcal J),\quad c_0=\dim(\operatorname{row}(L_0)\cap\mathcal J),\quad m=\max(c_0,1),\quad \rho=\operatorname{rank}(\mathcal VN)\ (N\ \text{为}\ \ker[C;CA]\ \text{的基}),$$

$$\varepsilon=\mathbf 1[L_0\ \text{不可行}],\qquad \rho^*=\min_{\mathcal V\ \text{可行}}\rho,\qquad S=\operatorname{row}(L_0).$$

---

## 1. 已证

**定理 1**（$(5b)$ 的交维数刻画）. 令 $F_\lambda=\{v:v(\lambda I-A)\in\mathcal J\}$（**原像**，不假定可逆）。则

$$(\lambda I-A)\mathcal V\cap\mathcal J=(\lambda I-A)(\mathcal V\cap F_\lambda),$$

$$(5b)\iff\dim(\mathcal V\cap F_\lambda)=\dim(\mathcal V\cap\mathcal J)\quad\forall\lambda\in\mathbb C .$$

*证明*：包含关系两个方向由定义直接给出。维数：$v\mapsto v(\lambda I-A)$ 在 $\mathcal V$ 上的核为 $\mathcal V\cap E_\lambda^{\mathrm L}$（维数 $e_\lambda$），限制在 $\mathcal V\cap F_\lambda$ 上核仍是它。故

$$\dim\big((\lambda I-A)\mathcal V+\mathcal J\big)=(q-e_\lambda)+j-\big(\dim(\mathcal V\cap F_\lambda)-e_\lambda\big)=q+j-\dim(\mathcal V\cap F_\lambda),$$

与 $\dim(\mathcal V+\mathcal J)=q+j-\dim(\mathcal V\cap\mathcal J)$ 相等即得。$\square$

**定理 2**（商空间矩阵铅笔）. 令 $\pi:\mathbb C^{1\times n}\to\mathbb C^{1\times n}/\mathcal J$ 为商映射，$L$ 为 $\mathcal V$ 的行基。则

$$Q_{\mathcal V}(\lambda)=\lambda\,\pi(L)-\pi(LA)$$

是 $q\times d$ 的矩阵铅笔，且

$$\boxed{\ (5b)\iff\operatorname{rank}Q_{\mathcal V}(\lambda)=\rho=q-c\quad\forall\lambda\ }$$

*证明*：$\ker Q_{\mathcal V}(\lambda)=\{x\in\mathcal V:\pi(\lambda x-xA)=0\}=\mathcal V\cap F_\lambda$，故 $\operatorname{rank}Q_{\mathcal V}(\lambda)=q-\dim(\mathcal V\cap F_\lambda)$；由定理 1 得证。$\square$

**这个表述不需要 $A$ 可对角化，也不需要 $(\lambda I-A)^{-1}$**，因此 $\lambda\in\sigma(A)$ 处的维数跳变不构成障碍。

**定理 3.** 可行 $\mathcal V$ 满足 $\rho\le d$、$c\ge1$、$q\le d+c$。

*证明*：由定理 1，$c=\dim(\mathcal V\cap F_\lambda)$，$F_\lambda$ 为 $j$ 维，故 $c\ge\max(0,q+j-n)=\max(0,q-d)$。$\square$

**定理 4.** $q\ge\rho+1$。

*证明*：若 $q=\rho$，则 $\mathcal V\cap\mathcal J=0$，$A$ 诱导 $\varphi:\mathcal V\to\mathcal V$；其特征值 $\lambda$ 与特征向量 $v$ 给 $(\lambda I-A)v\in\mathcal J$，与 $(5b)$ 矛盾。$\square$

**定理 5.** $q\ge\rho+\max(c_0,1)$，从而 $q_{\min}\ge\max(r+\varepsilon,\rho^*+1)$。

*证明*：$\operatorname{rank}(L_0N)=r-c_0$（因 $\ker(L_0N)=S\cap\mathcal J$），代入秩次可加得 $q\ge\rho+c_0$，与定理 4 合并。又 $q=r$ 时唯一候选 $\mathcal V=S$，不可行则 $q\ge r+1$。$\square$

**定理 6.** $q=d$ 且 $c=0$ 时不可行。

*证明*：$\mathcal V$ 是 $\mathcal J$ 的补空间，$\pi|_{\mathcal V}$ 同构，$\det Q_{\mathcal V}(\lambda)\propto\det(\lambda I_{\mathcal V}-\Lambda_{\mathcal V})$ 是首一 $d$ 次多项式，必有根。$\square$

**注意**：$c\ge1$ 时此论证失效，且**结论也是错的**——见 §2.3。

**定理 7.** $\rho^*=0\iff S\subseteq\mathcal J$ 且 $SA\subseteq\mathcal J$。

*证明*：若 $\rho=0$，则 $\mathcal V\subseteq\mathcal J$，$(5a)$ 要求 $\mathcal VA\subseteq\mathcal J$，故 $S\subseteq\mathcal J$、$SA\subseteq\mathcal J$。反之取 $\mathcal V=S$，则 $(5a)$ 成立，且 $\lambda L-LA$ 全部落在 $\mathcal J$ 里（因 $S\subseteq\mathcal J$ 与 $SA\subseteq\mathcal J$），$(5b)$ 成立。$\square$

**定理 8**（修正版，固定交维数层上的开性）. 令 $m=\max(c_0,1)$、$q=d+m$，并限制在参数层

$$\mathcal L=\Big\{\mathcal V:\ \mathcal V\supseteq S,\ \dim\mathcal V=q,\ \dim(\mathcal V\cap\mathcal J)=m\Big\}.$$

则：

(i) 该层上 $\dim(\mathcal V+\mathcal J)=q+j-m=n$，故 $\mathcal V+\mathcal J=\mathbb C^n$，$(5a)$ **自动成立**；

(ii) 该层上 $\rho=q-c=d$，故 $(5b)\iff\operatorname{rank}Q_{\mathcal V}(\lambda)=d\ \forall\lambda$，等价于 $Q_{\mathcal V}$ 的 $\binom{q}{d}$ 个 $d\times d$ 极大子式**无公共根**，即它们的最大公因式为常数。

*修正说明*：原文写"$q=d+m$ 时 $\mathcal V+\mathcal J=\mathbb C^n$"，这需要 $c=m$；若 $c>m$ 则不成立。另外，"结式非零"不是正确的等价表述——多个多项式可以两两有公共根而无共同根，正确判据是最大公因式（或 Bézout 矩阵）。

---

## 2. 反例

**2.1 旧公式 $q_{\min}=\max(r,\rho^*+1)$ 为假。**

$n=5$、$p=2$、$r=2$、$d=1$、$c_0=2$（$L_0\subseteq\mathcal J$）：

$$A=\begin{pmatrix}5&3&5&4&2\\0&1&3&0&6\\2&5&6&2&2\\3&6&4&0&6\\0&6&5&3&1\end{pmatrix},\quad
C=\begin{pmatrix}5&5&1&3&6\\6&0&4&4&1\end{pmatrix},\quad
L_0=\begin{pmatrix}1&0&0&0&-\frac{9869}{14034}\\0&1&0&0&\frac{2040}{2339}\end{pmatrix},$$

$$q_{\min}=3,\qquad\rho^*=1,\qquad\max(r,\rho^*+1)=2 .$$

该反例中 $\operatorname{rank}(L_0N)=0<r$，旧公式**违反定理 5**。

**2.2 $q_{\min}=d+\max(c_0,1)$ 为假。**

$A=0$、$C=(1,0,\dots,0)$、$L_0=C$：$\mathcal J=\operatorname{row}(C)$、$j=1$、$d=n-1$，$\mathcal V=L_0$ 可行，故 $q_{\min}=r$，而公式给 $n$。

**2.3 $q=d$、$c\ge1$ 可以可行（定理 6 不能推广）。**

$n=4$、$A=0$、$C=[I_3\mid 0]$、$L_0=(1,0,0,0)$：$\mathcal J=\operatorname{span}\{e_1,e_2,e_3\}$、$j=3$、$d=1$。取 $\mathcal V=\operatorname{span}\{e_1\}$，则 $q=1=d$、$c=1$，$(5a)$ 自动，且 $\lambda L-LA=\lambda L\in\mathcal J$ 对所有 $\lambda$，故 $(5b)$ 成立。

**2.4 $\rho<d$ 可以在 $A\ne0$、$\mathcal J$ 非 $A$-不变时出现。**

$A$ 为 $4\times4$ 幂零 Jordan 块（$e_i\mapsto e_{i+1}$）、$C=L_0=(1,0,0,0)$，则 $CA=(0,1,0,0)$，$\mathcal J=\operatorname{span}\{e_1,e_2\}$、$j=2$、$d=2$。取 $\mathcal V=\operatorname{span}\{e_1\}$：$e_1A=e_2\in\mathcal J$，且 $\lambda e_1-e_2\in\mathcal J$ 对所有 $\lambda$，故可行，而

$$q=1,\qquad c=1,\qquad \rho=0<d=2 .$$

且 $e_2A=e_3\notin\mathcal J$，所以 $\mathcal J$ 不是 $A$-不变的。

$$\boxed{\ \rho^*\ \text{不能由}\ d\ \text{决定；它依赖}\ S\ \text{与}\ A\ \text{在}\ \mathcal J\ \text{上的具体作用}\ }$$

---

## 3. 夹逼与猜想

$$\boxed{\ \max\big(r+\varepsilon,\ \rho^*+1\big)\ \le\ q_{\min}\ \le\ \max\big(r+\varepsilon,\ d+m\big),\qquad m=\max(c_0,1)\ }$$

左边已证（定理 5）。右边：$q=d+m$ 层上 $(5a)$ 自动、$(5b)$ 是开条件（定理 8），但**开集的非空性未证**——见 §4。

**猜想**

$$\boxed{\ q_{\min}=\max\big(r+\varepsilon,\ \rho^*+1\big)\ }$$

---

## 4. 唯一的核心瓶颈：开集的非空性

固定 $A,\mathcal J,S$，令 $m=\max(c_0,1)$、$q=d+m$，参数层 $\mathcal L$ 如定理 8。定义坏集

$$\mathfrak B=\Big\{\mathcal V\in\mathcal L:\ \operatorname{rank}Q_{\mathcal V}(\lambda)<d\ \text{对某个}\ \lambda\in\mathbb C\Big\}.$$

$$\boxed{\ \textbf{要证：}\mathfrak B\ne\mathcal L\ }$$

**已知**：

- $\mathfrak B$ 是闭集（投影自关联簇 $\mathfrak I=\{(\mathcal V,\lambda):\operatorname{rank}Q_{\mathcal V}(\lambda)<d\}$）；
- 46 个随机实例、每例 8 个随机 $\mathcal V$，全部落在 $\mathcal L\setminus\mathfrak B$（即全部可行）；
- 所以 $\mathfrak B$ 是**真**子集的可能性很高，但没有证明。

**困难**：不能套用"任意 $d\times q$ 矩阵满秩集合的余维"，因为 $Q_{\mathcal V}$ 由同一个 $A$、固定的 $\mathcal J$ 和受约束的 $\mathcal V$ 共同决定，不是任意铅笔。

**可尝试的路径**：证明 $\dim\mathfrak I<\dim\mathcal L$。$\mathfrak I\to\mathbb C$（$\lambda$ 投影）的纤维是每个 $\mathcal V$ 上"$\operatorname{rank}<d$"的集合，而 $\lambda$ 只有一维；若每个纤维的余维 $\ge2$，则 $\dim\mathfrak I\le\dim\mathcal L-2+1<\dim\mathcal L$。

---

## 5. 其它未决问题

**$\rho^*$ 的刻画**：已有精确但仍是优化型的表述

$$\rho^*=\min_{\mathcal V\ \text{可行}}\operatorname{rank}\big(\pi|_{\mathcal V}\big),$$

以及在 $(5a)$ 下 $(5b)\iff\operatorname{rank}(\lambda P_{\mathcal V}-B_{\mathcal V})=\operatorname{rank}P_{\mathcal V}\ \forall\lambda$（$P_{\mathcal V}=\pi|_{\mathcal V}$、$B_{\mathcal V}=\pi\circ A|_{\mathcal V}$）。尚无可算的闭式。$\rho^*=0$ 的判据已由定理 7 给出。链式交集 $\bigcap_k\{v:vA^k\in\mathcal J\}$ 刻画 $\mathcal J$ 内的 $A$-不变结构，但目前没有依据认为它单独决定 $\rho^*$。

**复杂度**：即使猜想成立，$q_{\min}$ 的可算性仍取决于 $\rho^*$ 的优化复杂度。

---

## 6. 具体问题

**Q1** 定理 8 的修正版是否已正确？（限定在 $c=m$ 的层；用最大公因式而非结式。）

**Q2** §4 的非空性：$\mathfrak B\ne\mathcal L$ 如何证？$\dim\mathfrak I<\dim\mathcal L$ 这条路线是否可行？需要对 $Q_{\mathcal V}$ 的"受约束铅笔"结构做哪些额外估计？

**Q3** 是否有 $\mathfrak B=\mathcal L$ 的情形？即：是否存在 $(A,C,L_0)$ 使 $q=d+m$ 层完全不可行？（此时上界必须提高。）

**Q4** $\rho^*$ 是否有可算的刻画？定理 7 处理了 $\rho^*=0$；$\rho^*\in(0,d)$ 的一般情形是否对应某个"$\mathcal J$ 与 $A$ 的部分对齐"的可算量？

**Q5** 若 $r+\varepsilon>d+m$，上界 $\max(r+\varepsilon,d+m)$ 中的第二项不适用（$q\ge r$ 层的 $c$ 会不同）。此时应如何取得上界？

**Q6** 公式 $q_{\min}=\max(r+\varepsilon,\rho^*+1)$ 或其等价形式是否已见于最小阶功能观测器文献（Fernando 的系列工作、Darouach–Fernando 2025 等）？需要逐项核对：最小化对象（$\operatorname{rank}L$ vs 动态阶数）、是否固定 $L_0$、$\mathcal J$ 的具体形式、以及是否含 $\rho^*$ 型的优化量。
