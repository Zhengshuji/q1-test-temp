# $c=2$、$r=1$、$q=\omega+1$ 的顶部 $2\times k$ 铅笔障碍

> 2026-11-08。实现 v2 在合成例上连续失败后，发现 $c=2$、$r=1$、$q=\omega+1$ 可化成一个
> **$2\times k$ 铅笔的 gcd 问题**；这解释了 seeds 全部失败，并给出更简单的算法。状态：**M2（纸面）**。

## 目标

设 $r=1$、$k=\omega+2$、$q=\omega+1=3$、$c=2$。把 $q=3$ 的可行性化为关于顶部块
$H_0=L_0N$、$H_{A0}=L_0AN$ 的 $2\times k$ 铅笔
$$P_0(\lambda)=\lambda H_0-H_{A0}$$
的常数秩条件，并写出提升参数 $X$ 的作用。

## 设想与理由

$V=\ker H$ 必须满足 $V\subseteq W_L=\ker[H_0;H_{A0}]$。$H$ 是 $3\times k$ 秩 2，其顶部 2 行就是
$[H_0;H_{A0}]$？不：$H$ 的顶部 1 行是 $H_0$，$H_A$ 的顶部 1 行是 $H_{A0}$；$H$ 的底部 2 行与
$H_A$ 的底部 2 行才是自由的（受提升约束）。

**关键观察**：$\operatorname{rank}H=2$ 意味着 $H$ 的 3 行中有一行是其余两行的组合；$H$ 的行空间由
$H_0$ 与一条底部行 $h_1$ 张成。同理 $H_A$ 的行空间由 $H_{A0}$ 与 $h_{A1}$ 张成。于是
$$P(\lambda)=\lambda H-H_A$$
的行空间由
$$\lambda H_0-H_{A0},\qquad \lambda h_1-h_{A1}$$
张成；$\operatorname{rank}P(\lambda)<2$ $\iff$ 这两行在 $\lambda$ 处线性相关
$\iff$ 它们的全部 $2\times2$ 子式在 $\lambda$ 处同时为零。

**提升约束**：$h_1$ 与 $h_{A1}$ 不是独立的；它们来自同一底部提升行 $r_1$：
$$h_1=r_1N,\qquad h_{A1}=r_1AN.$$
而 $r_1$ 的自由度是：$r_1N$ 固定后的解空间 + 看不见方向 $g\in\operatorname{row}[C;CA]$。
于是 $h_{A1}=h_1AN+gAN$，$gAN\in\operatorname{im}\Gamma=\operatorname{span}(CA^2N)$。
令 $X$ 为 $g$ 的参数，则
$$h_{A1}(X)=h_1AN+\Gamma(X).$$

**结论**：$q=3$ 可行 $\iff$ 存在底部行 $h_1$（与 $X$）使
$$\gcd\{\text{$2\times2$ 子式 of }[\lambda H_0-H_{A0};\ \lambda h_1-h_1AN-\Gamma(X)]\}\in\mathbb C^\times.$$
这是**一个 $2\times k$ 铅笔的常数秩问题**，变量是 $h_1$（$k$ 维，受 $h_1N$ 与 $V$ 的约束）与 $X$（$\dim\Gamma$ 维）。

## 做法

1. 由 $H_0,H_{A0}$ 算 $W_L$；若 $\dim W_L<2$，不可行；若 $=2$，$V=W_L$；若 $>2$，还需枚举 $V$。
2. 取 $H$ 的第三条行（张成 $H$ 行空间所需的那条）$h_1$；$h_{A1}=h_1AN+\Gamma(X)$。
3. 算 $2\times k$ 铅笔的 $2\times2$ 子式（$k$ 选 2 个），求其公共根：
   * 若存在 $h_1,X$ 使 gcd 常数 $\Rightarrow$ 可行；
   * 若对所有 $h_1,X$ 都有公根 $\Rightarrow$ 不可行。
4. 回代构造 $L$（顶部 $L_0$，底部两行由 $h_1$ 与依赖关系给出）。

## v3 实现（2026-11-08）

按本文件的约化写了 `c2_pencil_gcd.py`（scratch，未入库）：
固定 $H_0, H_{A0}$，枚举 $h_1\in\mathbb C^k$（小整数网格）与 $X$（$\Gamma$ 方向的小网格），
算两行 $\lambda H_0-H_{A0}$、$\lambda h_1-h_1AN-\Gamma(X)$ 的全部 $2\times2$ 子式，求 gcd；
gcd 为非零常数即“好”。

**结果**：seeds 10/16/21 的小网格内**没有**好对（$h_1,X$）。这与“顶部 $2\times2$ 子式有公根、
$\Gamma$ 小”的结构解释一致。该搜索是见证搜索，不是完备判定；要判定“对所有 $h_1,X$ 都有公根”
需要在参数上做符号 gcd。

## 进展

* 把 $q=3$、$c=2$、$r=1$ 的可行性化为 **$2\times k$ 铅笔的 gcd**；变量是底部行 $h_1$ 与 $\Gamma$ 参数 $X$。
* 解释了 seeds 的失败：顶部块 $[H_0;H_{A0}]$ 的 $2\times2$ 子式有公根（通常是 $H_0$ 的特征值），
  且 $\Gamma=0$（$CA^2N=0$）时 $H_A$ 完全固定，无法消除公根；即使 $\Gamma\ne0$，也只改一个方向。
* 合成例（顶部行是特征向量）正是这种公根的直接来源。

## 最终结论

* $c=2$、$r=1$、$q=3$ 的可行性是一个**低维多项式 gcd 问题**（$2\times k$ 铅笔），
  不再是“枚举六层参数族”的大问题；
* seeds 的“不可行”很可能是真结论（顶部 $2\times2$ 子式有公根 + $\Gamma$ 太小）；
* 算法 v3 应直接枚举 $h_1$ 与 $X$ 并算 gcd，而不是先构造完整 $L$。

## 放弃原因

* 未证“对所有 $h_1,X$ 都有公根”的判定（需要符号 gcd 在参数上）；
* 未处理 $r>1$ 与 $\dim W_L>2$ 的一般情形。

## 残留价值

* 把 $c=2$ 可行性降到 $2\times k$ 铅笔 gcd，可精确实现；
* 为 seeds 的失败提供结构性解释。

## 相关文件

* [attempts/152](152_lift_completion_fixed_l0.md)（提升/$H_A=HAN+\Gamma(X)$）
* [attempts/153](153_c2_complete_theorem.md)（$c=2$ 分类）
* [attempts/121](121_hyperplane_vector_bundle.md)（$c=1$ 的 gcd 判定）

## 状态

* 约化：**[已证-纸面，M2]**。
* 参数 gcd 判定/实现：**[未做]**。
