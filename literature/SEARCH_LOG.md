# 文献检索日志与我的检索缺陷（2026-10-28）

> 触发：用户指出 `literature/pdf/Static output-feedback stabilization is NP-hard.pdf`（Löfberg 2026）
> 是本项目的**关键**文献，而我此前**从未找到它**。本文记录原因、教训与补救。

## 1. 我为什么会漏掉它（四条具体缺陷）

### D1 把"文献综述"当成一次性的、已完成的继承物

项目的 `literature/` 是 2026-10-24 冻结的；我这几十轮里**没有一次**重新检索，
只是反复引用已有笔记（`LITERATURE_2026.md` / `LITERATURE_COMPLEXITY.md` / `LITERATURE_COVER.md`）。
$$\text{后果：任何 2026-10-25 之后出现的结果都不可能被发现。}$$

### D2 按"对象名"检索，而不是按"决策问题形状"检索

我搜的是 "minimum order functional observer"、"min-rank"、"copositivity" 这类**对象名**。
但 Löfberg 的论文标题里**没有** observer / functional / minimum order（全文 0 命中）——
它讲的是 **static output feedback stabilization**。

$$\text{而我真正要检索的是"\ }\exists K:\ A+BKC\ \text{Hurwitz}\text{"这个**形状**，不是"functional observer"这个词。}$$

### D3 "已知 NP-hard 邻居"表只收了**结构型**问题

项目笔记里的邻居表（sensor placement、min input selection）全是 0/1 结构型；
它**系统性遗漏**了"控制论里的判定问题"这一整条线：Blondel–Tsitsiklis、Toker–Özbay、Fu–Luo、**Löfberg 2026**。

### D4 没有"复查日期"机制

我没有任何"每隔 N 天重搜一次"的机制，也没有查询日志，所以无法发现覆盖缺口。

## 2. 补救：检索协议（已写入 CLAUDE.md 纪律 19）

1. **每次动一个命题之前，先做一轮检索**（不是每个会话一次，而是每个命题一次）；
2. **按问题形状检索**：把待证/待否的命题写成"$\exists$ 参数 + 条件"的形状，再用形状里的术语检索
   （例：`"∃ gain" "Hurwitz" NP-hard`，而不是 `functional observer NP-hard`）；
3. **固定查询清单**（每次至少跑一遍）：
   - `"<对象名>" NP-hard / complexity / polynomial`
   - `static output feedback NP-hard`, `simultaneous stabilization NP-hard`, `BMI feasibility NP-hard`
   - `complexity of <相邻设计问题>`（observer / sensor / actuator selection）
   - `arXiv <年份> complexity control hardness`
4. **记录到本文件**：查询式、日期、命中的新文献、判定（相关/不相关/待读）；
5. **复核"邻居表"**：每次新增一条复杂度文献，都要问"我们能不能从它归约/被它归约"。

## 3. 本次检索记录（2026-10-28）

| 查询式 | 命中 | 判定 |
|---|---|---|
| `minimum order functional observer computational complexity NP-hard` | Fernando 2024/2026 系列、Montanari 等 | 都只给**算法**，不谈复杂度类 |
| `functional observability design complexity NP-hard polynomial` | Zhang–Fernando（sensor placement）、Montanari（target observability）| **结构型**硬度（已知）|
| `Löfberg static output feedback NP-hard arXiv 2026` | **arXiv:2609.16886** | **关键命中**（本项目最重要）|
| `hardness results for structured linear systems` | FOCS 2017 | 结构型硬度（已知一类的总纲）|
| `A Polynomial Characterization of (A,B)-Invariant and Reachability Subspaces` | SIAM JCO **1978** | **Emre–Hautus**（这正是 Q3 要读的那篇！）|
| `minimum order observers for discrete-time systems` | Springer 2011 | 工程算法，谈复杂度无关 |
| `almost (A,B)-invariant subspace minimum dimension complexity` | Willems 1981 类 | 无复杂度结论 |

**结论**：截至 2026-10-28，**没有**查到"最小阶功能观测器"的复杂度类结果；
最近的判定问题是 Löfberg 的 SOF1（NP-hard）。所以 **$q1$ 开放**这一判断仍然成立 ✓，
但"用数值型数据 ⟹ 不易"这条启发式**已被证伪**。

## 4. 新增待读清单

| 文献 | 为什么必须读 |
|---|---|
| **Emre–Hautus**, SIAM J. Control Optim. 18(4), 1980（"A Polynomial Characterization of (A,B)-Invariant and Reachability Subspaces"）| 决定 $P\in\mathbf P$ 是否**新结果**；可能已有多项式算法 |
| **Hardness Results for Structured Linear Systems**（FOCS 2017）| 结构型硬度的总纲；判断我们能否借用其归约骨架 |
| **Toker–Özbay**（BMI feasibility / simultaneous stabilization NP-hard）| 与 SOF1 同族，可能含更贴合的 gadget |
| **Fu–Luo**（fixed-order output feedback 的矩阵不等式）| 同上 |
| **Blondel–Tsitsiklis** 综述（complexity of control）| 提供"哪些判定问题已定、哪些开放"的全表 |