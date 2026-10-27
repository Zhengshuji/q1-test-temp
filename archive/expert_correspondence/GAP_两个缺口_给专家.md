# 最小增广行数问题中的两个技术缺口

> **本文档自足**：所有定义、定理、验证方式都在文中，不需要任何外部文件或脚本。
> 目的是把问题准确地描述出来，便于请教。若您只想知道"要回答什么"，请直接看 §4.5 与 §5.6。

---

## 摘要

给定线性时不变系统 $(A,C,L_0)$，要找行数最少的 $R$ 使 $L=[L_0;R]$ 满足两条代数条件
$(5a)$、$(5b)$（下文给出）。这个问题来自"最小阶功能观测器"，其复杂度（是否 NP-hard）是开问题。

我把它约化为：**在一个 $d$ 维空间里，找包含两个给定向量的、维数最小的"几乎不变子空间"，
且它必须能"抬升"（$(b)$-liftable）**。

在这个框架下，我得到：

$$\text{最小行数}\ q_{\min}=\begin{cases}2 & \text{（P7 成立时，已有多项式判据）}\\[2pt]
\max(3,\ d+2-p) & \text{（否则，猜想）}\end{cases}$$

其中 $d=\dim\ker[C;CA]$、$p=\operatorname{rank}(R_0)\le d$ 是由 $(A,C)$ 决定的整数。

**这个闭式的下界已经证明**；**上界有显式构造**。剩下的两个缺口：

| | 缺什么 | 性质 |
|---|---|---|
| **Gap 1** | 证明"非饱和的 lift 不存在"（等价于下界） | 需要新想法；我试过 4 条路线都失败 |
| **Gap 2** | 证明显式构造给出的一个子空间总是合法的（"循环向量"条件） | 一条具体的代数条件；51 个测试点全过 |

若两个缺口都补上，则 $q_{\min}$ 多项式可算，**原问题（NP-hard）的答案为否**。

---

## 1. 问题

设 $A\in\mathbb{R}^{n\times n}$、$C\in\mathbb{R}^{p\times n}$（满行秩）、$L_0\in\mathbb{R}^{r\times n}$。
要找 $R\in\mathbb{R}^{k\times n}$ 使 $L=\begin{bmatrix}L_0\\R\end{bmatrix}$ 满足

$$(\mathrm{5a})\quad \operatorname{rank}[LA;L;CA;C]=\operatorname{rank}[L;CA;C],$$
$$(\mathrm{5b})\quad \operatorname{rank}[\lambda L-LA;CA;C]=\operatorname{rank}[L;CA;C],\qquad\forall\lambda\in\mathbb{C}.$$

**问**：最小的 $k$（等价地，$L$ 的最小行数 $q=k+r$）是多少？它是否多项式时间可算？

---

## 2. 约化与记号

令 $K=\ker[C;CA]$（维数 $d$），取基 $N\in\mathbb{R}^{n\times d}$（满列秩）。定义

$$A':=(N^{\mathsf T}N)^{-1}N^{\mathsf T}AN\in\mathbb{R}^{d\times d},\qquad
R_0:=AN-NA'\in\mathbb{R}^{n\times d},$$

$$S:=\operatorname{row}(R_0)\subseteq\mathbb{R}^d,\qquad p:=\operatorname{rank}(R_0)=\dim S .$$

记 $\alpha_0:=L_0N\in\mathbb{R}^d$、$\beta_0:=L_0AN\in\mathbb{R}^d$。注意 $\beta_0=\alpha_0A'+L_0R_0$。

对任意 $q$ 行的矩阵 $L$，令

$$M:=LN\in\mathbb{R}^{q\times d},\quad F:=LAN\in\mathbb{R}^{q\times d},\quad
\rho:=\operatorname{rank}M,\quad \mathcal A:=\operatorname{row}(M)\subseteq\mathbb{R}^d .$$

则（这是标准代数，可直接验证）

$$(\mathrm{5a})\iff \exists\,\Lambda\in\mathbb{R}^{q\times q}:\ F=\Lambda M,$$
$$(\mathrm{5b})\iff \operatorname{rank}(\lambda M-F)=\rho\quad\text{对所有}\ \lambda\in\mathbb{C}.$$

**可行性已完全解决**：存在 $L\supseteq L_0$ 满足 $(5a)\wedge(5b)$ 当且仅当

$$\alpha_0\in V:=\langle\operatorname{row}R_0\rangle_{A'}\quad(\text{row}(R_0)\ \text{在}\ A'\ \text{下的闭包}).$$

