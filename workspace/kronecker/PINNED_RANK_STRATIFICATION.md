# 有限频率的秩分层：行列式因子方案

> 2026-11-30。按 [PINNED_FIXED_SPLITTING](PINNED_FIXED_SPLITTING.md) §"用 gcd 分支代替不可约因子分解"
> 与 [PINNED_MAIN_THEOREM](PINNED_MAIN_THEOREM.md) §5 的路线，把"异常频率上的秩查询"归约到一个
> 独立的代数命题。本文给出**正确性**（初等）与**剩余算法缺口**；不声称位复杂度已闭合。

## 1. 命题（秩分层）

设 $M(t)\in\mathbb Q[t]^{r\times s}$，$p(t)\in\mathbb Q[t]$ 平方自由。对 $j\ge0$ 定义
$j$ 阶行列式因子

$$
\delta_j(M)=\gcd\{\text{全部 }j\times j\text{ 子式}\},\qquad \delta_0=1
$$

（$j>\min(r,s)$ 时没有 $j$ 阶子式，约定 $\delta_j=0$；并约定 $\gcd(p,0)=p$。）
令 $g_j=\gcd(p,\delta_j)$（取首一、平方自由），并置

$$
p_\rho=\frac{g_{\rho+1}}{g_\rho}\qquad(\rho=0,1,\dots,m),\qquad m=\min(r,s).
$$

**命题.** 对 $p$ 的每个根 $\alpha$（在 $\overline{\mathbb Q}$ 中），

$$
p_\rho(\alpha)=0\iff \operatorname{rank}M(\alpha)=\rho .
$$

并且 $p=\prod_{\rho=0}^{m}p_\rho$（首一形式下严格相等）。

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
两者都平方自由）。于是 $p_\rho=g_{\rho+1}/g_\rho$ 的根恰为

$$
\{\alpha:p(\alpha)=0,\ \operatorname{rank}M(\alpha)<\rho+1\}\setminus
\{\alpha:p(\alpha)=0,\ \operatorname{rank}M(\alpha)<\rho\}
=\{\alpha:p(\alpha)=0,\ \operatorname{rank}M(\alpha)=\rho\}.
$$

又 $\bigcup_{\rho=0}^{m}\{\operatorname{rank}=\rho\}$ 覆盖 $p$ 的全部根，且各层不交。
取 $m=\min(r,s)$：$\delta_{m+1}=0$，故 $g_{m+1}=p$；又 $g_0=\gcd(p,1)=1$。于是望远镜乘积给出

$$
\prod_{\rho=0}^{m}p_\rho=\frac{g_{m+1}}{g_0}=p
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

**定理（行列式因子的确定性计算，矩形情形）.** 设 $M\in\mathbb Q[t]^{m\times n}$，元素次数 $\le d$，
清分母后整数系数绝对值 $\le 2^\tau$，$\rho=\operatorname{rank}_{\mathbb Q(t)}M$。则存在确定性算法，
在 $\operatorname{poly}(m,n,d,\tau)$ 位时间内计算 $\delta_0,\dots,\delta_\rho$（首一）。

*证明路线.* $\mathbb Q[t]$ 是 PID，Smith 形 $UMV=\operatorname{diag}(s_1,\dots,s_\rho,0,\dots,0)$，
$s_1\mid\cdots\mid s_\rho$。行列式因子与 Smith 对角元的关系是
$\delta_j=\prod_{i\le j}s_i$（$j\le\rho$），$j>\rho$ 时 $\delta_j=0$；一次 Smith 计算即得全部 $\delta_j$。
方阵非奇异情形的确定性多项式时间算法见 Kaltofen–Krishnamoorthy–Saunders
（*SIAM J. Alg. Disc. Meth.* 8 (1987), 683–690）Thm 4.1；**矩形/秩亏情形不能把该定理原样引用**，
需用 [PINNED_SMITH_BOUND](PINNED_SMITH_BOUND.md) §3 的 Bézout 秩保持引理（引理 4）推广。

**三方面的界.**

1. **次数**：$\deg\delta_j\le jd$（$j$ 阶子式次数 $\le jd$，gcd 不增次）。
2. **位长**：任一 $j$ 阶子式的系数满足 $|c|\le j!\,(d+1)^{j-1}H^j$（$H=2^\tau$，排列展开/Hadamard）；
   由 $\delta_j$ 整除任一非零 $j$ 阶子式与 Mignotte 型界，
   $\operatorname{bitsize}(\delta_j)=O\bigl(jd+j\tau+j\log(j(d+1))\bigr)$。
3. **时间**：$\operatorname{poly}(m,n,d,\tau)$（引用上述确定性 Smith 算法）。

**加边子式的定位.** 它不作为全局 $\delta_j$ 计算的主引擎（避免组合爆炸），只保留在单次拟阵交的
局部秩查询中（[PINNED_FIXED_SPLITTING](PINNED_FIXED_SPLITTING.md) 的"加边"用法）。

## 5. 仍未闭合的接口

1. **矩形秩亏 Smith 推广的完整位长记账**：清分母、模素数筛选、CRT 重构三个环节；
2. **每次查询的子矩阵**：$M_S(t)$ 的列数 $h$ 与前缀长度有关，需说明其次数与位长仍被输入规模多项式控制；
3. **拟阵交重启预算**：每个节点只跑"单次多项式拟阵交的前缀"，总查询数为 $O(\deg p)$ 乘每次拟阵交的查询数；
4. **与前缀条件的接口**：$c(e_j)\ge j$、$g(e_j)=j\Rightarrow s_j=D_{\det}(e_j)$ 中的
   $c,g,D_{\det}$ 都要由同一套秩分层/饱和行列式给出。

## 6. 与现有文本的关系

- 正确性部分（§2–3）是 [PINNED_FIXED_SPLITTING](PINNED_FIXED_SPLITTING.md) §"用 gcd 分支代替
  不可约因子分解"的精确化：原文用"加边子式"做同一件事；这里改用行列式因子，便于引用标准 Smith 算法。
- 算法部分（§4）把 $\delta_j$ 的计算归约到 Smith 标准形；矩形秩亏的记账是下一项待写工作。
- 位复杂度、见证提取与原始模型对应仍见 [PINNED_MAIN_THEOREM](PINNED_MAIN_THEOREM.md) §5–6 与
  [PINNED_WITNESS](PINNED_WITNESS.md)。

## 7. 相关文件

- [PINNED_FIXED_SPLITTING.md](PINNED_FIXED_SPLITTING.md)（固定分裂型判据与 gcd 分支）
- [PINNED_MAIN_THEOREM.md](PINNED_MAIN_THEOREM.md) §5（位复杂度）
- [PINNED_SELECTION_PROOF.md](PINNED_SELECTION_PROOF.md)（选列充分性）
- [PINNED_DEC_AUDIT.md](PINNED_DEC_AUDIT.md)
