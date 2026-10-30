# $\mathrm{DEC}(q)\in\exists\mathbb R$（chart-free 编码）

**状态**：**证明（纸面）+ 两实例机器验证**。等级标 **[已证-纸面]**（编码构造与规模），
**验证**用下面的两个脚本。

## 1. 命题

给定有理矩阵 $A\in\mathbb Q^{n\times n}$、$C\in\mathbb Q^{p\times n}$（**行满秩**）、$L_0\in\mathbb Q^{r\times n}$
和整数 $q$，判定"是否存在阶 $q$ 的功能观测器"，即是否存在 $d=n-p-q$ 维子空间 $Z\subseteq H=\ker[C;L_0]$ 使

$$(A)\ \operatorname{rank}[Z,AZR_Z]=d,\qquad (S)\ \operatorname{rank}P_\Theta(\lambda)=h\ \ \forall\lambda\in\mathbb C$$

（$P_\Theta(\lambda)=[(\lambda I-A)\mathcal V\mid Z]$、$\mathcal V=\ker[C;CA]$、$h=\dim(\mathcal V+Z)$）的判定问题记作 $\mathrm{DEC}(q)$。

**定理**：$\mathrm{DEC}(q)\in\exists\mathbb R$。

## 2. 编码（专家 QA14 方案，无图卡析取）

记 $v=\dim\mathcal V$、$w=n-p$、$H=\ker[C;L_0]$、$d=n-p-q$，并对 $s=0,\dots,\min(d,v)$ 逐一取析取（$O(n)$ 项）。

### 变量

| 变量 | 尺寸 | 含义 |
|---|---|---|
| $S$ | $n\times s$ | $S=Z\cap\mathcal V$ 的基 |
| $Q$ | $n\times(v-s)$ | $\mathcal V$ 中 $S$ 的补 |
| $Y$ | $n\times(d-s)$ | $Z/S$ 的方向 |
| $K$ | $(v+d-s)\times n$ | 辅助左逆，编码列满秩 |
| $G_A$ | $d\times s$ | $A(S)=[S\,Y]G_A$ |
| $R$ | $q\times w$ | 商映射（$\ker R=\operatorname{im}Z_W$）|
| $J$ | $w\times q$ | $R$ 的右逆 |
| $X_0,\dots,X_{t-1}$ | $t\times q$ 每个 | 左逆证书，$t=v-s$ |

**变量数** $O(n^2)$。

### 约束

1. $K[S\,Q\,Y]=I$（等价于 $[S\,Q]$ 张成 $\mathcal V$、$[S\,Y]$ 张成 $Z$、$Z\cap\mathcal V=S$）；
2. $\operatorname{im}S\subseteq H$、$\operatorname{im}Y\subseteq H$（线性）；
3. $AS=[S\,Y]G_A$ —— 即 $(A)\iff A(S)\subseteq Z$（专家 QA13 的核心引理）；
4. $R Z_W=0$、$RJ=I_q$（商映射与右逆；$Z_W$ 是 $Z$ 在固定基下的坐标）；
5. $\operatorname{rank}(RQ_W)=t$（首项系数满列秩；等价于 $RQ_W$ 有右逆，用辅助矩阵编码）；
6. $X(\lambda)P(\lambda)=I_t$，其中 $P(\lambda)=R(\lambda Q_W-A_WQ_W)$、$\deg X\le t-1$（按 $\lambda$ 的系数逐项相等）。

**方程数** $O(n^2)$，次数 $\le t-1\le n$，系数来自有理输入与有理基变换 ⟹ **比特长度多项式**。

### 为什么充分且必要

- **必要性**：给定可行 $Z$，取 $S=Z\cap\mathcal V$、$Q$ 为补、$Y$ 为 $Z/S$ 的方向，则 1、2 成立；
  3 由核心引理；4 取 $R$ 为商映射；5 由 $\iota$ 列满秩；6 由左逆次数界（$t-1$）。
- **充分性**：给定满足 1–6 的变量，令 $Z=\operatorname{im}[S\,Y]$，则 $Z\subseteq H$、$\dim Z=d$、$Z\cap\mathcal V=\operatorname{im}S$（由 1），
  $(A)$ 由 3，$(S)$ 由 5+6（左逆存在 ⟹ 对每个 $\lambda$ 满列秩）。

## 3. 关键引理（引用）

- **核心引理**（专家 QA13、[c253](../../proof/layer_program/c253_missing_branch.py) 验证）：
  $Z\subseteq\ker C$ 时 $\ker(CAZ)=Z\cap\mathcal V$，故 $(A)\iff A(S)\subseteq Z$。
- **左逆次数界**（专家 QA13、[c254](../../proof/layer_program/c254_left_inverse.py) 4/4 验证）：
  $P(\lambda)=\lambda E-F$、$\operatorname{rank}E=t$、$\forall\lambda$ 满列秩 ⟹ $\exists X$，$\deg X\le t-1$，$XP=I_t$。
  证明用 PBH 可观测性；**注**：由 $X_{t-1}E=0$ 与 $E$ 列满秩可再降到 $t-2$。

## 4. 机器验证记录

| 实例 | 参数 | 点 | 检查 |
|---|---|---|---|
| R17 | $n=8,p=2,q=3,s=2,r=1,t=2$ | 3 个族点 | 结构 7/7 ×3（[c260](../layer_program/c260_encoding_check.py)）；左逆 ✓（[c259](../layer_program/c259_chartfree_full.py)）|
| 第二实例 | $n=6,p=1,q=2,s=3,r=0,t=1$ | 搜索到的可行点 | **10/10**（含 $(S)$ 与左逆，[c264](../layer_program/c264_general_check.py)）|

两个实例结构不同、都有真正可行的见证 ⟹ 编码不是单点巧合。

## 5. 未完成/待补

1. **一般 $n$ 的形式化陈述**尚未写成 Lean；目前是纸面 + 实例验证；
2. $s$ 的析取是 $O(n)$ 项（非指数），但**每个 $s$ 的可行性判定**仍是 ∃R 公式，**不做**多项式时间算法；
3. 比特长度界只写了"多项式"，未给显式常数；
4. 图卡-free 的商映射 $R$ 需要固定 $W$ 的有理基 —— 已写进约束 4，但基变换的比特长度未估。

## 6. 复现

```bash
python proof/layer_program/c260_encoding_check.py    # R17 三个族点
python proof/layer_program/c259_chartfree_full.py    # R17 左逆证书
python proof/layer_program/c264_general_check.py     # 第二实例（10 项）
```
