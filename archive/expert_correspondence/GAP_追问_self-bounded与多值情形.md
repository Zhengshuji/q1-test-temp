# 追问：self-bounded 的定义原文；以及多值情形下 Gap 1 的论证

> 上一份文档 [GAP_两个缺口_给专家.md](GAP_两个缺口_给专家.md) 收到了回复，很有帮助——
> **PBH/循环向量的框架与我的独立推导一致**（我已把它写成引理，见 §2）。
>
> 但还有三处需要**具体的定理陈述或原文**，否则无法推进。本文只问这三件事。
>
> 日期：2026-10-22

---

## 0. 一句话背景（假设你已读过上一份文档）

$$(b)\iff\text{Krylov 满秩}\iff l\ \text{是}\ \Lambda^{\mathsf T}\ \text{的循环向量}$$

$$l\notin H_i:=(\lambda_iI-\Lambda)(\mathcal A)\quad\text{对}\ \Lambda\ \text{的每个特征值}\ \lambda_i$$

---

## 1. 🆕 我方的新结果（供你判断）

**我们证出了**（这一步是新的，回复里没有）：

$$\boxed{\ 0\ \textbf{必是}\ \Lambda\ \text{的特征值}\ }$$

*证明*：$\Lambda=(I-\sigma)\circ(\cdot A')|_{\mathcal A}$，$\ker(I-\sigma)=S$。考虑
$$\Psi:\mathcal A\to\mathbb{R}^d/S,\quad v\mapsto[vA'] .$$
$$\dim\ker\Psi\ \ge\ \dim\mathcal A-\dim(\mathbb{R}^d/S)=(d+1-p)-(d-p)=1 .$$
故 $\exists\,0\ne v\in\mathcal A$ 使 $vA'\in S$，即 $\Lambda v=0$。$\blacksquare$

**数值**：10/10 个实例，$\operatorname{charpoly}(\Lambda)$ 的常数项全为 $0$。

$$\Longrightarrow\ (b)\ \text{在}\ \lambda=0\ \text{处的要求是一个\textbf{具体的超平面条件}}:\quad l\notin\Lambda(\mathcal A) .$$

**这是我们现在想攻的点**（比一般循环性窄）。如果你知道这条的现成判据，请直接指出。

---

## 2. ❓ 问题 A：self-bounded 的**定义原文**与"唯一最小元"的定理

回复里提到 Basile–Marro 的 **self-bounded controlled invariant subspaces**。我查了
Willems 1981、Karcanias–Vafiadis 1993、Malabre–Zou（IFAC）以及若干二手材料，**但拿不到确切定义**
（书是付费的；能打开的 PDF 都是 HTML 错误页）。所以请给：

> **(A1)** self-bounded（相对某个 $\mathcal K$）的**定义式**，例如是否为
> $$\mathcal V\cap(\mathcal B+\mathcal A\mathcal K)=\mathcal V\cap(\mathcal B+\mathcal A\mathcal V)\ ?$$
> **(A2)** 你所说的"经典结论"的**准确陈述 + 出处**（作者、年份、定理号），特别地：
> 在 $\{\mathcal V:\ \mathcal J\subseteq\mathcal V\subseteq\mathcal K,\ \mathcal V\ \text{controlled invariant}\}$ 中，
> **最小元是否唯一存在**？若是，给出**构造算法**。

**为什么问**：如果我们的 $\mathcal A$（$\dim=d+1-p$、$|\mathcal A\cap S|=1$）是该意义下的最小元，
那么 $\Lambda$ 就有了**规范形式**，$l$ 的循环性就可能直接算出。

---

## 3. ❓ 问题 B：多值情形（$\mathcal A\cap S\ne0$）下 Gap 1 的论证

回复指出"$\mathcal A\cap S\ne0$ 时 $\Lambda_{\mathcal A}$ 是多值的，多值性正是 $(b)$ 能成立的根源"——**这一点我完全同意**，
它也正是我卡住的地方。但回复随后说"非饱和 lift 自由度不足 ⟹ 必然退化到 $\rho=1$"，这一步**没有给出论证**。

> **(B1)** 请给出这条的**精确陈述**：是"$\mathcal A+S\ne\mathbb{R}^d$ 且存在解 ⟹ 存在 $\rho=1$ 的解"吗？
> **(B2)** 如果是，**证明的关键一步是什么**？（哪条不等式/哪个特征值/哪个维数计数？）
> 如果它其实是**未解决的**（我查 Willems 1981 与 Karcanias–Vafiadis 1993 都把最小维数列为 open），
> 也请直说——那对我同样是重要信息。

---

## 4. ⚠️ 两处我认为需要更正的地方

**4.1 关于"利用 $L_0$ 的通用性"**

$L_0$ 是**输入**（给定实例），不是可设计参数。我要的上界必须对**每个**可行实例成立；
而特殊实例（P7 分支）恰恰落在薄集上。所以

$$\text{"对几乎所有 }L_0\ \text{成立"}\ \not\Longrightarrow\ \text{"对给定的 }L_0\ \text{成立"}$$

如果我的理解有误（例如你认为 $L_0$ 可在某个族里取一般位置），请指出。

**4.2 关于"坏集测度为零 ⟹ 成立"**

"坏集测度为零"的前提是它**不等于全集**；而"不等于全集"正是要证的（需要**一个**好点）。
这一步是循环的，除非能给出该多项式**不恒为零**的论证——而那需要一个显式见证。

---

## 5. 我能提供的验证条件（便于你回答）

- 规模：$n\le10$、$d\le5$、$p\le3$；
- 我有**精确有理数**脚本，给一个具体例子（$A,C,L_0$ 的整数矩阵）我一秒判定 $(5a)\wedge(5b)$；
- 也能判定 Krylov 满秩、$\operatorname{charpoly}(\Lambda)$、$l\notin\Lambda(\mathcal A)$ 等所有中间量。

$$\textbf{所以：任何可检验的陈述（定义、定理、反例、条件）我都能立刻核对}$$

---

## 附：三份相关文档

| 文档 | 内容 |
|---|---|
| [GAP_两个缺口_给专家.md](GAP_两个缺口_给专家.md) | 初版（两个 gap 的完整陈述）|
| [proof/T_Gap1_非饱和lift.md](proof/T_Gap1_非饱和lift.md) | Gap 1 的自足说明 + 文献查证 |
| [proof/U_Gap2_上界存在性.md](proof/U_Gap2_上界存在性.md) | Gap 2 的显式构造 + PBH 条件 + §4.1 的 $0\in\operatorname{spec}\Lambda$ |
