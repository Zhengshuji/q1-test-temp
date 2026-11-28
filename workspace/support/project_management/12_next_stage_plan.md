# 12 下一阶段推进方案（2026-11-28）

> 来源：本轮通读 Paper I / Paper II + attempts 677–771 + 与 ChatGPT 的对话（部分轮次串线，只记录自洽且与本项目相关的部分）。
> 定位：本文件只讲"下一步做什么、为什么、怎么判死"，不重复已有结论。
> 状态：**[整理]** + **[路线建议]**（第 2 节的"次数跌落"微事实是 [精确验证]，其余不含新定理）。

---

## 0. 一句话

Paper I / II 已把"设计问题"压成**两层存在性 + 一条 FPT 上界**。**2026-11-28 之后，内层已经闭合**：

> 固定 $U$ 时，可行 $\iff$ $\gcd_{\mathbb C(t)[\lambda]}$（全部 $d'$-子式）的次数为 $0$。

（[773](../../../archive/paperV_attempts_20261128/773_generic_gcd_dichotomy.md)：$\lambda$-首项系数是 $\det H_{I,J}\ne0$ 的常数 ⟹ 本原代表的首项系数是常数 ⟹ 特化**永不**降次 ⟹ $\deg g\ge1$ 时处处不可行。）

由此两条旧的猜想都被消掉：

- "薄可行"（好集只落在 drop locus 上）**不存在**——765 的反例不是 Q1 实例（它的 $\lambda$-首项系数依赖参数）；
- 682 的随机化路线被确定性判据取代。

**剩下的唯一一件事：外层 $\exists U$（Grassmann 上的存在性）**，以及它的位复杂度。q1 的状态因此从"两层都不清楚"变成"内层是判据、外层是组合/几何问题"。

中间再多的必要条件不改变 q1 的状态（744/745 已经用"取等但结果相反"说过一次）。

---

## 1. 起点（已固定，不重复）

