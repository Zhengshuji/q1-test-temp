# 835 外层：$\mathcal C_a\subseteq\mathcal B_a$ 在 $Z''\ne0$ 时的分支问题

## 目标

[818](818_Z0_irreducible.md) 已证 $Z''=0$ 时 $\mathcal C_a$ 不可约，于是"分量 + 一般点"退化为
**一次**纤维 gcd 判定。本文处理剩下的情形：

> **Q1.** $Z''\ne0$ 时 $\mathcal C_a=\{U:\dim(U\cap T)=a,\ UZ''\subseteq U+T\}$ 是否仍不可约？
> 若可约，分支数由什么控制？

这决定 THIN-FEAS 是否必须做分量枚举；不提出新判据。

## 先前工作与核对

- [818](818_Z0_irreducible.md)：$Z''=0$ 时 $\mathcal C_a=\mathcal S_a\setminus\mathcal S_{a+1}$ 不可约
  （$\mathcal S_a$ 是 Schubert 闭集，818 用入射簇投影证明），任意 $a$。
- [815](815_component_count_exponential.md) 的"$\binom{t}{a}$ 个分量"**已撤回**：那是 $U\mapsto U\cap T$ 的纤维指标数。
- [805](805_thin_generic_point_gap.md)：一般点须取 $\mathcal C_a$ 的不可约分支，且该判定依赖 $\mathcal B_a$ **闭**。
- [803](803_thin_feas_problem.md) 引 Paper V 推论 12：$\mathcal B_a$ 在固定 $a$ 层上闭；
  [804](804_bad_not_closed.md) 只否定整条 $\mathrm{Gr}(d',k)$ 上的全局闭性。
- [814](814_a_dminus2_decision_plan.md)/[816](816_constructible_not_generic.md) 的"$\mathcal B_a$ 非闭、一般点不足"
  已撤回（前提不成立）。
- [806](806_rho_criterion_not_necessary.md)：不存在"单点 $\rho<d'$"式的必要判据。
- [802](802_thin_two_extremes.md)：$UZ''\subseteq T\cap U$ 且 $a<d'$ $\Rightarrow$ $\lambda=0$ 处整层坏
  ——目前少数**可证**的整层坏机制。

## 设想与理由

$\mathcal C_a=\mathcal S_a\cap\{\text{相容}\}$，其中 $\mathcal S_a$ 不可约（818），相容条件是闭条件。
**闭子集可以可约**，所以 818 的论证不能直接搬到 $Z''\ne0$。

结构上，固定 $S=U\cap T\in\operatorname{Gr}(a,T)$，有 $U=\pi_S^{-1}(W)$，$W\le V/S$，$\dim W=d'-a$，
$W\cap(T/S)=0$。相容性写成对 $W$ 的条件
$$WZ''\subseteq W+T/S\quad(\text{在 }V/S\text{ 中}).$$
若 $TZ''\subseteq T$，则 $SZ''\subseteq T$，上式化简为 $\pi_S(WZ'')\subseteq W+T/S$；
这是关于 $W$ 的闭条件，可能把纤维 $\mathrm{Gr}(d'-a,V/S)$ 切成多块。

于是有两个可判死的问题：

- **Q1a（反例）**：是否存在 $Z''\ne0$、$a\ge1$ 使 $\mathcal C_a$ 有 $\ge2$ 个不可约分支？
- **Q1b（证明）**：若总是不可约，能否把 $\mathcal C_a$ 写成某个不可约参数空间的纤维/像
  （例如相容条件在纤维方向线性，则 $\mathcal C_a$ 是子丛）？

## 做法

1. **先找反例**：$k=4$、$d'=2$、$t=2$、$a=1$ 的图卡上取若干 $Z''$，精确解相容条件，
   看 $\mathcal C_a$ 是否出现两块（例如两个不同的 $S$-纤维各成一支）。
2. **结构化尝试**：在 $TZ''\subseteq T$ 的情形把条件写成 $\pi_S(WZ'')\subseteq W+T/S$，
   检查它对 $W$ 是否为线性条件（若是，$\mathcal C_a\to\operatorname{Gr}(a,T)$ 是子丛，不可约）。
3. **若找到可约例**：记录两个分支的一般点给出的不同结论（一个坏、一个好），
   这直接给出 THIN-FEAS 需要分量枚举的实例结构，也给 805 的判定流程一个真实用例。

## 进展

- 复核 818：证明成立（入射簇投影 + 纤维丛不可约），815 的计数确为纤维指标数。
- 把开放问题精确定位到 $Z''\ne0$ 的相容切片；此前 814–816 的"非闭/一般点不足"不成立。
- 未做：小实例枚举、$TZ''\subseteq T$ 情形下的线性性证明。

## 最终结论

目前只能说：$Z''=0$ 已解决（818）；$Z''\ne0$ 时 $\mathcal C_a$ 的不可约性**开放**，
而它决定 THIN-FEAS 是否需要分量枚举。在 Q1 解决前，不应把"分量数指数"（815）当已知，
也不应把 802 的整层分类当已知（依赖 806 否定的判据）。

## 放弃原因

不适用（路线刚确定，尚未失败）。

## 残留价值

- 把"分量枚举 vs 不枚举"的争论压缩成一条不可约性命题（818 已给出 $Z''=0$ 的正面答案）。
- 明确区分两件事：$\mathcal C_a$ 的**分支数**（几何）与**构造一般点的成本**（算法）。
- 给出可判死的入口：先在小图卡上找可约例，再尝试把 $\mathcal C_a$ 写成子丛。

## 相关文件

- [818](818_Z0_irreducible.md)、[805](805_thin_generic_point_gap.md)、[803](803_thin_feas_problem.md)、
  [806](806_rho_criterion_not_necessary.md)、[802](802_thin_two_extremes.md)；
- 撤回记录：[814](814_a_dminus2_decision_plan.md)、[815](815_component_count_exponential.md)、
  [816](816_constructible_not_generic.md)；
- 综述：[THIN_STRATUM_SUMMARY.md](../THIN_STRATUM_SUMMARY.md)；
- 内层证书的定位：[workspace/direct_Find/AUDIT_2026-11-30.md](../../../direct_Find/AUDIT_2026-11-30.md)。
