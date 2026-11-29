# 文献综述：最小阶功能观测器判定的复杂度（2026-11-29）

> 范围：$q1$ = 给定 $(A,C,L_0)$ 与 $q$，判定是否存在 $R$ 使 $(5a)(5b)$ 成立。
> 目的：把"已解决的部分 / 相邻硬度结果 / 可迁移技术 / 尚未被回答的问题"分层写清，供后续选题。
> 标注：**[全文]** 本项目已读正文；**[摘要]** 只读摘要/题录；**[检索命中]** 本轮或前轮检索命中、未读全文。
> 本文件只记文献事实与由此产生的**待验想法**；待验一律标 **[待验]**，不作结论。

---

## 0. 一页结论

1. **刻画已解决**：Darouach 2000、Fernando–Trinh–Jennings 2010、Fernando 2026 两篇给出存在性、阶谱、逐阶充要、构造。
2. **算法已被做过，但不是最坏情况复杂度**：FTJ 2010 的数值实现是 $O(n^4)$ 迭代 SVD + 组合搜索（作者自述不可扩展）；
   Yuan et al. PNAS 2022 的结构泛型算法 $O(n^{2.5})$ 靠"每个目标节点有自环"绕过谱条件；Varga 的 dynamic cover 只给界。
3. **最坏情况复杂度是空白**：本轮及 2026-11-28 的检索都没有命中最小阶功能观测器的 NP-hard / $\exists\mathbb R$-hard 结果。
4. **相邻硬度很多，但不能直接搬**：SOF、固定阶输出反馈、BMI、同时镇定、分散控制、传感器放置、ARM、拟阵表示都有硬度；
   它们与 $q1$ 的差别在**变量入口**（$K$ / $C$ 的行 vs $R$）与**谓词**（Hurwitz / 矩阵不等式 vs 对所有 $\lambda$ 常秩）。
5. **$q1$ 的形状**是"$\exists R$ + 开代数条件（极大子式无公根）"，与 SOF 最接近；
   最可迁移的技术是 Liu 2026 的"残差进系数"块，但受 $H=LN,H_A=LAN$ 同源耦合阻挡。
6. **本项目投入最多的是乘法门**：已有 sound 的**数据分离型**门（520/528/530）与电路组合（521/531/532）；
   右铅笔的 R-型门（598/601/602/613）经 820 复核**门侧 $(5a)$ 不成立**，均无效；
   自由行 gadget 另有"自由可满足"（627/628）与秩 1 逃逸（605–611）问题。这条线目前**关闭**，
   关闭理由已从"审计级"升级为"引理 + 精确证书"级（820）。

---

## 1. 问题与形状

$$\mathrm{DEC}(q):\quad \exists R\in\mathbb C^{(q-r)\times n}\ \text{s.t.}\ (5a)\ \text{且}\ (5b)\ \forall\lambda\in\mathbb C .$$

- $\mathcal L=[L_0;R]$，**行满秩**、恰好 $q$ 行（[docs/00 §0.1](../../docs/00_problem.md)）。
- $(5a)$ 是闭秩等式；$(5b)\iff$ 全部极大子式的 $\gcd$ 为常数（[docs/02 B.1](../../docs/02_theorems_proven.md)）。
- 因此可行集是**局部闭**构造集，$\mathrm{DEC}(q)\in\exists\mathbb R$（Paper I, Theorem 5）。
- 形状：**$\exists$ 参数（$R$） + 一个开代数条件（unit ideal / 无公根）**。

> **模型警示**：不要把"$\le q$"与"$=q$"混用。行槽模型（允许零行）下补零行使 $\mathrm{DEC}$ 平凡单调、可二分；
> 本定义（行满秩）下单调性未证（[docs/00 模型口径](../../docs/00_problem.md)）。
> 参考文献里凡写"minimum order"的，必须核对其模型。

---

## 2. 三层现状

### 2.1 理论刻画（已解决，不再重证）

| 结果 | 文献 | 备注 |
|---|---|---|
| 最小阶的充要条件（Condition 1/2 = $(5a)/(5b)$）| Fernando–Trinh–Jennings, IEEE TAC 55(5):1268–1273, 2010 **[全文]** | 问题来源 |
| 阶谱、逐阶充要、最小阶 = 最小谱可行阶、构造 | Fernando, arXiv:2609.33615 / 2609.37992 (2026) **[全文]** | 本项目已对接；无复杂度声明 |
| 单功能最小阶的判据 + 迭代构造 | Rotella–Zambettakis, Automatica 47(1):164–169, 2011 **[摘要]** | 无复杂度分析 |
| 多功能最小阶 Algorithm 1（递归 OI）| Mohajerpoor–Abdi–Nahavandi, Asian J. Control 18(3):842–857, 2016 **[摘要]** | Step 6 候选族是否穷尽未证；无复杂度陈述 |