| 内容 | 位置 | 等级 |
|---|---|---|
| $\mathrm{DEC}\in\mathrm{XP}(q)$：$\mathcal L^{O(q^2)}$ | **Paper I**, Theorem 1 | 论文 |
| $\mathrm{DEC}\in\mathrm{FPT}(\ell)$：$\exp(O(\ell^2\log(\ell+2)))\operatorname{poly}(\mathcal L)$ | **Paper I**, Theorem 2 | 论文 |
| $r=0\in\mathrm P$；$\mathrm{DEC}\in\exists\mathbb R$ | **Paper I**, Prop. 4 / Theorem 5 | 论文 |
| $q_{\min}=r_0+t_{\min}\le r_0+2\ell$；谱下界；$\mathrm{OPT}\in\mathrm{FPT}(\ell)$ | **Paper II**, Prop. 1–3, Thm 4, Cor. 5 | 论文 |
| 固定 $H$ 可多项式判定（解 $Z$ + 算 $\gcd$） | 677/674/679/687 | 已证-纸面 |
| 中心化 $Z''=Z'+W_{\mathrm{top}}$、$G'=G-HW_{\mathrm{top}}\in T^q$ | 757 | 已证-纸面 |
| 固定 $U$ 的充要判据 | 761 | 已证-纸面（$N=[I_k;0]$ 约定） |
| $\mathcal F_U$ 是仿射空间，$\dim\mathcal F_U=q\,a$，$a=\dim(U\cap T)$ | 768 | 已证-纸面 |
| $\dim E_H=\dim(U\cap T)+\operatorname{cls}$（可行时取等） | 739/743 | 已证-纸面 |
| $\rho_{d'}=1\Rightarrow$ 不可行；方向性秩亏类 | 705 / 695/734 | 已证-纸面 |
| 733（$d'=2>\dim T$ 可行）、764（$d'<k$ 非退化可行）、638/661（不可行） | 733/764/709–710/726 | 已证 + 精确验证 |
| 基础事实 F1–F6 + 回归脚本 | [FOUNDATIONS.md](../../q1_false/feasibility_geometry/FOUNDATIONS.md)、`foundations_check.py` | 本轮已跑：PASS（fiber 55 例；764 的 $F_i$） |

**一条去重**：ChatGPT 建议"先把 $\exists\mathbb R$ membership 严格化"。这一条 **Paper I Theorem 5 已完成**（chart-free 编码，$O(n^3)$ 变量、次数 $\le n$，Lean 中有双向等价），属已覆盖内容，不采纳（R1 文献问）。

---

## 2. 剩余问题的精确形式

固定 $N=[I_k;0]$ 的标准形（761），令 $U=\operatorname{row}H$、$d'=\dim U$、$T=\{lW:lN=0\}$、$a=\dim(U\cap T)$：

$$\mathrm{DEC}\iff\exists U\ \bigl(\dim U=d',\ U\supseteq U_0\bigr):\quad
\mathcal F_U=\prod_{i=1}^{q}\bigl(T\cap(U-H_iZ'')\bigr)\neq\varnothing
\ \wedge\ \mathcal B_U\neq K^{qa},$$

其中 $\theta$ 参数化 $\mathcal F_U$，$\mathcal B_U=\{\theta:\ \gcd_\lambda(f_1,\dots,f_m)\neq1\}$，$f_j$ 是 $\lambda H-HZ''-G'(\theta)$ 的 $d'$-子式。

三个已证事实决定了它只能怎么打：

1. $\mathcal F_U$ 是**仿射空间**（768，F3）⟹ 内层是"在仿射空间上找一点使某多项式非零"，即 PIT；
2. $\mathcal B_U$ 只是**构造集**（F6，765 的反例），⟹ "非空即稠密"不成立，682 的 RP 不能靠"把 $S^q$ 换成仿射空间"修补；
3. **坏掉闭性的机制可以精确定位：$d'$-子式在 $\lambda$ 上的次数随 $\theta$ 跌落时，Resultant / Sylvester 判据的"特化"失效。**

第 3 条的最小例子（就是 765 那个，本轮补了 Sylvester 一侧的核验，**[精确验证]**）：

$$f_1=(x\lambda+1)(\lambda+1),\qquad f_2=(x\lambda+1)(\lambda+2).$$

- $\operatorname{Res}_\lambda(f_1,f_2)$ 作为 $x$ 的多项式**恒等于 0**，但在 $x=0$ 处两个多项式是 $\lambda+1,\lambda+2$，真实 $\gcd=1$、真实 Resultant $=1$；
- 固定尺寸的 $4\times4$ Sylvester 矩阵在 $x=0$ 处给 $\det=0$（两行的首项系数都是 $0$），与真实 Resultant 相反。

复现（sympy 1.13.2，约 1 秒）：

```
res generic = 0
res at x=0  = 1
4x4 Sylvester generic = 0
4x4 Sylvester at x=0  = 0
```

**结论**："$\theta\mapsto$ 某个固定尺寸子式"不是正确的不变量。682 失败、43/44 的"掉落轨迹"、50/52 的"必须秩分层"、765 的构造集反例，**是同一件事**。

---

## 3. 关键技术卡点（一句话版）

> 先按 $d'$-子式的**次数向量**在 $\lambda$ 上的取值分层；层内固定尺寸 Sylvester / Bézout 矩阵的满秩才等价于 $\gcd=1$，坏集才是闭的。

这句一旦写清：内层 = 有限个层，每层再按**不可约分支**做"是否恒零"测试（不是一次 PIT）；外层只剩"好 $U$ 是否稠密"一个问题——而"稠密 / 薄"正好对应"上界 / 下界"。

---

## 4. 两条路线（A 已闭合，只剩 B'）

### 路线 A（**已完成**）：固定 $U$ 的判据

> **2026-11-28（773）**：固定 $U$ 时
> $$\text{可行}\iff \deg_\lambda g=0,\qquad g=\gcd_{\mathbb C(t)[\lambda]}(\text{全部 }d'\text{-子式}).$$
> 证明：$\lambda$-首项系数是 $\det H_{I,J}\ne0$ 的**常数** ⟹ 本原代表 $h$ 的首项系数是常数 ⟹ 对每个 $t_0$ 都有 $\deg_\lambda h(t_0)=\deg h$ 且 $h(t_0)\mid f_j(t_0)$ ⟹ $\deg g\ge1$ 时处处不可行；反方向由 Bézout 清分母给出开稠密好集。
> **后果**：不需要次数分层、不需要 drop locus 递归、不需要随机化；"薄可行"不存在。

- **A1（引理，经典，引用即可）**：本原性 ⟹ 特化不降次（Gauss 引理 + $\mathbb C[t]$ 是 UFD）。文献：parametric GCD 的构造集分层 / subresultant 特化性质（见 773 的文献节）。
- **A2（773）**：把 A1 接到本题的 $d'$-子式族上，得到上述充要判据。已闭合。

### 路线 B'（新的唯一入口）：外层 $\exists U$

- **B1**：$\mathrm{DEC}\iff\exists U\ (\dim U=d',\,U\supseteq U_0)$ 使 $\mathcal F_U\ne\varnothing$ 且 $\deg_\lambda g_U=0$。$U$ 在 Grassmann 上，$g_U$ 随 $U$ 变——这是**唯一**剩下的存在性。
- **B2**：可尝试的方向（按可判性排）：(a) 对固定 $d'$ 给出多项式时间算法（Grassmann 上的"是否恒零"型判据）；(b) 证明 $g_U$ 与 $U$ 的依赖只通过少数不变量（如 $U\cap T$、$\operatorname{cls}$、$\rho_{d'}$），从而把 Grassmann 搜索降为有限枚举；(c) 若都不成，尝试从 $\exists U$ 编码 ETR-INV（注意 Paper I 的 FPT($\ell$) 要求 $\ell=\Theta(n)$）。
- **B3 判死**：若 (a)(b) 都做不出，且 (c) 的编码在 $\mathcal F_U\ne\varnothing$ 的约束下卡住，则 q1 保持开放，Paper V 只写内层判据 + 外层的结构描述。

### 路线 C（保底，可立即开始）：Paper V

见 §5。

---

## 5. 论文策略

**Paper V（结构，可写）**：*The free-row fiber: affine geometry and the residual existence problem for functional observers*

定理清单：

1. 固定 $H$ 的多项式判定 —— **对接 Paper I**，写作时标"重发现"；
2. 中心化 $(Z'',G')$ 与纤维 $HW_{\mathrm{top}}+T^q$（757）；
3. $\mathcal F_U$ 的仿射结构与 $\dim=q\,a$（768）；
4. 固定 $U$ 的充要判据（761；需补基不变性与一般 $N$）；
5. **次数分层引理（经典，标"对接"）+ 分支上的恒零测试**（路线 A 的 A1/A2）—— 唯一的新内容是把经典引理接到 $\mathcal B_U$ 上；
6. 必要条件链与两类排除（695/705/739/734），**明确写"完备性未证"**；
7. 实例：733、764、638、661；
8. 二分猜想（好点厚 vs 只在小次数层）+ 765 型反例。

**不写**：q1 的复杂度结论。
**Paper VI（复杂度）**：只在 A3 或 B2 有一个成立后写。
**Paper III / IV**：维持现状，不并入 Paper V（对象不同：层 vs 纤维）。

> **FIND 一侧的缺口另算**：Paper II 的构造只在算术模型下成立、位复杂度开放，而 2010/2015 的构造是"有限子集枚举 / 递归"，两者需要在同一张表上比较。见 [13_find_witness_and_literature.md](13_find_witness_and_literature.md)（DEC / OPT / FIND 三层定位 + 三个可判死的问题）。

---

## 6. 推进计划（并行工作流 + 决策闸门）

> 用户要求多派子 agent 并行推进；复杂的推导/审查仍由主会话做，子 agent 只做**可验证的搜索、复算、文献核对**，产出必须附最小证书，主会话逐行审读后才采信（R8）。

| 流 | 谁 | 时长 | 产出 | 状态 |
|---|---|---|---|---|
| **W1** 固定 $U$ 的判据 | 主会话 | 本周 | [772](../../../archive/paperV_attempts_20261128/772_degree_strata_733.md)（733 的层表，网格部分 **[初步验证]**）、[773](../../../archive/paperV_attempts_20261128/773_generic_gcd_dichotomy.md)（充要判据，**[已证-纸面]**） | **完成** |
| **W2** 薄集搜索 | — | — | 原计划搜"$\deg g\ge1$ 但 drop point 可行"的实例 | **取消**：773 已证这种实例不存在 |
| **W3** 文献核对 | 主会话 | 1 天 | 773 的文献节：parametric GCD 分层 / subresultant 特化 | **首轮完成**（引而不自证） |
| **W4** 761 严格化（基不变性 + 一般 $N$） | 主会话或子 agent | 2–3 天 | attempt；可选 Lean 内核 | 待做（优先级下降：773 只用 761 的框架） |
| **W5** $q_{\min}$ 处"可行集是否 Zariski 开" | 主会话（与 [13](13_find_witness_and_literature.md) 衔接） | 2 天 | 733/764（显式见证）+ 4245（$\mathbb Q(\sqrt2)$）上的判定 | 待做；773 的判据可直接用于 MEMBER 侧 |

**新的闸门**：内层已闭合，接下来只有一件事——**外层 $\exists U$**：

- 若能在固定 $d'$ 下把"$\deg_\lambda g_U=0$ 的 $U$ 是否存在"化为有限个线性代数条件（例如 $g_U$ 只依赖 $U\cap T$、$\operatorname{cls}$、$\rho_{d'}$ 这几个人不变量），则 $\mathrm{DEC}$ 在固定 $d'$ 下多项式；
- 否则尝试从 $\exists U$ 编码 ETR-INV（$\ell=\Theta(n)$ 的实例族）；
- 两者都失败则 q1 保持开放，Paper V 写"Inner criterion + outer structure"。

**暂停项**：新增必要条件（744 已把链做满，745 证明取等不决定结论）；695+705 完备性只在路线 B 需要时再动。

---

## 7. 与 ChatGPT 的交流记录（只记自洽部分）

- 它读到了 754 / 757 / 761 / 762，判断有四个实质缺口：**固定 $U$ 的仿射 gcd 存在性**、695+705 的完备性、Grassmannian 外层搜索、形式化与证据链。
- 建议顺序：(i) 先做 757 中心化后的完整定理审计（逐条复核 697/695/725/726/734/739/753），(ii) 把 761 写成正式定理，(iii) 攻仿射 gcd 的 Bézout/PIT 接口；论文题目建议 *Affine Feasibility Geometry and Polynomial-Pencil Certificates for Functional Observers*。
- 文献定位：最接近 **matrix-pencil completion / determinantal divisors**；其次是 affine rank minimization 与 PIT on varieties。检索词：`matrix pencil completion determinantal divisors`、`affine matrix pencil completion invariant factors`、`polynomial identity testing on algebraic varieties`。
- **采纳**：A1→A2 的顺序与它一致（它把 PIT 接口列为第三优先，本文档提到第一）；论文方向采纳但收窄为"纤维"。
- **不采纳**：它建议先补 $\exists\mathbb R$ membership —— Paper I Theorem 5 已完成。
- **保留分歧**：它认为 695+705 完备性不值得优先；本文档认为它是路线 B 的现成素材，低成本保留即可。

---

## 8. 第二轮（2026-11-28，专门核对"次数跌落"这一发现）

把 §2 的观察原样交给它、要求它反驳。它给了三条判断，**两条是对我的修正**：

1. **相对闭性成立**，但必须按**每个多项式的实际次数**分层（零多项式单独约定）；统一上界不够。
2. **"有限分层 ⟹ 有限个 PIT"是我的跳跃**：层可能可约；正确结论是"在层内相对开；在每个已知不可约分支上，非空 ⟺ 相应多项式限制不恒零"。它举的例子：$S=V(xy)$ 两支，某多项式只在一支上恒零，一次全局 PIT 判不出来。
3. 它给出的引理陈述与三行证明骨架（射影 incidence + 闭映射）与本文档 A1 一致，并指出这属于经典的 **degree-preserving specialization of subresultants / parametric GCD 分层 / comprehensive subresultant**；检索词三条。

**处理**：A2/A3 已按第 2 条改写（"层 × 不可约分支"而不是"层内 PIT"）；A1 标为"对接经典"而不是"新定理"；§6 的决策闸门按"层表 + 薄集搜索"重排。

**仍然保留的一句判断**：它说"目前只能严格推出坏集相对闭，不能直接推出外层降为 PIT"——这与本文档 §0 的二分一致，也正是把问题推回"好 $U$ 是否稠密"的那一步。

---

## 9. 第三轮（2026-11-28，问"GPC 能不能证"）

把 §2 的结构直接摆给它，问"情形 (iii)（$\deg g\ge1$、无 $\mathbb C[\lambda]$ 因子、首项系数非常数）下能否证明好集为空"。它给了三步证明：

1. 取 $g$ 的本原代表 $h$；2. Gauss 引理把 $h\mid f_j$ 降到 $\mathbb C[t][\lambda]$；3. 取 $d'$-子式 $f_*$，其 $\lambda$-首项系数 $=\det H_{I,J}\ne0$ 是常数，故 $\operatorname{lc}(h)$ 是常数 ⟹ 特化不降次 ⟹ 每点都不可行。

**核对结论：成立**，而且它比"二分"更强——情形 (iii) 根本不存在，故 $U$ 可行 $\iff\deg g=0$。旧版 773 的 (iii) 分支与 GPC 猜想据此作废（GPC 成为定理）。这条也解释了 765 为什么不是 Q1 实例（它的 $\lambda$-首项系数依赖参数）。

---

## 10. 2026-11-28 晚：773–789 之后的路线修正（取代 §0/§4/§6 的旧排序）

**内层（已闭合）**

- 773：固定 $U$ 可行 $\iff\deg_\lambda g=0$（$g$ 是全部 $d'$-子式在 $\mathbb C(t)[\lambda]$ 上的 gcd），含四条边界情形；
- 776：引理 E 补全（$\operatorname{rank}(\Pi ZX)\le a$，不用商空间）⟹ 726 与 774 定理 A 无条件；
- 778：761 的基不变性更正为**块三角** $S$（钉住行不能被混合）。

**外层（结构已清楚，判定仍开放）**

| 结果 | 内容 |
|---|---|
| 774 定理 A、C′ | $t=1$ 可行 ⟹ $U$ 不变 ⟹ 有限；相容层的 $Z$-集合闭 |
| 779 | G1 推翻：$t=2,a=1,q>d'$ 可行（可实现实例） |
| 780 | 该实例在整张 $\mathrm{Gr}(2,3)$ 上可行 |
| 782/783 | "坏"的两种机制：列掉落、列依赖（统一 $\lambda_0$） |
| 784 | (U) 被 $q=d'$ 反例否定；(U′)：秩一扰动 + $q>d'$ ⟹ 坏必为固定谱因子（已证） |
| 786 | **共享方向定理**：纤维每行方向都是同一个 $U\cap T$ ⟹ $B=B_0+YM$ ⇒ $q>d'$ 时坏必为固定谱因子（已证） |
| 787 | 坏 ⟺ 系数多项式族有公共根（纯系数检查），125 例与符号 gcd 零不一致 |
| 788 | 坏集在**固定 $a$ 层**上闭且薄 ⟹ 可行集在该层内相对开；~~全局闭~~ 被 804 否定（见 [proof/refuted R24](../../../proof/refuted/README.md)）|
| 789 | 782 是"某个 $U$ 坏"不是实例不可行；$\mathrm{DEC}=$ NO $\iff$ 整层落进坏集 |

**修正后的任务顺序**

1. **内层收尾**（技术性、可判死）：$N$ 归一化（五行）、符号 gcd 的位复杂度、FIND 的高度界；
2. **外层的判定**：坏判定已便宜（787），负面实例 = 整层 ⊆ 坏集。
   - 正维层：随机有理点 + 787 ⟹ 单边算法（RP 形状）；缺的是"层 ⊆ 坏"的确定性检测（把 786 的系数条件限制到层的坐标环上做恒零检查）；
   - 0 维层（$U$ 被强制）：直接算；
3. **决定性实验**：找一个**真正的负面实例**（某个 $q$ 下所有 $d'$ 都失败），或证明"负面实例必须满足某个显式条件"。

**已废弃/降级的旧条目**

- §0 的"上下界各缺一句话"叙述已被 773/786 取代；
- §4 的 A1/A2（次数分层 + 分支 PIT）不再需要（773 证明特化不降次）；
- 682 的 RP 路线：依据换成了 788 的"坏薄可行开"，但"层⊆坏"的确定性检测仍缺，故仍是条件性。

---

## 状态

- 本文：**[整理]**；
- 第 2 节的 Sylvester 特化失败：**[精确验证]**（sympy，四行输出见上）；
- A1 是**经典引理的对接**（不是新定理）、A2 是**待做**（层的分支分解）、B1 是**待构造**；
- §6 的 W1–W5 已按并行方式分派（子 agent 只做可验证的搜索/复算/文献核对）；
- 与 771 的 R1–R8 一致：先 `FOUNDATIONS`（已完成），再新命题。
