# 13 最小阶的"构造缺口"：DEC / OPT / FIND 的定位与三个问题（2026-11-28）

> 起因：上一轮把"最小阶的存在性刻画、判定算法、真正的矩阵构造"混在一起评价，对文献和 Paper II 都不公平。
> 本文按 **Decision / Search(Construction) / Optimization** 三层重新定位，并把"接下来做什么"收敛成三个可判死的问题。
> 状态：**[整理]** + **[文献定位]**（含一条对 12 号文件的修正）。

---

## 0. 一句话

Paper II 不是"没有构造"，而是**构造只在算术模型下成立、位复杂度开放、且依赖一个返回代数点的实代数采样器**；
2026 年那两篇文献才是"有存在性刻画、没有一般 witness extraction"。
真正缺的一步是：**判定器 → 见证生成器**，以及它的输出位长。

---

## 1. 三层区分（这是本文的骨架）

| 层 | 要求 | 谁给了 |
|---|---|---|
| **DEC** | 判断 $\exists L:\Phi(A,C,L_0,L,q)$ | Paper I（XP / FPT / $r=0$ / $\exists\mathbb R$）；本文仓库的固定 $H$、固定 $U$ 判据 |
| **SEARCH** | 存在时**输出**一个具体的 $L$ | Fernando–Trinh–Jennings 2010（子集枚举）；Rotella 2011（单功能，直接迭代）；Mohajerpoor 2015（递归 OI，全文已核）；Paper II 的 FIND（算术模型） |
| **OPT** | 证明输出的 $L$ 达到**全局最小**阶 | Paper II（$q_{\min}=r_0+t_{\min}$ + 二分）；2010 的 Theorem 4；2015 声称对其设计条件最小 |

一个"只给 chart 覆盖 + 存在性判据"的结果，不能算 SEARCH；一个"给了参数化但没说明怎么取点"的结果，也不能算 SEARCH。

---

## 2. 文献定位（修正版）

### 2.0 核验状态（先看这张表，再看结论）

| 工作 | 我手上有什么 | 读到什么程度 | 能写进论文的话 |
|---|---|---|---|
| **Fernando–Trinh–Jennings 2010** | 全文 PDF + 提取文本（`literature/pdf/observer/`、`literature/txt/fernando2010.txt`） | 已读 §V 的 Lemma 1–7、Theorem 3/4、Remark 2、式 (11)–(28) | 可写"Theorem 4 给出最小 $L$ 的形状；Remark 2 的候选数是二项式系数" |
| **Rotella–Zambettakis 2011** | **全文**（ScienceDirect 正本，用户 2026-11-28 补入；`literature/txt/rotella2011_single_functional.txt`） | 已读摘要 + Theorem 1（最小 $q$ 的判据）+ 第 3 节设计过程 | 可写"单功能、直接迭代、不用 Sylvester/标准形；Theorem 1 给最小 $q$；无复杂度分析" |
| **Mohajerpoor–Abdi–Nahavandi 2015/2016** | **全文**（Wiley 正本，用户 2026-11-28 补入；`literature/txt/mohajerpoor2015_oi.txt`） | 已读摘要 + Algorithm 1 + Remark 3/4 + §III 首段 | 可写"Algorithm 1 递归追加最少行；**Step 6 只从 $\operatorname{row}(CA)$ 取行**；全文无计算复杂度陈述" |
| **Fernando 2026a/2026b** | 全文（`literature/papers/2609.33615`、`2609.37992`） | 已读相关章节 + 本地对照笔记 | 可写 |
| **Paper I / II** | 全文（artifact 仓库 `.tex`） | 已读 | 可写 |

> **教训（本轮）**：上一版把"摘要级推断"写成了定位表里的结论。以后凡进表的文献，先在这一栏标"全文 / 摘要级"，摘要级的不进"定位"只进"待核"。
>
> **附注**：2010 的提取文本字体编码被打乱（$\mu,\nu,W_\Gamma$ 等显示成 `/22/114` 一类串），正文语句可读，符号是按上下文重建的；引用它的具体公式前应回原 PDF 核对。

### 2.1 定位表（带核验标记）