### 2.2 算法与结构（有，但都不是最坏情况）

| 结果 | 文献 | 覆盖 |
|---|---|---|
| $O(n^4)$ 迭代 SVD + 组合搜索 | Fernando–Jennings–Trinh, APCCAS 2010 **[转述]** | 数值实现；作者自述不可扩展 |
| 结构泛型 $O(n^{2.5})$ 最大匹配 | Yuan et al., PNAS 119(1):e2113750119, 2022 **[全文]** | 需"每个目标节点有自环"；(4)⇒(5) 概率 1 |
| 最小 dynamic cover 的阶梯形算法 | Varga, CDC 2003 / MTNS 2004 **[全文]** | 归约到 cover；只给界 |
| dynamic cover 的上下界 | Kimura, IEEE TAC 22(5):846–855, 1977 **[摘要]** | 指定极点集下的界 |

**文献自己指认的难点**：Yuan 2022 正文说 FTJ 2010 的数值实现需"combinatorial search"来满足 $(5b)$；
这与"代数条件容易、谱条件难"的判断一致。

### 2.3 最坏情况复杂度（空白）

- 未命中最小阶功能观测器的 NP-hard / $\exists\mathbb R$-hard / W[1]-hard 结果（2026-11-28、2026-11-29 两轮）。
- 已知上界：固定 $q$ 的 XP、固定 $\ell=\operatorname{rank}(AN)$ 的 FPT、$\mathrm{DEC}(q)\in\exists\mathbb R$（Paper I）。
- 已知下界：$q_0=\sum_j\eta_j$（代数），谱下界 $\operatorname{rank}[U_0;V_0]\le\omega\le s_0+t-1$（Paper II）。

---

## 3. 复杂度类地图

- $\mathrm{NP}\subseteq\exists\mathbb R\subseteq\mathrm{PSPACE}$；$\mathrm{ETR}$ 是 $\exists\mathbb R$-完全的标准问题。
- **$\exists\mathbb R$-hard 自动 NP-hard**；反过来不成立。因此"更强"的目标是 $\exists\mathbb R$-完全，而不是把两者并列。
- 本项目：输入在 $\mathbb Q$、存在性在 $\mathbb C$（[docs/00 §0.1.1](../../docs/00_problem.md)）。复化要把实部/虚部拆开，
  归约时必须显式处理；不能把"实 ETR"的结论直接写成"复 q1"的结论。

---

## 4. 相邻硬度结果（按形状）

### 4.1 $\exists$ 增益 + 谱条件（最接近）

| 问题 | 结果 | 技术 | 与 $q1$ 的差别 |
|---|---|---|---|
| SOF 稳定化 | NP-hard（Betweenness）| Routh 行列式、锚点、频率分离 | 谓词是 Hurwitz，不是无公根 |
| SOF 稳定化（无约束）| NP-hard（Subset Sum）| 带通变换 + Rouché + 增益有界 | 弱于 $\exists\mathbb R$ |
| SOF 稳定化（有理数据）| $\exists\mathbb R$-complete；固定有效增益维数 $\kappa$ 多项式 | 残差进特征多项式系数（$2\times2$ 块）、平方增广、分离界 | $K$ 自由；$q1$ 的 $(H,H_A)$ 同源耦合 |
| 输出反馈稳定化 | NP-hard（3-SAT）| 连续/离散两版 | 同上 |

### 4.2 固定阶 / 双线性

| 问题 | 结果 | 技术 |
|---|---|---|
| 固定阶输出反馈的矩阵不等式 | NP-hard（Fu–Luo 1997）| $XY=I$ 的非凸耦合 |
| BMI 可解性、同时镇定（SOF）| NP-hard（Toker–Özbay 1995）| 双线性矩阵约束 |
| 分散 / 最优分散控制 | NP-hard；可行集分量数无多项式上界 | 分散结构约束 |

### 4.3 组合选择

| 问题 | 结果 | 技术 |
|---|---|---|
| 最少传感器使功能可观测 | NP-hard（set cover）| 图覆盖 |
| 结构可观测指数 $\le k$ 的放置 | NP-complete | 组合 |

### 4.4 秩约束 / 代数

| 问题 | 结果 | 技术 |
|---|---|---|
| ARM(3) | $\exists\mathbb R$-complete | 违反乘法 ⇒ $4\times4$ 满秩；gauge block；composition lemma |
| 矩阵拟阵可表示性 | $\exists\mathbb R$-complete（秩 3）| 秩约束编码 |
| 常秩仿射子空间 | **结构定理**（非复杂度）| 分类、维数界 |
| 矩阵 pencil 完成 | 结构理论（Kronecker 不变量）| 组合不变量；未查到硬度 |

