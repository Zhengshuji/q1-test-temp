# 猜想 C31：$\rho\ge3$、$c=1$ 时 $(5b)$ 是"无害"的

> 2026-10-29。**猜想**，不是定理。它的价值在于：若成立，则 $c=1$、$\rho\ge3$ 的层判定塌成"类型条件 + $(5a)$"，
> 那是一个纯子空间存在问题（不需要 $\lambda$ 的论证）。

## 陈述

**猜想 C31**：设 $c=1$ 且 $\rho\ge3$。则第 $(\rho,1)$ 层可行当且仅当

$$\exists\,\mathcal V\supseteq\operatorname{row}L_0:\quad
\dim\pi(\mathcal V)=\rho,\quad \dim(\mathcal V\cap\mathcal J)=1,\quad \pi(\mathcal V A)\subseteq\pi(\mathcal V)\qquad\big((5a)\big).$$

即：**只要存在满足类型条件与 $(5a)$ 的 $\mathcal V$，就存在同时满足 $(5b)$ 的 $\mathcal V$**（可以是另一个）。

## 支持证据

| 证据 | 内容 |
|---|---|
| 固定 $(\mathcal U,\mathcal H)$ 的测量（[PROBE_31](PROBE_31.md) §2）| 约 200 例中，$\mathrm{Bad}=\mathcal A$ 仅 4 例（≈2%）⟹ $(5b)$ 泛型成立 |
| 层级别小样本扫描（[PROBE_31](PROBE_31.md) §5）| 7 个 $(\rho,c)=(3,1)$ 且 $(5a)$ 的真实实例，**7 个全部可行**，0 个不可行 |

## 反面证据（说明它为什么"不能"推广到 $\rho=2$）

**$(2,1)$、$w=0$ 的层**：类型条件与 $(5a)$ 可满足，但据（已证）定理 9.12，该层**恒不可行** ✗。
（数值复核 423/423 全部不可行。）

$$\boxed{\ \text{C31 在 }\rho=2\text{ 时是假的；}\rho\ge3\text{ 时才可能成立 —— 这正是它值得验证的原因}\ }$$

## 若 C31 成立，会得到什么

$q1$ 在 $c=1$ 部分归结为"$\exists\mathcal V$ 满足类型条件 + $(5a)$"，即
$$\exists\rho\text{-维 }U,\ \dim U_0\subseteq U,\ T(U)\subseteq U,\ \dim(B\cap U)\ge1$$
—— 这是一个**纯线性代数/子空间格**问题（不需要 $\forall\lambda$）。
它是否多项式可判是另一个独立问题，但至少**不再是投影型**。

## 如何证伪它（最直接的实验）

找一个 $(\rho,c)=(3,1)$ 的实例，使：
1. 存在满足类型条件 + $(5a)$ 的 $\mathcal V$（至少一个）；
2. **所有**这样的 $\mathcal V$ 都让 $(5b)$ 失败。

到目前为止（[scan_31_layer.py](../../proof/rho1_layer/scan_31_layer.py)、7 个实例）没有找到 ✗；
但样本极小，且构造只覆盖"$A$-不变闭包"这一子类 ✗。

## 如何证明它（若要证）

需要说明：当 $\rho\ge3$ 时，"$\mathcal V$ 让 $(5b)$ 失败"这一条件定义的子簇，**不**包含整个"类型 + $(5a)$"族
（除非该族为空）。目前的工具：$\mathrm{Bad}$ 的仿射性只在 $\rho=2$ 时成立（容器唯一），$\rho\ge3$ 时不成立 ✗。

## 诚实标注

- 本猜想**未证**，也**未被否** ✗✓；
- 支持证据来自小样本（$n\le6$、7 个实例）与固定 $(\mathcal U,\mathcal H)$ 的 200 例测量 ✗；
- 它与已知的否定结果（R7：秩型不变量不决定可行性）**不冲突** ✗：C31 讲的是"存在性"，不是"判据"。

---

## 6. 2026-10-30 更新：找到**候选反例**（但还不是反例）

放大扫描（[scan_31_refute.py](../../proof/rho1_layer/scan_31_refute.py)，$n\in\{6,7\}$、模 $\mathcal J$ 的 $A$-闭包、$\tau$ 方向 20 个）找到
**1 个实例**：$n=6$、$\dim\mathcal J=2$、$\dim\mathcal V=4$、$(\rho,c)=(3,1)$，其中

$$(5a)=\mathrm{True},\qquad (5b)=\ \textbf{False}$$

且该实例上**所有**（20 个方向的）$\tau$ 变体都让 $(5b)$ 失败 ✗。
数据：[candidate_c31_counterexample.json](../../proof/rho1_layer/candidate_c31_counterexample.json)（已独立复核上面的两个布尔值 ✓）。

**为什么它还只是"候选"** ✗：C31 的否证要求"**不存在**任何满足类型 + $(5a)$ 的 $\mathcal V$ 使 $(5b)$ 成立"，
而扫描只检查了"从该 $\mathcal V$ 出发的 20 个 $\tau$ 变体" ✗ ——
类型层 $\{(\mathcal U,\mathcal H)\}$ 是一个 Grassmannian，未被穷尽 ✗。

**要坐实它需要**：证明该实例的整个 (3,1) 型层上 $(5b)$ 恒失败 ✗（等价于"$\mathrm{Bad}$ 覆盖全族"，即专家 Q3 的问题）。
目前没有工具 ✗。

**注记**：这个候选反例**不与** §2 的"200 例中 2% 覆盖"矛盾 ✓（那是固定 $(\mathcal U,\mathcal H)$ 的统计 ✓），
也与 §5 的"7/7 可行"不矛盾 ✓（不同实例 ✓）。
