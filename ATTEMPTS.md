# 尝试总表

## 当前研究方向（2026-10-28 定稿，取代此前的 T/F 并列结构）

> 依据：[docs/07_literature_review.md](docs/07_literature_review.md) 的文献核查 + [STRATEGY](workspace/q1_false/STRATEGY_2026-10-28.md)。
> **只有四条是活的**；其余全部归档到 `archive/attempts_2026-10/`。

| # | 研究方向 | 文件 | 状态 | 一句话 |
|---|---|---|---|---|
| **L1** | **S1：容器唯一区的判定**（$c\ge\rho-1$）| [STRATEGY](workspace/q1_false/STRATEGY_2026-10-28.md)、[theorem.md §21–§25](proof/rho1_layer/theorem.md) | **维数路线已死** | 判据 $\dim K\ge\rho$ 被反例反驳；更强的负结果：可行性**不由** $(\rho,c,\mu,\nu)$ 决定 ⟹ **没有维数捷径**。剩两条路：Q-C1（Grassmannian）或硬度 |
| **L2** | **$\tau$ 量词的消除**（T11）| [theorem.md §17–§19, §27](proof/rho1_layer/theorem.md) | **完成**（判据层面）| 定理 27.2 证明 $m\ge3$（归纳 + 单调性，界 $2d(m-1)$）；[精确验证 195/195]。$\tau$ 量词 = 系数比较（多项式）✓。**剩**：$\exists(\mathcal U,\mathcal H)$ 的 Grassmannian 量词 |
| **L3** | **算术侧收尾**：$P\in\mathbf P$ 的 Lean 补全（$\sigma$）+ Emre–Hautus 参数化备选 | [proof/p_is_polynomial/](proof/p_is_polynomial/README.md) | 收尾 | 文献未覆盖（Emre–Hautus 只做 supremal）|
| **L4** | **硬度候选**：Löfberg gadget 迁移（Betweenness）| [workspace/q1_true/attempts/08_sof_betweenness.md](workspace/q1_true/attempts/08_sof_betweenness.md) | 备用 | 风险高、收益大，等 L1/L2 有结论再动 |
| **L5** | **Phase III 硬度骨架**（专家 QA9 §6 的两段式）| [workspace/q1_true/attempts/02_hardness_skeleton.md](workspace/q1_true/attempts/02_hardness_skeleton.md) | **设计稿** | Stage 1：2 个子式给双线性消元多项式；Stage 2：$\lambda[V\mid0]+[B\mid Z]$ 恒可实现，但 $(C,L_0)$ 钉死 $V,Z$ 是缺口（随机普查：$Z\not\subseteq V$ 595/596）|

### 参考（不主攻，但文献依据已备）

| # | 内容 | 文件 |
|---|---|---|
| R1 | 矩阵铅笔完成问题（Kronecker 型条件；Dodig 2008）| [F12](workspace/q1_false/attempts/09_pencil_completion.md) |
| R2 | 已死的 17 条路线（T1–T7、F1–F8、F10）| [archive/attempts_2026-10/](archive/attempts_2026-10/) |

---

# 方向总表

> 只列 方向 / 文件 / 最后更新 / 状态 / 一句话结论。细节在各自文件里。

## q1_true（目标：证 NP-hard）

| # | 路线 | 文件 | 最后更新 | 状态 | 一句话结论 |
|---|---|---|---|---|---|
| T1 | 拟阵 / TAP（树增广） | [archive/attempts_2026-10/q1_true/01_matroid_tap.md](archive/attempts_2026-10/q1_true/01_matroid_tap.md) | 2026-10-27 | **死** | 坐标层 $(5b)$ = 拟阵"无 coloop"，但 $(T)$ 有显式反例，且圈空间不可实现 |
| T2 | min-rank / 覆盖 / 反馈设计 | [archive/attempts_2026-10/q1_true/02_minrank_cover.md](archive/attempts_2026-10/q1_true/02_minrank_cover.md) | 2026-10-27 | 死/受阻 | 20 条路线全部落在公开的 min-rank $k{=}1$ 或 Lovitz 型 |
| T3 | Z 形式（最大化子空间维数） | [archive/attempts_2026-10/q1_true/03_z_formulation.md](archive/attempts_2026-10/q1_true/03_z_formulation.md) | 2026-10-27 | 未完成 | 形状对，但 (8c) 缺项、无归约 |
| T4 | 谱切割 / 块结构 | [archive/attempts_2026-10/q1_true/04_speccut.md](archive/attempts_2026-10/q1_true/04_speccut.md) | 2026-10-27 | 死 | 小素数枚举得到的是域伪影，非结构 |
| T5 | 图/超图归约（CYCLIC-COVER） | [archive/attempts_2026-10/q1_true/05_graph_reduction.md](archive/attempts_2026-10/q1_true/05_graph_reduction.md) | 2026-10-27 | 死 | 与 T1 同源，TAP 特化不可实现 |
| T6 | 混合情形（代数⊗谱）分离 | [archive/attempts_2026-10/q1_true/06_mixed_case.md](archive/attempts_2026-10/q1_true/06_mixed_case.md) | 2026-10-27 | 死 | 混合情形无额外组合结构 |
| T7 | 线性截面秩一（Lovitz 型） | [archive/attempts_2026-10/q1_true/07_linear_section.md](archive/attempts_2026-10/q1_true/07_linear_section.md) | 2026-10-27 | 受阻 | 落在公开问题（线性截面是否含秩一矩阵）|
| T8 | 五次归约尝试总结 | [archive/attempts_2026-10/q1_true/00_attempts_and_barriers.md](archive/attempts_2026-10/q1_true/00_attempts_and_barriers.md) | 2026-10-27 | 记录 | 五个具体失败点 |
| T9 | 静态输出反馈的 NP-hardness 传递（Löfberg 2026，Betweenness）| [workspace/q1_true/attempts/08_sof_betweenness.md](workspace/q1_true/attempts/08_sof_betweenness.md) | 2026-10-28 | **提出，未做** | 形状匹配（∃参数+根条件+开条件）；有一套可迁移归约模板 |
| T10 | 硬度归约的**精确目标**（blueprint：形式 A/B/C + Löfberg gadget 对照 + 三大障碍）| [workspace/q1_true/attempts/09_hardness_blueprint.md](workspace/q1_true/attempts/09_hardness_blueprint.md) | 2026-10-29 | **蓝图**，未做 | 障碍：自由度不匹配、Bad 不可设计、$\exists(\mathcal U,\mathcal H)$ 第二层量词 |
| T11 | 层判定 NP/$\exists\mathbb R$-难的**具体归约尝试**（路线 11c）| [workspace/q1_true/attempts/10_hardness_attempt.md](workspace/q1_true/attempts/10_hardness_attempt.md) | 2026-10-30 | **失败**（有记录）| 用"两个型层成员编码一位布尔变量"；四个卡点：型层非乘积集、$(5b)$ 是闭集命中、正维数族要统一覆盖、$\mathbb F_p$ 构造不可提升到 $\mathbb Q/\mathbb C$ |

