# MIN-ROWS：工作总结、当前障碍与拟定方向

## 0. 问题

给定 $A\in\mathbb R^{n\times n}$、$C\in\mathbb R^{p\times n}$（$\operatorname{rank}C=p$）、$L_0\in\mathbb R^{r\times n}$（$\operatorname{rank}L_0=r$）。

$$L=\begin{pmatrix}L_0\\R\end{pmatrix}\in\mathbb R^{q\times n},\quad \operatorname{rank}L=q,\quad \mathcal V=\operatorname{row}(L),\quad \mathcal J=\operatorname{row}[C;CA],\quad K=\ker[C;CA].$$

$$\text{(5a)}\quad \operatorname{rank}[\mathcal LA;\ \mathcal L;\ CA;\ C]=\operatorname{rank}[\mathcal L;\ CA;\ C],$$
$$\text{(5b)}\quad \operatorname{rank}[\lambda\mathcal L-\mathcal LA;\ CA;\ C]=\operatorname{rank}[\mathcal L;\ CA;\ C]\qquad\forall\lambda\in\mathbb C.$$

**MIN-ROWS**：给定 $(A,C,L_0)$，**求未知矩阵 $R$**（从而 $L=\binom{L_0}{R}$、$\mathcal V=\operatorname{row}(L)$），使其行数 $q$ 最小且满足 $(5a)(5b)$。

等价地：求 $\min_R q$，其中 $q=r+\operatorname{rows}(R)$。决策版：给定 $k$，是否存在行数 $\le k$ 的 $R$ 满足条件。

（$q$ 是 $R$ 的函数，不是独立变量；$\mathcal V$ 由 $R$ 的行空间与 $\operatorname{row}(L_0)$ 张成。下文以 $\mathcal V$ 为未知量，$R$ 由 $\mathcal V$ 的基给出。）

---

## 1. 已证的结果（请核对）

**(1.1)** $(5a)\iff\mathcal VA\subseteq\mathcal V+\mathcal J$。

**(1.2)** 在 $(5a)$ 下，$(5b)\iff\mathcal V(\lambda I-A)+\mathcal J=\mathcal V+\mathcal J\ \forall\lambda$，且等价于

$$\dim\big((\lambda I-A)\mathcal V\cap\mathcal J\big)=\dim(\mathcal V\cap\mathcal J)-\dim(\mathcal V\cap E_\lambda^{\mathrm L})\qquad\forall\lambda,$$

其中 $E_\lambda^{\mathrm L}=\{v\in\mathbb C^{1\times n}:vA=\lambda v\}$（左特征空间；$\mathcal V$ 是行空间）。

**(1.3)** 取 $N$ 为 $K$ 的基、$A'=(N^{\mathsf T}N)^{-1}N^{\mathsf T}AN$、$R_0=AN-NA'$、$M=\mathcal LN$、$N'=\mathcal LR_0$。则
$$\text{(5b)}\iff\ker(\lambda M-MA'-N')=\ker M\quad\forall\lambda .$$

**(1.4)** $q\ge\rho+1$，$\rho=\operatorname{rank}(\mathcal LN)$。

*证明*：若 $q=\rho$，由 $\rho=\dim\mathcal V-\dim(\mathcal V\cap\mathcal J)$ 得 $\mathcal V\cap\mathcal J=0$，故 $\mathcal V+\mathcal J=\mathcal V\oplus\mathcal J$。定义 $\varphi:\mathcal V\to\mathcal V$，$v\mapsto v'$，其中 $vA=v'+j$。$\varphi$ 有特征值 $\lambda$ 与特征向量 $v\ne0$，即 $vA=\lambda v+j$。于是
$$\dim\big((\lambda I-A)\mathcal V+\mathcal J\big)\le\dim(\lambda I-\varphi)\mathcal V+\dim\mathcal J\le(q-1)+j<q+j=\dim(\mathcal V+\mathcal J),$$
与 $(1.2)$ 矛盾。$\square$

**(1.5) 张成上界。** $L_0\ne0$、$r=1$ 时，$\mathcal V=\operatorname{span}\{L_0,w_1,\dots,w_{q-1}\}$ 的 Plücker 向量为

$$p(\mathcal V)=L_0\wedge w_1\wedge\cdots\wedge w_{q-1},$$

对 $w_i\in\mathbb R^n/L_0$ 多重线性，故
$$\operatorname{span}\big\{p(\mathcal V):\mathcal V\ \text{可行}\big\}\le\binom{n-1}{q-1}.$$

特别地 $q=2$ 时 $p=L_0\wedge w$ 关于 $w$ **线性**，故 $\operatorname{span}\le n-1$。

**(1.6) 对偶。** $L$ 是 $(A,\ker D)$-conditioned invariant $\iff A^{\mathsf T}(L^{\perp})\subseteq L^{\perp}+\operatorname{im}D^{\mathsf T}$（随机实例 $60/60$）。

