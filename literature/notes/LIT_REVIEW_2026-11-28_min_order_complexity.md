# 文献综述：最小阶功能观测器与"控制中的复杂度"（2026-11-28）

> 目的：系统性查一遍"最小阶功能观测器"与"控制问题的复杂度"，判断有没有撞车、有没有现成的多项式算法。
> 方法：arXiv API + Semantic Scholar/Unpaywall/HAL 元数据 + 出版社摘要；能拿到的 PDF 一律下载并抽取正文。
> 标注：**[全文]** = 已读正文；**[摘要]** = 只读了摘要/题录；**[转述]** = 从他人论文中转引。
> 本文件只记文献事实，不含本项目结论。

---

## 0. 五条结论（先看这个）

1. **理论刻画早已解决**：最小阶功能观测器的存在性与最小性，Darouach 2000 / Fernando–Trinh–Jennings 2010（[全文]）已给出；
   PNAS 2022 的 Yuan 等人 **[全文]** 直接写："The theoretical problem of finding a minimum-order $F_0$ that satisfies conditions (4)–(5) was solved in the past decade [31]"，[31] 即 FTJ 2010。
2. **谱条件是文献自己指认的难点**：Yuan 等人 **[全文]** 说 2010 的数值实现 [42] "is not scalable … because it iteratively uses SVD to construct $F_0$ that satisfies condition (4) and is followed by a **combinatorial search** to augment the number of rows of $F_0$ in order to satisfy condition (5)"。这与本项目"代数条件容易、谱条件难"的判断一致，而且是文献直述，不需要我们自证。
3. **文献绕过它的办法是结构泛型**：Yuan 等人 **[全文]** 证明"若每个目标节点有自环，则 (4) ⇒ (5) 以概率 1 成立"，于是只需判 (4)，把二部图最大匹配做到 $O(n^{2.5})$（对比 [42] 的 $O(n^4)$）。**这是"一般情形/最坏情形"仍开放的直接证据**。
4. **几何学派给的是界，不是精确最小阶**：Kimura 1977 **[摘要]** 用 dynamic cover 评估最小阶，摘要明说得到的是"**lower and upper bounds** … for function observers possessing an arbitrarily prescribed set of poles"；Varga 2003/2004 **[全文]** 把"minimum order functional observer 设计"归约为最小 dynamic cover（$AV\subseteq V+\mathcal B_1$，$\mathcal B_2\subseteq V+\mathcal B_1$），用正交阶梯形，称"低计算复杂度"。
5. **相邻问题有硬度，本问题没有**：传感器选择 NP-hard（Dey 2021、Zhang–Fernando–Darouach 2025 **[全文]**，本地 `2307.08923`）；最小阶本身仍无 hardness 结果。

> 一句话：**"最小阶"的结构部分与理论刻画都被做过；唯一没有被文献解决的是"谱条件 (5) 在一般矩阵上的最坏情况判定复杂度"。**

---

## 1. 证据表 A：多项式/可算结果

