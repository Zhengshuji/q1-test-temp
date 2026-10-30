# 最小增广行数问题（q1）—— 项目入口

> 最后更新：2026-10-27。规范见 [CLAUDE.md](CLAUDE.md)，现状见 [STATUS.md](STATUS.md)，方向总表见 [ATTEMPTS.md](ATTEMPTS.md)。

---

## 1. 问题

给定 $(A,C,L_0)$（$L_0$ 为 $r\times n$），求最小 $q$，使存在 $R$ 令 $\mathcal L=[L_0;R]\in\mathbb C^{q\times n}$ 满足

$$(5a)\ \operatorname{rank}[\mathcal LA;\mathcal L;CA;C]=\operatorname{rank}[\mathcal L;CA;C],\qquad
(5b)\ \operatorname{rank}[\lambda\mathcal L-\mathcal LA;CA;C]=\operatorname{rank}[\mathcal L;CA;C]\quad\forall\lambda .$$

**q1**：计算 $q_{\min}$ 是否 NP-hard？—— **仍开放**。

这等价于 Fernando–Trinh–Jennings（IEEE TAC 2010）最小阶功能观测器的阶数问题；他们给的是指数级枚举算法，不谈复杂度。详见 [docs/00_problem.md](docs/00_problem.md)。

---

## 2. 当前图景（一句话）

$$\boxed{\ q_{\min}=\min\{(\rho+c):(\rho,c)\ \text{可达}\},\qquad \rho_{ci}=P(T,B,U_0)\ \text{已可算}\ }$$

- **$\rho$ 一侧（$(5a)$）** = "包含 $U_0$ 的最小 $(T,B)$-不变子空间"，即 $P$。
  **已解决**：递归定理 + $O(n^4)$ 算法 + Lean 验证 ⟹ [proof/p_is_polynomial/](proof/p_is_polynomial/README.md)。
- **$c$ 一侧与可达性（$(5b)$）** = 哪些 $(\rho,c)$ 真有解。**开放**，这就是 $q1$ 的唯一真问题。
  - 顶层 $\rho=d$：$(5b)\iff(D_W^{\mathsf T},T_W)$ **可观测** ⟹ [proof/top_layer_observability/](proof/top_layer_observability/README.md)
  - $\rho=d_0{+}1$ 层：二次型判据 ⟹ [proof/rho1_layer/](proof/rho1_layer/README.md)
  - $\rho=0$ 层：$\mathcal V\subseteq\mathcal J$ ⟹ [proof/rho0_layer/](proof/rho0_layer/README.md)

**已死**：四个闭式（[proof/refuted/](proof/refuted/README.md)）、拟阵/TAP 归约（[archive/attempts_2026-10/q1_true/01_matroid_tap.md](archive/attempts_2026-10/q1_true/01_matroid_tap.md)）。

---

## 3. 目录

```
docs/        问题、记号、已证命题、引用定理、结构、开放问题、术语（只放正确的）
proof/       按命题组织：p_is_polynomial/ lower_bound/ pencil_equivalence/ top_layer_observability/
             rho1_layer/ rho0_layer/ cyclic_vector_criterion/ controllability_equivalence/ s_j_family/
             layer_31_theorems/ layer_program/ 5a_archive/ 5b_upper_bound/ refuted/
tools/       按类别：exact_linalg/ verification/ ledger/ layer_search/ p_algorithm/ certificates/ lean/
literature/  仅参考文献：pdf/ txt/ papers_2026/ notes/
archive/     按内容归档：attack_A2V0/ handovers/ expert_correspondence/ gap_analyses/ proof_audits/
             proof_notes_dimV_line/ problem_statements/ paper_drafts/ process_logs/ project_reports/
             session_history/ old_scripts/ q1_true_line/ q1_false_line/ data/ methodology/
workspace/   临时文件 + 两个工作方向
  q1_true/   方向：证 NP-hard（attempts/ 每条路线一篇开发日志）
  q1_false/  方向：证多项式（attempts/ + tests/ 复现脚本）
```

