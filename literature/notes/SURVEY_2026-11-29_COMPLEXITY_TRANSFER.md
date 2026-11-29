# 相邻复杂度结果与可迁移思路（2026-11-29）

> 目的：为 $q1$ 的复杂度定位做一轮"按问题形状"的文献梳理，重点不是最小观测器本身，
> 而是**控制与线性代数里已证的 NP-hard / $\exists\mathbb R$-complete 结果**，看哪些 gadget 与归约技术可迁移。
> 标注：**[全文]** = 本项目已读正文；**[摘要]** = 只读摘要/题录；**[检索命中]** = 本轮网络检索命中、未读全文。
> 本文件只记文献事实与由此产生的**待验想法**；待验想法一律标 **[猜想/待验]**，不作为结论。

---

## 0. 先钉住 $q1$ 的"形状"

$$\mathrm{DEC}(q):\quad \exists R\in\mathbb C^{(q-r)\times n}\ \text{s.t.}\ (5a)\ \text{且}\ (5b)\ \forall\lambda\in\mathbb C .$$

- $(5a)$ 是**闭**的秩等式；$(5b)$ 等价于"极大子式的 $\gcd$ 为常数"，是**开**条件
  （[docs/02 B.1](../../docs/02_theorems_proven.md)）。
- 因此可行集是**局部闭**的构造集，$\mathrm{DEC}(q)\in\exists\mathbb R$（Paper I, Theorem 5）。
- 关键量词结构：$\exists R$（连续） + $\forall\lambda$（连续，且等价于"无公根"）。

**这就是要找的"形状"：$\exists$ 参数 + 一个开代数条件（unit ideal / 无公根）。**
它与"$\exists K$：$A+BKC$ Hurwitz"（SOF）同属"$\exists$ 参数 + 开半代数条件"，故相邻结果主要在 SOF/固定阶控制一线。

---

## 1. 相邻结果表（按形状分类）

### 1.1 $\exists$ 增益 + 谱条件（最接近）

