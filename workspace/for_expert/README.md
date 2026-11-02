# for_expert —— 对外的材料（每次只提交一份）

> **规范**见 [CLAUDE.md](../../CLAUDE.md) §5.5：自包含、三段式（问题 / 已做的工作 / 请求）、无日期、
> 命名 `NN_<topic>.md`、语气中立。

## 当前对外文档

| 编号 | 文件 | 内容 |
|---|---|---|
| **02** | **[02_structural_results_and_questions.md](02_structural_results_and_questions.md)** | 自包含：问题与记号；B.9（零左指标计数 + 必要条件 $h<q+r_1$，已证/已验证）；Toeplitz 判据的采用与验证；56 个可观测实例上 $q_{\min}\in\{\mathrm{cl},\mathrm{cl}+1\}$（40/14/2，**未证**，且 $q_{\min}=\mathrm{cl}+1$ 已推翻）；$h<q+r_1$ 不充分（415/912）；**六个问题** |
| **01** | **[01_problem_progress_requests.md](01_problem_progress_requests.md)** | 自包含：问题（q1、$(5a)/(5b)$、等价形式、文献已解决的问题）＋ 项目已做的工作（固定 $\mathcal L$ 的判据、已定区域、结构障碍、复杂度、Kronecker 结果与更正、方法）＋ 请求（复杂度缺口、编码规模、结构缺口、4 个问题）|

## 提交状态

`01_problem_progress_requests.md` 已于 2026-11-02 提交并收到答复；答复原文与摘要见
`archive/expert_correspondence/answer_2026-11-02_to_01.md` 与
`archive/expert_correspondence/answer_2026-11-02_notes.md`。

## 历史

[archive/](archive/README.md)（按日期命名的旧版本，不再新增）。

## 提交前检查

1. 文档**自包含**：不出现 `proof/…`、`docs/…`、"见某处"；关键结论的陈述与证明在文档内；
2. 三段式结构齐全；
3. 无日期；
4. 命名 `NN_<topic>.md`；
5. 语气中立：只写"已证 / 已精确验证 / 未证 / 未知"，不写引导性判断。