所以下面只关心**行数最小化**。

（一个有用的引理：$\operatorname{row}[C;CA]\to S,\ k\mapsto kR_0$ 是**满射**。证明：对任意 $s=xR_0$，
取 $\ell:=x-xN(N^{\mathsf T}N)^{-1}N^{\mathsf T}$，则 $\ell N=0$ 且 $\ell AN=xAN-xNA'=xR_0=s$。）

---

## 3. 两条已证定理（本文后面要用）

**定理 A（维数恒等式）**　设 $\mathcal A=\operatorname{row}(M)$ 是一个解的行空间。令

$$V_{\mathcal A}:=\{\ell\in\mathbb{R}^n:\ \ell N\in\mathcal A,\ \ell AN\in\mathcal A}\}\quad(\text{线性子空间}).$$

若 $\dim V_{\mathcal A}=n-2(d-\rho)$，则

$$\dim\{\ell N:\ \ell\in V_{\mathcal A}\}\ =\ 2\rho-d+p-|\mathcal A\cap S| .$$

*证明要点*：$\ell\mapsto\ell N$ 在 $V_{\mathcal A}$ 上的核是 $\{k\in\operatorname{row}[C;CA]:kR_0\in\mathcal A\}$，
它的维数是 $(n-d-p)+|\mathcal A\cap S|$（用上面的满射引理）；再用 $\dim V_{\mathcal A}=n-2(d-\rho)$ 相减。

**推论**：$\rho\ \ge\ d-p+|\mathcal A\cap S|$。

**定理 B（交非空）**　任何解都有 $\mathcal A\cap S\ne0$，从而 $\rho\ge d-p+1$。

*证明*：设 $\mathcal A\cap S=0$。定义 $\Lambda_{\mathcal A}:\mathcal A\to\mathcal A$ 为 $\ell N\mapsto\ell AN$（$\ell\in V_{\mathcal A}$）。
它是**单值**的：若 $\ell_1N=\ell_2N$，则 $(\ell_1-\ell_2)N=0$，于是 $(\ell_1-\ell_2)AN=(\ell_1-\ell_2)R_0\in S$，
而它又在 $\mathcal A$ 里，故为 $0$。于是 $F=M\Lambda_{\mathcal A}$，$\lambda M-F=M(\lambda I-\Lambda_{\mathcal A})$；
$\Lambda_{\mathcal A}$ 在 $\mathbb{C}$ 上有特征对 $(\lambda_0,v)$，$v\in\mathcal A=\operatorname{im}M$，
故 $\operatorname{rank}(\lambda_0M-F)\le\rho-1<\rho$，$(b)$ 失败。

---

## 4. Gap 1（下界）

### 4.1 陈述

$$\boxed{\ \textbf{若存在解，且}\ \mathcal A+S\ne\mathbb{R}^d,\ \textbf{则存在一个}\ \rho=1\ \textbf{的解。}\ }$$

（$\rho=1$ 的解即"P7"情形；它已有独立的多项式判据。）

### 4.2 为什么它就是下界

$$\dim(\mathcal A+S)=\rho+p-|\mathcal A\cap S|\ \Longrightarrow\ \Big[\rho\ge d-p+|\mathcal A\cap S|\iff\mathcal A+S=\mathbb{R}^d\Big]$$

所以"**每个解的 $\mathcal A$ 都满足 $\mathcal A+S=\mathbb{R}^d$**"与"$\rho\ge d-p+|\mathcal A\cap S|$"是同一件事。
Gap 1 说的是后者（在 $\rho\ge2$ 时）。

**它不是平凡的**：$\rho=1$ 的解取 $\mathcal A=\operatorname{span}\{\alpha_0\}$，此时
$\dim(\mathcal A+S)\le 1+p\le d$，可以**严格小于** $d$。所以命题的实际内容是
"**非饱和的 lift 必可压到一行**"。

### 4.3 证据（数值，不是证明）

| 搜索 | 规模 | 结果 |
|---|---|---|
| $\mathcal A\supseteq S$ 的平面（$|\mathcal A\cap S|=p$）| 25 个 $\mathcal A$ × 3 个 $q$ | 全部不可行 |
| $\mathcal A=S$（构造使 $\alpha_0,\beta_0\in S$）| 2 实例 | 全部不可行 |
| P7 假实例上系统扫描（$\mathcal A=S$、$S+e$、$\operatorname{span}\{\alpha_0,\beta_0\}$）| 12 次 | 全部不可行 |

