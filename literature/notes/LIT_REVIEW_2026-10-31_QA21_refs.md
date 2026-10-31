# 文献阅读笔记（2026-10-31，QA21 的 5 条）

> 只记**与本项目的关系**，不做综述。每条：出处 / 读了什么 / 对我们的用处 / 局限。

## 1. Kim–de Mesmay–Miltzow：Matroid ℝ-Representability 是 ∃ℝ-完全的

**出处**：DMTCS **26:2** (2024) #10，[arXiv:2301.03221](https://arxiv.org/abs/2301.03221)（已读全文摘要 + §1–2）。

**结果**：给定一个（用独立集列表描述的）matroid，判定它是否可被 $\mathbb R$ 上的向量组表示，是 **∃ℝ-完全**的——**秩 3 就已如此**。
两条证明：(i) 直接用 von Staudt 构造编码 $x+y=z$、$xy=z$（配 Distinct-ETR 与"辅助点有自由度"的论证）；
(ii) 从 order type 可实现性（Mnëv）归约，用 Theorem 2（rank-$k$ order type → 模拟它的 rank-$k$ matroid，线性时间）。

**对我们的用处**：
- 这是"**秩条件下的 ∃ℝ-硬度**"的最接近模板：matroid 表示 = 一组向量的线性独立/相关模式必须匹配；
- 我们的 $\mathrm{DEC}(q)$ 也可看作"找一个子空间 $Z$ 满足若干秩条件"，所以**潜在的 gadget 源**就在这里；
- 关键差别（专家也强调过）：matroid 表示允许**任意多**的向量与约束；我们的族只有**一个固定铅笔** + 一个 $(A,C,L_0)$，表达力弱得多。

**局限**：他们的归约需要"设计一个 matroid 的独立集表"；把一个 matroid 实例变成我们的 $(A,C,L_0,q)$ 是**没有**的，而且是主要障碍。

## 2. Aprodu–Spiridon：Grassmannian 的线性截面与向量丛的共振

**出处**：IMRN **2025** #21，rnaf328，[arXiv:2510.09195](https://arxiv.org/abs/2510.09195)（已读摘要）。

**结果**：研究 $\operatorname{Gr}_2(\mathbb C^n)$ 的**横截（transversal）线性截面**上"受限的通用秩 2 商丛"的共振簇；
给出共振簇分层到 Quot 概形的自然态射族，作为对主问题"每个共振簇都来自向量丛吗"的**障碍**；
特别对 $\operatorname{Gr}_2(\mathbb C^6)$ 分类了 14 条互不相交直线组成的共振簇（Mukai 的丛）。

**对我们的用处**：
- 他们用"**transversal linear section**"这个词，正是我们的"**非退化**截面"（$\operatorname{span}(X)=L$）；
- ⟹ **G3 的两种情形（非退化/退化）在代数几何里是有名字的**：transversal vs 非 transversal；
- 他们的技术（把截面上的问题化到 $\operatorname{Gr}_2$ 的组合数据）也许能用来判 $\operatorname{span}(X)\subsetneq L$。

**局限**：他们的重点在共振簇与向量丛的对应，不在"判定 span"；而且只处理 $\operatorname{Gr}_2$。

## 3. Clark–Shekhtman：用子空间补集覆盖

**出处**：LMA **49** (1995) 1–13；PAMS **125** (1997) 251–254。
**状态**：原文未取到（Taylor & Francis 403；AMS 站点需 JS）。**只按专家 QA21 §4.3 的转述记录**。

**转述的结果**：代数闭域上，**有限**个补空间构成"覆盖"所需的最小个数是 $k(n-k)+1$。

**对我们的用处**：
- 这是**有限族**的覆盖问题；我们的问题是**无限参数族**（$\lambda\in\mathbb A^1$）；
- 关键区分（专家给的）：有限族**总是**有共同补空间（不可约 Grassmannian 上非空开集之交非空）；
  所以**硬度只能来自无限族**——Clark–Shekhtman 的有限结果不能直接帮我们，但它确认了"有限 vs 无限"是本质的分界。

**局限**：转述层面，未读原文；数量级 $k(n-k)+1$ 与我们的判据无直接关系。

## 4. Noferini–Van Dooren：铅笔的根多项式与极小基

**出处**：LAA **658** (2023) 86–115；预印本 [uclouvain](https://perso.uclouvain.be/paul.vandooren/publications/NoferiniV22.pdf)（只读了摘要页面片段，**Lemma 5.2 的精确陈述未核**）。

**与本项目的关系**：已把"**多项式左逆 + 次数界**"的证明路线 A 写成"对 $P(\lambda)^{\mathsf T}$ 应用 Lemma 5.2 再转置"
（[dec_q_existsR](../../proof/dec_q_existsR/README.md)）。

**待办（重要）**：**必须**核对 Lemma 5.2 的精确假设（有限特征值？左极小指标？方阵还是矩形？），
否则路线 A 是"未经核对的引用"。**本笔记明确记为未核对**。

## 5. Abdelkerim–Coskun：Grassmannian 超平面截面中的 Schubert 簇参数空间

**出处**：JPAA **216** (2012) 800–810。
**状态**：原文未取到（ScienceDirect/zbmath 403）。

**从标题与专家描述推断**：研究"**含于 Grassmannian 的超平面截面中的 Schubert 簇**"的参数空间。
**对我们的用处**：我们的坏集正是"$\operatorname{Gr}$ 的线性截面里的 Schubert 簇族"——
如果他们的参数空间维数结论可移植，可能对 $\mathcal X_{s,k,\ell}$ 的投影支配性有帮助。**未读，不能引用。**

---

## 总结：5 条里真正读到的只有 2 条

| 文献 | 状态 | 可用性 |
|---|---|---|
| Kim–de Mesmay–Miltzow | **已读摘要 + §1–2** | 硬度模板（但需 gadget）|
| Aprodu–Spiridon | **已读摘要** | G3 的术语（transversal）与思路 |
| Clark–Shekhtman | 未读（专家转述）| 有限族结论，方向性参照 |
| Noferini–Van Dooren | 未读原文（只读摘要片段）| **Lemma 5.2 假设未核** |
| Abdelkerim–Coskun | 未读 | 潜在工具，不能引用 |

**结论**：文献**没有**给出 G3 的判据，也**没有**给出我们问题的硬度归约；
最有价值的是 (a) G3 = non-transversal 的术语与 Aprodu–Spiridon 的技术框架，(b) matroid 硬度作为 gadget 模板。