---

## 4. 两条方向

| 方向 | 目标 | 现状 |
|---|---|---|
| [workspace/q1_true/](workspace/q1_true/README.md) | 证 MIN-ROWS 是 NP-hard | 6 条路线：拟阵/TAP（已死）、min-rank/覆盖、Z 形式、谱切割、图归约、线性截面 |
| [workspace/q1_false/](workspace/q1_false/README.md) | 证 $q_{\min}$ 多项式可算 | 8 条路线：$\dim V+1$（已推翻）、层公式、中间层、$\rho_{ci}$、贪心闭包、两值假设、二次型判据（有效）、$P$ 定理（已成功） |

---

## 4.5 复杂度类与底域（写论文前**必须**先钉住）

> 2026-10-30 补（HANDOVER2 的 Q4/Q5，作者与接手者一致同意）。

**（a）目标类：NP-hard 还是 $\exists\mathbb R$-hard？**
"层 $(\rho,c)$ 可行"是 $\exists(\mathcal U,\mathcal H,\tau)$ 的**半代数可行性**
（$\mathcal U$ 在 Grassmannian 上、$\tau$ 在仿射空间上，条件为多项式等式/不等式），
所以它**自然落在 $\exists\mathbb R$**。要得到 **NP-hard**，必须把连续量词显式消掉
（Grädel–Vorobjov 型的坑；旧笔记 `archive/session_history/proof/01_初始审查.md` 已警告过两次）。

$$\boxed{\ \text{两种结局都算 }q1\text{ 的答案：NP-hard；或 }\exists\mathbb R\text{-hard（"强 hard"但不是 NP-hard）}\ }$$

**（b）底域：$\mathbb C$ 还是 $\mathbb Q$？**
$q1$ 的存在性是在 $\mathbb C$ 上问的（所有判据都按 $\mathbb C$ 写 ✓），而复杂度的输入/输出约定是 $\mathbb Q$。
二者**不等价**（docs/00 §0.1.1 的 $x^2+1$ 反例）。论文里必须先声明：
"**输入在 $\mathbb Q$ 上给、存在性在 $\mathbb C$ 上问**"，否则"可判定"与"复杂度"两句话不能并列。

---

## 5. 怎么读

> 框架的五个目标（方便接手 / 基础坚实 / 不重复研究 / 不重复错误 / 查找方便）与对应机制见
> [CLAUDE.md §0](CLAUDE.md)。**第一次接手请先读那一节。**

1. 想快速知道"到哪了" → [STATUS.md](STATUS.md)
2. 想查"某条路线试过没有" → [ATTEMPTS.md](ATTEMPTS.md)
3. 想做数学 → [docs/](docs/00_problem.md) + [proof/](proof/p_is_polynomial/README.md)
4. 想复现 → 各目录的 `README.md` 里有命令

## 交接

- [HANDOVER.md](HANDOVER.md) —— **接手先读这一份**（2026-10-30 最新：一句话现状 / 三张表 / 阅读顺序 / 八个坑）。
- [archive/handovers/HANDOVER2_2026-10-30.md](archive/handovers/HANDOVER2_2026-10-30.md) —— 第二任接手者的**独立复核与疑问**（10 个问题 + §82 证书的更正），建议与上一份一起读。
- [archive/handovers/HANDOVER_2026-10-29.md](archive/handovers/HANDOVER_2026-10-29.md) —— 更早的一页速览（30 秒速览 / 已证 / 已否定 / 剩余两条路 / 复现命令）。

## 专家问答

- [archive/expert_correspondence/QA_2026-10-29.md](archive/expert_correspondence/QA_2026-10-29.md) —— 提问 + 专家回复 + 更正记录（含 R4"多项式"说法的重要更正）。

## 技术报告

- [archive/paper_drafts/TECHNICAL_REPORT_2026-10-29.md](archive/paper_drafts/TECHNICAL_REPORT_2026-10-29.md) —— 已证结果、已否定路线、$q1$ 的精确剩余内容（一页可读的汇总）。
