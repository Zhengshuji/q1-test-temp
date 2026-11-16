# 338 ARM(3) → q1：前史清点与一次独立的可行性分析

> 用户指定：独立尝试 F（ARM(3) 翻译引理），并先整理项目在这条路线上做过什么。
> **结论先行**：**没有**得到归约；但把"自然嵌入"算清了，并证明了一条**硬约束**：
> q1 的自由数据只有 $d_0\le n-p$ 列，而 ARM 的载体是 $m\times n$——所以**逐行忠实**的线性编码不可能。
> 剩下的可编码部分是一个更弱的翻译（约束可传递，秩条件必须重新编码），这就是下一步的靶子。

## 目标

1. 清点项目在硬度/ARM 路线上的全部记录（避免重复）。
2. 独立分析：ARM(3) 与 q1 的变量和条件能否对上，并给出**必要条件**。

## 设想与理由

83 号：最佳源是 ARM(3)（Majumdar 2026，arXiv:2602.14037），先做**一个翻译引理**，不是完整归约；
障碍预计是"$\mathcal T$ 的逐行同一性"。93/96 号：不要局部乘法门，走**全局秩解码**。
那就先把两边的变量空间与条件形状摊开比较。

## 前史清点（项目在这条路线上做过什么）

| # | 文件 | 做了什么 | 结果/状态 |
|---|---|---|---|
| 1 | [09_hardness_blueprint](../../q1_true/attempts/09_hardness_blueprint.md) | 形式 A（$\exists\mathbb R$-难）/ B（NP-难）/ C（条件性）；Löfberg gadget 对照表；三大障碍 | **蓝图**；$\rho=2$ 容器唯一 ⟹ 硬度只能从 $\rho\ge3$ 或 $c\ge2$ |
| 2 | [10_hardness_attempt](../../q1_true/attempts/10_hardness_attempt.md) | 具体尝试"两个成员"编码一位布尔 | **失败**；四卡点：型层非乘积（$(5a)$ 耦合）、$(5b)$ 是开条件需精确打闭集、要覆盖正维整层、$\mathbb F_p$ 不能提升 |
| 3 | [296](296_nonzero_gadget_observer.md) | sound 非零门：$(5b)\iff r_2\ne0$，对**所有** $R$ | **成功**（两个 sound 门之一） |
| 4 | [303C](303_79_verdict_lifts.md) | sound 输入非零门：$\exists R:(5a)\wedge(5b)\iff x\ne0$ | **成功** |
| 5 | [306](306_80_soundness_correction.md) | 乘法门 $z=xy$ | **unsound**（$R=0$ 绕过）；只是 realization |
| 6 | [315](315_83_verdict_roadmap.md) | 83 号落实：硬度源排序（ARM 第一）；Phase B 只做翻译引理 | ARM **未做** |
| 7 | [Majumdar 笔记](../../../literature/notes/MAJUMDAR_2026_ARM_ER.md) | ARM(3) 是 $\exists\mathbb R$-完全；可借三件技术：违反⟹满秩子式 / gauge block / composition lemma | 记录；注明"没有把 $(H,H_A)$ 模拟成带 gauge 的 $X$" |

**一句话**：局部门路线已被否定（只两个 sound 门），全局翻译引理**一次都没做过**。

## 做法：形状对照

### 1. q1 的自由数据

自由行只通过
$$\Phi=R\,[N\ AN]\in\mathbb C^{m\times d_0},\qquad d_0=\operatorname{rank}[N\ AN]$$
进入条件，且 $R\mapsto\Phi$ 满射（$[N\ AN]$ 行满秩），故 q1 的自由数据恰是 $\Phi\in\mathcal T^{\,m}$。

> **命题（载体界）.** $d_0\le n-p$。

*证明.* 每个 $N$ 的列与每个 $AN$ 的列都落在 $K_0=\ker[C;CA]$ 里，故都被 $C$ 的**每一行**消去；
于是 $[N\ AN]$ 的所有列落在 $\ker C$（$n-p$ 维）里，秩 $\le n-p$。$\square$

**实测（c342）**：$n=4..10$、$p=1,2$ 的 7 个模式上 $d_0\le n-p$ 全部成立，而且**全部取等**（$d_0=n-p$）——
即 $[N\ AN]$ 的列恰好张成 $\ker C$。于是 q1 的载体就是 $m\times(n-p)$ 的。

### 2. 逐行忠实编码不可能

若要把 ARM 的 $X\in\mathbb C^{m\times n}$ 用 $\Phi$ 编码且**每行都可辨识**（存在单射线性 $\mathbb C^n\hookrightarrow\mathcal T$），
需要 $n\le d_0\le n-p$——**$p\ge1$ 时不可能**。

所以任何翻译都必须接受"**丢掉 $p$ 个方向**"：q1 只能看到 $d_0$ 个线性泛函的方向。

