# conditioned-invariant 维数优化：补充数据与具体问题

## 0. 问题

给定 $A\in\mathbb R^{n\times n}$、子空间 $S\subseteq\mathbb R^n$、$B\subseteq\mathbb R^n$。称 $W$ 是 $(A,B)$-不变的，若
$$A W\subseteq W+B .$$
定义
$$P(A,B,S)=\min\big\{\dim W:\ W\supseteq S,\ A W\subseteq W+B\big\}.$$

---

## 1. 已验证的事实

**(1)** $A W\subseteq W+B\iff\exists\varphi\in\operatorname{Hom}(\mathbb R^n,B)$ 使 $(A+\varphi)W\subseteq W$。故
$$P=\min_{\varphi}\dim\langle S\rangle_{A+\varphi}$$
（$40/40$ 随机实例验证）。

**(2)** 等价秩形式（把 $\varphi=B_0K$ 写出、$H=A+B_0K$）：
$$P=\min_K\operatorname{rank}\big[S_0\ \ HS_0\ \ H^2S_0\ \cdots\ H^{n-1}S_0\big].$$

**(3)** 格结构（$\mathbb F_3^4$ 全枚举：$212$ 个子空间、$6$ 组随机 $(A,B)$、$751$ 个不变子空间、$51118$ 个二元组）：
$$W_1+W_2\ \text{仍不变：}\ 0\ \text{例外；}\qquad W_1\cap W_2\ \text{仍不变：}\ 13245\ \text{例外}.$$

**(4)** 对偶（$60/60$）：$L$ 是 $(A,\ker D)$-conditioned invariant $\iff A^{\mathsf T}(L^{\perp})\subseteq L^{\perp}+\operatorname{im}D^{\mathsf T}$。

**(5) 受限情形：$\dim B=1$、$A=\operatorname{diag}(1,2,3,4)$、$\mathbb F_7^4$**，对每个 $S$ 穷举全部 $2401$ 个 $\psi$：

| $\dim S$ | $P$ 的分布（$40$ 个随机 $S$）|
|---|---|
| 1 | $\{1{:}33,\ 2{:}3,\ 3{:}4\}$ |
| 2 | $\{2{:}3,\ 3{:}12,\ 4{:}25\}$ |
| 3 | $\{3{:}3,\ 4{:}36\}$ |

即 $P$ 可以顶到 $n$，且不是 $\dim S$ 的函数。

**(6)** 对 $\dim S=2$ 的 $40$ 个实例，$P$ 与"$S$ 的坐标支撑大小"没有单调关系：

| support | 实例数 | $P$ |
|---|---|---|
| 4 | 32 | 均出现（$P=2$：2 例；$P=3$：9 例；$P=4$：21 例）|
| 3 | 8 | 全为 $3$ |

即：支撑为 $3$ 时 $P$ 恒等于 $3$，支撑为 $4$ 时 $P$ 在 $\{2,3,4\}$ 中变化。

---

## 2. 具体问题

**Q1**：在 $\dim B=1$、$A$ 对角（特征值互异）的受限情形，$P(A,B,S)$ 有闭式或多项式算法吗？若没有，能否给出这一受限情形的 NP-hard 归约？

**Q2**：一般情形 $P$ 的复杂度：多项式可解，还是 NP-hard？

**Q3**：文献中"minimum-dimensional $(A,B)$-invariant subspace containing a prescribed subspace"（注意是**维数最小**，不是"含于 $K$ 的最大"）是否已有算法或复杂度结果？我查到的格论结果只覆盖另外两个角落。

**Q4**：等价的秩形式
$$\min_K\operatorname{rank}\big[S_0\ \ (A+B_0K)S_0\ \ \cdots\ \ (A+B_0K)^{n-1}S_0\big]$$
属于哪一类问题？$H$ 对 $K$ 仿射、Krylov 矩阵对 $K$ 多项式；这种"仿射参数 + 多项式 Krylov"的秩最小化是否有已知复杂度分类（例如与 min-rank、稀疏恢复、或反馈设计问题的关系）？

