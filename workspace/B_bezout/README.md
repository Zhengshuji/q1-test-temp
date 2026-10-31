# B_bezout/ —— 不依赖系数判据的 A3 编码（分支 2）

> **任务**：B-1（Bézout 证书 + 次数界）→ B-2（显式 $\exists S\exists U\exists\{g_{ij}\}$）→ B-3（constructibility）。
> **为什么独立**：这条路只用 **minors 的 gcd 判据**（`feasible_by_minors`，§27 已验证的正确判据），
> 不碰已撤回的系数判据（A2 §38）。

## 1. 数学基础

$$U\cap I_\lambda=0\ \ \forall\lambda\in\mathbb C
\iff \operatorname{rank}[U\mid P(\lambda)]=r+t\ \ \forall\lambda
\iff \gcd(f_1,\dots,f_N)\in\mathbb C^\times,$$

其中 $f_i$ 是 $[U\mid P(\lambda)]$ 的全部 $(r+t)$ 阶极大子式，$N=\binom{m}{r+t}$，$\deg f_i\le t$。

**Bézout 证书**：$\gcd=\text{unit}\iff\exists g_i(\lambda)$：
$$\sum_i g_i(\lambda)f_i(\lambda)=1 .$$

## 2. B-1 的验收

| 检查 | 标准 |
|---|---|
| 证书恒等式 | $\sum g_if_i=1$ **精确成立**（有理算术）|
| 与直接判据一致 | 证书存在 $\iff$ `feasible_by_minors` 判可行 |
| 次数界 | 实测 $\deg g_i\le(N-1)\cdot\max\deg f_i$ |
| 非平凡性 | 至少一个实例 $N>1$（否则证书退化成单多项式）|

## 3. 进展

### 2026-11-01：B-1 开始

模块：`tools/verification/bezout_cert.py`（`minors_of`、`gcd_and_certificate`、`degree_bound`、`analyse`）。
脚本：`scripts/b1_certificate.py`（本目录）。

**待记录**：结果表。

---

## 4. B-1 结果（2026-11-01）

脚本：[`scripts/b1_certificate.py`](scripts/b1_certificate.py)，模块 `tools/verification/bezout_cert.py`。

### 4.1 数据

| 实例 | $\dim W/S$ | $\dim H/S$ | $r+t$ | $N$（非零子式数）| 结论 |
|---|---|---|---|---|---|
| c282（$q=4,s=1$）| 5 | 4 | 4 | **1** | 单一子式 |
| c282（一般位置 $U$，5 个）| 5 | 4 | 4 | **1** | 同上 |
| 第二实例（$q=2,s=2$）| 3 | 2 | 3 | **1** | 方阵，只有行列式 |

**与直接判据（`feasible_by_minors`）一致：0 不一致** ✓

### 4.2 **关键发现：$N=1$ 是结构性的**

$N$ 只统计**非零**子式。在 c282 上 $\operatorname{im}P\subseteq H/S$，而 $U\subseteq H/S$，
故 $[U\mid P]$ 的**所有列**都落在 $H/S$ 的坐标子空间里 ⟹ 任何包含"外面那一行"的子式**恒为零** ⟹ 只剩一个。

在第二实例上 $r+t=\dim W/S$ ⟹ 方阵 ⟹ 只有一个最大子式。

$$\boxed{\ \text{在本项目所有已测实例上，gcd 判据退化为\textbf{单个多项式}\ }f(\lambda)\ \text{是否非零常数}\ }$$

### 4.3 对 B-2 的影响（**简化**）

于是 Bézout 证书是**平凡的**（$g_1=1/f_1$），真正的编码是：

$$f(\lambda)=\det[U\mid P(\lambda)]=\sum_{j=0}^{d}c_j(S,U)\,\lambda^j,\qquad
\boxed{\ c_1=\cdots=c_d=0,\quad c_0\ne0\ }$$

即**有限多个多项式方程 + 一个非零条件**——比通用 Bézout 干净得多。

**诚实限制**：我们**没有**找到 $N>1$ 的实例（需要同时满足 $\operatorname{im}P\not\subseteq H/S$ 且 $r+t<\dim W/S$）。
所以"通用 Bézout 版本"**未经检验**；$N=1$ 的结论只覆盖已测实例。

## 5. B-2：显式系统（下一项）

在 $N=1$ 的情形下（本项目已测全部），

$$\exists S\,\exists U:\ \underbrace{S\subseteq D,\ S\subseteq U\subseteq H,\ U\cap G=S}_{\text{线性/秩}},\ \underbrace{c_j(S,U)=0\ (j\ge1),\ c_0(S,U)\ne0}_{\text{系数条件}}$$

其中 $c_j$ 是 $\det[U\mid P(\lambda)]$ 的 $\lambda^j$ 系数，对 $U$ 的 Plücker 坐标**线性**、对 $S$ **多项式**。

