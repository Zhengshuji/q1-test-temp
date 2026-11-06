# for_expert —— 对外的材料（每次只提交一份）

> **规范**见 [CLAUDE.md](../../CLAUDE.md) §5.5：自包含、三段式（问题 / 已做的工作 / 请求）、无日期、
> 命名 `NN_<topic>.md`、语气中立。

## 当前对外文档

| 编号 | 文件 | 内容 |
|---|---|---|
| **25** | **[25_review_checklist.md](archive/25_review_checklist.md)** | 自包含：**24 条尚未复核命题的送审清单**，按三档重要度排列（框架与复杂度 / 铅笔与结构定理 / 特殊层与工具）。每条给出：陈述要点、证明的**关键一步**、现有机器证据（`[Lean]` / `[Lean-conditional]` / 无）、以及**希望先确认的点**。请求只有三条：逐条判"成立 / 有缺口（指出哪一步）/ 需额外假设"；若关键一步需换证法给一句方向即可；`[Lean-conditional]` 只作可信度参考、不算证明 **已复（21 成立 / 2 有缺口：B.4、B.13 / 1 需额外假设：D.1）**；答复已归档 |
| **26** | **[26_d1_b13_revisions.md](archive/26_d1_b13_revisions.md)** | 自包含：回应三条裁决——**B.4** 约定澄清（**3962/3962 支持右特征向量 (P)**；对偶写法 117 个反例；现有 Lean 内核编码的是对偶写法，已撤回其覆盖地位）；**D.1** 按建议补全（$P$ 的精确定义与 $+\infty$ 约定、$\Phi'$ 良定义落在 $\frac{Y/M}{C'}$、逐可行 $U$ 的下界证明、递归两半与空族一致性）；**B.13** 射影化修订（$[\alpha:\beta]$ 与齐次铅笔 $\alpha I-\beta A$、三段式：入射/纤维/覆盖，$z\ne0$ 与可构造像）、B.13e 独立、剩余缺口明示；另含 12 条资格修订与两项结构合并（B.16+B.17+B.21 → 统一商铅笔定理；B.23+B.24 → 内蕴谱刻画）。Part V 四问：D.1 的 $(\le)$ 半、B.13 三段是否正确的拆法、B.4 重述计划、合并是否符合预期 **已复：B.4 接受；D.1 下界成立、递归(≤)未接受；B.13 三段接受但纤维须分离基轨迹；两项合并通过（内蕴刻画改用"部分特征向量"措辞）** |
| **28** | **[28_open_items_and_requests.md](archive/28_open_items_and_requests.md)** | 自包含：**六条未完成命题的缺口清单**（B.4、B.10、B.14、B.24 缺 Lean；B.8 卡 Mathlib 的 Smith/极大子式 gcd；B.13 缺覆盖定理），当前完成度 23/29（L4 8 + L3 15），并重申 D.1 的 $\sigma$ 与 B.13a 两处待确认。Part III 四问：①对偶搬运（$J\le E^*$、$J^{\perp}\le E$、$\operatorname{range}M^*\le E^*$）的标准 Lean 路径；②是否可绕开 Smith 形、只用子式插值 + 根/整除性来做 B.8；③B.13 的覆盖判据是否成立、可否给纸面 sketch；④缺 Lean 的四条能否按 L3 记账 **已复**：B.4 用抽象求值配对（自定义 annihilator，四引理）；B.8 走 gcd/Bézout（四层）；B.13b/c 成立（充分条件 $\mathcal B=\varnothing\wedge v<k-1$）；L3 口径：四条缺 Lean 者**保持 L2**，并建议改用 (M,F) 双维状态 |
| **29** | **[29_status_and_requests.md](archive/29_status_and_requests.md)** | Self-contained, **in English**: project status, gaps and requests. Part I: the $q1$ problem, notation, three equivalent forms, and the part settled by the literature. Part II: results in seven groups (order structure and lower bounds; pencils and the spectral condition; necessary condition and terminal region; unified quotient-pencil theorem; intrinsic spectral characterisation; incidence variety and coverage criterion; arithmetic and complexity), each with statement, proof idea and verification level, including the B.4 right-eigenvector versus dual correction (3962/3962 and 117 counterexamples) and the list of withdrawn results. Part III: obstacles (no reduction, no polynomial algorithm, constrained regular subpencil / AVOID), two approaches (hardness via the rank barrier or the coverage criterion; tractability via the intrinsic characterisation), and five questions (placement in the literature, starting point for a reduction, whether chart enumeration is the real obstruction, completeness of the unified description, and which results are genuinely new **Reviewed**: B.23–B.24 is the key advance; B.17 and B.23–B.24 are complementary (4-layer unified theorem proposed); Approach B preferred but chart elimination ≠ polynomial algorithm; B.13c base-locus hypothesis intrinsic, replace by coverage relative to the admissible locus; fixed-candidate test is polynomial (rectangular pencil $\lambda\iota-\Phi$, gcd of maximal minors), minimal-polynomial proposal withdrawn; audit items: B.8 field $\mathbb Q\to\mathbb C$, B.22 vs B.24, B.17 permanent kernel (common kernel vs polynomial null module), B.32 terminal order $n_0$, G.1 encoding |
| **30** | **[30_conventions_and_open_questions.md](archive/30_conventions_and_open_questions.md)** | Self-contained, in English. Part I: problem, column-convention notation, status (30 propositions, 22 with Lean kernels, four review rounds). Part II: the **convention problem** for the partial map — two readings of $\Phi(x\mathcal L)=x\Lambda$ versus $\Phi(w)=\Lambda w$; the identity $\Lambda\mathcal Lv=\mathcal LAv$ for $v\in V\cap\ker[C;CA]$; where $(5a)$ enters; and the question whether the domain is $W=\mathcal LV$ or $W_0=\mathcal L(V\cap\ker[C;CA])$. Part III: seven outstanding questions (third necessary-and-computable interface for AVOID; improving the lower bound; degenerate cases to treat; novelty assessment of the four-way statement; publishing with an open problem). Part IV: what we will do with the answers **Reviewed**: Q1 → primary domain is $W_K=\mathcal L K$ (kernel equation does not force $v\in V$); the equality $\mathcal LK=\mathcal L(V\cap K)$ is left as the first task (prove or counterexample) before rerunning dependent Lean proofs; Q2 yes, $(\ast)\iff(5a)$, $\Lambda|_{\mathcal LK}$ unique; Q3 third interface = finite elementary divisors / determinantal divisor, plus bounded Bézout certificate; Q4 improve via joint $(\rho,c)$ profile; Q5 twelve degenerate cases (incl. $K=0\Rightarrow(5b)$ automatic, $d_\infty=h-\operatorname{rank}\mathcal L$); Q6 structural contribution, not new order characterization; Q7 publish structural paper first, with L1–L7 as Lean milestones |
| **31** | **[31_progress_and_open_issues.md](31_progress_and_open_issues.md)** | Self-contained, in English. Part I: problem, column-convention notation, status (30 propositions, 22 with Lean kernels, five review rounds). Part II: (i) domain settled at $W_K=\mathcal LK$ with well-definedness, intrinsicality, criterion and $\dim W_K$; (ii) the equality $\mathcal LK=\mathcal L(V\cap K)$ is **refuted** (explicit admissible instance with $\dim K=2$, $\dim(V\cap K)=1$, plus a 382/382 sweep); (iii) milestones L2/L3/L6 machine-checked; (iv) third AVOID interface (determinantal divisor, exact) and its Bézout form; (v) the lower bound as a joint profile; (vi) twelve degenerate cases. Part III: five unresolved items with questions — the Kronecker accounting identity (script unusable, Smith implementation calibrated), L1 not formalised, the relation between $\overline N_{\mathcal Z}$ and $P_K$, whether the incidence construction should move to $\mathbb P(W_K)$, and what to prioritise |
| **05** | **[05_integer_obstruction_occlusion_anomaly.md](archive/05_integer_obstruction_occlusion_anomaly.md)** | 自包含：失败类型的**整数判据**（$h=s_0+\dim\pi(V')\ge q+r_1$）；公开例子两阶都是 Type I（$q_0$ 阶已证并给出显式 $L$）；整族不可行的**遮蔽论证**（坏点像满射）；边界观察 $r_1=p+r$；~~一个无解实例~~（**该结论已撤回**，见 06 的更正表与非零常数子式证书）；六个问题 |
| **04** | **[04_two_obstructions.md](archive/04_two_obstructions.md)** | 自包含：T 的反例（$q_0$ 阶 $h<q_0+r_1$ 但 $d_{\rm fin}>0$，Jordan 块 $A$）；$h=\dim(\mathcal Z^{\perp}+W)$ 的恒等式；$h=n\Rightarrow(5a)$ 自动；公开例子 $q_0+1$ 失败的**整数**解释；$(5a)$ 的 $G_{\mathcal Z}$ 判据；阶差与机制的正交性；**七个问题** |
| **03** | **[03_minimum_order_gap_and_conjecture.md](archive/03_minimum_order_gap_and_conjecture.md)** | 自包含：闭包不是最小值的更正；公开两阶差例子复现（$q_0=3\to q_{\min}=5$，$q=4$ 的 40 个可行增广全失败）；加强的必要条件 $q+r_1-s\le h<q+r_1$、$d_{\rm fin}\le s-(q+r_1-h)$（已证+698 例）；$q_0$ 阶统计（39/56 精确 $q_{\min}=q_0$）；失败全为 Type I；**猜想 T**；$(*)$ 等价改写；**七个问题** |
| **02** | **[02_structural_results_and_questions.md](archive/02_structural_results_and_questions.md)** | 自包含：问题与记号；B.9（零左指标计数 + 必要条件 $h<q+r_1$，已证/已验证）；Toeplitz 判据的采用与验证；56 个可观测实例上 $q_{\min}\in\{\mathrm{cl},\mathrm{cl}+1\}$（40/14/2，**未证**，且 $q_{\min}=\mathrm{cl}+1$ 已推翻）；$h<q+r_1$ 不充分（415/912）；**七个问题** |
| **01** | **[01_problem_progress_requests.md](archive/01_problem_progress_requests.md)** | 自包含：问题（q1、$(5a)/(5b)$、等价形式、文献已解决的问题）＋ 项目已做的工作（固定 $\mathcal L$ 的判据、已定区域、结构障碍、复杂度、Kronecker 结果与更正、方法）＋ 请求（复杂度缺口、编码规模、结构缺口、4 个问题）|

## 已收到的答复

* 对 `01_...`：`archive/expert_correspondence/answer_2026-11-02_to_01.md`（摘要 `answer_2026-11-02_notes.md`）
* 对 `02_...`、`03_...`：见 `archive/expert_correspondence/answer_2026-11-03_to_03.md`（摘要 `answer_2026-11-03_notes.md`）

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
