# archive/ 索引

> 归档原则：**只归档"对主线已无帮助"的东西**，但**不删除**（[CLAUDE](../CLAUDE.md) §7 纪律 1）。
> 活的方向见 [ATTEMPTS.md](../ATTEMPTS.md) 的"当前研究方向"。

## 目录

| 目录 | 内容 |
|---|---|
| [`attempts_2026-10/`](attempts_2026-10/) | **2026-10-28 新增**：旧 `workspace/*/attempts/` 里已死/已推翻/已弃用的 17 条路线日志与配套脚本 |
| [`attack_A2V0/`](attack_A2V0/) | 早期"$A^2V_0$"攻击线（14 文件）|
| [`expert_correspondence/`](expert_correspondence/) | 与专家的问答往来（含 REPLY.md）|
| [`framework_map/`](framework_map/README.md) | **旧框架 20 条定理的现状对照表**（引用旧结论前必查）|
| [`gap_analyses/`](gap_analyses/) | 差距分析 |
| [`handovers/`](handovers/) | 每次交接的快照（STATUS_*）|
| [`methodology/`](methodology/) | 方法论笔记（含形式化验证方法的案例）|
| [`old_scripts/`](old_scripts/) | 旧脚本（core 67 / lean 29 / q1_true_routes 20）|
| [`paper_drafts/`](paper_drafts/) | 论文草稿（FINAL.md 等）|
| [`problem_statements/`](problem_statements/) | 问题陈述（q1–q4 等 8 份）|
| [`process_logs/`](process_logs/) | 过程日志（含旧记忆 CLAUDE）|
| [`proof_audits/`](proof_audits/) | 证明审计 |
| [`proof_notes_dimV_line/`](proof_notes_dimV_line/) | $\dim V$ 一线的证明笔记（含 OLD_20_theorems）|
| [`project_reports/`](project_reports/) | 项目报告生成器 |
| [`session_history/`](session_history/) | 会话历史（475 文件）|
| [`data/`](data/) | 数据残留 |

## attempts_2026-10/（2026-10-28）

| 子目录 | 内容 |
|---|---|
| `q1_true/` | T1–T8（拟阵/TAP、min-rank、Z 形式、谱切割、图归约、混合情形、线性截面，+ 30 条路线总表）|
| `q1_false/` | F1–F8、F10（$\dim V{+}1$、层公式、中间层、$\rho_{ci}$ 闭式、贪心、两值、二次型判据、层紧性、地板 gap）|
| `tests/` | 与上述路线配套的扫描/复核脚本与结果 JSON |
| `q1_false/archive_attack_log/` | 更早的 D1–D52 攻击日志（7 份）|

**仍在 `workspace/` 的活方向**：L1（S1 容器唯一区）、L2（T11 有限化）、L3（$P$ 收尾）、L4（Löfberg 硬度）、R1（铅笔完成，参考）。

## paperV_attempts_20261128

Paper V 阶段的 40 个开发日志（`760`–`799`），2026-11-28 从
`workspace/q1_false/feasibility_geometry/attempts/` 移入。**归档后只读。**

- 为什么归档：这一阶段的结论已提炼进 Paper V（artifact 仓库 `q1-functional-observer` 的
  `paper/paper_V_fibre.tex`、`Q1Paper/PaperV/`），工作区只保留经验总结；
- 经验总结：`workspace/q1_false/feasibility_geometry/LESSONS_paperV.md`；
- 指针：`workspace/support/project_management/16_paperV_source_of_truth.md`；
- 目录内文件：`760_…md`–`799_…md` 共 40 篇，含全部失败记录与被推翻的猜想（g1、g2、O 等）。