### 3. 还能救的部分：让 ARM 的约束因子化

取一个 $n\times d_0$ 的满列秩 $M$（$\operatorname{col}M=\mathcal T$ 的坐标像），令
$$\Phi=X M\qquad(\text{即 }X\text{ 只通过其列在 }\operatorname{col}M\text{ 上的投影被看到}).$$
则对 $A_\ell=M a_\ell^{\mathsf T}$（每行落在 $\operatorname{col}M$ 里）有
$$\langle A_\ell,X\rangle=\operatorname{tr}(A_\ell^{\mathsf T}X)=\langle a_\ell,\Phi\rangle .$$
**所以"仿射约束"这一半是可以传递的**：它们变成 $\Phi$ 上的线性约束。

而秩条件要小心：$\operatorname{rank}\Phi\le\operatorname{rank}X\le3$，反之给定 $\operatorname{rank}\Phi\le3$ 时
$X=\Phi M^{+}$ 给出 $\operatorname{rank}X\le3$ 且 $XM=\Phi$ ✓。**所以"$\operatorname{rank}X\le3$"翻译成"$\operatorname{rank}\Phi\le3$"是等价的。**

### 4. 于是剩下的任务被精确指认

> **翻译引理 = 构造 $(A,C,L_0)$ 使 q1 的可行集恰为**
> $$\left\{\Phi\in\mathcal T^{\,m}:\ \langle a_\ell,\Phi\rangle=b_\ell,\ \operatorname{rank}\Phi\le3\right\}.$$

而 q1 的条件是 $\operatorname{rank}H=\omega$、$(5a)$、$(\operatorname{rank}(\lambda H-H_A)=\omega\ \forall\lambda)$。
其中只有 $H$ 是 $\Phi$ 的线性像；**没有任何一条直接给"$\operatorname{rank}\Phi\le3$"**。
且注意方向差：q1 的层条件是**等式**（秩恰为 $\omega$）+ $(5a)$ 的**包含**；ARM 的秩界是**不等式**（闭集）。

## 进展

1. 前史清点完成（7 条，含死因）。
2. **载体界 $d_0\le n-p$ 已证**，并在 $n=4..10$、$p=1,2$ 上精确验证；$p=1$ 时取等。
3. 由载体界得：**逐行忠实编码不可能**（$p\ge1$）。
4. 但"丢掉 $p$ 个方向"后**约束仍可传递**（$A_\ell=Ma_\ell^{\mathsf T}$ 时 $\langle A_\ell,X\rangle=\langle a_\ell,\Phi\rangle$），
   而秩界可等价地换成"$\operatorname{rank}\Phi\le3$"。
5. 因此翻译引理的靶子被缩成一句：**让 q1 的条件等价于"$\operatorname{rank}\Phi\le3$"（连同线性约束）**。

## 最终结论

**没有翻译引理**，但得到：
- 一条已证的硬约束（$d_0\le n-p$），解释了此前"随手取实例对不上"的结构原因；
- 一个**精确的剩余任务**：用 q1 的三条条件（秩等式 + 包含 + 铅笔）去编码"$\operatorname{rank}\Phi\le3$"。
  这三条里没有一条天然给秩**上界**，方向与 ARM 相反——这是真正的关口。

## 放弃原因

- 没有构造出编码；$\operatorname{rank}\Phi\le3$ 与 q1 条件的桥没找到。
- 只读了 Majumdar 的笔记，未验证 gauge/composition 的可迁移性。
- 没有处理"$A_\ell$ 的行必须落在 $\operatorname{col}M$"这一限制对 ARM 硬度的影响（若 ARM 的硬实例需要全方向约束，则这条路仍死）。

## 残留价值

- 不重复的前史（7 条 + 死因）；
- **载体界 $d_0\le n-p$**（已证 + 已验证），以及由它得到的"忠实编码不可能"；
- 把下一步从"做归约"改成一句可检验的话：**用 q1 条件编码 $\operatorname{rank}\Phi\le3$**。

## 相关文件

- [09_hardness_blueprint](../../q1_true/attempts/09_hardness_blueprint.md)、[10_hardness_attempt](../../q1_true/attempts/10_hardness_attempt.md)
- [296](296_nonzero_gadget_observer.md)、[303](303_79_verdict_lifts.md)、[306](306_80_soundness_correction.md)
- [315](315_83_verdict_roadmap.md)、[Majumdar 笔记](../../../literature/notes/MAJUMDAR_2026_ARM_ER.md)
- [c342](../../../tools/verification/c342_carrier_dimension.py)

## 状态

- 前史清点：**[完成]**。
- 载体界 $d_0\le n-p$：**[已证-纸面]** + **[精确验证 7 模式]**。
- 翻译引理：**[未得到]**；靶子：**[已精确化]**。
