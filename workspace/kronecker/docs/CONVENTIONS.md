# Conventions —— Kronecker 线的规则

本文件约束本目录的写作、验证与状态标注，目标是与 `q1-functional-observer` 的
`docs/CONVENTIONS.md` 对齐，便于后续迁移。

## 1. 验证分级（强制标注）

| 等级 | 含义 | 写法 |
|---|---|---|
| Lean | 机器检查通过（`lake build` 0 error，公理仅 `propext / Classical.choice / Quot.sound`） | `[Lean]` + 声明名 |
| 已证 | 完整纸面证明，可逐行核对 | `[已证]` + 证明位置 |
| 精确验证 | 对**指定对象**（单实例/单矩阵）的有理或整数算术判定，带断言、可被坏输入打挂 | `[精确验证]` + 脚本 |
| 初步验证 | 参数族/网格/随机采样 | `[初步验证 n/N]`，只能筛假 |
| 猜想 | 其余 | `[猜想]` |

硬规则：

1. 没有实例/证书的断言等于零；公式与反例必须能点到脚本或文档。
2. 不得把 `[精确验证]` 写成 `[已证]`；不得把采样写成 `[精确验证]`。
3. Lean 声明必须可追溯到 `tools/lean/STATEMENT_MAP.md` 的条目名。
4. 被修正/撤回的结论保留记录并标“已撤回”，不得删除。

## 2. 状态口径（2026-12-01 起）

* 数学状态 M：M0 未证 · M1 仅实验 · M2 纸面草稿 · M3 内部闭合审查 · M4 文献定理。
* 形式状态 F：F0 无 · F1 辅助引理 · F2 非平凡核心已形式化 · F3 字面陈述已形式化。
* **定稿标准**：M≥3（内部闭合审查）即可；外部独立审查是加分项，不是前提。
* 本条线当前整体标 **M3（定性，内部复核）**：DEC/OPT/FIND 的定性证明已闭合；
  定量 $T\le Cn^{17}H_0^2$ 待补证；Lean 为 F2（核心形式化，未覆盖几何/复杂度）。

## 3. 命名与文件

* 技术报告：`PINNED_<主题>.md`（大写、下划线），一主题一份。
* Lean 模块：`Pinned<主题>.lean`，`namespace Pinned<主题>`。
* 验证脚本：`verify_pinned_<对象>.py`；通用求解器在 `general_solver/`。
* 论文稿：`paper/`，以 `.tex` 为唯一事实源（尚未开始）。
* 历史文档进 `archive/`，改造/替换前先备份。

## 4. 引用

* Paper I / Paper II / Paper V 按参考文献处理：只写篇名，不写仓库内文件、章节、行号。
* 本目录内部用相对链接；跨仓库链接在迁移时统一改写。

## 5. 迁移目标（q1-functional-observer）

| 本目录 | 迁移目标 |
|---|---|
| `PINNED_*.md` + `docs/` | `docs/paper_kron/`（GUIDE / PROOF_MAP / MODULE_MAP / CLAIMS + 技术报告） |
| `verification/`（脚本 + `general_solver/`） | `verification/kron/`（Python 包，带 `requirements.txt`） |
| `lean/MyProof/Pinned*.lean` | `Q1Kron/`（从 WSL MyProof port，需先确认导入图） |
| `paper/` | `paper/paper_VI_*.tex`（编号待定） |
| `attempts/`、`archive/`、`data/` | 留在工作库或 `verification/kron/archive/` |

同一份文件只保留一个可编辑副本；迁移后原位置只留指针。