## q1_false（目标：证多项式）

| # | 路线 | 文件 | 最后更新 | 状态 | 一句话结论 |
|---|---|---|---|---|---|
| F1 | $\dim V+1$ | [archive/attempts_2026-10/q1_false/01_dimV_plus_1.md](archive/attempts_2026-10/q1_false/01_dimV_plus_1.md) | 2026-10-27 | **推翻** | $n{=}5$ 反例；差 $A^2V_0\subseteq V_0$ 未证 |
| F2 | 层公式（$q(\rho)$ 表） | [archive/attempts_2026-10/q1_false/02_layer_formula.md](archive/attempts_2026-10/q1_false/02_layer_formula.md) | 2026-10-27 | 部分有效 | 分层正确，紧性 70 对中 69 紧、1 例外已解释 |
| F3 | 中间层 | [archive/attempts_2026-10/q1_false/03_middle_layer.md](archive/attempts_2026-10/q1_false/03_middle_layer.md) | 2026-10-27 | 有证书 | 中间层存在且不可非平凡放大 |
| F4 | $\rho_{ci}$ 闭式 | [archive/attempts_2026-10/q1_false/04_rho_ci.md](archive/attempts_2026-10/q1_false/04_rho_ci.md) | 2026-10-27 | 推翻 | 极小 ci 元素上 $\rho$ 不恒定（$\mathbb Q$ 反例）|
| F5 | 贪心闭包 | [archive/attempts_2026-10/q1_false/05_greedy_closure.md](archive/attempts_2026-10/q1_false/05_greedy_closure.md) | 2026-10-27 | 死 | 20/24，且不可修复（需要非贪心选择）|
| F6 | 两值假设 $\rho^*\in\{\rho_0,\dim V\}$ | [archive/attempts_2026-10/q1_false/06_two_values.md](archive/attempts_2026-10/q1_false/06_two_values.md) | 2026-10-27 | 推翻 | 三值、甚至更多（F3 反例）|
| F7 | $\rho=d_0{+}1$ 二次型判据 | [archive/attempts_2026-10/q1_false/07_quadratic_criterion.md](archive/attempts_2026-10/q1_false/07_quadratic_criterion.md) | 2026-10-27 | **有效** | 46/47，可多项式判定该层 |
| F8 | 层紧性引理（THE_LEMMA） | [archive/attempts_2026-10/q1_false/00_the_lemma.md](archive/attempts_2026-10/q1_false/00_the_lemma.md) | 2026-10-27 | 部分有效 | $\rho=1$ 层有完整刻画（D46/D47） |
| F9 | $P$ 定理（算术侧） | [proof/p_is_polynomial/README.md](proof/p_is_polynomial/README.md) | 2026-10-27 | **成功** | $P\in\mathbf P$，$O(n^4)$ |
| F10 | (5a) 地板 $\rho_{ci}$ vs 真实 $\rho^*$ | [archive/attempts_2026-10/q1_false/08_floor_gap.md](archive/attempts_2026-10/q1_false/08_floor_gap.md) | 2026-10-27 | 测量完成 | 地板不紧（gap 分布 $\{0{:}7,1{:}8,2{:}1\}$）；地板层失败有线性/二次型判据 |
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
| q1_true | [03_hardness_pencil.md](workspace/q1_true/attempts/03_hardness_pencil.md) | 2026-10-30 | 已放弃 | 抽象矩形铅笔 rank-drop 多项式可判，不能作为硬度中间问题；硬度须来自实现约束 |
| q1_true | [04_realization.md](workspace/q1_true/attempts/04_realization.md) | 2026-10-31 | 已完成 | 实现定理：给定 (V,Z,Ā) 总能实现（V⊆ker C、codim≤p），实现不限制 ⟹ 硬度不来自实现 |