---

## 2. 当前障碍：$(R)$

$$(R):\quad \text{给可行的 }\mathcal V\ \big(\rho=\operatorname{rank}(\mathcal VN)\big),\ \text{构造可行 }\mathcal V'\ \text{使}\ \dim\mathcal V'=\max(r,\rho+1),\ \operatorname{rank}(\mathcal V'N)=\rho .$$

若 $(R)$ 成立，则 $q_{\min}=\max(r,\rho^*+1)$（$\rho^*$ 为可达的最小 $\rho$），于是 q1 化为 $\rho^*$ 的计算。

**自然构造及其失败。** 取 $\mathcal V'\subseteq W:=\mathcal V+\mathcal J$，$\mathcal V'+\mathcal J=W$，$\dim\mathcal V'=\rho+1$。它要求

$$\mathcal V'A\subseteq\mathcal V'+\mathcal J=\mathcal V+\mathcal J .$$

若 $W$ 是 ci（$WA\subseteq W+\mathcal J$），则满足 $\mathcal V'\subseteq W$ **且** $\mathcal V'+\mathcal J=W$ 的 $\mathcal V'$ 都自动满足 $(5a)$（因为 $\mathcal V'A\subseteq WA\subseteq W=\mathcal V'+\mathcal J$）。注意后一条不能省：仅有 $\mathcal V'\subseteq W$ 时 $\mathcal V'+\mathcal J$ 一般真包含于 $W$。由 $W+\mathcal J=W$：

$$WA\subseteq W+\mathcal J\iff(\mathcal V+\mathcal J)A\subseteq\mathcal V+\mathcal J\iff\mathcal J A\subseteq\mathcal V+\mathcal J\quad(\text{用 }(5a)).$$

**障碍（精确证书）。** 取 $n=6$ 的一个证书实例，$\dim\mathcal J=4$、$\dim(\mathcal J+\mathcal JA)=6$，故 $\mathcal JA\not\subseteq\mathcal J$，于是（取 $\mathcal V\subseteq\mathcal J$ 时）条件 $\mathcal JA\subseteq\mathcal V+\mathcal J$ 不成立，$W$ 不是 ci，构造失效。

**另一个必要条件（$r\ge\rho+1$ 的情形）。** 此时 $(R)$ 的目标维数是 $r$，而 $\operatorname{row}(L_0)\subseteq\mathcal V'$ 已占满 $r$ 维，故 $\mathcal V'=\operatorname{row}(L_0)$ 被唯一确定。于是 $(R)$ 要求

$$\operatorname{rank}(L_0N)=\rho .$$

但从 $\mathcal V\supseteq\operatorname{row}(L_0)$ 只能推出 $\operatorname{rank}(L_0N)\le\rho$。所以 $r\ge\rho+1$ 时 $(R)$ 蕴含"$L_0$ 本身达到压缩秩 $\rho$"。若存在可行 $\mathcal V$ 使 $\operatorname{rank}(L_0N)<\rho$，则 $(R)$ 被否定。

---

## 3. 拟定方向

**A. 刻画 $\mathcal V+\mathcal J$ 何时是 ci。**

$$\mathcal J A\subseteq\mathcal V+\mathcal J\quad(\mathcal V\ \text{可行})$$

这个条件对 $\mathcal V$ 是一个额外的闭条件。问题是：它与 $(5a)(5b)$ 合起来是否总能满足？若能，$(R)$ 的自然构造就通了。

**B. 直接构造 $(R)$ 的 $\mathcal V'$。**

不用 $W$，而是找 $\mathcal V'$ 的另一族候选（例如 $\mathcal V'$ 为 $\mathcal V$ 在某个商空间下的像、或 $\mathcal V\cap(\cdot)$ 的变形），逐条验证 $(5a)(5b)$。

**C. 找 $(R)$ 的反例。**

若 $(R)$ 假，则层公式 $q_{\min}=\max(r,\rho^*+1)$ 假，这会直接推翻当前的启发式公式（已有 50 个实例支持它）。

---

## 4. 具体问题

**Q1** $(1.4)$ 的证明是否有漏洞？（特别是 $\varphi$ 在 $\mathbb C$ 上必有特征值这一步，以及 $\dim\mathcal V=\rho$ 的推导。）

**Q2** $(R)$ 是否成立？若成立，最自然的构造是什么？若不成立，最小的反例应该长什么样？

**Q3** 条件 $\mathcal J A\subseteq\mathcal J+\mathcal VA$（$\mathcal V$ 可行）是否有已知的几何控制含义？它是否等价于某个可判定条件？

**Q4** 是否存在"把可行子空间压缩到指定维数"的通用技术？（例如在 conditioned-invariant 子空间格上做某类投影。）

**Q5** $(1.5)$ 的多重线性上界是否已见于文献？（"线性截面与 Grassmannian 相交"这一族问题的复杂度现状。）