| 工作 | 真出矩阵？ | 多功能？ | 最小性 | 复杂度 |
|---|---|---|---|---|
| **Fernando–Trinh–Jennings 2010**（IEEE TAC 55(5)）**全文已核** | 是 | 是 | **是**（Theorem 3/4 给出最小 $L$ 的形状） | **有限子集枚举**：Theorem 4 要在 $W_\Gamma$ 的行中选 $\beta_1$ 行、在 $W_{\Gamma_{\mu_2+}}$ 的行中选 $\beta_2(i)$ 行；Remark 2 明说候选数是二项式系数 $\binom{\nu(W_\Gamma)}{\beta_1}$、$\binom{\nu\Gamma_\mu}{k}$ ⟹ 最坏指数。**没有位复杂度界** |
| **Rotella–Zambettakis 2011**（Automatica 47）**全文已核** | 是：Theorem 1 给最小 $q$ 的判据 + 第 3 节直接迭代设计（不用 Sylvester/标准形；含固定极点版） | **否**：单功能 | 是（最小 $q$） | 全文无复杂度分析（可写） |
| **Mohajerpoor–Abdi–Nahavandi 2015/2016**（Asian J. Control 18(3):842–857）**全文已核** | 是：Algorithm 1 递归追加最少行；Step 4/5 满足 Condition I（$\Pi_i$ 加 $a_i$ 不加 $b_i$，$\Lambda_i$ 两者都加），**Step 6 满足 Condition II 且只从 $\operatorname{row}(CA)$ 取行**（要求 $qA\in\operatorname{range}(H_{\beta 2})$） | 是 | 作者声称最小；**但 Step 6 的候选族是否穷尽没有定理** | **全文无任何计算复杂度陈述**（grep "computational" 零命中，可写） |
| **Fernando 2026a/2026b** **全文已核** | **否**（无一般 witness extraction） | 是 | 存在性刻画（阶谱、逐阶充要） | chart 枚举，$\binom{n-p-q}{q-r}$ 个参数/图卡，随 $n$ 增长 |
| **Paper I** **全文已核** | 否（DEC；affirmative 证书含见证，但算法层是判定） | 是 | — | XP($q$)、FPT($\ell$)、$r=0$ 多项式 |
| **Paper II** **全文已核** | **是，但只在算术模型**：FIND 用 BPR 采样点取 $W$，再解线性方程升到 $R$ | 是 | 是（$q_{\min}=r_0+t_{\min}$，二分为最优） | 算术复杂度 $f(\ell)\operatorname{poly}$，**位复杂度开放**；输出是代数数 |

**对 12 号文件的一处修正**：12 号说"下界缺'可行集是薄的'"，这只对 q1 的 DEC 成立；对 **FIND**，缺的是另一件事——**输出位长**（见问题 C）。两者共用同一个"厚/薄"二分，但结论不同。

---

## 3. 三个模块现在各自证了什么

- **DEC**：固定 $H$ 多项式（677/679/687）；固定 $U$ 有充要判据（761）；Paper I 给 XP/FPT/$\exists\mathbb R$。
- **OPT**：可行阶单调且饱和（Paper II, Claim 1 + Prop 1），$q_{\min}=r_0+t_{\min}\le r_0+2\ell$，二分 $O(\log(\ell+2))$ 次 DEC（Paper II, Thm 4 + Cor 5）。
- **FIND**：Paper II, Cor 6 给算术模型；关键缺口是 **"判定器返回 True" → "求解器返回一个代数点"**，以及这个点的位长。

---

## 4. 三个问题（带判死条件）

### 问题 A：功能观测器"构造"的算法复杂度（独立表述，不依赖未读文献）

不要把问题写成对某篇论文的判断（那需要全文）。改写成**本项目自己的**问题：

> 对"给定代数条件 + 给定构造步骤"的功能观测器设计族，是否存在输入规模（维数 $n$、系数位长 $\mathcal L$、目标阶数 $q$）意义下的**确定性多项式时间**构造算法？若不存在，能否给出复杂度下界或参数化分类？

拆成四项，各自独立：

- **A1 条件判定（DEC）**：已由 Paper I 覆盖（XP/FPT/$\exists\mathbb R$），不重复。
- **A2 构造（FIND）**：见问题 B。
- **A3 特定构造的成本（只对已读全文的 2010 做）**：把 Theorem 4 的"在 $W_\Gamma$ 中选 $\beta_1$ 行、在 $W_{\Gamma_{\mu_2+}}$ 中选 $\beta_2(i)$ 行"形式化，写出枚举量的公式，并在 733 / 764 / Paper II 的公开例子上算实际的候选数。**本周可做，且有原文依据。**
- **A4（原为"待全文"，2026-11-28 已解决）**：两篇全文已取得（Rotella 2011、Mohajerpoor 2015），
  结论写进 2.1 与 `literature/notes/LIT_REVIEW_2026-11-28_min_order_complexity.md`。
- **A5（新，可立即做）**：把 Mohajerpoor **Algorithm 1** 跑在"$q_{\min}>q_0$"的实例上（Paper II 公开例子 $q_0=3,q_{\min}=4$；733、764），
  输出 $L$ 过 `check_candidate`+gcd。它是"Step 6 的候选族是否穷尽"的直接检验。