| 结果 | 文献 | 覆盖什么 | 不覆盖什么 | 核验 |
|---|---|---|---|---|
| 最小阶的充要条件（(4)(5) 型）| Fernando–Trinh–Jennings, IEEE TAC 55(5):1268, 2010 | 存在性与最小性 | 复杂度 | **[全文]**（本地 txt） |
| 最小阶的数值实现：迭代 SVD + 组合搜索，$O(n^4)$ | Fernando–Jennings–Trinh, APCCAS 2010 | 具体构造 | 可扩展性（作者自述）| **[转述]**（Yuan 2022 正文） |
| 单功能最小阶：Theorem 1 给"最小 $q$"的判据 + 直接迭代构造（不用 Sylvester/标准形）；含固定极点版 | Rotella–Zambettakis, Automatica 47(1):164–169, 2011 | **单功能**的最小阶 | 多功能；复杂度 | **[全文]**（新到，2026-11-28） |
| 多功能最小阶：Algorithm 1（递归 OI）。Step 4/5 为满足 Condition I 追加最少行（$\Pi_i$ 加 $a_i$ 不加 $b_i$，$\Lambda_i$ 两者都加）；Step 6 为满足 Condition II 追加行，且**只从 $\operatorname{row}(CA)$ 中取**（并要求 $qA\in\operatorname{range}(H_{\beta 2})$） | Mohajerpoor–Abdi–Nahavandi, Asian J. Control 18(3):842–857, 2016（online 2015-07） | 多功能最小阶（作者声称）| **Step 6 的候选族是否穷尽未证**；**全文无任何计算复杂度陈述**（grep "computational" 零命中）| **[全文]**（新到，2026-11-28） |
| 最小阶的结构/图论算法：最大匹配，$O(n^{2.5})$ | Yuan et al., PNAS 119(1):e2113750119, 2022 | 结构功能可观测 + 自环假设下 | 一般矩阵（非结构）情形 | **[全文]**（arXiv 2201.07256） |
| 最小 dynamic cover 的数值算法（含 descriptor 系统）| Varga, CDC 2003 / MTNS 2004 | cover 维数与反馈/前馈矩阵 | 指定极点下的精确最小阶（只有界）| **[全文]**（DLR elib） |
| dynamic cover 理论：最小阶的上下界 | Kimura, IEEE TAC 22(5):846–855, 1977 | 几何刻画 | 精确值 | **[摘要]**（scilit/zbMATH） |
| 强功能可观测 + 未知输入下的构造 | Darouach, arXiv:2611.27296, 2026-11 | 未知输入、频域秩判据、约束 Sylvester 方程 | 最小阶与复杂度 | **[全文]**（新下载） |

## 2. 证据表 B：硬度结果

| 问题 | 文献 | 结论 | 与 q1 的差别 | 核验 |
|---|---|---|---|---|
| 最少传感器使功能可观测 / SFO | Zhang–Fernando–Darouach, IEEE TAC 2025（arXiv 2307.08923）| NP-hard（set cover 归约）| 变量是 $C$ 的行，不是 $\mathcal L$ | **[全文]**（本地）|
| 约束传感器放置使结构可观测指数 $\le k$ | Dey–Balachandran–Chatterjee, Automatica 2021 | NP-complete | 同上 | **[摘要]**（本地笔记）|
| 静态输出反馈（谱谓词）| Löfberg 2026；Barkai–Shames 2026 | NP-hard | 谓词是谱横坐标 | **[全文]**（本地）|
| 静态输出反馈（实可行性）| Liu 2026 | $\exists\mathbb R$-complete | 同上 | **[全文]**（本地）|
| 仿射秩最小化 | Majumdar 2026 | $\exists\mathbb R$-complete（$k=3$ 已完）| 目标是低秩闭条件，不是 gcd=1 开条件 | **[全文]**（本地）|
| **最小阶功能观测器** | — | **无结果** | — | 本轮检索未命中 |

## 3. 证据表 C：相邻但不同的问题（防止误引）

| 问题 | 与 q1 的差别 |
|---|---|
| 传感器选择（选 $C$ 的行）| $C$ 是变量；q1 中 $C$ 固定，$\mathcal L$ 是变量 |
| 结构功能可观测（图论）| 只对"几乎所有"同结构矩阵成立；q1 是给定数值矩阵 |
| dynamic cover（几何）| 给最小阶的界；q1 要精确的 $q_{\min}$ 判定 |
| Darouach/未知输入观测器 | 换了条件（未知输入解耦），阶数通常取 $n-p$ 或给定 |
| 静态输出反馈 | 谱谓词是稳定性，不是"对所有复 $\lambda$ 常秩" |

---

## 4. 本轮新下载（可复现）

