# for_expert —— 给外部专家的材料

> **用途**：本目录放**给专家审阅**的英文材料（报告、问题清单、对具体证明的复核请求）。
> 与 `workspace/questions_for_expert_2026-11-01.md`（中文、逐条清单）配套。

| 文件 | 内容 |
|---|---|
| **[REPORT_2026-11-02_5B_STATE_EN.md](REPORT_2026-11-02_5B_STATE_EN.md)** | **$(5b)$ 现状清单 + 缺口**（英文）：等价形式、各层判据、结构障碍、复杂度（只有 $\in\exists\mathbb R$）、本周新增（B.6–B.8、descriptor 约化）、撤回记录、**4 个缺口（G-1..G-4）与 4 个问题** |
| **[REPORT_2026-11-02_WORKSTREAM_B_FINAL_EN.md](REPORT_2026-11-02_WORKSTREAM_B_FINAL_EN.md)** | **最新（取代下面所有 Workstream B 报告）**：两条定理 **B.6**（$(5a)\Rightarrow$ 右最小指标全 0，Lean 内核 + 150/150）与 **B.7**（$(5a)\Rightarrow$ 无穷初等因子全 1 次，$d_\infty=h-\operatorname{rank}L$，151/151）；三处自我更正 R18/R19/R20；"Kronecker 数据在聚合层面完全确定，只剩左指标划分"这一剩余问题与 3 个问题 |
| [REPORT_2026-11-01_EN.md](REPORT_2026-11-01_EN.md) | 英文报告：项目现状、近几轮 Lean 工作、方向与目标类、具体纸面证明复核、Lean 建模选择、开放问题入口与归约建议、期望回答的四项（共 18 个问题，编号 Q3.1–Q5.6）|
| [REPORT_2026-11-02_WORKSTREAM_A_EN.md](REPORT_2026-11-02_WORKSTREAM_A_EN.md) | 英文报告（续）：Workstream A 的三次实验——闭包算法与 P 交叉核对（含约定差异更正）、图卡比较（合成+真实实例的精确反例）、最小层可行 U **不唯一**；以及因此对"最小秩层归约"的修正与 4 个新问题（Q4.1–Q4.4）|
| ~~[REPORT_2026-11-02_WORKSTREAM_B_EN.md](REPORT_2026-11-02_WORKSTREAM_B_EN.md)~~（已被 FINAL 取代；§5 有已撤回的错误）| 英文报告（Workstream B）：Kronecker 工具箱、五步扫描（42 铅笔）、已知可行实例（ε=[4]）、撒网（12 实例 59 铅笔 4 个可行）、**已证观察：$(5b)\Rightarrow$ 右最小指标全为 0**、5 个问题（左指标/无穷因子/归一化/是否现在写猜想）|
| ~~[REPORT_2026-11-02_WORKSTREAM_B_FULL_EN.md](REPORT_2026-11-02_WORKSTREAM_B_FULL_EN.md)~~（已被 FINAL 取代；R19/R20 已更正）| **英文报告（Workstream B 汇总，取代上一篇）**：撤回 R18、修正后的恒等式、**新定理 B.6（$(5a)\Rightarrow$ 右指标全 0，已证 + 150/150）**、归一化=压缩、可观性链可行族、103 个可行铅笔的统计（$d_\infty=h-\operatorname{rank}L$，103/103）、T4-b 猜想与 5 个问题 |

| ~~[NOTE_2026-11-02_T4B_PROVED_EN.md](NOTE_2026-11-02_T4B_PROVED_EN.md)~~（内容已并入 FINAL）| 英文短简：**T4-b 已被证明**（六步：分解 $LA=XL+Y_1CA+Y_2C$ → 严格等价 → 反转铅笔 → 局部等价 → 行列式因子 → 不变因子），不需 $(5b)$；附两处更正（R20：$d_\infty$ 要用 $\mu$-adic 赋值；T4-b′ 逐字版不是正确判据）；并提出剩余问题（左指标的划分）|

## 阅读顺序（给专家）

> **最新建议**：直接读 [REPORT_2026-11-02_WORKSTREAM_B_FINAL_EN.md](REPORT_2026-11-02_WORKSTREAM_B_FINAL_EN.md)
> （自包含：两条定理 + 三处更正 + 剩余问题）。下面 1–4 是 2026-11-01 那份报告的顺序，仍适用于背景。

1. §1 现状 → §2 我们做了什么（可跳过 2.1–2.3 的明细）；
2. §3 方向与正确性（最重要：Q3.1 目标类、Q3.3 具体证明）；
3. §4 Lean（Q4.3“是否值得继续形式化 J/K.1/K.3”是决策点）；
4. §5 开放问题（Q5.1 入口、Q5.2 一般层缺什么、Q5.3 归约）。
