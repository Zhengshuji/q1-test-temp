# 超平面限制下的确定性有理见证提取

> 2026-11-30。修补 [PINNED_WITNESS](PINNED_WITNESS.md) 的"逐次缩小列空间"：原来的
> $u_s=z u_{s-1}$ 代换论证不成立（核含 $2\times2$ 子式），改用**单块超平面**上的因子计数。
> 等级：**[已证-纸面]**（引理 1）；应用部分依赖 [固定型判据](PINNED_FIXED_SPLITTING.md) 的判定器。

## 1. 引理（超平面因子计数）

设 $K$ 是特征零的无限域，$C(\mathbf y,x_1,\dots,x_s)\in K[\mathbf y,x]\setminus\{0\}$，且
$\deg_x C\le B$。取 $B+1$ 个**两两不成比例**的线性形式
$\ell_0,\dots,\ell_B\in K[x]$。则存在 $i$ 使
$$C\big|_{\ell_i=0}\ne0 .$$

*证明.* 若全部为零，则 $\ell_i\mid C$（$\ell_i$ 不可约，$C$ 在超平面 $\ell_i=0$ 上恒零）。
两两不成比例给 $\ell_i$ 互不相同，故 $\prod_{i=0}^{B}\ell_i\mid C$，于是
$\deg_x C\ge B+1>B$，矛盾。$\square$

> **Lean 状态.** 一元情形已形式化（[PinnedHyperplaneUnivariate.lean](lean/MyProof/PinnedHyperplaneUnivariate.lean)：
> `exists_eval_ne_zero`、`eq_zero_of_eval_eq_zero`，`lake build MyProof` exit 0，公理三条）。
> 多变元情形也已形式化（[PinnedHyperplaneMultivariate.lean](lean/MyProof/PinnedHyperplaneMultivariate.lean)）：
> 用 `MvPolynomial.finSuccEquiv` 把 $F$ 切成 $\bigl(\mathrm{MvPolynomial}(\mathrm{Fin}\,n)\,K\bigr)[X_0]$，
> 限制 $X_0=cX_j$ 写成 `Polynomial.eval`，再用一元根计数定理。
> 假设是 `[Field K] [CharZero K]` 与 `degreeOf 0 F ≤ B`（$F\neq0$）；$K=\mathbb Q$ 满足。
> 任意域不成立：$\mathbb F_p$ 上 $B=p$、$F=X^p-XY^{p-1}$ 在每个斜率上取零。
> 原编号（$X_s=cX_{s-1}$）经 `MvPolynomial.rename` 的变量置换接回：**包装已 Lean 化**
> （[PinnedHyperplaneRename.lean](lean/MyProof/PinnedHyperplaneRename.lean) 的
> `exists_slope_restriction_ne_zero_rename`，对任意变量置换 $\sigma$ 搬运非零性与 `degreeOf` 界）。
> `finSuccEquiv` 后的 `eval` 与显式代入的对照也已 Lean 化
> （同文件的 `finSuccEquiv_eval_eq_aeval`：
> $\mathrm{eval}_a\circ\mathrm{finSuccEquiv}=\mathrm{aeval}(\mathrm{Fin.cases}\,a\,(\lambda j.X_j))$，
> 用 `MvPolynomial.algHom_ext` 在生成元上验证）。
> **原编号的显式代入已完成 Lean 化**（同文件的 `rename_aeval_comp` 与
> `exists_slope_subst_ne_zero`）：结论直接写成原始环中的
> $\mathrm{aeval}\bigl(X_{\sigma^{-1}0}\mapsto Cc\cdot X_{\sigma^{-1}(j.\mathrm{succ})},\ X_i\mapsto X_i\bigr)F\ne0$，
> 不再停在 `finSuccEquiv` 表达式。
> **仍未形式化**：多轮限缩的归纳组合（`PinnedShrink`）。

## 2. 证书与次数界

保持 [PINNED_WITNESS](PINNED_WITNESS.md) §"次数有界的非零证书"的记号：$k$ 列、次数 $e_1,\dots,e_k$，
$D=\sum_{i\le k}a_{(i)}-\sum_j e_j$，证书 $C=\operatorname{Res}(F,G)$，$F,G$ 是频率 $D$ 次的二元形式，
且 $C(u)\ne0$ 蕴含 $u$ 是好点。

