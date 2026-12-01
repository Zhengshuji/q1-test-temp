# 845 两条路线的逻辑关系：PINNED 若成立，乘法门目标不可达

## 目标

把"乘法门方向为何反复失败"的结构解释，与 Kronecker 主线的最新候选定理放在同一个逻辑框架里，
指出一个比"哪个引理有漏洞"更硬的约束。

## 事实

1. **PINNED 主定理（候选）**：在原始行满秩模型下，DEC、OPT、FIND 均可在确定性多项式位时间内完成；
   OPT 返回最小阶 $q_{\min}$（[PINNED_MAIN_THEOREM](../../../kronecker/PINNED_MAIN_THEOREM.md)）。
2. **q1**：问计算 $q_{\min}$ 是否 NP-hard（[docs/00](../../../../docs/00_problem.md)）。

## 逻辑推论（[已证-逻辑]）

若 PINNED 主定理成立，则 $q_{\min}$ 可在多项式时间内计算，故 $q1\in\mathrm P$。
于是（除非 $\mathrm P=\mathrm{NP}$）**不存在 q1 的 NP-hardness 归约**。
乘法门方向的目标是构造这样的归约，因此：

$$\boxed{\text{PINNED 主定理}\ \Longrightarrow\ \text{乘法门方向的目标不可达}.}$$

同理，若乘法门能给出 $\exists\mathbb R$-hard 归约，则 $\mathrm P=\exists\mathbb R$；
这不是逻辑矛盾，但是一个极强的副作用，说明两条路线不能同时"都只是差一点"。

## 对"失败原因"的解释

ChatGPT 的分层解释（代数层 $(5a)$、几何层 Kronecker 奇异块、逻辑层 $\forall R$）与这个推论一致：

- 我们此前一直在**区域内部**找门，而 PINNED 主定理若成立，则整个可行域的多项式时间结构已经排除了任何 NP-hard 门；
- 因此那些失败不是"还差一个引理"，而是**目标与主定理互斥**；
- 835 的线性 sound 门、830 的数据分离门，都是这个结构的局部表现，不是通向 hardness 的阶梯。

## 这不等于"乘法门已死"

逻辑上只有两种可能：

1. **PINNED 主定理正确**：乘法门方向应关闭，q1 归入 P；
2. **PINNED 主定理有缺口**：则缺口本身就是项目最重要的对象，乘法门才有意义。

两种情况下，**下一步都是独立复核 PINNED 主定理**，而不是继续造门。

## 对"消去理想是否线性"问题的定位

"$\mathcal I_H$ 是否总线性"仍是好数学问题（844 已把它化为常秩铅笔结构），
但它**不能**在 PINNED 成立时给出 NP-hardness；它最多给出"乘法门不存在"的结构性解释。
所以它的优先级低于复核 PINNED。

## 建议

1. **暂停**乘法门的新构造与新区块枚举；
2. 把力量放到 PINNED 主定理的独立复核，优先：
   - 全频率充分性（§4 的紧列/零次数条件与无穷远换图）；
   - 固定型 $\to$ 子丛分裂的接口（§3）；
   - 动态规划状态合并（§5）与总位界；
3. 若复核发现缺口，再把缺口反馈到乘法门方向；若复核通过，正式关闭硬度侧。

## 等级与状态

- 逻辑推论：**[已证-逻辑]**（只依赖 OPT ∈ P 与 q1 的定义）；
- PINNED 主定理本身：**候选，待独立复核**，本文不声称其正确。

## 相关文件

- [PINNED_MAIN_THEOREM](../../../kronecker/PINNED_MAIN_THEOREM.md)、[PINNED_DEC_AUDIT](../../../kronecker/PINNED_DEC_AUDIT.md)、
- [844](844_constant_rank_pencil.md)、[835](835_R4_counterexample.md)。
