# workspace/ —— 按任务/目标组织的工作区

> **规则**：一个目标一个目录；每目录必须有 `README.md`。结论不进这里——进 `proof/`（证明）+
> `docs/02`（登记）；工具进 `tools/`；文献进 `literature/`；历史材料进 `archive/`；无用内容进 `trash/`。
>
> **路线图（2026-11-08）**：证明 / Lean / 专家审的分工与下一步见 [ROADMAP.md](ROADMAP.md)。

## 当前任务

| 目录 | 目标 | 状态 |
|---|---|---|
| [augmentation_family/](augmentation_family/README.md) | 当前主线：块判据、$q=\omega+1,\omega=2$、约束区（attempts 100–103）| **活跃** |
| [q1_true/](q1_true/README.md) | 证 $q1$ 为真（$\exists\mathbb R$-hard / NP-hard）：候选归约 | 停滞（无候选） |
| [q1_false/](q1_false/README.md) | 证 $q1$ 为假（$\mathrm{DEC}(q)$ 多项式判定）：算法与判据 | 停滞 |
| [kronecker/](kronecker/README.md) | 观测器铅笔的 Kronecker 结构（B.6/B.7 的实验、数据、总图）| 历史 |
| [for_expert/](for_expert/README.md) | 对外材料：每次一份自包含文档 | 50 号已寄、已答复（见其 README）|

## 主线与缺口（一屏）

$q1$ = 固定阶判定 $\mathrm{DEC}(q)$ 的复杂度：

$$\mathrm{DEC}(q):\ \text{给定 }(A,C,L_0)\text{ 与 }q,\ \text{判定 }\exists\,\mathcal L\ (q\times n,\ \operatorname{row}L_0\subseteq\operatorname{row}\mathcal L)\ \text{使 }(5a)\wedge(5b).$$

* 存在性刻画与 $(5a)$ 的通式/完备族：文献已解决（Fernando 2026 两篇），**不由本项目承担**；
* 本项目上界：$\mathrm{DEC}(q)\in\exists\mathbb R$（chart-free 编码）；$k=\omega\in\mathbf{RP}$（M2）；
* 缺口：**一般 $k>\omega$ 的分量描述与约束纤维判据**（$q1$ 的主峰）、复杂度下界（或多项式算法）、
  G.1 编码规模三项。分工见 [ROADMAP.md](ROADMAP.md)。

详见 [docs/05 Q1](../docs/05_open_questions.md)；$(5b)$ 工作总图在
[archive/project_reports/5b_map.md](../archive/project_reports/5b_map.md)。

## 索引与工具（不在 workspace）

| 需要什么 | 去哪 |
|---|---|
| 命题索引（152 条，可 `--grep` 检索）| [tools/hygiene/claims.tsv](../tools/hygiene/claims.tsv)（`python tools/hygiene/claim_index.py --grep <词>`）|
| 命题依赖关系表 | [proof/README.md](../proof/README.md) |
| 已证命题 | [docs/02](../docs/02_theorems_proven.md) |
| 被推翻的命题 | [proof/refuted/README.md](../proof/refuted/README.md) |
| 历史工作笔记、专家复核记录、旧框架目录 | [archive/](../archive/) 下的 `workspace_notes/`、`expert_correspondence/`、`attempts_2026-10/` |
| 流程复盘（重复研究） | [archive/process_logs/repeat_research_2026-11-02/](../archive/process_logs/repeat_research_2026-11-02/repeat_research_postmortem_2026-11-02.md) |

## 放置规则（2026-11-02 起）

| 内容类型 | 去处 |
|---|---|
| 结论 / 引理（要给别人用的）| `docs/`（登记）+ `proof/<claim>/`（证明）|
| 可复用工具、脚本 | `tools/<类别>/` |
| 文献与阅读笔记 | `literature/` |
| 独立成篇、有留存价值但不是结论 | `archive/<内容类>/` |
| 无用 / 被取代 | `trash/`（登记后移入，不删除）|

`workspace/` 只留**正在推进的任务/目标**；任务结束后，其材料按上表分派出去。