**从未见过一个 $\mathcal A+S\ne\mathbb{R}^d$ 的解（$\rho=1$ 的 P7 分支除外）。**

### 4.4 试过并失败的路线

1. **在 $\lambda=c$ 处降秩**（$c$ 由 $\beta_0=c\alpha_0$ 定义）：只在 $\beta_0\parallel\alpha_0$ 时存在 $c$；
2. **预设 $\Lambda_{\mathcal A}$ 幂零**：实测真实解的 $\Lambda_{\mathcal A}$ **满秩**；
3. **猜 $\Lambda_{\mathcal A}$ 的特征多项式**：10 个解的特征多项式**互不相同**，它不是不变量；
4. **用 $w\perp\mathcal A+S$ 做投影压缩**：能得到 $w\perp\mathcal A$、$w\perp S$、$w\perp\mathcal A\mathcal A'$、$Mw=0$、$M(A'w)=0$，
   但没能把 $(\mathcal L,\Lambda,w)$ 变成一行。

**我认为的困难**：定理 B 靠"$\mathcal A\cap S=0$ 时 $\Lambda_{\mathcal A}$ 单值"。
而 $\mathcal A\cap S\ne0$ 时它只是**多值**（歧义落在 $\mathcal A\cap S$ 里），多值性正是允许 $(b)$ 成立的原因。
Gap 1 相当于说"**多值性只要维数 $\ge2$ 就救不活 $(b)$**"。

### 4.5 我要的答案

1. 一个证明：从 $(\mathcal L,\Lambda)$ 与 $0\ne w\perp\mathcal A+S$ 构造一个 $\rho=1$ 的解；
2. 一个反例：显式的 $(A,C,L_0)$ 与一个解，$\mathcal A+S\ne\mathbb{R}^d$ 且 $\rho\ge2$；
3. 或指出它等价于某个标准问题（例如 almost invariant subspace 的最小维数问题）。

---

## 5. Gap 2（上界）

### 5.1 构造

固定 $\mathcal A$ 满足

$$\dim\mathcal A=\rho=d+1-p,\qquad \mathcal A\supseteq\operatorname{span}\{\alpha_0,\beta_0\},\qquad \dim(\mathcal A\cap S)=1 .$$

（存在性：$\operatorname{span}\{\alpha_0,\beta_0\}+S$ 的维数 $\le p+2<d$，补几个一般方向即可。）

取 $\mathcal A$ 的基 $v_1=\alpha_0,v_2,\dots,v_\rho$，取 $0\ne l\in L:=\mathcal A\cap S$，记 $N^{+}=(N^{\mathsf T}N)^{-1}N^{\mathsf T}$。

> **S1** 对每个 $i$，分解 $v_iA'=a_i+s_i$，其中 $a_i\in\mathcal A$、$s_i\in S$（存在，因 $\mathcal A+S=\mathbb{R}^d$）。
>
> **S2** 令 $\Lambda v_i:=a_i$（把 $L$-自由度取 $0$）。
>
> **S3** 解 $k_i\in\mathbb{R}^n$：
> $$k_iN=0\quad\text{且}\quad k_iR_0=\Lambda v_i+c_i\,l-v_iA'-v_iN^{+}R_0,$$
> 其中 $c\in\mathbb{R}^\rho$ 任意（如 $c=(1,1,0,\dots)$）。
>
> **S4** $\ell_i:=v_iN^{+}+k_i$，$L^{*}:=\begin{bmatrix}L_0\\ \ell_1\\ \vdots\\ \ell_\rho\end{bmatrix}$（共 $q=\rho+1$ 行）。

**S3 可解**：右边逐项属于 $S$，而 $\{k:kN=0\}\to S$ 满射（§2 的引理）。
**$(a)$ 自动**：$\ell_iN=v_i$，故 $f_i=\Lambda v_i+c_il\in\mathcal A=\operatorname{row}M$。

### 5.2 $(b)$ 化简

$F=M\Lambda+l\,c^{\mathsf T}$，故在 $\Lambda$ 的特征值 $\lambda_i$ 处

$$\text{row space}\big(M(\lambda_iI-\Lambda)-l\,c^{\mathsf T}\big)
=\underbrace{(\lambda_iI-\Lambda)(\mathcal A)}_{=:H_i,\ \dim=\rho-1}+\langle l\rangle$$

$$\boxed{\ (b)\iff l\notin H_i\quad\text{对每个特征值}\ \lambda_i\ }$$

