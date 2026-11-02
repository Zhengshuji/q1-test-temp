# workspace/ —— 工作区索引

> **用途**：放**正在做的工作**（草稿、实验脚本、试算、任务笔记、对外材料）。
> 结论沉到 `proof/`、`docs/`、`tools/`、`literature/`。
> **规则**：每个目录必须有 `README.md`（`tools/hygiene/audit_layout.py` 会检查）；
> 不删除，过时内容移 `trash/`（登记）或 `archive/`。

---

## 当前主线（2026-11-02 定位）

$q1$ = 固定阶判定 $\mathrm{DEC}(q)$ 的**复杂度**：

$$\mathrm{DEC}(q):\quad \text{给定 }(A,C,L_0)\text{ 与 }q,\ \text{判定 }\exists\,\mathcal L\ (q\times n,\ \operatorname{row}L_0\subseteq\operatorname{row}\mathcal L)\ \text{使 }(5a)\wedge(5b).$$

* 存在性刻画已由文献完成（Fernando 2026 两篇：阶谱、$q_0=\sum_j\eta_j$、构造、最小增广的完备族），
  $(5a)$ 亦有显式通式与完备族——**不由本项目承担**；
* 本项目已有的上界：$\mathrm{DEC}(q)\in\exists\mathbb R$（chart-free 编码）；
* **缺口**：复杂度下界（或多项式算法）、G.1 编码规模三项、左指标划分的刻画。

详见 [docs/05 Q1](../docs/05_open_questions.md)、$(5b)$ 总图 [inventory/5b_map.md](inventory/5b_map.md)。

> 早期的 A2/A3 分解（固定 $S$ / 存在 $S$）是**上一版框架**；余留目录
> `A2_fixedS`（已并入 [notes/A2_fixedS_README.md](notes/A2_fixedS_README.md)）、
> `A3_basefamily/`、`B_bezout/` 作历史入口，结论以 `proof/` 为准。

---

## 目录一览

| 目录 | 类型 | 内容 | 状态 |
|---|---|---|---|
| [for_expert/](for_expert/README.md) | **对外** | 当前唯一对外文档 [01_problem_progress_requests.md](for_expert/01_problem_progress_requests.md)（自包含三段式）；旧版本在 [archive/](for_expert/archive/README.md) | 等专家回复 |
| [kronecker/](kronecker/README.md) | 方向 | 观测器铅笔的 Kronecker 结构（B.6/B.7 的实验与总图）| 本轮活跃 |
| [inventory/](inventory/README.md) | 索引 | [claims.tsv](inventory/claims.tsv)（152 条命题索引）、[5b_map.md](inventory/5b_map.md)、[inventory.tsv](inventory/inventory.tsv) | 维护中 |
| [notes/](notes/README.md) | 笔记 | 支线 1–5、任务清单、项目梳理、给专家的中文问题清单（历史入口）| 历史 |
| [process/](process/README.md) | 流程 | 重复研究复盘 | 已完成 |
| [expert_review_2026-11-01/](expert_review_2026-11-01/README.md) | 记录 | **专家**对第一份报告的复核 | 归档 |
| [expert_review_2026-11-02/](expert_review_2026-11-02/README.md) | 记录 | **专家** 2026-11-02 的四封复核（附一–附四）| 归档 |
| [review_2026-11-01/](review_2026-11-01/README.md) | 记录 | **接手方**对交接文档的核对脚本与证据（非专家）| 归档 |
| [lean/](lean/README.md) | 工具 | workspace 侧的 Lean 探针（3 个 `.lean`）| 备用 |
| [q1_true/](q1_true/README.md) | 方向 | 证 $q1$ 为真（$\exists\mathbb R$-hard / NP-hard）：`attempts/` | 停滞（无候选归约）|
| [q1_false/](q1_false/README.md) | 方向 | 证 $q1$ 为假（多项式算法）：`attempts/` + `tests/` | 停滞 |
| [A3_basefamily/](A3_basefamily/README.md) | 历史 | 上一版框架的 A3（$\exists S$、$\pi_S$ 支配性）| 历史 |
| [B_bezout/](B_bezout/README.md) | 历史 | 上一版框架的 Bézout 编码支线 | 历史 |

> `expert_review_*` 与 `review_2026-11-01` 名字相近但内容不同：前者是**专家**的回复记录，
> 后者是**我们**接手时对交接文档的核对（含 `check_*.py` 证据）。

## 常用入口

```bash
python tools/hygiene/claim_index.py --grep "<命题形状词>"   # 先查有没有做过
python tools/hygiene/claim_index.py --check                  # 索引是否最新
python tools/hygiene/audit_layout.py                         # 布局/断链（0 issue 才干净）
```

## 清洁规则

1. 根目录只放 `README.md`；其余文件进子目录（已把 `支1–5`、`TASKS`、`项目梳理`、
   `questions_for_expert`、`A2_fixedS` 移入 `notes/`，链接已重写）；
2. 目录名不用日期；对外文档序号命名 `NN_topic.md`，历史进 `for_expert/archive/`；
3. 每目录一个 `README.md`；
4. 新结论不进 `workspace/`，进 `proof/` + `docs/02`。