| 文件 | 来源 | 页/字符 | 用途 |
|---|---|---|---|
| `pdf/observer/Yuan_2022_PNAS_functional_observability.pdf` + `txt/yuan2022_functional_observability.txt` | arXiv:2201.07256 | 27 页 / 124k | **最直接的竞争算法**（结构泛型 $O(n^{2.5})$）|
| `pdf/observer/Varga_2003_min_dynamic_covers.pdf` + `txt/varga2003_dynamic_covers.txt` | DLR elib 12000 | 6 页 / 25k | cover 的快速算法 + "functional observer" 归约的原始表述 |
| `pdf/observer/Varga_2004_min_dynamic_covers_descriptor.pdf` + `txt/varga2004_dynamic_covers_descriptor.txt` | DLR elib 12061 | / 27k | descriptor 版本（本地原有一份误命名的同一篇，见 INDEX 勘误）|
| `pdf/observer/Darouach_2026_strong_fo_unknown_input.pdf` + `txt/darouach2026_strong_fo.txt` | arXiv:2611.27296 | 16 页 | 2026-11 最新，未知输入方向；无最小阶/复杂度主张 |
| `txt/varga2003_dynamic_covers.txt` 等 | 上述 PDF 的 pypdf 抽取 | — | 检索用 |
| `pdf/observer/Rotella_2011_min_single_functional.pdf` + `txt/rotella2011_single_functional.txt` | Automatica 47(1):164–169（ScienceDirect 正本）| 6 页 / 22k | **单功能**最小阶的构造（用户补入；已按命名约定移入 `observer/`）|
| `pdf/observer/Mohajerpoor_2016_min_multifunctional_observers.pdf` + `txt/mohajerpoor2015_oi.txt` | Asian J. Control 18(3):842–857 | 16 页 / 60k | **多功能**最小阶的 Algorithm 1（用户补入；同上）|
| `pdf/observer/Mohajerpoor_2016_citation_report.pdf` + `txt/exaly_citation_report.txt` | Mohajerpoor 2015 的引文报告（Exaly 生成）| 3 页 | 35 篇引用文献清单：**全是时滞/模糊等应用**，唯一相关的是 IEEE TAC 2020 的未知输入功能观测器；**无复杂度跟进** |

**拿不到**：Rotella–Zambettakis 2011（HAL 反爬、OATAO 502）、Mohajerpoor 2015/2016（Wiley closed，Unpaywall 无 OA）。
按 13 号文件的获取预算处理：只登记"待核"，不写其复杂度或最小性断言。

---

## 5. 初步影响（读完 2010/2011/2015 时的三条）

1. **Paper II 的 related work 必须改写**：现在的故事是"2026 两篇给了刻画、我们给复杂度"；
   实际应写成三层——(i) 理论刻画（Darouach 2000 / FTJ 2010）；(ii) 数值/结构算法（[42] $O(n^4)$ 组合搜索；Yuan 2022 结构泛型 $O(n^{2.5})$；Varga 的 cover 算法）；
   (iii) **最坏情况复杂度（本文）**。否则会被审稿人指出"忽略了 PNAS 2022 的最小阶算法"。
2. **q1 的"难点在哪"可以引用文献直述**：谱条件需要组合搜索（[42]），结构泛型下才消失（Yuan 2022 Cor. 1）。
   这比我们自己论证"代数容易、谱难"有力得多。
3. **出现一个新问题（可能可发表）**：**结构泛型假设"每个目标节点有自环"何时可以去掉？**
   即：$(4)\Rightarrow(5)$ 的充要条件是什么？本项目的 2-gap 实例（$q_0=3,q_{\min}=4$）正是它失败的例子。
   若能把"自环"换成"关于 $(A,C,L_0)$ 的显式代数条件"，就是一个干净的定理，且直接连到 $q_{\min}>q_0$ 的机理。

---

## 6. 与 ChatGPT 讨论后的定稿（取代 §5 的措辞）

ChatGPT 的判断与本轮读到的文献一致，归纳成四条：

