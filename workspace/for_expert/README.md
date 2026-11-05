# for_expert —— 对外的材料（每次只提交一份）

> **规范**见 [CLAUDE.md](../../CLAUDE.md) §5.5：自包含、三段式（问题 / 已做的工作 / 请求）、无日期、
> 命名 `NN_<topic>.md`、语气中立。

## 当前对外文档

| 编号 | 文件 | 内容 |
|---|---|---|
| **19** | **[19_spectral_pair_and_class_I.md](19_spectral_pair_and_class_I.md)** | 自包含：两个新结果并附完整证明——**B.23**（谱侧统一因子化：$Q_{\mathcal L}(\lambda)=P(\lambda)H_0$，秩公式、$\det P=\det(\lambda I_q-K_1)$，8128/8128；B.22 成为等号特例）与 **B.24**（判据显式化：$(5b)$ 失败 $\iff\mathcal LV$ 含 $K_1$ 的特征向量，$\dim\mathcal LV=h-2$）；以及 **Class I 的 $d\ge2$ 状态**（47 个可容许候选、穷举扫描全失败；维数上允许避开 ⟹ 障碍来自 $(5a)$ 与 $K_1$ 的耦合）。Part III 五问：**Q1 这个耦合该怎么攻**、Q2 是否有我们漏掉的结构性理由、Q3 该不该形式化矩阵秩层、Q4 $q_{\min}=n-1$ 该作为猜想还是略去、Q5 计数/谱框架是否可定稿 |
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
