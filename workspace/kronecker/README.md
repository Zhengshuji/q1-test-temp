# kronecker —— Kronecker / PINNED 方向

> **状态（2026-12-04）**：定性证明链已闭合（DEC/OPT/FIND 的 $\operatorname{poly}(\mathcal L)$；FIND 见
> [WITNESS §FIND ∈ FP](PINNED_WITNESS.md)），内部复核通过；定量 $T\le Cn^{17}H_0^2$ 待补证。
> 验收口径为**作者内部闭合审查**（外部独立审查是额外学术保障，不是定稿前提）。Lean 覆盖代数/组合核心
> （14 模块，`lake build MyProof` 9142 jobs exit 0），不覆盖 §2/§3/位复杂度。
> **从这里开始**：[docs/START_HERE.md](docs/START_HERE.md)。
> 主证明：[PINNED_MAIN_THEOREM.md](PINNED_MAIN_THEOREM.md)；终审清单：
> [PINNED_FINAL_AUDIT.md](PINNED_FINAL_AUDIT.md)。
>
> 本目录是 q1 的**Kronecker 主线**：从原始行对铅笔的右块提取到 DEC/OPT/FIND 的确定性多项式位时间。
> `workspace/q1_false/feasibility_geometry/`（845 投影空间线）是**另一条独立线**，不在本目录。

## 目录结构

```
workspace/kronecker/
├── README.md                     ← 本文件（目录索引）
├── docs/                         ← 项目管理（仿 q1-functional-observer）
│   ├── START_HERE.md             ← 入口与阅读顺序
│   ├── CONVENTIONS.md            ← 验证分级、命名、状态口径、迁移映射
│   ├── architecture/             ← RESEARCH_MAP / FORMALIZATION_SCOPE / ALGORITHM_STATUS
│   └── paper_kron/               ← GUIDE / PROOF_MAP / CLAIMS / MODULE_MAP
├── paper/OUTLINE.zh.md           ← 论文提纲（当前维护的中文论文级文档）；tex 待写
├── PINNED_OVERVIEW.md            ← 方向总览（技术报告）
├── PINNED_*.md                   ← 主链文档（见下）
├── lean/                         ← Lean 源码（lean/MyProof/Pinned*.lean，14 模块）+ build.sh
├── verification/                 ← 精确验证包（run_all.py、requirements.txt、脚本、general_solver/）
├── check.py / check.sh            ← 验证 + 四道 hygiene 门（--lean 额外跑 Lean）
├── archive/                      ← 历史文档（2026-11-02 Workstream B 及早期专题，已过时）
├── attempts/                     ← 早期开发日志（01/02）
├── data/                         ← 早期扫描数据（TSV）
└── proof/kron_null_module/       ← 早期核模理论文与验证
```

## 主线文档（PINNED_*.md）

按主题分组，括号内是职能：

