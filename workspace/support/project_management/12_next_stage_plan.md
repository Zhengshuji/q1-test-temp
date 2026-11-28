# 12 下一阶段推进方案（2026-11-28）

> 来源：本轮通读 Paper I / Paper II + attempts 677–771 + 与 ChatGPT 的对话（部分轮次串线，只记录自洽且与本项目相关的部分）。
> 定位：本文件只讲"下一步做什么、为什么、怎么判死"，不重复已有结论。
> 状态：**[整理]** + **[路线建议]**（第 2 节的"次数跌落"微事实是 [精确验证]，其余不含新定理）。

---

## 0. 一句话

Paper I / II 已把"设计问题"压成**两层存在性 + 一条 FPT 上界**。q1 的两种结局各自只剩一个技术卡点，而且**是同一个**：

> **$\gcd$ 判据在"次数跌落"处不能特化。**

- 上界缺的那句是"好集是厚的还是被压在 drop locus 里"——**2026-11-28 已证成定理**（[773](../../q1_false/feasibility_geometry/attempts/773_generic_gcd_dichotomy.md) 的 generic-gcd 二分）；
- 下界缺的那句是"可行点只落在 drop locus / 低次数层"（薄集才装得下等式 gadget）。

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

## 4. 三条路线

### 路线 A（首选，2–4 周）：次数分层 + 分支上的恒零测试

> **2026-11-28 更新（773）**：A 的目标已部分达成——"厚/薄"不再是猜想，而是**定理**：
> 固定 $U$ 时，先算一次 $g=\gcd_{\mathbb C(\theta)[\lambda]}(f_1,\dots,f_m)$，则
> $\deg g=0$ ⟹ 可行且好集开稠密；$g$ 有 $\mathbb C[\lambda]$ 正次数因子 ⟹ 不可行；否则好集被压在 $\{c=0\}$ 里（drop locus）。
> 所以 A2 的"分支分解"**只需在第三支里做**；A1 的层内闭性仍要（用于第三支的递归），但不再是判定入口。

- **A1（引理；经典，写作时标"对接"不标"新"）**：设 $S$ 是复仿射空间中的局部闭集，$p_1,\dots,p_s\in\mathcal O(S)[\lambda]$，且每个 $p_i$ 在 $S$ 上**次数固定**（零多项式按 $d_i=-\infty$ 单独约定）。则
  $$\mathcal B=\{\theta\in S:\ \gcd_\lambda(p_1,\dots,p_s)\neq1\}$$
  是 $S$ 中的 Zariski 闭集。
  **证明骨架**：按各自**实际**次数齐次化 → 射影 incidence 集 $\mathcal I\subset S\times\mathbb P^1$ 闭 → $\mathbb P^1$ 上投影是闭映射（固有） → 像即 $\mathcal B$。
  **要点**：必须按"每个多项式在该层上的实际次数"齐次化；用统一上界齐次化会把无穷远点误判成公共根，重新引入 765 的假象。
- **A2（真正的推论，措辞必须收）**：分层只给"坏集在层内闭"，**不等于**"有限个 PIT"。层可能可约；正确说法是：在每个**不可约分支** $Z$ 上，好集非空 $\iff$ 某个 $2d'$ 阶子式在 $Z$ 上不恒为零。于是内层 = 层 × 分支上的恒零测试，**分支数是新的复杂度参数**（与 Paper III 的分量计数同类）。
- **A3（可声称的）**：若某层的分支有显式参数化且可采样，则该层上"固定 $U$ 可行性"是 PIT、可随机化判定；若可行点只落在低次数层，则须在该层上做符号消元（"drop locus"情形）。
- **判死条件**：若某实例的可行点只落在"给不出不可约分解"的层上，A 只能给判定框架、给不出算法，转路线 B。
- **为什么值得先做**：它把 682 的条件性结论换成无条件的、把 46/49/52 的"秩分层没打通"、43/44 的"掉落轨迹"、765 的构造集反例收口到一条**经典**引理；剩下的工作量被精确定位在"层的分支分解"上。
- **文献名**：degree-preserving specialization of subresultants / parametric GCD 的构造集分层 / comprehensive subresultant algorithm。检索：`specialization of subresultants degree drop`、`parametric polynomial gcd constructible stratification`、`comprehensive subresultant algorithm`。

