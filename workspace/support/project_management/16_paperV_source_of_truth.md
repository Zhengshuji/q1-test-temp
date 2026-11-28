# 16 Paper V 的唯一来源与本地清账（2026-11-28）

> 本文件是**指针**，不是 Paper V 的内容。Paper V 的全部正文、Lean 与证书只维护在
> **artifact 仓库** `q1-functional-observer`；本仓库（？？？）不再保存任何副本。

## 一、可靠来源在哪

| 内容 | 位置（artifact 仓库） |
|---|---|
| 论文正文与 PDF | `paper/paper_V_fibre.tex`、`paper/paper_V_fibre.pdf`（9 页，两栏 IEEEtran） |
| Lean 形式化 | `Q1Paper/PaperV/`（14 个模块，**40 条**受审计声明，`Audit.lean` 逐条 `#print axioms`） |
| 覆盖与状态说明 | `docs/PAPER_V_GUIDE.md`（complete / partial / paper-only 三层） |
| 定理 → 假设 → 使用处 | `docs/PAPER_V_DEPENDENCIES.md` |
| 精确证书 | `verification/fibre.py`、`verification/ci/c773_paperV_fibre.py` |
| 仓库门 | `scripts/check.sh`（构建 + 公理审计）、CI |

**状态（截至本次清账）**：9 页；40 条声明全部只依赖 `propext` / `Classical.choice` /
`Quot.sound`，无 `sorryAx`；ChatGPT 独立复核（读 `main` 分支）结论为「可以继续，作为后续研究
的基础」，并以提交 `9124a0b` 作为阶段基线；其后的 `12171e5` 只做文档清理。

**明确开放**：定理 4 必要性方向的形式化（`ℂ(t)[λ]` 上的多元 gcd）、全 Grassmannian 上坏集的
闭性、薄层的外层判定、位复杂度与硬度。

## 二、本仓库里曾经有什么，现在在哪

| 曾经的文件 | 内容 | 现在 |
|---|---|---|
| `workspace/support/project_management/14_paper_V_skeleton.md` | 骨架：结果清单与缺口 | `trash/paperV_superseded_20261128/` |
| `workspace/support/project_management/15_stage_freeze_paperV.md` | 阶段冻结：框架、定理清单、Lean 计划 | 同上 |
| `workspace/q1_false/feasibility_geometry/attempts/800_paperV_audit_ledger.md` | 多轮审读台账（累计约 71 项） | 同上 |

移入 trash 的理由：这三份都在描述 Paper V，而 Paper V 的正文、状态与审读结论现在由 artifact
仓库的 `paper/paper_V_fibre.tex`、`docs/PAPER_V_GUIDE.md` 承担；留在本地只会产生两份会漂移的
描述。按仓库纪律，文件**不删除**，移入 `trash/` 并在 `trash/README.md` 登记。

## 三、研究日志的保留

`workspace/q1_false/feasibility_geometry/attempts/` 里 761–799 的开发日志**保留**：它们记录的是
推导过程与失败原因，属于研究档案，不是 Paper V 的副本。其中指向旧骨架（14 号）的链接已改指本文件。

## 四、引用规则

对外引用 Paper V 时按**论文**处理：写篇名与作者，不写仓库内的文件、章节、页数或行号。
仓库路径只用于内部复现。
