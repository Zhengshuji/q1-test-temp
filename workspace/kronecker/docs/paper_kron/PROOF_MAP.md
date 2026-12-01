# Proof map —— 命题 ↔ 文档 / Lean / 脚本

行号只给到"节"，因为文档会增删；Lean 声明名是稳定锚点。

| 命题 | 文档 | Lean | 脚本 |
|---|---|---|---|
| C2 $W_{\max}=\rho(\mathcal O)$、可行行在 $\mathcal O$ | [ORIGINAL_DEC](../../PINNED_ORIGINAL_DEC.md) §"直接从原始两条秩条件复核最大性" | — | `verify_pinned_original.py` |
| 右块提取、$m_a=d_{a+2}-d_{a+3}$ | [ORIGINAL_DEC](../../PINNED_ORIGINAL_DEC.md) §"从可观测秩增量读出块长度" | — | `verify_pinned_pipeline.py` |
| 截断核链 ↔ 源/目标坐标 | [FORMAL §2](../../PINNED_FORMAL.md)、[ORIGINAL_DEC](../../PINNED_ORIGINAL_DEC.md) §"链坐标与指定行的配对" | `PinnedChains`、`PinnedLift` | `verify_pinned_original.py` |
| C3 子丛、两次截面满射、$\dim W$ | [MAIN §3](../../PINNED_MAIN_THEOREM.md)、[GEOMETRY_CLOSURE](../../PINNED_GEOMETRY_CLOSURE.md) | — | — |
| C4 固定型判据（Hall + 紧集） | [FIXED_SPLITTING](../../PINNED_FIXED_SPLITTING.md)、[SELECTION_PROOF](../../PINNED_SELECTION_PROOF.md) | `PinnedTightSets.hall_sup_of_tight`、`PinnedRado.*` | `verify_pinned_pipeline.py`（31 型 DP 对照） |
| C5 前缀判据与 DP | [SPLITTING_DP](../../PINNED_SPLITTING_DP.md) | `PinnedPrefix.hall_iff_prefix`、`PinnedPrefixColumns.hall_iff_prefix_columns`、`PinnedDP`、`PinnedMaxLast` | `verify_pinned_pipeline.py` |
| C8 饱和次数 $D(e)$ | [MAX_MINOR_GCD](../../PINNED_MAX_MINOR_GCD.md) | — | `verify_pinned_invariants.py`（双图/加权 Gram/直接子式） |
| 超平面限缩单步 | [HYPERPLANE](../../PINNED_HYPERPLANE_RESTRICTION.md) | `PinnedHyperplaneUnivariate/Multivariate/Rename` | `verify_pinned_invariants.py` |
| C6 阶数区间 | [MAIN §7](../../PINNED_MAIN_THEOREM.md)、[ORIGINAL_DEC](../../PINNED_ORIGINAL_DEC.md) | `PinnedOrder` | `verify_pinned_pipeline.py` |
| C7 Rado | [FIXED_SPLITTING](../../PINNED_FIXED_SPLITTING.md) | `PinnedRado.rado` | — |
| C9 位复杂度 | [BIT_CLOSURE](../../PINNED_BIT_CLOSURE.md)、[END_TO_END](../../PINNED_END_TO_END_COMPLEXITY.md) | — | — |
| C10/C11 附录例与求解器 | [README](../../README.md) | — | `kronecker_paper_ii_example.py`、`general_solver/` |

## 反向查询

* 从 Lean 声明找命题：`tools/lean/STATEMENT_MAP.md`（PinnedRado / PinnedOrder / PinnedDP 等条目）。
* 从脚本找命题：脚本头注释与 [ALGORITHM_IMPLEMENTATION_STATUS](../architecture/ALGORITHM_IMPLEMENTATION_STATUS.md)。
* 从审计项找缺口：[PINNED_FINAL_AUDIT](../../PINNED_FINAL_AUDIT.md)。
