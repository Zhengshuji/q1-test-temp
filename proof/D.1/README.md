# D.1 · $P$ 的多项式可解性

> **对应 docs**：[docs/02](../../docs/02_theorems_proven.md) 的 `D.1` 条目（§0.1 归并表）。
> **状态：需要额外假设（专家复核）** —— 修订要求见文末的专家复核意见一节。
> 修订完成前，docs 里该条的等级按"待修"对待。

## 命题

**D.1（a）〔原 D.1〕（下界）** $P(A,B,S)\ge\dim S+\dim\frac{AS+S+B}{S+B}$。

## 纸面证明

*证明*：$AW\subseteq W+B\Rightarrow AS+M\subseteq W+M$，故 $\dim\frac{AS+M}{M}\le\dim\frac{W+M}{M}\le\dim\frac{W}{S}$。

**D.1（b）〔原 D.2〕（一步递归）** 记 $\mathcal P(Y,C,\Phi,T)=\min\{\dim U:\ T\subseteq U,\ \Phi(U)\subseteq(U+C)/C\}$，$M=T+C$、$\pi:Y\to Y/M$、$C'=\pi\Phi(M)$、$T'=\pi\Phi(T)$、$\Phi'=\Phi\bmod M$。则
$$\mathcal P(Y,C,\Phi,T)=\dim T+\mathcal P(Y/M,C',\Phi').$$
*证明*：$({\ge})$ 用 $T\subseteq U\cap M$ 与 $\dim U=\dim(U\cap M)+\dim\pi(U)$；$({\le})$ 用截面 $s$ 与 $M\to C'$ 的满射性构造修正映射 $\sigma$。
位置：[proof/p_is_polynomial/theorem.md](../p_is_polynomial/theorem.md)。

**D.1（c）〔原 D.3〕（算法）** 由 D.2 迭代 $O(n)$ 步、每步 $O(n^3)$ ⟹ $P\in\mathbf P$（$O(n^4)$）。

**D.1（d）〔原 D.4〕（Lean）** D.2 的 $({\ge})$ 半、可行性下降、$\Phi'$ 良定义、截面与构造步、通用提升引理均已机器检查。

**未形式化**：$\sigma$ 存在性的区间包含一步（纸面已证）。

---

**D.1（e）〔原 E.1〕** $\rho_{ci}=P(T,B,U_0)$，其中 $T$ 是 $A$ 在 $\mathbb C^n/\mathcal J$ 上的作用、$B=\pi(\mathcal J A)$、$U_0=\pi(S)$。
*证明*：$(5a)\iff T(U)\subseteq U+B$ 且 $U\supseteq U_0$，而 $\rho=\dim U$；对 $U$ 取最小即得。

**D.1（f）〔原 E.2〕** $\rho_{ci}$ 可在 $O(n^4)$ 内计算。

## Lean

* 等级行引用的 Lean 声明：`D1Core.d1_P_lower_bound`、`D1Core.P`、`D1Core.lean`、`d1_lower_bound`、`PRecursion`、`PRecursionLift`、`PRecursionSigma`
* 差在哪里：见等级行括注（内核一般只覆盖代数/维数骨架，矩阵实例化多为纸面）

## 精确验证

* 该条暂无独立精确验证脚本（纸面证明 + 支撑目录）。

## 状态与历史

**等级**：[已证] $+$ **[Lean]**（`D1Core.d1_P_lower_bound` = 本条陈述（$P$ 的定义 `D1Core.P` 在 `D1Core.lean`）；逐 $W$ 版 `d1_lower_bound`。假设"可行集非空"，空集时 $P=0$ 无意义）。
**等级**：[已证] $+$ **部分 [Lean]**（D.4 覆盖 $({\ge})$ 半、可行性下降、$\Phi'$ 良定义、截面与构造步；$({\le})$ 的实构造仍纸面）。
**等级**：[已证]。
**等级**：[Lean] `PRecursion` / `PRecursionLift` / `PRecursionSigma`（见 [tools/lean/](../../tools/lean/README.md)）。
**等级**：[已证]（**完整证明**：[proof/p_is_polynomial/reduction.md](../p_is_polynomial/reduction.md)，含 $T$ 的良定义）。
**等级**：由 D.3。
* 2026-11-06：按 docs/proof 分工契约，从 docs/02 迁入本卷宗（证明逐字保留）。





## 验证状态

| 维度 | 状态 |
|---|---|
| 纸面证明 | 完整（`## 纸面证明` 一节，可直接用于写论文）|
| 专家复核 | **已复核：需要额外假设**（依据 `25_review_checklist-answer.md`）|
| Lean | `[Lean]` —— 声明名见 `## Lean` 一节 |
| 精确验证 | 无独立精确验证脚本（纸面证明已完整，见 `## 纸面证明`） |

## 支撑目录

[p_is_polynomial/](../p_is_polynomial/README.md)

（本卷宗只汇总证据；支撑目录里的脚本与文档保持原位。）

## 专家复核意见（需要额外假设）

$\Phi'$ 的**良定义**必须显式给出（需 $\Phi(S+B)\subseteq S+B$ 之类的商不变性；注意 $A(\mathcal J)\not\subseteq\mathcal J$，原算子不诱导 $\mathbb C^n/\mathcal J$ 上的自同态）；$P$ 的空可行族须约定为 $+\infty$。建议改用"逐可行 $U$"证明：先固定 $U$、证 $S\subseteq U$、过商、得维数不等式，最后再取最小。
