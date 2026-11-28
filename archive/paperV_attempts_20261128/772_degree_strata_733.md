# 772 次数分层：733 族的层表与"厚"证据

> 2026-11-28。W1 的第一个数据点：把 12 号方案的 A1（次数分层）落到一个具体实例上，检验"好集是厚还是薄"。
> 状态：**[精确验证]**（单个见证在原矩阵上的秩与 gcd 断言）+ **[初步验证]**（343 点网格，只能筛假）。
> **2026-11-28 后续**：本文的"厚/薄"问题已由 [773](773_generic_gcd_dichotomy.md) 证成判据（可行 $\iff$ generic gcd $=1$）；本文的网格部分从此只作**初步验证**使用，不再作为"733 属厚"的证据——那一条现在由 773 的定理 + 证书给出。

## 目标

12 号方案把 q1 的内层问题写成

$$\exists\theta\in\mathcal F_U:\ \gcd_\lambda(f_1,\dots,f_m)=1,$$

并提出二分：好集是**开稠密**（则 PIT/随机化路线可行），还是只落在**低次数层**（则薄集，可作 gadget 底座）。本文用一个已知可行、数据完全显式的实例（733）测这个二分。

**注意区分两件事**（765 的教训）：
- **结构性跌落**：某个 $d'$-子式的 $\lambda^{d'}$ 系数恒为零（由 $H$ 本身决定），与 $\theta$ 无关；
- **参数性跌落**：系数随 $\theta$ 变化而在某些点归零，导致 Resultant/Sylvester 特化失效。

只有后者才会让"好集"变成薄集。

## 设想与理由

733：$n=4$、$k=2$、$q=3$、$N$ 前两坐标、$Z'=\begin{bmatrix}1&2\\1&1\end{bmatrix}$、$W=e_3e_1^{\mathsf T}$、$T=S=\operatorname{span}\{e_1\}$、$d'=2$、$a=1$。此时 $\mathcal F_U=T^q\cong\mathbb C^3$，$\theta=(s_1,s_2,s_3)$ 就是 $G'$ 的三行。

因为 $H$ 的前两行成比例（$(2,2)$ 与 $(-1,-1)$），对应 2-子式的 $\lambda^2$ 系数应该恒为零——于是这个实例**天然落在低次数层**。问题于是变成：这一层里好集是开的还是薄的？

## 做法

证书脚本 [certificates/deg_strata_733.py](../certificates/deg_strata_733.py)（sympy，全有理/整数精确算术）：

1. 先断言不变量：$\dim\ker[C;CA]=2$、$LN=H$、$H_A=ZH$、$\operatorname{rank}H=2$；
2. **(5a)/(5b) 在原始矩阵上验**（不是只在压缩形式里）：$\operatorname{rank}[LA;L;CA;C]=\operatorname{rank}[L;CA;C]$；原铅笔 $[\lambda L-LA;CA;C]$ 的全部 $4\times4$ 子式 $\gcd=1$；
3. 计算三个 2-子式的次数向量与 $\gcd$ 的次数；
4. 断言 $\lambda^2$ 系数与 $\theta$ 无关；对 $\theta\in\{-3,\dots,3\}^3$ 的 343 个点算层与 $\gcd$；
5. 负控制：把 $H$ 的 $(2,2)$ 项改掉（`--mutate`），证书必须失败。

## 进展

```
PASS  (5a) rank[LA;L;CA;C] = rank[L;CA;C];  (5b) compressed gcd = 1
      (5b) original pencil gcd = 1
witness degree vector = (1, 2, 2)  (max possible is (2,2,2))
lambda^2 coefficients = [0, -2, 1]
  = the three 2x2 minors of H; one vanishes identically
grid |s_i|<=3 (343 points): gcd constant 322, not constant 21
degree vectors seen: {(1, 2, 2): 322, (-1, 2, 2): 21}
G=0: first minor identically zero; gcd degree = 2 (infeasible)
```

三条读数：

1. **733 的见证层是 $(1,2,2)$，不是 $(2,2,2)$**：第一个子式的 $\lambda^2$ 系数恒为零（= $H$ 的对应 2-子式），这是**结构性**跌落，与 $\theta$ 无关；脚本断言了三个 $\lambda^2$ 系数在四个不同 $\theta$ 下完全相同。
2. **网格上 322/343 可行**（**[初步验证]**，不是证据）：21 个失败的**恰好**是第一个子式恒等于零的那层（次数 $-1$）。这只说明"采样没碰到反例"，不能当结论——真正把这条变成定理的是 [773](773_generic_gcd_dichotomy.md) 的 generic-gcd 判据（本条实例的 $\deg g=0$ 已由证书精确算出）。
3. **$G=0$ 不可行**（$\gcd$ 次数 2），是退化层里的点，与 2 一致。

## 最终结论

- 733 的**命中判据**是 $\deg_\lambda g=0$（773 的定理），不是网格比例；
- 733 的跌落是**结构性**的（由 $H$ 的秩亏决定，$\theta$ 不动它），因此不与 773 的"特化不跌落"冲突；
- 343 点网格（**[初步验证]**）与定理一致，但**不作为**任何结论的依据。

**范围**：一个实例的精确检查（**[精确验证]**）+ 343 点网格（**[初步验证]**）；本文不主张任何一般命题。

## 放弃原因（若失败）

不适用（未放弃）。

## 残留价值

- 733 此前只在压缩形式下验证；本证书把 $(5a)/(5b)$ 在**原始矩阵**上重验了一遍（秩 + 原铅笔的 $\gcd$），并把"结构性 vs 参数性跌落"这个区分写成了可执行断言（$\lambda^2$ 系数 $\theta$-无关）。
- 这个区分解释了为什么 733 的见证可以落在非最大次数层而不违反 773：跌落发生在 $f_*$ 之外（$f_*$ 仍抓着常数首项系数）。

## 相关文件

- [certificates/deg_strata_733.py](../certificates/deg_strata_733.py)
- [773](773_generic_gcd_dichotomy.md)（判据）、[733](733_counterexample_d_gt_t.md)、[765](765_B_bezout_interface.md)、[768](768_FU_affine_geometry.md)
- [12 号方案](../../../support/project_management/12_next_stage_plan.md)

## 状态

- 见证在原矩阵上的 $(5a)/(5b)$：**[精确验证]**（含负控制）；
- 343 点网格：**[初步验证]**（只能筛假）；
- [772](772_degree_strata_733.md) 的"733 属厚"：已由 [773](773_generic_gcd_dichotomy.md) 的定理取代，不再是猜想也不是采样结论。
- "结构性 vs 参数性跌落"：**[整理]**（区分本身是定义性的）；
- 下一步：764 已由 773 的证书覆盖；638 的层表（$a=0$ 单点）可不再做（773 已说明它与判据无关）。
