# 794 $\mathrm{DEC}\in\mathrm{RP}$ 的一个 regime：$d'+t\ge k+1$（相容自动 + 坏薄）

> 2026-11-28。793 给内层 RP，788 说坏集薄、可行集开。两者合起来，在"相容自动"的 regime 里外层也是 RP。
> 状态：**[已证-纸面]**（随机化算法 + 单边正确 + 完备性）+ 需注意的抽样前提。

## Regime 与几何

固定 $d'$，设 $d'+t\ge k+1$（$t=\dim T$）。对 $\mathrm{Gr}(d',k)$ 的**一般** $U$：$a=\dim(U\cap T)=d'+t-k\ \ge1$，且

$$\dim(U+T)=d'+t-a=k\ \Longrightarrow\ U+T=\mathbb C^k\ \Longrightarrow\ \text{相容 }UZ''\subseteq U+T\ \text{自动}.$$

于是外层量词退化为"$\exists U\in\mathrm{Gr}(d',k),\ U\supseteq U_0$，使纤维不坏"。由 788：坏集闭且薄、可行集（在 $\mathrm{Gr}$ 里）**开**；非空则稠密。

## 算法（RP）

1. 随机取有理 $U\in\mathrm{Gr}(d',k)$ 且 $U\supseteq U_0$（有理点稠密，直接取随机有理基）；
2. 检查相容（数值秩判定，$\operatorname{poly}$）；
3. 对 $U$ 跑 793 的内层 RP 测试（随机 $t$ 上算数值 resultant）：
   - 出现非零 resultant ⟹ 输出 **YES**（带见证）；
   - 否则重取 $U$（或换 $t$）。

**正确性**：

- **单边**：只有在拿到具体见证（$U$ 相容、$t$ 使 resultant 非零）时才输出 YES ⟹ 不会把 NO 判成 YES ✓；
- **完备性**：若该 $d'$ 层可行（即 $\mathrm{Gr}\setminus\mathcal B\ne\varnothing$），由 788 它是开集、故稠密，随机 $U$ 落在其中的概率 $\ge1-\varepsilon$；落在其中时 793 的测试以高概率给出见证 ⟹ 接受 ✓。

故在该 regime 里，固定 $d'$ 的判定 $\in\mathrm{RP}$；对 $\mathrm{DEC}(q)$ 只需对每个 $d'\le\min(q,k)$ 且满足 $d'+t\ge k+1$ 的层各跑一次（有限多个）。

## 适用范围与缺口

$$\boxed{d'+t\ge k+1:\ \mathrm{DEC}\ \text{的该层}\in\mathrm{RP};\qquad d'+t\le k:\ \text{仍开放}}$$

- $d'+t\le k$ 时相容**不自动**：相容集是行列式型/Schubert 型子簇（$t=1$ 时甚至有限，见 774 定理 A），随机抽样会在它上面失败——需要枚举或符号方法；
- 特别地，$t=1$（733/764 所在）不在 RP regime 里，这与 774 的"有限"结论一致（有限层用枚举更像 P 而不是 RP）。

## 与 682、793 的关系

- 682 的"固定 $d'$ 的可行性 ∈ RP"当年是条件性的（靠"Zariski 稠密"的假设，被 685 降级）；现在：**内层**由 793 无条件 RP，**外层**在 $d'+t\ge k+1$ 由 788 的"坏薄"给出稠密性——假设变成了定理；
- 但两个 regime 的边界（$d'+t\le k$）仍是开放的。

## 诚实标注

- 这是"$\mathrm{DEC}$ 在某个 regime 上 ∈ RP"，**不是** $\mathrm{DEC}\in\mathrm{RP}$；
- 抽样前提：$\mathrm{Gr}$ 上有理点稠密、且随机有理基几乎必然给出一般位置（$a=d'+t-k$）——标准；
- 内层测试的失败概率由 793 控制；外层由"可行的开稠密性"控制。

## 相关文件

- [793](793_inner_RP.md)、[788](788_outer_open_set.md)、[786](786_shared_direction_theorem.md)、[774](774_outer_t_stratification.md)、[682](682_fixed_d_RP.md)

## 状态

- Regime 内 $\mathrm{DEC}\in\mathrm{RP}$：**[已证-纸面]**；
- $d'+t\le k$：**开放**（$t=1$ 是有限层，$t\ge2$ 需要行列式型相容集的枚举/符号方法）；
- 未做：把 $d'+t\le k$ 的情形接上（可能要枚举不变子空间，或对相容簇做符号抽样）。