（与 $c$ 无关，只要 $c\ne0$。）

### 5.3 剩下的条件

> **要证**：对上述 $\Lambda$ 与 $l$，$l\notin\operatorname{im}(\lambda_iI-\Lambda)$ 对 $\Lambda$ 的每个特征值成立。
> 等价地：$l$ 是 $\Lambda^{\mathsf T}$ 的**循环向量**（每个左特征向量 $\phi_i$ 满足 $\phi_i\cdot l\ne0$）。

### 5.4 证据

| 检验 | 规模 | 结果 |
|---|---|---|
| 随机 $(\eta,c)$（$\eta$ 是 S2 里可选的 $L$-修正）| 12 | **12/12** |
| 固定 $(\eta,c)\in\{0,1\}^3\times\{0,1\}^3$ | 25 | **25/25** |
| 固定 $\eta=(1,1,0)$、$c=(1,1,0)$，跨实例 | 6 实例 | **6/6** |
| $\eta=0$、$c=(1,1,0)$ | 8 实例 | **8/8** |
| Krylov 矩阵 $[l_c;l_c\Lambda;l_c\Lambda^2]$ 的秩 | 4 实例 | **3（满）** |

（全部精确有理数；$(b)$ 用 $\rho$ 阶子式的 gcd 判定，不用随机 $\lambda$ 采样。）

### 5.5 为什么它不平凡

$\Lambda$ 由 $(A',\mathcal A)$ **决定**，不是可选的。"$l$ 恰好是循环向量"是关于 $(A,C,L_0)$ 的一条代数条件。
若 $\Lambda$ 有两个左特征向量 $\phi_1,\phi_2$ 都垂直于 $l$，则 $l\in H_1\cap H_2$，$(b)$ 在两个特征值处同时失败。
这可能在 $l$ 与 $\mathcal A$ "位置特殊"时发生。

### 5.6 我要的答案

1. 证明 $l$ 总是循环向量（或给出使它成立的条件）；
2. 反例：使 $l\in H_i$ 对某个特征值成立；
3. 或指出它等价于某个已知概念（如 PBH 型可控性条件）。

---

## 6. 一个可直接用的测试实例

取 $n=8$、$p=2$，则 $d=4$、$\dim S=2$。**$\rho=d+1-p=3$，预测 $q_{\min}=4$。**

$$A=\begin{bmatrix}
0&0&-1&0&1&0&0&0\\
0&0&1&-1&1&-1&0&-1\\
-1&1&0&1&1&1&-1&0\\
-1&1&-1&1&0&0&1&-1\\
0&0&0&1&1&-1&1&0\\
0&1&0&-1&1&-1&-1&1\\
0&1&1&1&-1&1&0&0\\
-1&1&0&1&-1&-1&1&-1
\end{bmatrix},\quad
C=\begin{bmatrix}-1&-1&1&0&-1&-1&0&1\\ 0&-1&0&1&0&1&-1&1\end{bmatrix},\quad
L_0=\begin{bmatrix}0&1&-1&1&1&1&0&0\end{bmatrix}.$$

对这个实例：$\alpha_0=(13/10,-2/5,1/20,4/5)$、$\beta_0=(2,-3,1,0)$，
$S$ 的基为 $(1,0,-535/1162,56/83)$、$(0,1,-667/581,36/83)$。

按 §5.1 的 S1–S4（取 $\eta=0$、$c=(1,1,0)$）可得到一个 4 行的 $L^{*}$，其 $\operatorname{rank}(LN)=3$ 且 $(5a)\wedge(5b)$ 成立。

（我另有 8 个 $n\le8$ 的实例，行为相同。）

---

## 7. 这两个缺口的意义

$$\text{Gap 1}+\text{Gap 2}\ \Longrightarrow\ q_{\min}=\max(3,\ d+2-p)\ \Longrightarrow\ q_{\min}\in\mathrm{P}\ \Longrightarrow\ \textbf{原问题（NP-hard）为假}.$$

单独看：

- **Gap 1** 是"**最小维数的几乎不变子空间**"问题的一个具体形态（$S=\operatorname{row}(R_0)$，
  即几乎 $A'$-不变；这与 Willems 的 almost controlled invariant subspace 同族，只是把 $\operatorname{im}B$ 换成 $S$）；
- **Gap 2** 是一个**循环向量**条件，很可能与 PBH 型的可控性判据同源。

两者都可以独立回答——这也是我把它们分开写的原因。