- **判据**：A3 的产出 = 枚举量公式 + 两三个实例上的真实候选数。
- **判死**：若这个数在 $n$ 上确实指数，则"2010 的构造可多项式化"被否掉（只针对 2010），不需要 2015 的全文就能下这一条结论。
- **获取预算（ChatGPT 建议，采纳）**：OATAO/HAL 再试一次 → 给作者发一封邮件 → 馆际互借；仍不可得就停止追索，不让文献获取阻塞复杂度研究。

### 问题 B：Paper II 的 FIND 能否变成确定性算法？

- **第一步（不是写代码，而是先判一个几何问题）**：在 $q=q_{\min}$ 处，合法 $L$ 的集合是否是**有理仿射空间里的非空 Zariski 开集**？
  - 若是 ⟹ 有理点稠密，**存在有理见证**，FIND 的输出位长问题消失，剩下的只是把采样器换成消元；
  - 若不是（可行点被迫落在真代数子集上，如 350 的"可容许 $v$ 是特征向量"）⟹ 见证可能是代数数，进入问题 C。
- **这一步比直接写采样器优先**：它决定 FIND 是"工程问题"还是"理论问题"。
- **判死**：若在 $q_{\min}$ 处可行集是开集且找到有理见证，则 B 归结为消元实现，不再有理论缺口。

### 问题 C：构造的困难是否不可避免（输出位长下界）？

- **猜想（要证或推翻）**：存在实例族，使**每个**最小阶观测器的某个元素生成次数 $\ge d$ 的代数扩张，$d$ 随 $n$ 增长 ⟹ FIND 的输出位长指数 ⟹ 没有多项式时间的 FIND，而 DEC 仍可在 P。
- **必过的第一关（ChatGPT 的建议，采纳）**：先证/否"$q_{\min}$ 处可行集是有理仿射空间的开子集"。若是，猜想基本被排除（有理点稠密）。
- **gadget 的最难一步**：不是把高次不可约多项式塞进 $A$（$A$ 有高次特征值不代表观测器增益必须含它），而是证明**所有最小阶实现都绕不开这个根**（不能靠改 $L$、改 $U$ 绕开）。
- **检索词**：`algebraic degree of pole placement`、`minimal realization algebraic degree observer gain`、`algebraic degree lower bounds in control system design`。

---

## 5. 与 12 号方案的关系

同一个二分，两个后果：

| | 厚（开稠密） | 薄（真代数子集） |
|---|---|---|
| **DEC** | 随机化 / PIT 路线可行（12 号的 A1/A2） | 需要消元；也是 gadget 的入口 |
| **FIND** | 有理见证存在，输出小 | 见证可能高次，输出位长下界 |

所以 12 号的 A1（次数分层）**同时**是 B 的第一步工具：分层之后，"$q_{\min}$ 处可行集是否开"就变成一个可以逐层检查的问题。

---

## 6. 本周清单

1. **A3（有原文依据，先做）**：把 2010 Theorem 4 的候选数写成公式 $\binom{\nu(W_\Gamma)}{\beta_1}\prod_i\binom{\nu(W_{\Gamma_{\mu_2+}})}{\beta_2(i)}$，在 733 / 764 / 公开例子上算真实值；
2. **A5（有全文依据，先做）**：把 Mohajerpoor Algorithm 1 的 Step 4/5/6 写成几十行 Python（只需 $\Pi_i,\Lambda_i,\Xi_1$ 三个子空间），
   在 2-gap 实例上跑并过 `check_candidate`；
3. **B 的几何判定**：在 $q_{\min}$ 处检验"可行集是否 Zariski 开"——先在 733、764 上做（见证显式），再看 4245 那类需要 $\mathbb Q(\sqrt2)$ 的实例；
4. 把结果写进 `q1_false/decision_algorithms/` 下的 attempts（A/B/C 各一篇），不要只留这份计划。

---

## 状态

- 文献定位：**2010 / 2011 / 2015 三篇全文均已核**（2026-11-28 补入后两篇）；Kimura 1977 仍摘要级；
- **补充（2026-11-28 系统检索）**：综述见 `literature/notes/LIT_REVIEW_2026-11-28_min_order_complexity.md`；
  新下载 Yuan 2022（PNAS，结构泛型 $O(n^{2.5})$ 最小阶算法）、Varga 2003/2004（dynamic cover）、Darouach 2026（未知输入）；
  **Yuan 2022 正文直述**"谱条件需要组合搜索"，可作为本项目"代数容易、谱难"的文献依据；
- 文献定位表（第 2.1 节）：2010 的行是原文直述，其余按 2.0 的标记读；
- 问题 A：改为独立的算法复杂度问题；A3（2010 的枚举量）**待做且有原文依据**；
- 问题 B 的几何判定：**待做**（决定 FIND 是工程还是理论）；
- 问题 C：**猜想**，且已有一个"先决检查"（B 的第一步）。