- **主干**：[PINNED_OVERVIEW](PINNED_OVERVIEW.md)（总览）、[PINNED_MAIN_THEOREM](PINNED_MAIN_THEOREM.md)（主定理与 §1–§7）、[PINNED_FINAL_AUDIT](PINNED_FINAL_AUDIT.md)（终审/审阅顺序）、[PINNED_PAPER_REVIEW](PINNED_PAPER_REVIEW.md)（自审与审读记录）
- **输入与几何**：[PINNED_ORIGINAL_DEC](PINNED_ORIGINAL_DEC.md)（原始输入接口/三种阶数约定）、[PINNED_GEOMETRY_CLOSURE](PINNED_GEOMETRY_CLOSURE.md)（§3–§4 展开）、[PINNED_SELECTION_PROOF](PINNED_SELECTION_PROOF.md)（选列充分性独立复核）、[PINNED_FORMAL](PINNED_FORMAL.md)（两个接口的形式化状态）
- **固定型与 DP**：[PINNED_FIXED_SPLITTING](PINNED_FIXED_SPLITTING.md)（Hall/Rado 判据）、[PINNED_SPLITTING_DP](PINNED_SPLITTING_DP.md)（前缀条件与 DP）、[PINNED_MAX_MINOR_GCD](PINNED_MAX_MINOR_GCD.md)（饱和次数公式）、[PINNED_RANK_STRATIFICATION](PINNED_RANK_STRATIFICATION.md)（$\delta_j$ 分层）、[PINNED_HYPERPLANE_RESTRICTION](PINNED_HYPERPLANE_RESTRICTION.md)（超平面限缩）、[PINNED_WITNESS](PINNED_WITNESS.md)（见证收缩）
- **复杂度与审计**：[PINNED_BIT_CLOSURE](PINNED_BIT_CLOSURE.md)（FIND 位成本复算）、[PINNED_END_TO_END_COMPLEXITY](PINNED_END_TO_END_COMPLEXITY.md)（端到端账本）、[PINNED_SMITH_BOUND](PINNED_SMITH_BOUND.md)（Smith 位长，备选路径）、[PINNED_DEC_AUDIT](PINNED_DEC_AUDIT.md)（模型边界交叉验证）
- **归档**：`archive/`（TWO_BLOCKS、THREE_BLOCKS、TARGET_FORM_T、DIRECT_FIND_INTERFACE、FIXED_H_GRAM_SYLVESTER、NEXT_STEPS、REVIEW_2026-11-30、旧 README）

## Lean（14 个模块）

`PinnedLift`、`PinnedChains`、`PinnedDP`、`PinnedMaxLast`、`PinnedHyperplaneUnivariate`、
`PinnedHyperplaneMultivariate`、`PinnedHyperplaneRename`、`PinnedRankSurplus`、`PinnedExceptional`、
`PinnedPrefix`、`PinnedPrefixColumns`、`PinnedOrder`、`PinnedTightSets`、`PinnedRado`。

构建（WSL）：

```bash
cd ~/WorkSpace/lean4/MyProof && lake build MyProof   # 当前 9142 jobs，exit 0
```

声明与命题的对照见 `tools/lean/STATEMENT_MAP.md`；只允许 `propext`、`Classical.choice`、`Quot.sound`。

## 精确验证

```bash
python workspace/kronecker/verification/verify_pinned_pipeline.py     # 端到端：可行阶、回溯、缩列、见证
python workspace/kronecker/verification/verify_pinned_invariants.py   # δ_j / Smith、最大子式 gcd、超平面计数
python workspace/kronecker/verification/verify_pinned_direct_dec.py   # 原始坐标对照（68 项 + 35 见证）
python workspace/kronecker/verification/verify_pinned_original.py     # 原始增广矩阵直接核验
python workspace/kronecker/verification/kronecker_paper_ii_example.py # Paper II 附录例（q_min=4）
```

注：这些是**实例级精确验证**；参数族/网格采样只能是 `[初步验证]`。

## 通用求解器（general_solver/）

`general_solver/q1_paper2_general.py`：JSON 输入、三种阶数约定（`paper-ii` / `row-full-rank` /
`output-independent`）、DEC/OPT/FIND、Smith 形验证与自测。用法见
[general_solver/README.md](verification/general_solver/README.md)：

```bash
python workspace/kronecker/verification/general_solver/q1_paper2_general.py --self-test
python workspace/kronecker/verification/general_solver/q1_paper2_general.py --example
```

## 当前状态

- 主链：**候选证明链，内部闭合审查中**（逐节签核表见 [FINAL_AUDIT](PINNED_FINAL_AUDIT.md)；外部审查为额外保障，非前提）；
- 已自审并记录：输入接口、固定型选列充分性、饱和次数 $D(e)$、DP 压缩与回溯、FIND 位成本；
- 未闭合：定量 $T\le Cn^{17}H_0^2$ 待补证（定性 $\mathrm{FIND}\in\mathrm{FP}$ 已证，见 [WITNESS §FIND ∈ FP](PINNED_WITNESS.md)）、§2/§3 的完整 Lean、§6 循环与 §7 提升的 Lean、位复杂度 Lean；
- 历史记录：`attempts/`、`data/`、`proof/kron_null_module/` 与 `archive/` 保留，供追溯。
