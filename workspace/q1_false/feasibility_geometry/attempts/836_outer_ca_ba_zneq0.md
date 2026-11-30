# 836 外层：$Z''\ne0$ 时 $\mathcal C_a$ 的分量分类（否决"不可约"）

## 目标

[818](818_Z0_irreducible.md) 已证 $Z''=0$ 时 $\mathcal C_a$ 不可约。本文处理 $Z''\ne0$，回答：

> **Q1.** $Z''\ne0$ 时 $\mathcal C_a=\{U:\dim(U\cap T)=a,\ UZ''\subseteq U+T\}$ 是否不可约？

**答案是否定的**：只要 $Z''(T)\subseteq T$ 且 $Z''$ 在 $V/T$ 上的诱导算子有 $\ge2$ 个不同特征值，
$\mathcal C_a$ 就有多个分量；分量恰好由该算子的不变子空间分类，个数可以是
$\binom{k-t}{d'-a}$（指数级）。[815](815_component_count_exponential.md) 的
$\binom{t}{a}$ 是错的，但"分量数可指数"这个结论在修正后**仍然成立**。

## 先前工作与核对

- [818](818_Z0_irreducible.md)：$Z''=0$ 时 $\mathcal C_a=\mathcal S_a\setminus\mathcal S_{a+1}$ 不可约；
  本文的命题在 $\delta=0$ 时退化为它，因此与 818 相容。
- [805](805_thin_generic_point_gap.md)：一般点须取 $\mathcal C_a$ 的不可约分支；判定依赖 $\mathcal B_a$ 闭。
- [803](803_thin_feas_problem.md) 引 Paper V 推论 12：$\mathcal B_a$ 在固定 $a$ 层上闭；804 只否定全局闭性。
- [814](814_a_dminus2_decision_plan.md)/[816](816_constructible_not_generic.md) 的"$\mathcal B_a$ 非闭、一般点不足"已撤回。
- [815](815_component_count_exponential.md) 的计数已撤回（纤维指标数，不是分量数）。
- [806](806_rho_criterion_not_necessary.md)：不存在单点 $\rho<d'$ 的必要判据。
- [802](802_thin_two_extremes.md)：$UZ''\subseteq T\cap U$ 且 $a<d'$ $\Rightarrow$ $\lambda=0$ 处整层坏（可证的整层坏机制）。

## 命题（$Z''(T)\subseteq T$ 的分量分类）

设 $Z''(T)\subseteq T$，令 $q:V\to V/T$，$\delta:V/T\to V/T$ 为 $Z''$ 的诱导算子。
对 $U$ 记 $W'=q(U)\le V/T$（$\dim W'=d'-a$）。则

$$UZ''\subseteq U+T\quad\Longleftrightarrow\quad \delta(W')\subseteq W'.$$

**证明.** （$\Rightarrow$）$q(UZ'')=q(U)\delta$（因为 $Z''(T)\subseteq T$，$q$ 与 $Z''$ 可交换），
而 $UZ''\subseteq U+T$ 给出 $q(UZ'')\subseteq q(U)+q(T)=W'$，故 $\delta(W')=W'\delta\subseteq W'$。

（$\Leftarrow$）若 $\delta(W')\subseteq W'$，则 $q^{-1}(W')$ 包含 $U$（因为 $q(U)=W'$）与 $T$，
且 $\dim q^{-1}(W')=t+\dim W'=t+d'-a=\dim(U+T)$；所以 $q^{-1}(W')=U+T$。
对 $u\in U$，$q(uZ'')=\delta(q(u))\in\delta(W')\subseteq W'$，故 $uZ''\in q^{-1}(W')=U+T$。$\square$

**分量.** 固定 $\delta$-不变的 $W'\le V/T$（$\dim W'=d'-a$），令
$$X_{W'}=\{U\in\mathrm{Gr}(d',V):\ q(U)=W',\ \dim(U\cap T)=a\}.$$
记 $E=q^{-1}(W')$（$\dim E=t+d'-a$）。$\dim(U\cap T)=a$ 在 $U+T=E$ 时自动成立
（$d'+t-\dim E=a$），故
$$X_{W'}=\{U\in\mathrm{Gr}(d',E):\ U+T=E\},$$
是 $\mathrm{Gr}(d',E)$ 的**开**子集（$U+T\subseteq E$ 恒成立，$U+T=E$ 是开条件），
因而**不可约**，维数 $d'(t-a)$。
由命题，$\mathcal C_a=\bigsqcup_{W'\in I_r(\delta)}X_{W'}$，$I_r(\delta)=\{W'\in\mathrm{Gr}(r,V/T):\delta(W')\subseteq W'\}$，
且不同的 $W'$ 给出不交的 $X_{W'}$（$U$ 决定 $q(U)$）。

> **分支的准确说法.** $I_r(\delta)$ 本身是闭子簇，可以可约、可以是正维的
> （$\delta=\lambda I$ 时 $I_r=\mathrm{Gr}(r,V/T)$；$\delta$ 为单个 Jordan 块时每个 $r$ 至多一个点）。
> $q$ 把 $\mathcal C_a$ 纤维化到 $I_r(\delta)$ 上，纤维 $X_{W'}$ 不可约。因此
> $\mathcal C_a$ 的分支对应 $I_r(\delta)$ 的分支，**前提是各分支的预像不可约**
> （$I_r$ 有限或光滑时成立；一般奇异情形需要平坦性，本文不声称）。
> 只有 $I_r(\delta)$ 有限时才是"每个不变子空间一个分支"。
> （此点经 ChatGPT 2026-11-30 核对后修正。）

**推论（计数）.** 若 $\delta$ 在 $\mathbb C$ 上可对角化且特征值互异，则
$$\#\{\text{分支}\}=\binom{k-t}{d'-a}.$$
特别地 $t=0,a=0$ 给 $\binom{k}{d'}$（正是 805 的 $T=0$ 例）；$\delta=0$（含 $Z''=0$）
给唯一分支，回到 818；$\delta$ 为数量算子也给唯一分支（所有子空间不变）。

## 例子（[精确验证]）

[verify_ca_components.py](../verify_ca_components.py)：

| 参数 | $\delta$ | 预测分支数 | 结果 |
|---|---|---|---|
| $k=4,t=2,d'=2,a=1$，$Z''=\operatorname{diag}(1,2,3,4)$ | $\operatorname{diag}(3,4)$ | $\binom21=2$ | 等价性 590 个随机 $U$ 全部一致；两支各有相容代表；非不变 $W'$ 失败 |
| $k=5,t=2,d'=3,a=1$，$Z''=\operatorname{diag}(1,2,3,4,5)$ | $\operatorname{diag}(3,4,5)$ | $\binom32=3$ | 同上 |

覆盖范围：只这两组矩阵；命题本身是纸面证明。

## badness 在分支上**不是**常数（$a=0$ 反例）

同一分支 $X_{W'}$ 里可以一个点 bad、另一个点 good。取
$$k=4,\quad T=\mathbb Ce_1\ (t=1),\quad d'=1,\quad a=0,\quad Z''=\operatorname{diag}(1,2,3,4),$$
$W'=\mathbb Ce_3$，则 $E=q^{-1}(W')=\operatorname{span}\{e_1,e_3\}$，
$X_{W'}=\mathrm{Gr}(1,E)\setminus\{\mathbb Ce_1\}\cong\mathbb A^1$ 连通。

| $U$ | $P(\lambda)$ | gcd | 判定 |
|---|---|---|---|
| $\mathbb Ce_3$ | $[0,0,\lambda-3,0]$ | $\lambda-3$ | **bad** |
| $\operatorname{span}\{e_3+e_1\}$ | $[\lambda,0,\lambda-3,0]$ | $1$ | **good** |

（$a=0$ 时纤维是单点：$G$ 由 $hZ''$ 的 $T$-分量唯一确定。薄层条件
$d'+t-k=1+1-4=-2<a=0<d'$ 成立。）证书：[verify_badness_varies.py](../verify_badness_varies.py)。

**推论**：
- "badness 在每支上常数"**不成立**，所以不能靠"取一支的代表点"来判定整支；
  正确做法仍是 805 的**一般点**判定——在 $X_{W'}$ 的参数函数域上算纤维 gcd（符号计算），
  而不是随机抽一个 $U$（随机点落在好开集里只证明 YES，不证明 NO）。
- 结合 $\mathcal B_a$ 闭：$X_{W'}\subseteq\mathcal B_a$ $\iff$ $X_{W'}$ 的一般点 bad。
  由于 $X_{W'}$ 是 Grassmannian 的开集，一般点可用有理图卡参数化，不需要准素分解。

## 含义

- **"$Z''\ne0$ 时不可约"是假的**；但分量结构比一般分量分解简单得多：它只依赖**一个算子**
  $\delta=Z''|_{V/T}$ 的不变子空间簇 $I_r(\delta)$，而不是 $\mathcal C_a$ 的抽象分解。
- 因此"分量枚举"在最坏情形确实可能指数（$\binom{k-t}{d'-a}$），但它现在是**可计算、可参数化**的：
  每个分支是一族 $U$（$\mathrm{Gr}(d',q^{-1}(W'))$ 的开集）。
- 对 THIN-FEAS：分支已经**显式**（每个 $X_{W'}$ 是 $\mathrm{Gr}(d',q^{-1}(W'))$ 的开集），
  但坏性在分支上不是常数（上面的 $a=0$ 反例）。所以判定 = 在每个 $X_{W'}$ 的**一般点**上做一次
  函数域 gcd；NO 侧需要符号计算，随机点不够。
- 815 的错误计数被替换为正确的 $\binom{k-t}{d'-a}$；这也解释了为什么 805 的 $T=0$ 例给 $\binom{k}{d'}$。

## 下一步

1. **去掉 $Z''(T)\subseteq T$**：一般 $Z''$ 下 $q(UZ'')\ne\delta(q(U))$，相容条件变成
   "仿射/斜"版本。问题：分量是否仍由某个映射（例如 $T$ 上的一个仿射作用）分类？
2. **一般点 badness 是否只依赖 $W'$ 的 $\delta$-共轭类？** 若只依赖（例如 $Z''$ 在 $W'$ 上的
   谱/若尔当型），则 $I_r(\delta)$ 的指数枚举可以按共轭类去重；若不依赖，需要给出同一 $W'$
   但不同一般点的差别从何而来。
3. 与 [802](802_thin_two_extremes.md) 的 $\lambda=0$ 机制对接：$UZ''\subseteq T\cap U$ 对应
   $W'=0$ 且 $q(UZ'')=0$，是 $X_0$ 这一支的整支坏。

## 最终结论

$$\boxed{\ Z''(T)\subseteq T:\quad \mathcal C_a\ \text{的分支}\ \leftrightarrow\ I_r(\delta)\ \text{的分支},\ \ I_r(\delta)=\{W':\delta(W')\subseteq W'\};\ }
$$
特征值互异时 $I_r(\delta)$ 有限、分支数为 $\binom{k-t}{d'-a}$（可指数）。所以"分量 + 一般点"路线在一般情形
不能靠"$\mathcal C_a$ 不可约"来消去枚举；而坏性在分支上**不是**常数（$a=0$ 反例），
NO 侧必须在每支的一般点上做函数域 gcd。

## 放弃原因

不适用（正面分类 + 反例）。

## 残留价值

- 给出 $\mathcal C_a$ 在 $Z''(T)\subseteq T$ 时的完整分量描述与正确计数，替换 815 的错误结论。
- 把"不可约性"这个开放问题在 $T$-不变情形完全解决（答案：否）。
- 为 THIN-FEAS 提供一个更小的枚举对象（$\delta$ 的不变子空间）。

## 相关文件

- [818](818_Z0_irreducible.md)、[805](805_thin_generic_point_gap.md)、[803](803_thin_feas_problem.md)、
  [806](806_rho_criterion_not_necessary.md)、[802](802_thin_two_extremes.md)；
- 撤回记录：[814](814_a_dminus2_decision_plan.md)、[815](815_component_count_exponential.md)、
  [816](816_constructible_not_generic.md)；
- 精确验证：[verify_ca_components.py](../verify_ca_components.py)；
- 综述：[THIN_STRATUM_SUMMARY.md](../THIN_STRATUM_SUMMARY.md)。
