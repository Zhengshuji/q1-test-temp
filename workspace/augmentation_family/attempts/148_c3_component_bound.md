# $c=3$ 可容许层的不可约性与分量数上界

> 2026-11-08。补 146 的缺口：$c=3$ 的可容许层逐层不可约（或按特征值分块），
> 由此得到分量数上界
> $$\boxed{\binom{s}{3}+3s^2+6s+1},\qquad s=\#\{\text{$A$ 的不同特征值}\}\le n.$$
> 状态：**M2（纸面）**。

## 目标

证明 $c=3$ 可容许 locus 的不可约分量数不超过上述界；好 locus 同界。

## 设想与理由

146 已把可容许 locus 分成八层：
$$(3a),(3b),(3b'),(3c),(3c'),(3d),(2a),(2b),(1a),(1b),(0).$$
每层是某个底空间上的（开）纤维丛；底与纤维不可约 ⟹ 全层不可约。不同特征值标号的层互不相交，
故分量数 = 各块数之和。

## 做法

**(3a) 三个不同特征值**：对每个无序三元组 $\{\lambda,\mu,\nu\}$，参数
$\big(\mathbb P\times\mathbb P\times\mathbb P\big)/S_3$ 不可约；块数 $\binom{s}{3}$。

**(3b) 单特征值 $1+1+1$**：$\operatorname{Gr}(3,E_\lambda\cap K_0)$ 不可约；每 $\lambda$ 一块，$\le s$。

**(3b′) $\lambda$ 的 $1+1$ 与 $\mu\ne\lambda$ 的 $1$**：$\operatorname{Gr}(2,E_\lambda\cap K_0)\times\mathbb P(E_\mu\cap K_0)$
不可约；每对有序 $(\lambda,\mu)$ 一块，$\le s(s-1)$。

**(3c) 单特征值 $2+1$**：底是射影线性子空间（链提升 $\ell\subseteq(A-\lambda I)(K_0)$），纤维仿射；每 $\lambda$ 一块，$\le s$。

**(3c′) $\lambda$ 的 $2$ 与 $\mu\ne\lambda$ 的 $1$**：链参数 $\times$ $\mathbb P(E_\mu\cap K_0)$；每对 $(\lambda,\mu)$ 一块，$\le s(s-1)$。

**(3d) 单特征值 $3$**：3-链的底是线性条件（双重提升），纤维仿射；每 $\lambda$ 一块，$\le s$。

**(2a) $\dim U=3$**：$W$ 的 2-维型有 $\binom{s}{2}+2s$ 块（$c=2$ 的 $t=2$ 三子型：$\binom{s}{2}$、$s$、$s$），
$b$ 的纤维不可约；$\le\binom{s}{2}+2s$。

**(2b) $\dim U=2$**：$W$ 不变 2-维型同样 $\binom{s}{2}+2s$ 块，$x$ 纤维不可约；同界。

**(1a) $AL\subseteq L$**：$L$ 的 $s$ 块 $\times$ $\operatorname{Gr}(2,K_0/L)$ 的开子集（不可约或空）；$\le s$。

**(1b) $AL\not\subseteq L$**：$L$ 的 $s$ 块 $\times$ $x$ 纤维；$\le s$。

**(0)**：$\operatorname{Gr}(3,K_0)$ 的开子集；$\le1$。

**求和**：
$$\binom{s}{3}+s+s(s-1)+s+s(s-1)+s+2\Big(\binom{s}{2}+2s\Big)+s+s+1.$$
化简：
$$=\binom{s}{3}+2s(s-1)+2\binom{s}{2}+9s+1
=\binom{s}{3}+2s^2-2s+s^2-s+9s+1
=\binom{s}{3}+3s^2+6s+1.$$

**好 locus**：每层的好条件是开条件，故好 locus 是各不可约块的开子集，分量数不超过同界。

## 进展

* 八层逐层不可约性/块数核对；得到 $\binom{s}{3}+3s^2+6s+1$。
* 与 147（$c=2$ 的 $\binom{s}{2}+3s+2$）同方法。
* $s\le n$，故界与 $k$ 无关（$n$ 固定）。

## 最终结论

* $c=3$ 可容许 locus 的分量数 $\le\binom{s}{3}+3s^2+6s+1$；好 locus 同界。
* 每层是（特征值标号的）不可约块上的（开）纤维丛。
* 这是 $c=3$ 的第一个严格分量上界（M2）。

## 放弃原因

* 未证各层非空性（空块不计，上界仍成立）；
* 未给下界/精确分量数；
* 实点/算法未做；好性未做。

## 残留价值

* $c=3$ 的分量上界，与 147 一起构成 $c=2,3$ 的“分量数”结果；
* 可直接用于 Q9 与论文的 $c=3$ 一节。

## 相关文件

* [attempts/146](146_c3_rigorous_parameterization.md)（八层参数化）
* [attempts/147](147_c2_component_bound.md)（$c=2$ 同方法）

## 状态

* 不可约性/分量上界：**[已证-纸面，M2]**。
* 非空/下界/实点/好性：**[未做]**。