### 路线 B（并行，1–2 周准备）：薄集构造（下界入口）

- **B1**：构造一个实例族，使"好 $U$"落在真构造集里，或使"好 $\theta$"只出现在低次数层（典型形状：$U$ 必须包含某个代数向量——350 的"可容许 $v$ 是特征向量"在 Q1 里的对应物）。
- **B2**：若成功，该族就是 gadget 底座；再尝试把 ETR-INV 或子集和编码进 $U$ 的选择。注意 **Paper I 的 FPT(ℓ) 意味着硬度必须让 $\ell=\Theta(n)$**（$\ell$ 小时多项式可解）。
- **B3 判死**：若所有随机族的好点都在最大次数层且开稠密，则薄集不存在，回到 A 的密度定理。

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

| 流 | 谁 | 时长 | 产出 | 判死条件 |
|---|---|---|---|---|
| **W1** A1 的纸面证明 + 实例层表 | 主会话 | 本周 | [772](../../q1_false/feasibility_geometry/attempts/772_degree_strata_733.md)（733）、**完成** [773](../../q1_false/feasibility_geometry/attempts/773_generic_gcd_dichotomy.md)（二分定理 + 733/764 的 generic gcd）；待补 638 的表 | 已不适用：二分已证，W1 的剩余只是补表 |
| **W2** 找 (iii) 支的可行实例（薄集） | 子 agent A | 1–2 天 | 脚本 + 结论：扫 $U$ 与 $(A,C,L_0)$，是否存在 $\deg g\ge1$ 但某个 drop point 可行 | 连续 200 个候选无此类实例 ⟹ 记"未找到" |
| **W3** 文献核对（三条检索词） | 子 agent B | 1–2 天 | 一页 note：可引用的定理、与我们 A1/773 的差别 | 若文献已有更强的现成定理，A1 直接引用、删掉自证 |
| **W4** 761 严格化（基不变性 + 一般 $N$） | 子 agent C | 2–3 天 | attempt；可选 Lean 内核 | 若基不变性有反例，761 需改陈述 |
| **W5** $q_{\min}$ 处"可行集是否 Zariski 开" | 主会话（与 [13](13_find_witness_and_literature.md) 衔接） | 与 W2 共用扫描器 | 733/764（显式见证）+ 4245（$\mathbb Q(\sqrt2)$）上的判定 | 若找到有理见证 ⟹ FIND 的位长问题消失 |

**决策闸门（W1+W2 完成后）**：

- **已有数据点（772 + 773）**：733 与 764 都在二分的第一支（$\deg g=0$）——可行且好集开稠密；733 的 322/343 由此得到解释。闸门第一条分支**不触发**。
- 若 W2 **未**找到 (iii) 支的可行实例 ⟹ 主攻"厚"路线：Paper V 按 §5 写，并加一条**猜想**（"可行 ⟹ 一般点可行"），附 733/764 的证据与判死条件；
- 若 W2 **找到** ⟹ 该实例就是 gadget 底座（路线 B），Paper V 的结论改写为"厚/薄二分 + 该族落在薄支"。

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

## 状态

- 本文：**[整理]**；
- 第 2 节的 Sylvester 特化失败：**[精确验证]**（sympy，四行输出见上）；
- A1 是**经典引理的对接**（不是新定理）、A2 是**待做**（层的分支分解）、B1 是**待构造**；
- §6 的 W1–W5 已按并行方式分派（子 agent 只做可验证的搜索/复算/文献核对）；
- 与 771 的 R1–R8 一致：先 `FOUNDATIONS`（已完成），再新命题。
