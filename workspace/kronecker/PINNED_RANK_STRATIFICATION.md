# 有限频率的秩分层：行列式因子方案

> 2026-11-30。按 [PINNED_FIXED_SPLITTING](PINNED_FIXED_SPLITTING.md) §"用 gcd 分支代替不可约因子分解"
> 与 [PINNED_MAIN_THEOREM](PINNED_MAIN_THEOREM.md) §5 的路线，把"异常频率上的秩查询"归约到一个
> 独立的代数命题。本文给出**正确性**（初等）与**剩余算法缺口**；不声称位复杂度已闭合。

## 1. 命题（秩分层）

设 $M(t)\in\mathbb Q[t]^{r\times s}$，$p(t)\in\mathbb Q[t]$ 平方自由。对 $j\ge0$ 定义
$j$ 阶行列式因子

$$
\delta_j(M)=\gcd\{\text{全部 }j\times j\text{ 子式}\}\ \text{（取首一）},\qquad \delta_0=1
$$

（$j>\min(r,s)$ 时没有 $j$ 阶子式，约定 $\delta_j=0$；并约定 $\gcd(p,0)=p$。）
令 $g_j=\gcd(p,\delta_j)$（取首一、平方自由），并置

$$
p_i=\frac{g_{i+1}}{g_i}\qquad(i=0,1,\dots,m),\qquad m=\min(r,s).
$$

**命题.** 对 $p$ 的每个根 $\alpha$（在 $\overline{\mathbb Q}$ 中），

$$
p_i(\alpha)=0\iff \operatorname{rank}M(\alpha)=i .
$$

并且 $p=\prod_{i=0}^{m}p_i$（首一形式下严格相等）。
（层指标用 $i$；总秩仍记 $\rho$。本文的 $r,s$ 是行、列数，与
[PINNED_SMITH_BOUND](PINNED_SMITH_BOUND.md) 的 $m,n$ 无关。）

## 2. 证明

**2.1 行列式因子判据.** 对任意 $\alpha$，

$$
\operatorname{rank}M(\alpha)<j
\iff \text{全部 }j\times j\text{ 子式在 }\alpha\text{ 处为零}
\iff \delta_j(\alpha)=0 .
$$

（$\delta_j$ 是全部 $j$ 阶子式的 gcd，其根恰为公共根。）

**2.2 分层.** $g_j=\gcd(p,\delta_j)$ 的根是"$p$ 的根且 $\operatorname{rank}<j$"。
由 $\operatorname{rank}<j\Rightarrow\operatorname{rank}<j+1$ 得 $g_j\mid g_{j+1}$（在 $p$ 平方自由时
两者都平方自由）。于是 $p_i=g_{i+1}/g_i$ 的根恰为

$$
\{\alpha:p(\alpha)=0,\ \operatorname{rank}M(\alpha)<i+1\}\setminus
\{\alpha:p(\alpha)=0,\ \operatorname{rank}M(\alpha)<i\}
=\{\alpha:p(\alpha)=0,\ \operatorname{rank}M(\alpha)=i\}.
$$

又 $\bigcup_{i=0}^{m}\{\operatorname{rank}=i\}$ 覆盖 $p$ 的全部根，且各层不交。
取 $m=\min(r,s)$：$\delta_{m+1}=0$，故 $g_{m+1}=p$；又 $g_0=\gcd(p,1)=1$。于是望远镜乘积给出

$$
\prod_{i=0}^{m}p_i=\frac{g_{m+1}}{g_0}=p
$$

（首一化后严格相等）。$\square$

## 3. 用到拟阵交查询上

设当前分支的根集合由平方自由因子 $f\mid p$ 表示。一次独立性查询涉及列子矩阵
$M_S(t)$（$|S|=h$）。令

$$
d_S=\gcd\bigl(f,\ \delta_h(M_S)\bigr).
$$

则 $d_S$ 的根是"这批列在该频率不独立"，$f/d_S$ 的根是"独立"（在 $f$ 的根上二分）。
若两支都非空，就在两支上分别重启拟阵交；由于 $f$ 平方自由，非平凡二分树的叶子数
$\le\deg f$，节点数 $O(\deg f)$。

## 4. $\delta_j$ 的计算：Smith 标准形路线

