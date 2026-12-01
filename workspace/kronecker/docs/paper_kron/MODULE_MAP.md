# Module map —— Lean 模块

源码位置：仓库副本 `workspace/kronecker/lean/MyProof/Pinned*.lean`；WSL 构建树
`~/WorkSpace/lean4/MyProof/MyProof/`（`lean/build.sh` 同步后构建）。
构建：`cd ~/WorkSpace/lean4/MyProof && lake build MyProof`（当前 **9142 jobs，exit 0**）。
公理：全部声明只含 `propext`、`Classical.choice`、`Quot.sound`（无 `sorry`/自定义公理）。

| 模块 | 命名空间 | 主要声明 | 对应 |
|---|---|---|---|
| `PinnedLift` | `PinnedLift` | `pinned_lift_iff`、`exists_between` | 接口 1：提升维数区间 |
| `PinnedChains` | `PinnedChains` | 截断核商同构 | 接口 2：系数链 |
| `PinnedDP` | `PinnedDP` | 状态合并、回溯、可达维数 | §5 DP |
| `PinnedMaxLast` | `PinnedMaxLast` | 最大末项压缩 | §5 |
| `PinnedPrefix` | `PinnedPrefix` | `sup_eq_min`、`hall_iff_prefix` | §4 前缀 |
| `PinnedPrefixColumns` | `PinnedPrefixColumns` | `hall_iff_prefix_columns` | §4 同一次数多列 |
| `PinnedTightSets` | `PinnedTightSets` | `tight_union`、`tight_inter`、`hall_sup_of_tight` | §4 紧集 |
| `PinnedRado` | `PinnedRado` | `rado`、`hall_of_independent`、`strict_of_not_tight`、`exists_nonzero`、`hall_quotient_of_*`、`linearIndependent_*_of_quotient`、`optionEquiv`、`map_finset_sup` | §4 Rado |
| `PinnedRankSurplus` | `PinnedRankSurplus` | `strict_surplus_quotient`、商维数 | §4 严格余量 |
| `PinnedExceptional` | `PinnedExceptional` | 取商后仍独立 | §4 异常点 |
| `PinnedHyperplaneUnivariate` | `PinnedHyperplaneUnivariate` | 单变量超平面限缩 | §6 |
| `PinnedHyperplaneMultivariate` | `PinnedHyperplaneMultivariate` | 多变量版本 | §6 |
| `PinnedHyperplaneRename` | `PinnedHyperplaneRename` | 变量重编号、原编号代入 | §6 |
| `PinnedOrder` | `PinnedOrder` | `exists_map_eq_finrank_of_le`、区间两端 | §7 |

## 未覆盖（纸面）

§2 压缩/Kronecker 提取、§3 丛论与上同调、§6 多轮限缩循环、§7 见证提升、位复杂度。
理由与取舍见 [FORMALIZATION_SCOPE](../architecture/FORMALIZATION_SCOPE.md) §4。

## 迁移

迁到 `q1-functional-observer` 的 `Q1Kron/` 时：
1. 先确认其 `Q1Paper` 工具链与 Mathlib pin 能容纳这些模块（当前 MyProof: Lean v4.35.0）；
2. 逐模块 port，`namespace` 不改；
3. 在目标仓库用 `lake build Q1Kron` 与 axioms 审计替换本表的构建记录。
