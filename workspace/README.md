# workspace/ —— 工作区索引

> **用途**：放**正在做的工作**（草稿、实验脚本、试算、任务笔记）。结论沉到 `proof/`、`docs/`、`tools/`、`literature/`。
> **规则**：每个任务/方向一个目录，**每个目录必须有 README.md**（`tools/hygiene/audit_layout.py` 会检查）。
> **纪律**：不删除；过时内容移到 `trash/`（登记）或 `archive/`（按内容归档）。

---

## 主线是什么（先读这一节）

$$q1\ =\ \underbrace{\text{固定 }S\text{ 的可判定性}}_{\mathbf{A2}}\ +\ \underbrace{\exists S\ \text{（基族选择）}}_{\mathbf{A3}}$$

目标：判定 $\mathrm{DEC}(q)$ 的复杂度（求最小 $q$ 使 $\exists R$ 满足 (5a)(5b)）。

**当前判断（2026-10-31）**：
- **A2**：$r=2$ 的判据已化为系数空间判据，并在所有已测情形中**坍缩为线性代数**（G3 不是障碍）；
- **A3**：$\exists S$ / $\pi_S$ 支配性 **几乎未碰**——这是 $q1$ 现在唯一的实质空白。

```
q1
├── A2 固定 S            ← 已有判据（系数空间 + G3 坍缩）
│   ├── 系数空间判据 ✓
│   └── G3 坍缩（r=2）✓
└── A3 存在 S            ← 空白（当前重点）
    ├── a_j(S) 的依赖 ✗
    ├── π_S 支配性     ✗
    └── 复杂度         ✗
```

---

## 目录一览

| 目录 | 类型 | 在做什么 | 状态 | 与主线的关系 |
|---|---|---|---|---|
| [`q1_true/`](q1_true/README.md) | 方向 | 证 $q1$ NP-hard（$\exists\mathbb R$-hard）| 停滞（无候选归约）| 主线的"真"分支 |
| [`q1_false/`](q1_false/README.md) | 方向 | 证 $q1$ 多项式 | 停滞 | 主线的"假"分支 |
| [`A2_fixedS/`](A2_fixedS/README.md) | 任务 | 固定 $S$ 的判据（系数空间、G3 坍缩、退化）| **接近完成**（$r=2$）| 主线的一半 |
| [`支1.md`](支1.md) | **分支 1 成果汇总**（判据链验证、1 条 Lean、3 个被推翻的猜测）|
| [`A3_basefamily/`](A3_basefamily/README.md) | 任务 | $\exists S$：$a_j(S)$ 依赖、$\pi_S$ 支配性、复杂度 | **空白** | 主线的另一半，**当前重点** |
| [`lean/`](lean/README.md) | 支撑 | Lean 草稿与 API 探针 | 持续 | 形式化 A2/A3 的结构引理 |
| [`支2.md`](支2.md) | **成果总结** | 分支 2：不依赖系数判据的 A3 编码（B-1..B-5）| 纸面/精确完成 | $q1$ 的有限编码 |
| [`B_bezout/`](B_bezout/README.md) | 任务 | 分支 2 的技术记录与脚本 | 进行中 | 同上 |
| [`inventory/`](inventory/) | 基础设施 | 全项目文件清单（`inventory.tsv`）| 已建 | 查找文件 |
| [`review_2026-11-01/`](review_2026-11-01/README.md) | 支撑 | HANDOVER2 核对 + 第二实例无解证书（专家报告 §4） | 完成 | 证据，不再更新 |

**分支成果汇总**：[`支4.md`](支4.md)（支 4 / E-1：文献 + adapted basis + A-1 前置，已全部验证）

> 已归档：`review_2026-10-30/`、`review_A2_synthesis/` → [`archive/reviews_2026-10/`](../archive/reviews_2026-10/)。

---

## 工作流（本项目约定）

1. **开工**：在对应任务目录写/更新 README 的"当前进展"；
2. **做实验**：脚本放 `proof/layer_program/cNNN_*.py`（编号递增），**脚本头写清检验哪个命题**；
3. **出结论**：沉到 `proof/<claim>/README.md`，标验证等级（Lean / 已证 / 精确验证 / 数值 / 猜想）；
4. **收尾**：`python tools/hygiene/audit_layout.py` 必须 0 issue；提交。

> 详细规范见仓库根 [`CLAUDE.md`](../CLAUDE.md)；任务台账见 [`TASKS.md`](TASKS.md)。

---

## 工作路径 vs 归档（2026-11-01 明确）

| 路径 | 角色 | 规则 |
|---|---|---|
| **`workspace/`** | **工作路径**——推进过程中不断产生新文件都在这里 | 随时可改；草稿、WIP、未验证脚本、任务笔记 |
| `proof/`、`docs/`、`tools/`、`literature/` | **归档**——基本上是历史沉淀 | **只在结论被验证后归档**；归档后几乎不再改 |

**推论**：
- 新脚本、新实验、新笔记 → 先放 `workspace/<任务>/`；
- 只有**经过验证**（Lean / 已证 / 精确证书）的结论才写进 `proof/`；
- `proof/layer_program/cNNN_*.py` 保留的是**被归档文档引用**的脚本；活跃脚本在 `workspace/<任务>/scripts/`。

## 目录（更新后）

| 目录 | 类型 | 状态 |
|---|---|---|
| [`q1_true/`](q1_true/README.md) | 方向 | 停滞 |
| [`q1_false/`](q1_false/README.md) | 方向 | 停滞 |
| [`A2_fixedS/`](A2_fixedS/README.md) | 任务 | 主体已归档到 `proof/incidence_strata` |
| [`A3_basefamily/`](A3_basefamily/README.md) | 任务 | **当前活跃**；脚本在 `scripts/`（c295–c299）|
| [`lean/`](lean/README.md) | 支撑 | 持续 |
| [`inventory/`](inventory/) | 基础设施 | 已建 |

---

## 分支文档

| 文件 | 分支 | 内容 |
|---|---|---|
| [`支1.md`](支1.md) | **分支 1：判据链验证** | $(A)$ 独立于 $(S)$（c282 的 4 条"可行"只是 $(S)$-可行）；R17 $12/26$；`R17A.lean` |
| [`支2.md`](支2.md) | **分支 2：Bézout 编码** | $\gcd=1\iff\exists g_i$；首个非平凡证书（$N=4$）；可行 $S$ 集是构造集 |
| [`支3.md`](支3.md) | **支线 3：Lean 形式化** | D-5（语义同构）已完成一半；D-4 待做；含回滚与验证纪律 |
| [`支4.md`](支4.md) | **分支 4：Smith / adapted basis** | 适用条件 $q=t$；$\det$ 恒等式 $r\le3$；$r=1$ 判据含 True 点 |
| [`支5.md`](支5.md) | **分支 5：$D(K_S)$ vs $K_S$** | $D\subsetneq K$ 在 58 例上发生（**全在 $q\ne t$ 域**；$q=t$ 的重做见 `c301`）|
| [`项目梳理_2026-11-01.md`](项目梳理_2026-11-01.md) | 合并裁决 | 三条硬更正 + 一个跨分支发现 |