1. **削弱"构造"层面的新颖性，不削弱 DEC 的复杂度结果。**
   2011（单功能、定理 + 直接迭代）与 2016（多功能、递归 OI）都已给出构造，因此**不能**再写
   "已有工作只有判定条件、没有构造算法"。Paper II 的定位句应改为：
   > 本文研究一般有理矩阵输入下最小阶判定的**最坏情况计算复杂度**（固定阶 XP、固定 $\ell$ 的 FPT、$r=0$ 多项式），
   > 并给出 $q_{\min}=r_0+t_{\min}$ 的结构刻画与构造分析；这不同于已有的单功能迭代设计、结构泛型匹配算法与 dynamic-cover 上下界。
2. **q1 的目标不变，但边界要写死**：$\mathrm{DEC}(q)$ 在**一般给定矩阵、最坏情况**下的复杂度。
   Rotella 无复杂度界；Mohajerpoor 无复杂度分析；Yuan 的 $O(n^{2.5})$ 是结构泛型；cover 的多项式可算不等于带谱约束的精确最小阶可多项式判定。
3. **最该先做的是审查 Mohajerpoor Step 6 的候选族，而不是先跑算法**：
   把候选集形式化 → 证明"任一全局最优解可等价落入该族"或给反例 → 再用 $q_{\min}>q_0$ 的实例做实验。
4. **不要把 FIND 的算术模型包装成多项式时间**（这条我们本来就守，但要在 related work 里显式写）。

**我补一条 ChatGPT 没说的**：如果 Step 6 的候选族**不**穷尽，那么 2011/2016 的"最小"只是**受限族内的最小**，
而我们按 (5a)(5b) 定义的 $q_{\min}$ 可以**严格更小**——Paper II 把文献值 $5$ 改正为 $4$ 可能正是这个现象的一个实例。
若能在一般构造上证实这一点，它本身就是一条可发表的结论（"已发表的最小阶算法的极小性只在其构造族内成立"），
且直接解释我们与文献的数值差异。**这条要作为 A5 的一部分去查，不要先当成结论。**

**一条要在投稿前核对的风险**：Paper II 现在写"文献没有从谱条件出发的下界"。
Kimura 1977 给的是"指定极点下最小阶的上下界"，字面上也可能被审稿人视为"谱侧下界"。
投稿前必须逐字核对 Kimura 的陈述与假设，必要时把这句话改成"文献的下界针对指定极点集的观测器，而本文的下界只用到 $\lambda=0$ 与结构界，二者不同"。

---

## 7. 待办

1. **（新，可立即做）把 Mohajerpoor Algorithm 1 跑在我们的 2-gap 实例上**（Paper II 公开例子 $q_0=3,q_{\min}=4$；733、764），
   输出 $L$ 过 `check_candidate`+gcd。判据：若它返回 $q>q_{\min}$ 或 $L$ 违反 $(5b)$，则"Step 6 的候选族不穷尽"被坐实；
   若恒等于 $q_{\min}$，则它是真正的实现级算法，Paper II 必须把它列为 prior art 并说明差别。
2. 读 Kimura 1977 全文（需馆际互借）：确认"上下界"的确切陈述与假设；
3. 读 Yuan 2022 的 Methods（Algorithm 2 + SI Section IV）：把它的"组合搜索"与我们的 $t=\dim(W/W_0)$ 对齐；
4. 核 [42]（Fernando–Jennings–Trinh, APCCAS 2010）的 $O(n^4)$ 与"组合搜索"的具体形式；
5. 把第 5 节第 3 条写成 attempt（`workspace/q1_false/decision_algorithms/`），先找文献里的"$(4)\Rightarrow(5)$ 充分条件"清单。

---

## 状态

- 综述：**[整理]**；
- 下载 4 篇（3 篇新），其中 2 篇 **[全文]** 支撑本文件的结论 1–3；
- 2011/2015 两篇仍 **仅摘要**（见 §4）。