对**任一**列参数块 $u_j$：每个最大子式对 $u_j$ 线性，故 $F,G$ 的每个系数对 $u_j$ 线性；
二元 $D$ 次结式对 $F$ 的系数齐次 $D$ 次、对 $G$ 的系数齐次 $D$ 次。所以
$$\boxed{\ \deg_{u_j}C\le 2D\quad(D>0)\ }$$
（对每个块统一成立，不需要展开结式）。

**$D=0$ 的边界.** 此时 $D=\sum a_{(i)}-\sum e_j=0$，[WITNESS](PINNED_WITNESS.md) §1 不用结式，而取
"在好点非零的常数频率子式"作证书。它对每个列参数块仍至多**一次**（子式对每块线性），故
$\deg_{u_j}C\le1$。统一写成

$$
\boxed{\ B=\max(1,2D),\qquad \deg_{u_j}C\le B\ }
$$

（$D>0$ 取结式、$D=0$ 取常数频率子式；两种情形都满足同一个 $B$ 界）。

## 3. 单块超平面收缩

当前列空间 $V$ 的有理基 $v_1,\dots,v_s$（$s>1$），参数 $x\in K^s$ 对应 $\sum x_i v_i$。
取 $B=\max(1,2D)$ 与 $c=0,\dots,B$，令
$$\ell_c(x)=x_s-c\,x_{s-1},\qquad H_c=\ker\ell_c .$$
则
$$H_c=\operatorname{span}_{\mathbb Q}\{v_1,\dots,v_{s-2},\,v_{s-1}+c\,v_s\}.$$
由引理，存在 $c$ 使 $C|_{H_c}\ne0$；而 $C|_{H_c}$ 是限制后问题的一个合法证书（$C|_{H_c}(u)\ne0$
仍蕴含好点），故该限制**可行**。用固定型判定器逐个测试 $c=0,\dots,B$，取第一个可行者。

关键点：这里限制的是**一个块内的一个线性超平面**，不是把两个参数块 $u_s,u_{s-1}$ 识别为成比例
（后者的核含 $u_s,u_{s-1}$ 的 $2\times2$ 子式，正是旧论证的反例）。

## 4. 每轮重取证书与统一次数界

$D$ 只依赖分裂型（列数 $k$ 与次数 $e_j$），不依赖基；限制不改变 $e_j$，故 $B=\max(1,2D)$ 对**每一轮**统一成立。
每轮从当前（可行）空间重新构造它的证书 $C$：存在性好点保证这样的 $C$ 存在（[WITNESS](PINNED_WITNESS.md) 的构造），
算法不需要实际计算 $C$，只用它的次数界做计数。

## 5. 算法与复杂度

1. 若某列空间维数 $>1$，构造 $B+1$ 个超平面 $H_c$（$B=\max(1,2D)$）；
2. 逐个调用固定型 DEC，取第一个可行者；
3. 维数减一，重复。

轮数 $\le\sum_j(\dim V_j-1)=O(n^2)$；每轮 $B+1=O(n)$ 次判定；总判定次数 $O(n^3)$。
每次基变换只乘整数 $c\le B$ 后相加；清分母一次，跨轮高度增加 $O(n^2\log n)$ 位。输出每条直线上的
一个非零有理基向量，即得有理见证。

## 6. 与旧论证的关系

旧论证声称 $u_s\mapsto z u_{s-1}$ 在函数域上单射，从而 $C(z u_{s-1})\ne0$。这不成立：
$C=u_{s,1}u_{s-1,2}-u_{s,2}u_{s-1,1}\ne0$ 但代入为零。新引理不依赖任何代换单射，只用一个块内的
真超平面，因此修补了该缺口。

## 7. 相关文件

- [PINNED_WITNESS.md](PINNED_WITNESS.md)（证书构造与恢复）
- [PINNED_FIXED_SPLITTING.md](PINNED_FIXED_SPLITTING.md)（固定型判定器）
- [PINNED_END_TO_END_COMPLEXITY.md](PINNED_END_TO_END_COMPLEXITY.md)（FIND 的调用次数）
