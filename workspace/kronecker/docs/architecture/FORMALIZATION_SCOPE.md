# Formalization scope —— 哪些是 Lean，哪些是纸面

标注口径见 [CONVENTIONS](../CONVENTIONS.md)。Lean 源码在 WSL `~/WorkSpace/lean4/MyProof/MyProof/`，
本目录 `Pinned*.lean` 是副本；构建命令 `lake build MyProof`（当前 9142 jobs，exit 0）。

## 1. Lean（核心代数/组合）

| 结果 | 声明 | 模块 |
|---|---|---|
| Rado 定理（Hall ⇒ 独立代表） | `rado` | `PinnedRado` |
| Hall 必要性 / 严格性 / 商 Hall | `hall_of_independent`、`strict_of_not_tight`、`hall_quotient_of_*` | `PinnedRado` |
| 粘合引理（两支共用） | `linearIndependent_option_of_quotient`、`linearIndependent_sum_of_quotient` | `PinnedRado` |
| 紧集运算与紧集分支商 Hall | `tight_union`、`tight_inter`、`hall_sup_of_tight` | `PinnedTightSets` |
| 前缀判据（含同一次数多列） | `hall_iff_prefix`、`hall_iff_prefix_columns` | `PinnedPrefix*` |
| DP 状态合并 / 回溯 / 可达维数 | — | `PinnedDP` |
| 最大末项压缩 | — | `PinnedMaxLast` |
| 阶数区间两端、每个 $q$ 可达 | `exists_map_eq_finrank_of_le` 等 | `PinnedOrder` |
| 超平面限缩单步 | `exists_slope_restriction_ne_zero_rename`、`exists_slope_subst_ne_zero` | `PinnedHyperplane*` |
| 严格余量 / 商维数 | `strict_surplus_quotient` 等 | `PinnedRankSurplus` |
| 截断核商同构（接口 2） | — | `PinnedChains` |
| 提升区间（接口 1） | `pinned_lift_iff` | `PinnedLift` |

## 2. 纸面（有完整证明，未 Lean）

| 结果 | 文档 |
|---|---|
| §2 压缩与右块提取（含 $W_{\max}=\rho(\mathcal O)$ 的直接证明） | [PINNED_ORIGINAL_DEC](../../PINNED_ORIGINAL_DEC.md) |
| §3 子丛与两次截面满射 | [PINNED_MAIN_THEOREM](../../PINNED_MAIN_THEOREM.md) §3、[GEOMETRY_CLOSURE](../../PINNED_GEOMETRY_CLOSURE.md) |
| §4 两条充分性证明 | [PINNED_FIXED_SPLITTING](../../PINNED_FIXED_SPLITTING.md)、[PINNED_SELECTION_PROOF](../../PINNED_SELECTION_PROOF.md) |
| §5 DP 完备性 | [PINNED_SPLITTING_DP](../../PINNED_SPLITTING_DP.md) |
| §6 多轮限缩与见证恢复 | [PINNED_WITNESS](../../PINNED_WITNESS.md)、[PINNED_HYPERPLANE_RESTRICTION](../../PINNED_HYPERPLANE_RESTRICTION.md) |
| §7 阶数推论与三种约定 | [PINNED_ORIGINAL_DEC](../../PINNED_ORIGINAL_DEC.md) |
| 饱和次数 $D(e)$ 公式 | [PINNED_MAX_MINOR_GCD](../../PINNED_MAX_MINOR_GCD.md) |
| 位复杂度账本 | [PINNED_BIT_CLOSURE](../../PINNED_BIT_CLOSURE.md)、[PINNED_END_TO_END_COMPLEXITY](../../PINNED_END_TO_END_COMPLEXITY.md) |

## 3. 计算/实验（不能当证明）

实例级 `[精确验证]`：`verify_pinned_pipeline.py`、`verify_pinned_invariants.py`、
`verify_pinned_direct_dec.py`、`verify_pinned_original.py`、`kronecker_paper_ii_example.py`、
`general_solver/q1_paper2_general.py`。

## 4. 明确不追 Lean 的部分

§2 的 Kronecker 标准形提取、§3 的 $\mathbb P^1$ 丛上同调、位复杂度成本模型。
理由：Mathlib 无对应基础（无 Kronecker 标准形、无 P¹ 分裂/线丛上同调、无成本模型），
形式化成本远高于收益；这些以纸面证明 + 针对性检查为准。

## 5. 可后续补、但本轮未做的 Lean

| 目标 | 现状 | 备注 |
|---|---|---|
| §6 多轮限缩循环 | 单步已 Lean（`PinnedHyperplane*`），循环未做 | 需把单步迭代到维数下降终止，给出终止与不变量 |
| §7 见证提升 | 阶数区间已 Lean（`PinnedOrder`），行恢复未做 | 需从 $W/W_0$ 构造行并证明保留 $L_0$ |

这两项是"值得做"而非"必须做"：按当前验收口径，关键代数核心已覆盖，纸面 + 精确验证可支撑定稿。