| 问题 | 结果 | 技术/gadget | 与 $q1$ 的差别 | 来源 |
|---|---|---|---|---|
| 静态输出反馈（SOF）稳定化 | **NP-hard**（Betweenness 归约） | 把离散顺序编进"根落在指定频率区间"；频率分离 | 谓词是 Hurwitz（根位置），$q1$ 是"无公根" | Löfberg 2026, arXiv:2609.16886 **[全文]** |
| SOF 稳定化（无约束） | **NP-hard**（Subset Sum） | 带通变换 + Rouché 根计数 + 增益有界 | 弱于 $\exists\mathbb R$-完全 | Barkai–Shames 2026, arXiv:2609.38728 **[全文]** |
| SOF 稳定化（有理数据） | **$\exists\mathbb R$-complete**；固定有效增益维数 $\kappa$ 时多项式 | 把方程残差 $\ell_j^2-h_j$ 塞进特征多项式的**非首项系数**（$2\times2$ 块 $s^{2q}+b-a^2$）；平方增广编码乘法；分离界 + 锚点 | 增益 $K$ **自由**；$q1$ 的 $H=LN,H_A=LAN$ **同源耦合** | Liu 2026, arXiv:2610.00390 **[全文]** |
| 输出反馈稳定化 | **NP-hard**（3-SAT） | 连续/离散两版 | 同上 | Ahmadi et al. 2026, arXiv:2609.20636 **[全文]** |
| 固定阶输出反馈的矩阵不等式 | **NP-hard** | 把组合选择编进 LMI/BMI 的可解性 | 谓词是矩阵不等式，不是秩恒等 | Fu–Luo, Systems & Control Letters 30(5), 1997 **[检索命中]**（[zbMATH](https://zbmath.org/?q=an%3A0901.93023)）|
| BMI 可解性 / 同时镇定（SOF） | **NP-hard** | BMI 的二次耦合；同时镇定 | 同上 | Toker–Özbay, ACC 1995 **[检索命中]**（[引用页](https://scholar.google.nl/citations?view_op=view_citation&hl=ko&user=2SCxY-EAAAAJ&citation_for_view=2SCxY-EAAAAJ:WA5NYHcadZ8)）|

### 1.2 结构/组合型（远处但可借"离散选择"）

| 问题 | 结果 | 技术 | 与 $q1$ 的差别 | 来源 |
|---|---|---|---|---|
| 最少传感器使功能可观测 | **NP-hard**（set cover） | 集合覆盖 | 变量是 $C$ 的行 | Zhang–Fernando–Darouach 2025, arXiv:2307.08923 **[全文]** |
| 结构可观测指数 $\le k$ 的传感器放置 | **NP-complete** | 组合 | 同上 | Dey et al., Automatica 2021 **[摘要]** |
| 分散控制 / 最优分散控制 | **NP-hard**；可行集分量数无多项式上界 | 分散结构约束 | 结构是给定的 | Blondel–Tsitsiklis, Automatica 36 (2000) 1249–1274 **[检索命中]**；[SIAM 2019 连通性](https://epubs.siam.org/doi/10.1137/19M123765X) |

### 1.3 代数/秩型（$\exists\mathbb R$ 源）

| 问题 | 结果 | 技术 | 与 $q1$ 的差别 | 来源 |
|---|---|---|---|---|
| 仿射秩最小化 ARM(3) | **$\exists\mathbb R$-complete** | 违反乘法 $\Rightarrow$ 某 $4\times4$ 子阵满秩；gauge block 去歧义；composition lemma | $X$ 完全自由；$q1$ 的 $(H,H_A)$ 同源耦合，且条件是"所有 $\lambda$" | Majumdar 2026, arXiv:2602.14037 **[全文]** |
| 矩阵拟阵可表示性 | **$\exists\mathbb R$-complete**（秩 3 已完） | 秩约束编码 | 无 $\lambda$ | Kim–de Mesmay–Miltzow, DMTCS 26:2 (2024) **[摘要]** |
| 常秩仿射子空间 | **结构定理**（非复杂度） | 分类 | 说明"常秩"本身有强结构，未必硬 | arXiv:2111.14997 **[检索命中]** |
| 矩阵 pencil 完成（Kronecker 不变量） | 结构理论；未查到硬度 | 组合不变量 | 与"对所有 $\lambda$ 常秩"不同 | LAA 综述/2026 **[检索命中]** |

---

## 2. 哪些技术可能迁移

### 2.1 可迁移的三件（按可行性排序）

1. **Liu 的"残差进系数"块**（最直接）。
   Liu 用 $\det\begin{pmatrix}s^q+a&b\\-1&s^q-a\end{pmatrix}=s^{2q}+b-a^2$ 把 $\ell_j^2-h_j$ 变成系数。
   $q1$ 在**方阵情形**（$q=t$）下据 [LIU 笔记 §4](LIU_2026_SOF_EXISTS_R.md) 有
   $(5b)\iff\det[U\mid P(\lambda)]\in\mathbb C^\times$（**待核**），
   即"全部非首项系数为零 + 常数项非零"——与 Liu 的形状**逐项对应**；
   所以"把源方程残差塞进 $\det[U\mid P]$ 的系数"在形式上是通的（[LIU 笔记 §4](LIU_2026_SOF_EXISTS_R.md)）。
   **障碍**：$\det[U\mid P]$ 的系数受 $H=LN,H_A=LAN$ 的同源耦合约束，不能像 $K$ 那样自由赋值；
   这正是 596/627/628 关闭"自由行 gadget"的原因。要先解决"如何在不自由的行空间里赋值"。

2. **ARM 的 rank-forcing + gauge block**。
   若能把观测器压缩对模拟成"带 gauge 的 $X$"，就能把"违反乘法 $\Rightarrow$ 满秩子式"搬过来。
   **障碍**：ARM 的秩约束是**单点、全局**的；$q1$ 要求**对所有 $\lambda$** 常秩，强得多；
   也许反过来用：若"对所有 $\lambda$"可退化为"在足够多 $\lambda$ 上"（用次数界 + 插值），
   则可用有限个 ARM 型约束近似——但这会引入"选择 $\lambda$ 点"的离散性，需单独论证。

3. **Löfberg 的离散编码**（Betweenness）。
   把"根落在哪个区间"当作离散选择。$q1$ 的根是子式的公根，位置自由；
   若能让"公根存在与否"依赖一个离散顺序，就可能得到 NP-hard。
   **障碍**：$q1$ 的 $(5b)$ 是"无公根"，要把"有公根"变成离散谓词，需要根的位置可被外部数据钉住——
   目前没有这种 gadget；项目此前的乘法/线性门（591–601）都因可实现性失败。

### 2.2 不能直接迁移的

- SOF 的 Hurwitz 是**实**半代数条件（严格不等式）；$q1$ 的 $(5b)$ 是**复**代数条件（unit ideal）。
  "实"与"复"的差别决定了 $\exists\mathbb R$-完全性不能靠"换个谓词"直接搬。
- 传感器放置的 NP-hard 来自**选择行**（组合）；$q1$ 的行数 $q$ 是输出，不是输入集合的选择。
- Fu–Luo/Toker–Özbay 的 NP-hard 来自矩阵不等式（凸性/谱），不是秩恒等。

---

## 3. 三条最值得追的线索

1. **Liu 2026（arXiv:2610.00390）§4.1 的残差块**：把 $\ell_j^2-h_j$ 换成 $q1$ 的 $\det[U\mid P]$ 系数。
   要读的重点：它如何保证"残差为零"与"常数项非零"同时成立而不引入伪解（分离界、锚点）。
2. **Majumdar 2026（arXiv:2602.14037）的 composition lemma**：若 $q1$ 能嵌入多个 gadget，
   需要类似的"无隐藏耦合"引理；先看它如何处理 gauge。
3. **Blondel–Tsitsiklis 综述（Automatica 2000）**：作为"哪些控制判定问题已定/开放"的总表，
   核对 $q1$ 是否已被某条等价问题覆盖（本轮检索仍未命中最小阶观测器的复杂度结果）。

**补充线索（代数侧）**：常秩仿射子空间的结构定理（arXiv:2111.14997）说明"常秩"是强约束；
若 $q1$ 的可行集落在某个常秩仿射族里，则判定可能是多项式的——这与 $q1_{\rm false}$ 的方向一致，值得作为"反向"线索读。

---

## 4. 对方向的判断（[猜想/待验]，不是结论）

- **$q1$ 更可能是 $\exists\mathbb R$-完全，而不是 NP-hard 本身**：因为 $(5b)$ 是开代数条件，
  与 Liu 的 SOF 同型；若只能做到 NP-hard，多半是靠离散 gadget（Löfberg 型），而那需要额外的"钉根"结构。
- **最可行的硬度路线**：把 Liu 的残差块搬到方阵情形 $q=t$，先做"一个乘法门"，再做 composition；
  这与项目已关闭的"自由行 gadget"不同——它用的是 $\det[U\mid P]$ 的**系数**，不是自由行。
- **最可行的算法路线**：若 $q=t$ 时 $(5b)$ 化为"系数等式 + 常数项非零"，则问题变成
  "参数化多项式系统的单位理想判定"，可用 Gröbner/Bézout 做**符号**判定（复杂度待定），
  这与 Paper I 的固定 $q$ XP 一脉相承。
- **一个具体的开放问题**（可写进论文）：**pencil-minor 映射的像是否通用？**
  即：任意多项式系统能否编码成"某矩阵 pencil 的极大子式无公根"？
  812 只证明了单个二阶子式是秩 $\le4$ 的二次型；合取 + $\exists\lambda$ 的整体像未刻画。
  这是"硬度 vs 算法"的分水岭。

---

## 5. 本轮检索缺口

- Fu–Luo 1997、Toker–Özbay 1995、Blondel–Tsitsiklis 2000 三篇只到题录/摘要，**未读全文**；
  需要馆际/出版社权限。
- 未命中"最小阶功能观测器"的 NP-hard / $\exists\mathbb R$-hard 结果（与 2026-11-28 的结论一致）。
- 未命中"pencil-minor 映射的像"的文献；这可能是本项目可以自己定义并研究的问题。

---

## 6. 参考（本地可点）

- [LIU_2026_SOF_EXISTS_R.md](LIU_2026_SOF_EXISTS_R.md)（$\exists\mathbb R$-完全 + 残差块）
- [MAJUMDAR_2026_ARM_ER.md](MAJUMDAR_2026_ARM_ER.md)（ARM(3) + rank-forcing）
- [LOFBERG_2026_SOF_NP_HARD.md](LOFBERG_2026_SOF_NP_HARD.md)、[BARKAI_2026_SOF_NP_HARD.md](BARKAI_2026_SOF_NP_HARD.md)
- [AHMADI_2026_OUTPUT_FEEDBACK.md](AHMADI_2026_OUTPUT_FEEDBACK.md)
- [LIT_REVIEW_2026-11-28_min_order_complexity.md](LIT_REVIEW_2026-11-28_min_order_complexity.md)
- 网络命中：[SOF ∃R-complete（Zenodo）](https://zenodo.org/records/23074149)、
  [Fu–Luo（zbMATH）](https://zbmath.org/?q=an%3A0901.93023)、
  [Toker–Özbay（引用页）](https://scholar.google.nl/citations?view_op=view_citation&hl=ko&user=2SCxY-EAAAAJ&citation_for_view=2SCxY-EAAAAJ:WA5NYHcadZ8)、
  [常秩仿射子空间](https://arxiv.org/abs/2111.14997)、
  [分散控制连通性](https://epubs.siam.org/doi/10.1137/19M123765X)。