---

## 5. 可迁移技术对照

| 技术 | 出处 | 可迁移性 | 障碍 |
|---|---|---|---|
| 残差进系数（$s^{2q}+b-a^2$）| Liu 2026 | **高**：$q=t$ 时 $(5b)\iff\det[U\mid P]\in\mathbb C^\times$ **[待验]** | 同源耦合，$H,H_A$ 不能自由赋值 |
| rank-forcing + gauge | Majumdar 2026 | 中：可编码"违反 ⇒ 满秩" | $q1$ 要求**对所有 $\lambda$**，不是单点秩 |
| 离散编码（Betweenness / Subset Sum）| Löfberg、Barkai–Shames | 中：可做 NP-hard | 需要"钉根"结构，目前没有 |
| 区间矩阵族 | Blondel–Tsitsiklis 1997 | 低：结构型 | 变量入口不同 |
| $XY=I$ 耦合 | Fu–Luo 1997 | 低–中 | 需要乘法关系；$q1$ 的变量是行 |
| Set Cover | Zhang 2025、Dey 2021 | 低：只给 NP-hard | 变量是 $C$ 的行，不是 $R$ |
| 块对角合取 / wiring | 本项目 521/531/532 | **已实现**（数据分离型）| 变量进 $R$ 后失效（627/628）|

---

## 6. 与本项目已有工作的接口（乘法门）

> 详细编号见 [multiplication_gate/STATUS](../../workspace/q1_true/multiplication_gate/STATUS.md) 与 attempts。

### 6.1 有什么

- **sound 的数据分离型门**：520（$n=5,q=3$，坏超平面 $x=-1/2$）、528（无坏集压缩门）、530（$p=2,n=7,q=3$ 的落地；Lean 核验核心）。
- **电路组合**：521（块对角合取）、531（两个 530 的合取）、532（链、平方）。
- **右铅笔门（已判定无效）**：598（乘积）、601（线性）、602（混合合取）、613（不可约）。
  [820](../../workspace/q1_true/multiplication_gate/attempts/820_5a_gap_right_pencil.md) 证明 $H_A=HZ'$ 不蕴含 $(5a)$：
  正确形式是 $HZ'(\ker H)=0$，而 598/601/613 的门侧都不满足（证书 `verify_5a_right_pencil.py`）。

### 6.2 卡在哪

1. **未知量入口**（522/533/534）：$q1$ 的唯一量词是 $\exists R$；520/528/530 的门条件在**固定数据**上，
   是"实例检查器"而不是"变量编码器"。一个自由行只能编码线性条件（534），$z=xy$ 需 $m\ge2$。
2. **齐次性障碍**（537/538）：$H_{A,0}=0$ 时子式关于 $R$ 齐次，编码不了非齐次的 $z-xy$；需 $H_{A,0}\ne0$。
3. **自由可满足**（627/628）：自由行 gadget 中求解者可以选 $H$ 去满足门条件，故不能承载 hardness。
4. **秩 1 逃逸**（605–611）：块对角 $Z'$（$\ge2$ 块）必有第一坐标为 0 的左特征向量，秩 1 解绕过门；
   要阻断需不可约 $Z'$，但这与块对角门不相容（611）。
5. **不可约 $Z'$ 的多门失败**（614–616）：六阶循环 + 块对角 $H$、跨块耦合 $H$ 都无门；
   组合路线在 616 停止，617 汇总为"倾向多项式"的结构证据（M2）。

### 6.3 诊断（含 820 的更正）

**乘法门不是"没造出来"，而是造出来后发现它只能以四类形式存在**：

- **无效门**（820）：$H_A=HZ'$ 不蕴含 $(5a)$；598/601/602/613 的门侧 $(5a)$ 不成立，
  "可行 $\iff$ 门"只对 $(5b)$ 成立；
- 数据分离型（能落地、sound，但变量不在 $R$ 里，不能编码输入）；
- 自由可满足型（变量在 $R$ 里，但求解者可满足门条件，不构成归约；目前无有效例子）；
- 逃逸型（秩 1 解绕过门）。

共同根源是：**$q1$ 只有 $\exists R$ 一个量词，门的"强制"必须对所有 $R$ 成立；
而 $(5b)$ 是开条件，低秩/自由行总能让它成立。** 另加一条：$(5a)$ 必须先验，不能由 $H_A=HZ'$ 自动推出。

---

## 7. 开放问题（建议按此排序）

