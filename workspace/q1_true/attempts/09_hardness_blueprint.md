# 路线 10：硬度归约的**精确目标**（blueprint）

> 2026-10-29。本文件不是证明，而是把"要证 $q1$ = 真"所需的归约写成可检验的目标。
> 依据：[theorem.md §28–§30](../../proof/rho1_layer/theorem.md)、[TECHNICAL_REPORT 附录 A](../../archive/paper_drafts/TECHNICAL_REPORT_2026-10-29.md)。

## 1. 现在的精确形状

$c=1$ 时（任意 $\rho\ge2$），**固定** $(\mathcal U,\mathcal H)$ 之后：

$$\text{可行}\iff \mathcal A\not\subseteq\mathrm{Bad},\qquad
\mathrm{Bad}=\{\tau\in\mathcal A:\ \exists\lambda:\ \operatorname{rank}R(\tau,\lambda)\le\rho-1\}$$

其中 $R(\tau,\lambda)$ 是 $(\rho+1)\times d$ 的铅笔行矩阵。于是

$$\boxed{\ \text{层判定}=\exists(\mathcal U,\mathcal H):\ \mathcal A_{(\mathcal U,\mathcal H)}\not\subseteq \pi_\tau\{\operatorname{rank}\le\rho-1\}\ }$$

- $\rho=2$ 时容器唯一 ⟹ $\mathrm{Bad}$ 仿射 ⟹ 全程线性代数 ✓（定理 9.10/10.1 ✓）；
- $\rho\ge3$ 时 $\mathrm{Bad}$ 是**投影**（$\forall\tau\exists\lambda$）⟹ 才是硬度可能的入口 ✓。

## 2. 要证的东西（两个可选形式）

### 形式 A（$\exists\mathbb R$-难，最强）

找一个多项式时间映射
$$\varphi:\ \{\text{某已知 }\exists\mathbb R\text{-完全问题}\}\ \longrightarrow\ (A,C,L_0,\rho,c)$$
使得

$$\text{原问题可满足}\iff \text{第 }(\rho,c)\text{ 层可行}.$$

### 形式 B（$NP$-难，较弱但可能更易）

同上，但用 Betweenness / 3-SAT / 子集和等 $NP$-完全问题。参考 [Löfberg 2026 的 gadget 清单](../../literature/notes/LOFBERG_2026_GADGETS.md)：

| gadget | 我们的对应物 | 障碍 |
|---|---|---|
| G1 消去型源多项式（Routh 行列式变成 $Nuv-1$）| 我们的行由 $A$ 决定、不能自由设计 ✗ | **主要障碍** |
| G2 锚点（把参数关进盒子）| 可以用 $L_0$ 与 $C$ 的部分结构 | 待设计 |
| G3 定量裕度 | 整数实例的常数间隔 | 待设计 |
| G4 频率分离（AND ⟹ 一个多项式）| 我们的 $\gcd$ 判据天然是 AND | **可对接** ✓ |
| G5 一阶截断（仿射）| 我们的 $\tau$ 本来就仿射 ✓ | **可对接** ✓ |
| G6 全局缺陷（不可满足 ⟹ 全参数被抓）| 需要"不可满足 ⟹ $\mathrm{Bad}=\mathcal A$" | **最难**：$\mathrm{Bad}$ 由铅笔决定 |

## 3. 为什么难（诚实）

1. **自由度不匹配**：Löfberg 的 $K$ 是 $n$ 个自由实数；我们的 $\tau$ 只有 $\rho j$ 个，而且**行被 $(5a)$ 绑住** ✗；
2. **$\mathrm{Bad}$ 不是我们能设计的**：它由 $A$ 与 $\mathcal V$ 决定 ✗，而 gadget 需要"逐条构造"某些多项式 ✗；
3. **$(\mathcal U,\mathcal H)$ 还要 $\exists$**：即使固定 $(\mathcal U,\mathcal H)$ 的 gadget 成立，还要让它在 Grassmannian 上出现 ✗ —— 这是**第二层**量词 ✗。

## 4. 若做不成，退而求其次

**形式 C（条件性结果）**：证明

$$\text{若 }\exists\text{ 多项式时间的 }\mathrm{Bad}\text{-成员测试（对一般 Grassmannian）},\ \text{则 }q1=\text{假}$$

即把 $q1$ 归约到一个**明确的**算法问题 ✓（这本身就是有价值的定位 ✓）。

## 5. 状态

- **未做**：形式 A/B/C 的任何一个 ✗；
- 已排除的捷径：所有**秩型不变量**判据 ✗（[S1_dimension_route_dead](../q1_false/S1_dimension_route_dead.md)）；
- 已完成的相邻工作：$\tau$ 量词消除 ✓（T11）、固定 $(\mathcal U,\mathcal H)$ 的 $O(n^3)$ 判定 ✓（定理 29.1）、可判定性 ✓（§30）。

## 6. 相关文件

- [theorem.md §28–§30](../../proof/rho1_layer/theorem.md)
- [TECHNICAL_REPORT](../../archive/paper_drafts/TECHNICAL_REPORT_2026-10-29.md)
- [LOFBERG_2026_GADGETS](../../literature/notes/LOFBERG_2026_GADGETS.md)
- [S1_dimension_route_dead](../q1_false/S1_dimension_route_dead.md)
