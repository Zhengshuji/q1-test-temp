# 方向总表

> 只列 方向 / 文件 / 最后更新 / 状态 / 一句话结论。细节在各自文件里。

## q1_true（目标：证 NP-hard）

| # | 路线 | 文件 | 最后更新 | 状态 | 一句话结论 |
|---|---|---|---|---|---|
| T1 | 拟阵 / TAP（树增广） | [workspace/q1_true/attempts/01_matroid_tap.md](workspace/q1_true/attempts/01_matroid_tap.md) | 2026-10-27 | **死** | 坐标层 $(5b)$ = 拟阵"无 coloop"，但 $(T)$ 有显式反例，且圈空间不可实现 |
| T2 | min-rank / 覆盖 / 反馈设计 | [workspace/q1_true/attempts/02_minrank_cover.md](workspace/q1_true/attempts/02_minrank_cover.md) | 2026-10-27 | 死/受阻 | 20 条路线全部落在公开的 min-rank $k{=}1$ 或 Lovitz 型 |
| T3 | Z 形式（最大化子空间维数） | [workspace/q1_true/attempts/03_z_formulation.md](workspace/q1_true/attempts/03_z_formulation.md) | 2026-10-27 | 未完成 | 形状对，但 (8c) 缺项、无归约 |
| T4 | 谱切割 / 块结构 | [workspace/q1_true/attempts/04_speccut.md](workspace/q1_true/attempts/04_speccut.md) | 2026-10-27 | 死 | 小素数枚举得到的是域伪影，非结构 |
| T5 | 图/超图归约（CYCLIC-COVER） | [workspace/q1_true/attempts/05_graph_reduction.md](workspace/q1_true/attempts/05_graph_reduction.md) | 2026-10-27 | 死 | 与 T1 同源，TAP 特化不可实现 |
| T6 | 混合情形（代数⊗谱）分离 | [workspace/q1_true/attempts/06_mixed_case.md](workspace/q1_true/attempts/06_mixed_case.md) | 2026-10-27 | 死 | 混合情形无额外组合结构 |
| T7 | 线性截面秩一（Lovitz 型） | [workspace/q1_true/attempts/07_linear_section.md](workspace/q1_true/attempts/07_linear_section.md) | 2026-10-27 | 受阻 | 落在公开问题（线性截面是否含秩一矩阵）|
| T8 | 五次归约尝试总结 | [workspace/q1_true/attempts/00_attempts_and_barriers.md](workspace/q1_true/attempts/00_attempts_and_barriers.md) | 2026-10-27 | 记录 | 五个具体失败点 |
| T9 | 静态输出反馈的 NP-hardness 传递（Löfberg 2026，Betweenness）| [workspace/q1_true/attempts/08_sof_betweenness.md](workspace/q1_true/attempts/08_sof_betweenness.md) | 2026-10-28 | **提出，未做** | 形状匹配（∃参数+根条件+开条件）；有一套可迁移归约模板 |

## q1_false（目标：证多项式）

| # | 路线 | 文件 | 最后更新 | 状态 | 一句话结论 |
|---|---|---|---|---|---|
| F1 | $\dim V+1$ | [workspace/q1_false/attempts/01_dimV_plus_1.md](workspace/q1_false/attempts/01_dimV_plus_1.md) | 2026-10-27 | **推翻** | $n{=}5$ 反例；差 $A^2V_0\subseteq V_0$ 未证 |
| F2 | 层公式（$q(\rho)$ 表） | [workspace/q1_false/attempts/02_layer_formula.md](workspace/q1_false/attempts/02_layer_formula.md) | 2026-10-27 | 部分有效 | 分层正确，紧性 70 对中 69 紧、1 例外已解释 |
| F3 | 中间层 | [workspace/q1_false/attempts/03_middle_layer.md](workspace/q1_false/attempts/03_middle_layer.md) | 2026-10-27 | 有证书 | 中间层存在且不可非平凡放大 |
| F4 | $\rho_{ci}$ 闭式 | [workspace/q1_false/attempts/04_rho_ci.md](workspace/q1_false/attempts/04_rho_ci.md) | 2026-10-27 | 推翻 | 极小 ci 元素上 $\rho$ 不恒定（$\mathbb Q$ 反例）|
| F5 | 贪心闭包 | [workspace/q1_false/attempts/05_greedy_closure.md](workspace/q1_false/attempts/05_greedy_closure.md) | 2026-10-27 | 死 | 20/24，且不可修复（需要非贪心选择）|
| F6 | 两值假设 $\rho^*\in\{\rho_0,\dim V\}$ | [workspace/q1_false/attempts/06_two_values.md](workspace/q1_false/attempts/06_two_values.md) | 2026-10-27 | 推翻 | 三值、甚至更多（F3 反例）|
| F7 | $\rho=d_0{+}1$ 二次型判据 | [workspace/q1_false/attempts/07_quadratic_criterion.md](workspace/q1_false/attempts/07_quadratic_criterion.md) | 2026-10-27 | **有效** | 46/47，可多项式判定该层 |
| F8 | 层紧性引理（THE_LEMMA） | [workspace/q1_false/attempts/00_the_lemma.md](workspace/q1_false/attempts/00_the_lemma.md) | 2026-10-27 | 部分有效 | $\rho=1$ 层有完整刻画（D46/D47） |
| F9 | $P$ 定理（算术侧） | [proof/p_is_polynomial/README.md](proof/p_is_polynomial/README.md) | 2026-10-27 | **成功** | $P\in\mathbf P$，$O(n^4)$ |
| F10 | (5a) 地板 $\rho_{ci}$ vs 真实 $\rho^*$ | [workspace/q1_false/attempts/08_floor_gap.md](workspace/q1_false/attempts/08_floor_gap.md) | 2026-10-27 | 测量完成 | 地板不紧（gap 分布 $\{0{:}7,1{:}8,2{:}1\}$）；地板层失败有线性/二次型判据 |
| F11 | "可控性"刻画 $(5b)\iff(S_\tau,\beta|_H)$ 可控（Q5）| [proof/controllability_equivalence/](proof/controllability_equivalence/README.md) | 2026-10-27 | **否决** | $\beta(\mathcal H)\subseteq B$ 恒成立，输入算子为零 |
| F12 | 矩阵铅笔完成问题（Kronecker 型判据）| [workspace/q1_false/attempts/09_pencil_completion.md](workspace/q1_false/attempts/09_pencil_completion.md) | 2026-10-28 | **提出，未做** | $(5b)$ 是 Kronecker 型条件；完成问题有经典多项式解 |
| F13 | **P 的扩展**：带整数不等式约束的最小维数（S1 区，$c\ge\rho-1$）| [workspace/q1_false/STRATEGY_2026-10-28.md](workspace/q1_false/STRATEGY_2026-10-28.md) | 2026-10-28 | **确定为主攻**，未做 | S1 只有线性+整数条件，与 $P$ 同型 |

## 文献

| # | 主题 | 文件 | 最后更新 |
|---|---|---|---|
| L1 | Fernando 2010（问题真身） | [literature/notes/LITERATURE_2026.md](literature/notes/LITERATURE_2026.md) | 2026-10-24 |
| L2 | 相邻问题的 NP-hardness | [literature/notes/LITERATURE_COMPLEXITY.md](literature/notes/LITERATURE_COMPLEXITY.md) | 2026-10-24 |
| L3 | cover 问题 | [literature/notes/LITERATURE_COVER.md](literature/notes/LITERATURE_COVER.md) | 2026-10-24 |
| L4 | 待补：Emre–Hautus 1980 | — | 待读 |