**命题（依赖矩形推广；原为"定理"）.** 设 $M\in\mathbb Q[t]^{m\times n}$，元素次数 $\le d$，
清分母后系数高度为 $H$（位长 $\tau^\ast=\log_2H$；编码约定见
[PINNED_SMITH_BOUND](PINNED_SMITH_BOUND.md) §1），$\rho=\operatorname{rank}_{\mathbb Q(t)}M$。
在 [PINNED_SMITH_BOUND](PINNED_SMITH_BOUND.md) §3–6 的矩形、秩亏推广成立时，可在
$\operatorname{poly}(m,n,d,\tau^\ast)$ 位时间内计算 $\delta_0,\dots,\delta_\rho$（首一）；
其**确定性**依赖模素数 Smith 的引用，见 SB §6.1（当前尚未闭合）。

*证明路线.* $\mathbb Q[t]$ 是 PID，Smith 形 $UMV=\operatorname{diag}(s_1,\dots,s_\rho,0,\dots,0)$，
$s_1\mid\cdots\mid s_\rho$（Smith 对角元；勿与 [PINNED_FIXED_SPLITTING](PINNED_FIXED_SPLITTING.md)
的选列 $s_j$ 混淆）。行列式因子与 Smith 对角元的关系是
$\delta_j=\prod_{i\le j}s_i$（$j\le\rho$），$j>\rho$ 时 $\delta_j=0$；一次 Smith 计算即得全部 $\delta_j$。
方阵非奇异情形的确定性多项式时间算法见 Kaltofen–Krishnamoorthy–Saunders
（*SIAM J. Algebraic Discrete Methods* **8(4):683–690, 1987**，DOI 10.1137/0608057）Theorem 4.1；
**矩形/秩亏情形不能把该定理原样引用**（该文只做非奇异方阵），需用
[PINNED_SMITH_BOUND](PINNED_SMITH_BOUND.md) §3 的引理 4–5（统一 Bézout 次数界 +
模素数 gcd 保持）推广。

**三方面的界**（详细记账见 SB §2–4）。

1. **次数**：$\deg\delta_j\le jd$。
2. **位长**：$\operatorname{bitsize}(\delta_j)=O\bigl(jd+j\log_2H+j\log(j(d+1))\bigr)$。
3. **时间**：在上述推广成立时为 $\operatorname{poly}(m,n,d,\tau^\ast)$；确定性见 SB §6.1。

**加边子式的定位.** 它不作为全局 $\delta_j$ 计算的主引擎（避免组合爆炸），只保留在单次拟阵交的
局部秩查询中（[PINNED_FIXED_SPLITTING](PINNED_FIXED_SPLITTING.md) 的"加边"用法）。

## 5. 仍未闭合的接口

1. **显式常数**：矩形秩亏 Smith 的位长记账已在 [PINNED_SMITH_BOUND](PINNED_SMITH_BOUND.md) §1–4
   给出渐近界；显式常数与模素数 Smith 的确定性引用仍见 SB §6；
2. **每次查询的子矩阵**：$M_S(t)$ 的列数 $h$ 与前缀长度有关，需说明其次数与位长仍被输入规模多项式控制；
3. **拟阵交分支的常数与位长记账**：叶子 $\le\deg p$ 的计数见
   [PINNED_FIXED_SPLITTING](PINNED_FIXED_SPLITTING.md) §"位复杂度与结论范围"，这里缺的是显式常数；
4. **与前缀条件的接口**：$c(e_j)\ge j$、$g(e_j)=j\Rightarrow s_j=D_{\det}(e_j)$ 中的
   $c,g,D_{\det}$ 都要由同一套秩分层/饱和行列式给出。

## 6. 与现有文本的关系

- 正确性部分（§2–3）是 [PINNED_FIXED_SPLITTING](PINNED_FIXED_SPLITTING.md) §"用 gcd 分支代替
  不可约因子分解"的精确化：原文用"加边子式"做同一件事；这里改用行列式因子，便于引用标准 Smith 算法。
- 算法部分（§4）把 $\delta_j$ 的计算归约到 Smith 标准形；矩形秩亏的位长记账见
  [PINNED_SMITH_BOUND](PINNED_SMITH_BOUND.md) §1–4，确定性引用见其 §6.1。
- 位复杂度、见证提取与原始模型对应仍见 [PINNED_MAIN_THEOREM](PINNED_MAIN_THEOREM.md) §5–6 与
  [PINNED_WITNESS](PINNED_WITNESS.md)。

## 7. 相关文件

- [PINNED_FIXED_SPLITTING.md](PINNED_FIXED_SPLITTING.md)（固定分裂型判据与 gcd 分支）
- [PINNED_MAIN_THEOREM.md](PINNED_MAIN_THEOREM.md) §5（位复杂度）
- [PINNED_SELECTION_PROOF.md](PINNED_SELECTION_PROOF.md)（选列充分性）
- [PINNED_DEC_AUDIT.md](PINNED_DEC_AUDIT.md)
