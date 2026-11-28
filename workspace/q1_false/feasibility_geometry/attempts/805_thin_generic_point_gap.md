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
