# 12 下一阶段推进方案（2026-11-28）

> 来源：本轮通读 Paper I / Paper II + attempts 677–771 + 与 ChatGPT 的对话（部分轮次串线，只记录自洽且与本项目相关的部分）。
> 定位：本文件只讲"下一步做什么、为什么、怎么判死"，不重复已有结论。
> 状态：**[整理]** + **[路线建议]**（第 2 节的"次数跌落"微事实是 [精确验证]，其余不含新定理）。

---

## 0. 一句话

Paper I / II 已把"设计问题"压成**两层存在性 + 一条 FPT 上界**。q1 的两种结局各自只剩一个技术卡点，而且**是同一个**：

> **$\gcd$ 判据在"次数跌落"处不能特化。**

- 上界缺的那句是"按次数分层后坏集是闭的"（有了它，内层 = 有限个 PIT）；
- 下界缺的那句是"可行点只落在低次数层"（薄集才装得下等式 gadget）。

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

这句一旦写清：内层 = 有限多个 PIT；内层一旦是 PIT，外层只剩"好 $U$ 是否稠密"一个问题——而"稠密 / 薄"正好对应"上界 / 下界"。

---

## 4. 三条路线

### 路线 A（首选，2–4 周）：次数分层 + 层内 PIT

- **A1（分层引理，目标 M3）**：对固定 $U$，按次数向量 $\sigma(\theta)=(\deg_\lambda f_1,\dots,\deg_\lambda f_m)$ 把 $\mathcal F_U$ 分成有限多个局部闭层 $\mathcal F_U=\bigsqcup_\sigma X_\sigma$。在 $X_\sigma$ 上次数恒定，故固定尺寸 Sylvester（或 Bézout）矩阵的满秩 $\iff\gcd=1$（标准 determinant-divisor 事实），从而
  $$\mathcal B_U\cap X_\sigma=\{\theta\in X_\sigma:\ \text{全部 }2d'\text{-子式}=0\}$$
  **在 $X_\sigma$ 中闭**。
- **A2（内层判定）**：于是 $\exists\theta\in\mathcal F_U:\gcd=1$ $\iff$ 存在 $\sigma$ 与一个 $2d'$ 阶子式在 $X_\sigma$ 上不恒为零 ⟹ 有限个 PIT。
- **A3（推论，措辞要小心）**：若各层都可有效采样，则**固定 $U$ 的可行性 $\in\mathrm{RP}$**；若可行点只在低次数层，则须在该层上做符号消元（"drop locus"情形），此时是 PIT + 消元，不再是一步随机化。
- **判死条件**：若某实例的可行点只落在某个**无法参数化**的层（层本身不是构造集），则 A1 的"分层"不成立，转路线 B。
- **为什么值得先做**：它把 682 的条件性结论换成无条件的、并给可实现的判定器；同时把 46/49/52 的"秩分层没打通"、43/44 的"掉落轨迹"收口到一条引理。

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
5. **次数分层引理 + 层内 PIT**（路线 A 的 A1/A2）—— 唯一的新算法内容；
6. 必要条件链与两类排除（695/705/739/734），**明确写"完备性未证"**；
7. 实例：733、764、638、661；
8. 二分猜想（好点厚 vs 只在小次数层）+ 765 型反例。

**不写**：q1 的复杂度结论。
**Paper VI（复杂度）**：只在 A3 或 B2 有一个成立后写。
**Paper III / IV**：维持现状，不并入 Paper V（对象不同：层 vs 纤维）。

> **FIND 一侧的缺口另算**：Paper II 的构造只在算术模型下成立、位复杂度开放，而 2010/2015 的构造是"有限子集枚举 / 递归"，两者需要在同一张表上比较。见 [13_find_witness_and_literature.md](13_find_witness_and_literature.md)（DEC / OPT / FIND 三层定位 + 三个可判死的问题）。

---

## 6. 本周可执行清单

1. `FOUNDATIONS.md` 已落地、回归已 PASS（本轮复核）；下一步是按 F6 写 **A1 的草案**，在 733 / 764 / 638 上把每个实例的次数向量层数算出来；
2. 把 765 的反例搬进 Q1 的具体家族：构造 $U$ 使 $\mathcal B_U$ 是开的（或使好点只在低次数层）；找不到就明确记"未找到"——这本身就是二分猜想的证据；
3. 给 761 补基不变性与一般 $N$ 的严格化（现在只有 $N=[I_k;0]$）；
4. `STATUS.md` §4 已加一行指向本文件。

---

## 7. 与 ChatGPT 的交流记录（只记自洽部分）

- 它读到了 754 / 757 / 761 / 762，判断有四个实质缺口：**固定 $U$ 的仿射 gcd 存在性**、695+705 的完备性、Grassmannian 外层搜索、形式化与证据链。
- 建议顺序：(i) 先做 757 中心化后的完整定理审计（逐条复核 697/695/725/726/734/739/753），(ii) 把 761 写成正式定理，(iii) 攻仿射 gcd 的 Bézout/PIT 接口；论文题目建议 *Affine Feasibility Geometry and Polynomial-Pencil Certificates for Functional Observers*。
- 文献定位：最接近 **matrix-pencil completion / determinantal divisors**；其次是 affine rank minimization 与 PIT on varieties。检索词：`matrix pencil completion determinantal divisors`、`affine matrix pencil completion invariant factors`、`polynomial identity testing on algebraic varieties`。
- **采纳**：A1→A2 的顺序与它一致（它把 PIT 接口列为第三优先，本文档提到第一）；论文方向采纳但收窄为"纤维"。
- **不采纳**：它建议先补 $\exists\mathbb R$ membership —— Paper I Theorem 5 已完成。
- **保留分歧**：它认为 695+705 完备性不值得优先；本文档认为它是路线 B 的现成素材，低成本保留即可。

---

## 状态

- 本文：**[整理]**；
- 第 2 节的 Sylvester 特化失败：**[精确验证]**（sympy，四行输出见上）；
- A1/A2 是**待证**目标，B1 是**待构造**目标；
- 与 771 的 R1–R8 一致：先 `FOUNDATIONS`（已完成），再新命题。
