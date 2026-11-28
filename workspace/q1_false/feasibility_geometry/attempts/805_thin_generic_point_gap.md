# 805 薄层 XP 论证的缺口：一般点检验的是 $S_a$，不是 $C_a$

## 目标

审计 [803](803_thin_feas_problem.md) 的"THIN-FEAS 可判定、属 XP（参数 $d'$）"论证
（803 的「上界方向」一节）。本文不给出新的复杂度结论，只把该论证的缺口固定下来。

## 设想与理由

803 的论证是：

1. $X=\{U:\text{相容且坏}\}$ 在薄层里闭；
2. 于是 $X=\text{整层}\iff X$ 含非空 Zariski 开集 $\iff$ 一般点 $\in X$；
3. 取图卡坐标为独立超越元，做一次 $\mathbb C(t)[\lambda]$ 上的 gcd 判定。

问题在于：THIN-FEAS 问的是 $C_a\subseteq B_a$（相容层是否整条落进坏集），
不是 $X=S_a$。在"兼容性是真正约束"的情形里 $C_a$ 是 $S_a$ 的**真**闭子集，
而 $X=C_a\cap B_a\subseteq C_a\subsetneq S_a$，所以

$$X=S_a\ \text{恒假},\qquad \text{而 }S_a\text{ 的一般点}\notin C_a .$$

于是第 2 步的等价对 THIN-FEAS 不提供任何信息：一般点根本不在问题的定义域里。

## 做法

取 Paper V §VI(A) 的薄层例子（也是 801/802 的 $e_1e_3^\top$ 族）：
$k=4$、$t=2$、$d'=2$、$T=\operatorname{span}\{e_1,e_2\}$、$Z''=e_1e_3^\top$（行作用 $e_1\mapsto e_3$），
图卡 $U=\operatorname{span}\{e_1,(s,1+t,1,u)\}$。此时

$$UZ''=\mathbb Ce_3,\qquad U+T=\operatorname{span}\{e_1,e_2,(s,1+t,1,u)\},$$

而 $e_3=v-s e_1-(1+t)e_2-u e_4$，故

$$U\text{ 相容}\iff e_3\in U+T\iff u=0 .$$

即 $C_a$ 是超平面 $\{u=0\}$，是 $S_a$ 的真闭子集；而 $S_a$ 的一般点（$u$ 为超越元）**不相容**。
脚本 [thin_generic_gap.py](../thin_generic_gap.py) 用符号消元验证了这一点：
相容方程给出唯一解 $(\alpha,\beta,\gamma,u)=(-s,-t-1,1,0)$，且 $u=1$ 时秩检验判为不相容。

## 进展

- 确认 803 的第 2 步把 $X=C_a\cap B_a$ 与 $S_a$ 混同；在 $C_a$ 真闭时，
  一般点检验的输出与 $C_a\subseteq B_a$ 无关。
- 这不是 802/804 的闭性结论的问题：$B_a$ 在固定 $a$ 层上闭仍然成立；
  问题只在"用 $S_a$ 的一般点判定 $C_a$"这一步。

## 正确的判定结构（可判定性的正面向）

把 803 的一般点检验搬到正确的对象上，可以得到一个（效率未知但）正确的判定原则：

> **命题.** 设 $C_a=\bigcup_j Z_j$ 是 $C_a$ 的不可约分解（有限个闭不可约分支）。
> 则 $C_a\subseteq B_a$ 当且仅当每个 $Z_j$ 的一般点属于 $B_a$。

**证明.** 若 $C_a\subseteq B_a$，显然每个 $Z_j$ 的一般点（作为 $Z_j$ 的点）属于 $B_a$。
反之，若 $Z_j$ 的一般点 $\eta_j\in B_a$，则 $Z_j\cap B_a$ 是 $Z_j$ 中含 $\eta_j$ 的闭集；
一般点是稠密的，故 $Z_j\cap B_a$ 在 $Z_j$ 中稠密；又 $B_a$ 闭，故 $Z_j\subseteq B_a$。
对有限个 $j$ 取并即得 $C_a\subseteq B_a$。$\square$

于是 THIN-FEAS 的正确判定流程是：

1. 求 $C_a$ 的不可约分解（或至少每个分支的一个参数化/一般点）；
2. 在每个分支的一般点上算 $\deg g_\rho$（和 803 一样的 gcd 检验，但对象是 $C_a$ 的分支）；
3. 若所有分支的一般点都坏，则 THIN-FEAS = NO；否则 YES。

**代价**：第 1 步是主理想/准素分解或量词消去，最坏代价是双指数；第 2 步在每个分支上是
$d'$ 固定的多项式时间算术。**因此**：可判定性成立，但"XP（参数 $d'$）"要求第 1 步能
在 $d'$ 固定时多项式时间完成，这一点没有证明；$C_a$ 的分支数/次数是否有与 $k,d',t$ 无关的界，
就是当前真正的技术缺口。

## 最终结论

**803 的 XP/可判定论证不成立**。正确的表述是：

- THIN-FEAS 仍可在 $\mathbb C$ 上用代数闭域的量词消去判定（存在性理论可判定）；
- 但"一次一般点检验即 XP"没有证明；正确的检验对象是 $C_a$ 的**不可约分量**的一般点
  （或 $C_a$ 的一个参数化），而 $C_a$ 可能为空、真闭、甚至可约；
- 因此 THIN-FEAS 的复杂度仍开放，不能写"属 XP 已证"。

## 残留价值

- 把 THIN-FEAS 的正确判定对象固定为 $C_a\subseteq B_a$，而不是 $X=S_a$；
- 给出一个可复用的符号证书（超平面型 $C_a$ + 不相容的一般点），
  可用于检验未来任何"一般点"型判据；
- 指出下一步的明确技术问题：$C_a$ 的不可约分解/参数化是否有与 $k,d',t$ 无关的界。

## 相关文件

- [803](803_thin_feas_problem.md)（被审计的 XP 论证）、[802](802_thin_two_extremes.md)（整层坏/可行）、
  [804](804_bad_not_closed.md)（全局闭性反例）；
- [THIN_STRATUM_SUMMARY.md](../THIN_STRATUM_SUMMARY.md)（§四.3 的"XP 已证"需改）；
- 脚本：[thin_generic_gap.py](../thin_generic_gap.py)。
