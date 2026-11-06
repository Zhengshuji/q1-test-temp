# B.17 · 永久核与商铅笔

> **对应 docs**：[docs/02](../../docs/02_theorems_proven.md) 的 `B.17` 条目（§0.1 归并表）。

## 命题

**B.17（永久核与商铅笔判据；专家 2026-11-04 §2.1/§5 给出，本项目核验）** 设 $\mathcal L$ 满足 $(5a)$、
$\mathcal Z=\ker[C;\mathcal L]$、$S=V\cap\mathcal Z$、$N_{\mathcal Z}(\lambda)=T_{\mathcal Z}-\lambda J_{\mathcal Z}$。则

1. **永久核**：$S\subseteq\ker N_{\mathcal Z}(\lambda)$ 对**一切** $\lambda$ 成立；
2. **商判据**：
$$(5b)\ \text{成立}\iff\ker N_{\mathcal Z}(\lambda)=S\ \ \forall\lambda
\iff \overline N_{\mathcal Z}(\lambda):V/S\to X/\mathcal Z\ \text{对一切}\ \lambda\ \text{单射};$$
3. **可计算形式**：取 $V'$ 为 $S$ 在 $V$ 中的补（$\dim\rho=\dim V-s$）、$P_{\mathcal Z}$ 满足 $\ker P_{\mathcal Z}=\mathcal Z$，则
$\overline N_{\mathcal Z}(\lambda)$ 的矩阵为 $P_{\mathcal Z}(A-\lambda I)V'$（$(n-d)\times\rho$），它对**一切有限** $\lambda$ 单射
$\iff$ 其 $\rho$ 阶极大子式的 gcd 为**非零常数**（$\rho=0$ 时条件空、自动可行）。

## 纸面证明

*证明*：1. $x\in S$ 时 $x\in\mathcal Z$ 给 $J_{\mathcal Z}x=x+\mathcal Z=0$；由 B.16b 的 $(5a)\Rightarrow A(S)\subseteq\mathcal Z$ 给
$T_{\mathcal Z}x=Ax+\mathcal Z=0$；故 $N_{\mathcal Z}(\lambda)x=0$。
2. 由 B.16(c)，失败 $\iff\exists\lambda:\ker N_{\mathcal Z}(\lambda)\not\subseteq S$；而 1 说 $S\subseteq\ker$ 恒成立，
故 $\neg$失败 $\iff\ker N_{\mathcal Z}(\lambda)=S\ \forall\lambda$。又 $\ker\overline N_{\mathcal Z}=\ker N_{\mathcal Z}/S$，
故"核 $=S$"$\iff$"$\overline N_{\mathcal Z}$ 单射"。
3. 多项式矩阵在一切有限 $\lambda$ 上单射 $\iff$ 极大子式无公共有限根 $\iff$ gcd 为非零常数（行列式因子论证）。
**注意**：这与"法秩满"**不同**（专家 2026-11-04 §2.2）：法秩满只排除**一般** $\lambda$ 的掉秩，不排除有限个 $\lambda$。$\square$


*意义*：这是**统一所有 $s$ 层的一条判据**——$s=0$ 时退化为 $N_{\mathcal Z}$ 本身，$s=\dim V$ 时条件空；
它取代了"$s>0$ 时必须用核判据"的分情形叙述（专家 §2.1 的更正）。

## Lean

* 等级行引用的 Lean 声明：`Criterion.permanent_kernel`、`Criterion.ker_eq_iff`
* 差在哪里：见等级行括注（内核一般只覆盖代数/维数骨架，矩阵实例化多为纸面）

## 精确验证

* `tools/verification/quotient_pencil.py`

## 状态与历史

*等级*：**[已证-纸面]** $+$ **[Lean-conditional]**（`Criterion.permanent_kernel` 永久核、`Criterion.ker_eq_iff` 判据的核形式；差在"诱导映射 $W/S\to W$ 单射"的商空间表述）$+$ **[精确验证]**（**1513/1513** 个随机可容许 $(\mathcal Z,q)$ 样本上"商铅笔单射"与 B.12 可观性判据完全一致，`tools/verification/quotient_pencil.py`）。
* 2026-11-06：按 docs/proof 分工契约，从 docs/02 迁入本卷宗（证明逐字保留）。



## 验证状态

| 维度 | 状态 |
|---|---|
| 纸面证明 | 完整（`## 纸面证明` 一节，可直接用于写论文）|
| 专家复核 | **已复核：成立**（依据 `25_review_checklist-answer.md`）|
| Lean | `[Lean-conditional]` —— 内核覆盖代数/维数骨架，矩阵实例化仍是纸面 |
| 精确验证 | [精确验证] |

## 支撑目录

无（证据全部在本卷宗内）。

## 专家复核意见（成立）

永久核只用 $(5a)$；$(5b)\iff\ker N_Z(\lambda)=S\ \forall\lambda$ 的等价由精确失败判据得到。