1. **受限单参数 pencil 的常秩判定**：$P(x,\lambda)=P_0(x)+\lambda P_1(x)$，$P_0,P_1$ 有固定线性耦合；
   问 $\exists x\forall\lambda\ \operatorname{rank}P(x,\lambda)=r$。哪些耦合仍 $\exists\mathbb R$-hard？
2. **乘法门在受限 pencil 中是否可能**：若可能，三阶段归约有地基；若不可能，给出 no-go 定理（本身可能是结果）。
3. **pencil-minor 映射的像是否通用**：任意多项式系统能否编码成"极大子式无公根"？
   812 只给单个二阶子式的秩 $\le4$；合取 + $\exists\lambda$ 的整体像未刻画。
4. **$q=t$ 的系数判据**：$(5b)\iff\det[U\mid P]\in\mathbb C^\times$ 是否成立？若成立，问题化为参数化单位理想判定。
5. **模型与单调性**：行满秩模型下 $\mathrm{DEC}(q)\Rightarrow\mathrm{DEC}(q+1)$ 是否成立？（决定 OPT 能否二分）

---

## 8. 推荐路线（三阶段）

1. **阶段一**：受限 pencil 的表达能力（不要求 realization）。目标：给出一个明确的判定问题 + ETR 归约或 no-go。
2. **阶段二**：pencil → 观测器 realization（$A,C,L_0$ 显式构造；$(5a)$ 不引入额外约束；无低秩伪解）。
3. **阶段三**：变量编码进 $R$（每个可行 $R$ 对应合法赋值；每个合法赋值可构造 $R$；处理秩亏边界）。

**判死条件**：若阶段一证明"受限 pencil 的乘法门不可能"，则整个 $\exists\mathbb R$-hard 路线应停止，
转而把 no-go 写成结构定理，并回到多项式方向（$q=t$ 系数判据 + 单位理想）。

---

## 9. 参考（精确题录）

1. V. Blondel, J. N. Tsitsiklis, *NP-Hardness of Some Linear Control Design Problems*, SIAM J. Control Optim. 35(6):2118–2127, 1997. DOI 10.1137/S0363012994272630.
2. M. Fu, Z.-Q. Luo, *Computational complexity of a problem arising in fixed order output feedback design*, Systems & Control Letters 30(5):209–215, 1997. DOI 10.1016/S0167-6911(97)00014-5.
3. O. Toker, H. Özbay, *On the NP-hardness of solving bilinear matrix inequalities and simultaneous stabilization with static output feedback*, ACC 1995.
4. J. Löfberg, *Static output-feedback stabilization is NP-hard*, arXiv:2609.16886, 2026.
5. Z. Liu, *Computational complexity of static output feedback stabilization*, arXiv:2610.00390, 2026.
6. A. Majumdar, *Affine Rank Minimization is ER Complete*, arXiv:2602.14037, 2026.
7. Y. Zhang, T. Fernando, M. Darouach, *Functional Observability, Structural Functional Observability and Optimal Sensor Placement*, IEEE TAC 70(3):1592–1607, 2025. DOI 10.1109/TAC.2024.3462558.
8. P. Dey, N. Balachandran, D. Chatterjee, *Complexity of constrained sensor placement problems for optimal observability*, Automatica, 2021. arXiv:1711.08264.
9. T. Fernando, H. Trinh, L. Jennings, *Functional observability and the design of minimum order linear functional observers*, IEEE TAC 55(5):1268–1273, 2010.
10. T. Fernando, *A Minimum-Order Functional Observer Beyond the Darouach and Luenberger Constructions*, arXiv:2609.33615, 2026.
11. T. Fernando, *Complete Characterization of Minimum-Order Functional Observers from Darouach to Luenberger*, arXiv:2609.37992, 2026.
12. Yuan et al., *Functional observability and optimal sensor placement*, PNAS 119(1):e2113750119, 2022 (arXiv:2201.07256).
13. Varga, *Reliable algorithms for computing minimal dynamic covers for descriptor systems*, MTNS 2004.
14. Kimura, *On the design of observers with specified poles*, IEEE TAC 22(5):846–855, 1977.
15. Rotella, Zambettakis, *A note on functional observability*, Automatica 47(1):164–169, 2011.
16. Mohajerpoor, Abdi, Nahavandi, *Minimum-order functional observers for linear systems*, Asian J. Control 18(3):842–857, 2016.

**本地全文/笔记**：见 [INDEX.md](../INDEX.md) 与 [REFERENCES.md](../REFERENCES.md)；
专题笔记：[LIT_REVIEW_2026-11-28_min_order_complexity.md](LIT_REVIEW_2026-11-28_min_order_complexity.md)、
[SURVEY_2026-11-29_COMPLEXITY_TRANSFER.md](SURVEY_2026-11-29_COMPLEXITY_TRANSFER.md)。
