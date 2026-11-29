# 828 $W=0$ 的统一 no-go：与 629 合起来看，正秩完全不可能

## 目标

把 827 的 "$AN=NZ'\Rightarrow$ 无 $r>0$ 解" 与 629 的 "$A K_0\subseteq K_0\Leftrightarrow$ 可行 $\Leftrightarrow L_0N=0$" 合并，
写成一条干净的边界，并说明它统一覆盖 598/601/613。

## 设定与两个已知事实

$K_0=\ker[C;CA]=\operatorname{im}N$，$N$ 列满秩；$L=[L_0;R]$，$H=LN$，$H_A=LAN$。

- **827 的推论**：若 $AN=NZ'$（等价于 $A K_0\subseteq K_0$），则不存在 $r=\operatorname{rank}H>0$ 的完整可行解。
- **629**：若 $A K_0\subseteq K_0$，则可行 $\iff L_0N=0$；且 $q_{\min}=r_0$。

## 合并定理（[已证-纸面]）

设 $A K_0\subseteq K_0$。则对任何 $L$：

$$\text{可行}\iff L_0N=0\iff \operatorname{rank}H=0 .$$

**证明.**
- 若 $L_0N=0$：取 $L=L_0$（$q=r_0$）或任意满足 $LN=0$ 的 $L$，则 $H=0$、$H_A=0$，两条秩条件都化为
  $\operatorname{rank}[0;CA;C]=\operatorname{rank}[0;CA;C]$，成立（629）。
- 若 $L_0N\ne0$：则 $\operatorname{rank}H\ge\operatorname{rank}(L_0N)>0$，与 827 的"无 $r>0$ 解"矛盾（629）。$\square$

**注意**：$LN=0$ 不要求 $L=0$；$L$ 的行可以落在 $\operatorname{row}[C;CA]$ 中。所以"$r>0$ 不可能"与"存在 $r=0$ 的可行 $L$"并不冲突。

## 对 598/601/613 的统一结论

三者都满足 $AN=NZ'$（$Z'$ 分别为 $\operatorname{diag}(0,1,0)$、$J$、$C_3$），故：

$$\boxed{\text{它们没有任何 }r>0\text{ 的完整可行解}.}$$

它们的门需要 $r=1$ 或 $2$，所以门构造从**实现层**就不可能成立——这比 820 的"指定 witness 违反 $(5a)$"更强，
也解释了 826 的筛选表为何在门上仍要回到 $(5a)$：其实连秩正解都不存在。

> 保留的细节：三者的 $L_0$ 都是 0，若 $q>0$ 且取 $LN=0$，则 $H=0$、$r=0$，这是**平凡解**（不满足门的正秩要求），
> 与"门不可实现"不矛盾。q1 的 $q$ 是行数，$q>0$ 而 $\operatorname{rank}H=0$ 完全可能。

## 边界：$W\ne0$ 是唯一可能有正秩解的區域

- $W=0$：正秩 impossible（本文）。
- $W\ne0$：827 的单行泄漏族表明 $\operatorname{rank}W=1$ 就可以有任意 $r$ 的完整解。

因此，**任何想承载 hardness 的乘法门必须使用 $W\ne0$**；这是本项目此前 630/633 的"只剩 $W\ne0$"结论的一个更干净的证明。

## 等级与状态

- 合并定理：**[已证-纸面]**（依赖 629 与 827）；
- 未 Lean；未用例子。

## 相关文件

- [629](../../../q1_false/feasibility_geometry/attempts/629_invariant_K0_trivial.md)、[827](827_joint_rowspace_criterion.md)；
- [598](../../../q1_false/feasibility_geometry/attempts/598_right_pencil_product_gate.md)、
  [601](../../../q1_false/feasibility_geometry/attempts/601_linear_gate_exists.md)、[613](613_irreducible_gate.md)、[820](820_5a_gap_right_pencil.md)。