**Q5**：若 $P$ 是 NP-hard，最自然的归约源是哪个问题？（我试过从 min-rank、覆盖、反馈设计三条路，均未构造出保持可行性与最优值的双向归约。）

---

## 3. 数据说明

所有有限域数据都可用 $212$（或 $\mathbb F_7$ 下相应数量）个子空间的穷举复现；$\psi$ 的枚举是 $p^n$ 个。

---

## 4. 对角情形的新结构（修正版）

> 修正说明：本节前一版的数据用错了"像"的约定（行向量表示下应取 $wH^{\mathsf T}$ 而非 $wH$），已全部重算，旧结论作废。

在 $A=\operatorname{diag}(1,\dots,n)$（特征值互异）、$B=\operatorname{span}\{f\}$、$\dim S\le3$ 上穷举（$\mathbb F_7^4$，枚举全部 $\psi$）：

**(7)** 对固定的 $W$，"$\exists\psi:(A+f\psi^{\mathsf T})W\subseteq W$" 等价于 $AW\subseteq W+B$。所以 $P$ 的可行域就是通常的 $(A,B)$-不变族，$\psi$ 只是隐变量。

**(8)** 最优 $W$ 总可写成"$S$ + 一个坐标子空间"：

$$P=\min_{C\subseteq[n]}\big\{\dim(S+C):\ A(S+C)\subseteq(S+C)+B\big\}$$

修正后验证：$35/35$。

**(9)** 样本内 $P-\dim S\le2$。

**(10)** 但"只补 $\operatorname{supp}(S)$ 外至多 2 个坐标"的算法失败（$11/36$）：$C$ 可包含 $\operatorname{supp}(S)$ 内的坐标（此时 $e_j\notin S$，仍增加维数）。精确算法仍需枚举全部 $2^n$ 个坐标子集。

**新问题**：

**Q6**：$\dim B=1$、$A$ 对角时，$P$ 有多项式算法吗？等价地：$\{C:\ S+C\ \text{是}\ (A,B)\text{-不变}\}$ 上的最小权问题是否多项式？

**Q7**：$P-\dim S$ 有与 $n$ 无关的上界吗？（样本内最大为 $2$。）

**(11)** 因 $A$ 对角，$A C\subseteq C$，所以

$$A(S+C)\subseteq(S+C)+B\iff AS\subseteq S+B+\operatorname{span}\{e_j:j\in C\}.$$

于是 $P$ 等价于

$$P=\min_{C}\big\{|\operatorname{supp}(S)\cup C|:\ \forall a\in AS,\ \exists x\in a+(S+B)\ \text{使}\ \operatorname{supp}(x)\subseteq C\big\}.$$

**(12)** 每个陪集 $a+(S+B)$ 的**极小支撑族**（$n=6$、$\dim(S+B)=3$、$\mathbb F_3$、5 个随机 $U$、全部 $3^6$ 个陪集）：共出现 **62 种不同的反链**，含单点、二元组、三元组。例如

$$\{(0,5),\ (1,3,5),\ (1,4,5),\ (2,5),\ (3,4,5)\}.$$

所以问题是：**从每个陪集的极小支撑族中选一个，最小化并集**。

**Q8**：这种"choose-one + 最小化并集"在陪集支撑族上有多项式算法吗？它能编码 set cover 吗（即，能否对任意 set system 构造 $(S,B)$ 使这些族等于它）？

---

## 5. 来源

该问题来自最小阶功能观测器的阶数计算：$q_{\min}$ 的代数部分是
$$q_{\mathrm{alg}}=r+\dim(E\cap K)-L_{\max},$$
其中 $L_{\max}$ 是"含于 $F$ 的最大 conditioned-invariant 子空间的维数"，$E=\ker C\cap L_0^{\perp}$、$K=\ker[C;CA]$、$F=(E\cap K)\cap A^{-1}E$。由第 (4) 条对偶，$L_{\max}=n-P(A^{\mathsf T},\operatorname{im}D^{\mathsf T},F^{\perp})$。
