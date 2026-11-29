# 818 $Z''=0$ 时 $\mathcal C_a$ 不可约：815 的更正与"分量 + 一般点"路线的一个正面情形

## 目标

把 [815](815_component_count_exponential.md) 的"$\binom{t}{a}$ 个不可约分量"彻底更正，并给出一个正面结构结果：
当 $Z''=0$ 时，交数层 $\mathcal C_a=\{U:\dim(U\cap T)=a\}$ **不可约**。由此，"分量分解 + 每分量一般点"
（[805](805_thin_generic_point_gap.md) 的判定结构）在这一情形只需**一次**检验，不涉及分量枚举。

## 设想与理由

815 的构造是：固定 $S=U\cap T$（$\dim S=a$），取 $W\le V/S$ 为 $d'-a$ 维且 $W\cap(T/S)=0$，令 $U$ 为 $W$ 的原像。
对不同的 $S$ 这些 $U$ 集合互不相交，815 据此断言它们是不可约分量。

但"互不相交的子族"不等于"分量"：它们都是同一闭集
$$\mathcal S_a=\{U\in\mathrm{Gr}(d',V):\ \dim(U\cap T)\ge a\}$$
的子集，而 $\mathcal S_a$ 是 Schubert 型闭集、**不可约**；$\{\dim(U\cap T)=a\}$ 只是它的开子集。
不同 $S$ 给出的是映射 $U\mapsto U\cap T$ 的**纤维**，不是分量。

## 做法（证明）

设 $V=\mathbb C^k$，$T\le V$，$\dim T=t$，$d'\le k$，$0\le a\le\min(d',t)$。

1. **$\mathcal S_a$ 是入射簇的像.** 令
   $$\mathcal I_a=\{(S,U):\ S\le T,\ \dim S=a,\ S\le U\le V,\ \dim U=d'\}.$$
   投影 $\pi:\mathcal I_a\to\mathrm{Gr}(d',V)$，$(S,U)\mapsto U$。则
   $$\pi(\mathcal I_a)=\{U:\dim(U\cap T)\ge a\}=\mathcal S_a:$$
   包含 "$\supseteq$" 取 $U\cap T$ 内任一 $a$ 维 $S$；"$\subseteq$" 显然。

2. **$\mathcal I_a$ 不可约.** 投影 $\mathcal I_a\to\mathrm{Gr}(a,T)$，$(S,U)\mapsto S$，是纤维丛，
   纤维 $\cong\mathrm{Gr}(d'-a,\,V/S)$。底 $\mathrm{Gr}(a,T)$ 与纤维都不可约，故全空间不可约
   （标准事实：不可约底上、不可约纤维的纤维丛不可约；等价地，$\mathcal I_a$ 是齐性空间
   $\mathrm{GL}(V)$ 作用下的轨道，故不可约）。

3. **$\mathcal S_a$ 不可约、闭.** 连续像 $\pi(\mathcal I_a)$ 不可约；$\dim(U\cap T)\ge a$ 是闭条件
   （秩条件），故 $\mathcal S_a$ 闭且不可约。

4. **$\mathcal C_a$ 不可约.** $Z''=0$ 时相容性 $UZ''=0\subseteq U+T$ 自动成立，故
   $$\mathcal C_a=\{U:\dim(U\cap T)=a\}=\mathcal S_a\setminus\mathcal S_{a+1},$$
   是 $\mathcal S_a$ 的非空开子集（$a<d'$ 时非空），因而是不可约的。

> **注（$a=d'$ 的边界）**：$a=d'$ 时 $\mathcal C_a=\mathrm{Gr}(d',T)$，同样不可约；上式按
> $\mathcal S_{d'+1}=\varnothing$ 理解即可。

## 进展

- 证明完成（[已证-纸面]；用到两条标准事实：Grassmannian 不可约、不可约底+不可约纤维的丛不可约）。
- 815 的"分量数指数"结论**撤回**：$\binom{t}{a}$ 是纤维的指标数，不是分量数。
- 对 814–816 的争论给出确定答案：在 $Z''=0$ 的薄层里，$\mathcal C_a$ 只有一个不可约分支，
  "一般点"检验是**充分必要**的（配合 803 的 $\mathcal B_a$ 逐层闭性）。

## 最终结论

$$Z''=0\ \Longrightarrow\ \mathcal C_a\ \text{不可约（任意 }a\text{）}.$$

因此：
- 一般点坏 $\Rightarrow$（$\mathcal B_a$ 闭 + $\mathcal C_a$ 不可约）整层坏，THIN-FEAS = NO；
- 一般点好 $\Rightarrow$ 可行集在 $\mathcal C_a$ 中含开稠密集，THIN-FEAS = YES（且可行点可取一般点）。

即"分量分解"在这一情形退化为**一次**纤维 gcd 判定；分量数爆炸（若存在）只能来自 $Z''\ne0$ 的相容切片
$\{UZ''\subseteq U+T\}$ 与 $\mathcal S_a$ 的交，而不是交数层本身。

## 放弃原因

不适用（正面结果）。

## 残留价值

- 撤销 815 的错误计数，并把"分量 + 一般点"路线的适用范围讲清楚；
- 把"分量数是否有界"这一开放问题精确定位到 $Z''\ne0$ 的相容切片；
- 与 805 的 $T=0$ 指数例不冲突（那里 $Z''=\operatorname{diag}(1,\dots,k)\ne0$，且 $T=0$，机制不同）。

## 相关文件

- [815](815_component_count_exponential.md)（被更正）、[814](814_a_dminus2_decision_plan.md)、[816](816_constructible_not_generic.md)；
- [805](805_thin_generic_point_gap.md)（分支一般点判定）、[803](803_thin_feas_problem.md)（$\mathcal B_a$ 逐层闭）；
- [THIN_STRATUM_SUMMARY.md](../THIN_STRATUM_SUMMARY.md)。
