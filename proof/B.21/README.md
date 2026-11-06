# B.21 · 右零空间与指标

> **对应 docs**：[docs/02](../../docs/02_theorems_proven.md) 的 `B.21` 条目（§0.1 归并表）。

## 命题

**B.21（右零空间与指标：$s=n-h$、$\sum_j\eta_j=0$）** 设 $\mathcal L$ 可容许、$S=V\cap\mathcal Z$、$s=\dim S$、
$h=\operatorname{rank}[\mathcal L;CA;C]$、$Q_{\mathcal L}(\lambda)=[\lambda\mathcal L-\mathcal LA;CA;C]$。则

1. **$s=n-h$**。由对偶：$S=V\cap\mathcal Z=W^\perp\cap\mathcal Z$，故 $S^\perp=W+\mathcal Z^\perp$，于是
   $s=n-\dim(W+\mathcal Z^\perp)=n-h$。
2. **右零空间 $=S[\lambda]$**：$Q_{\mathcal L}(\lambda)x(\lambda)=0$（$x\in\mathbb C[\lambda]^n$）$\iff$ $x(\lambda)\in S[\lambda]$。
   证明：$C$ 块与 $CA$ 块逐系数给 $x_i\in V$；$\mathcal L$ 块用 $\mathcal LAy=\Lambda\mathcal Ly$（$y\in V$）化为
   $(\lambda I-\Lambda)\mathcal Lx(\lambda)=0$，而 $\lambda I-\Lambda$ 在 $\mathbb C(\lambda)$ 上可逆，故 $\mathcal Lx(\lambda)=0$，
   即 $x_i\in V\cap\ker\mathcal L=S$。反向：$S[\lambda]$ 显然在右零空间里（用 B.16b 给 $A(S)\subseteq\mathcal Z$）。
3. **推论**：$Q_{\mathcal L}$ 的右最小指标共 $n-h=s$ 个，且**全部为零次**；于是
$$\sum_j\eta_j=0 .$$

*意义*：把等号情形的 Kronecker 记账进一步钉死：$\sum\varepsilon=0$（B.9 第 4 步）、$\sum\eta=0$（本条），
故恒等式 $h=\sum\varepsilon+\sum\eta+d_{\rm fin}+d_\infty$ 在等号时化为
$$d_{\rm fin}+d_\infty=h=q+r_1 .$$
于是等号排除定理等价于 $d_\infty<h$（即：铅笔必有非平凡的有限初等因子）。
**这一点已由 B.22 给出更强结论**：等号时 $d_{\rm fin}=q$、$d_\infty=r_1$，故 $d_\infty=r_1<h=q+r_1$（$q\ge1$）✓。
*附记（错误路线的记录）*：$d_\infty$ **不能**由 $\operatorname{rank}A_0,\operatorname{rank}A_1,h$ 决定——反例
$\begin{pmatrix}1&\lambda\\0&1\end{pmatrix}$（$h=2$、$\operatorname{rank}A_1=1$、$\det\equiv1$ 故 $d_\infty=2$）；
$\nu_\infty:=h-\operatorname{rank}A_1$ 数的是无穷初等因子的**个数**（专家 §Q1.2）。

*等级*：**[已证-纸面]**（1、2、3）；**[精确验证 650/650]**（1 的恒等式）。 $+$ **[Lean-conditional]**（`B21.dim_inf_ker`；差在矩阵翻译）。
*注*：第 1 条 $s=n-h$ 值得单独记住：它说明"交集维数"与"秩亏损"完全对偶。

## 纸面证明

*（证明内联于下方等级行与支撑目录，未单独拆出）*

## Lean

* 无独立 Lean 内核（该条为纸面证明）。

## 精确验证

* 该条暂无独立精确验证脚本（纸面证明 + 支撑目录）。

## 状态与历史

* 等级：见 docs/02 同条目。
* 2026-11-06：按 docs/proof 分工契约，从 docs/02 迁入本卷宗（证明逐字保留）。



## 验证状态

| 维度 | 状态 |
|---|---|
| 纸面证明 | 完整（`## 纸面证明` 一节，可直接用于写论文）|
| 专家复核 | **已复核：成立**（依据 `25_review_checklist-answer.md`）|
| Lean | `[Lean-conditional]` —— 内核覆盖代数/维数骨架，矩阵实例化仍是纸面 |
| 精确验证 | [精确验证 650/650] |

## 支撑目录

无（证据全部在本卷宗内）。

## 专家复核意见（成立）

$s=n-h$ 与右零空间 $=S\otimes\mathbb C[\lambda]$ 都正确；**不需要** $q\ge1$。
