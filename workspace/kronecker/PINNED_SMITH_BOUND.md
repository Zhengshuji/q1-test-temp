# 矩形秩亏 Smith：位长记账草案

> 2026-11-30。对象是 [PINNED_RANK_STRATIFICATION](PINNED_RANK_STRATIFICATION.md) §5 第 1 项：
> 把"$\delta_j$ 可由确定性 Smith 算法给出"补成带位长记账的引理。
> 本文只做**可以严格写出的部分**（清分母、次数/高度界、素数个数下界），
> 把坏素数判定与重构验证标为待补；**不是**已完成的复杂度定理。

## 1. 输入与清分母

设 $M\in\mathbb Q[t]^{m\times n}$，$\deg M_{ij}\le d$，元素的分子、分母整数绝对值 $\le 2^\tau$。
取公共分母 $D=\operatorname{lcm}$（各元素分母），$M^\ast=D\,M\in\mathbb Z[t]^{m\times n}$。

- $D\le 2^{mn\tau}$，故 $M^\ast$ 的系数高度 $H\le 2^{\tau(mn+1)}$，位长 $\tau'=O(mn\tau)$。
- 每个 $j$ 阶子式满足 $\det M^\ast_{I,J}=D^j\det M_{I,J}$，故
  $$\delta_j(M^\ast)=D^j\,\delta_j(M)$$
  （两边都取首一；首项系数同时乘 $D^j$）。
- 因此只需对 $M^\ast\in\mathbb Z[t]^{m\times n}$ 计算 $\delta_j$，最后按 $D^{-j}$ 还原。

## 2. 次数与高度界（严格）

**引理 1.** $\deg\delta_j\le jd$。

*证明*：$j$ 阶子式是 $j$ 个次数 $\le d$ 的多项式之积的和，次数 $\le jd$；gcd 不增次。$\square$

**引理 2.** 设 $f\in\mathbb Z[t]$ 是某个 $j$ 阶子式，$\deg f\le jd$，系数 $|f_k|\le H_j$。
若 $\delta_j\mid f$（在 $\mathbb Q[t]$ 中）且 $\delta_j$ 首一，则
$$\operatorname{bitsize}(\delta_j)\le jd+\log_2 H_j+O(1).$$

*证明*：Mignotte 界：整系数多项式的整系数因子 $g\mid f$ 满足
$\|g\|_\infty\le 2^{\deg g}\|f\|_\infty$。取 $g$ 为 $f/\operatorname{lc}(f)\cdot$（首一化的因子），
分母由 $\operatorname{lc}(f)$ 控制，位长多 $\log H_j$。$\square$

**推论.** 任一 $j$ 阶子式的系数满足
$|f_k|\le j!\,(d+1)^{j-1}H^j$（排列展开；每个乘积的单个系数至多 $(d+1)^{j-1}$ 项）。
故
$$\operatorname{bitsize}(\delta_j)\le jd+j\tau'+j\log_2(j(d+1))+O(1)
=O\bigl(jd+j\,mn\tau+j\log(j(d+1))\bigr).$$

## 3. 模算法骨架与素数个数

**骨架**（KKS 1987 的确定性框架）：对一组素数 $p$，

1. 约化 $M^\ast\bmod p$ 得 $M_p\in\mathbb F_p[t]^{m\times n}$；
2. 在 $\mathbb F_p[t]$ 上算 Smith 形，取前 $j$ 个不变因子之积 $\delta_{j,p}$；
3. 对 $\delta_{j,p}$ 的系数做 CRT 重构（有理重构），得到 $\delta_j$ 的候选；
4. 用"多数票 + 验证"排除坏素数。

**坏素数.** $p$ 坏，当且仅当 $\operatorname{rank}_{\mathbb F_p(t)}M_p<\rho$，或某个不变因子的首项系数在
$\bmod p$ 下为零。坏素数集合是有限个非零整数的素因子之并：这些整数是某个非零 $\rho$ 阶子式的系数
与各 $\delta_j$ 的首项系数。它们的绝对值 $\le 2^{\operatorname{bitsize}}$，故**不同坏素数的个数**
不超过这些整数的总位长，即 $O\bigl(mn\tau+md\bigr)$（多项式）。

**素数个数.** 要重构分子分母位长 $\le B=O(jd+jmn\tau+j\log(j(d+1)))$ 的有理数，需
$\prod p>2^{2B+1}$。取 $p\le P$，则素数个数
$$O\bigl(B/\log P\bigr).$$
取 $P$ 为与输入位长同阶的多项式（例如 $P=2^{\lceil\log_2 B\rceil+2}$），则素数个数为多项式。

## 4. 各环节的位代价（在 $\S3$ 的素数集固定后）

| 环节 | 代价 |
|---|---|
| 约化 $\bmod p$ | $O(mn\,d\log P)$ 位 |
| $\mathbb F_p[t]$ 上 Smith | $\operatorname{poly}(m,n,d,\log P)$ 位（标准 Euclid 消元；次数 $\le n d$） |
| 每个系数的 CRT | $O(\#P\cdot\log P)$ 位 |
| 有理重构 | $O(B^2)$ 位 |
| 验证 | 待补（见 §5） |

合计在素数集固定后为 $\operatorname{poly}(m,n,d,\tau)$。

## 5. 仍待补的两点（本文不声称）

1. **坏素数的确定性排除**：§3 只给了坏素数个数的上界；"多数票 + 验证"如何在不枚举子式的前提下
   给出确定性证书，需要 KKS 的构造（其 Thm 4.1 的并行算法）或一个显式的验证子程序。
2. **矩形秩亏的降秩处理**：$\rho$ 需先在 $\mathbb Q(t)$ 上算出（Bareiss 无分数消元，位长多项式；
   见 [PINNED_RANK_STRATIFICATION](PINNED_RANK_STRATIFICATION.md) §4 的引用）；
   $j>\rho$ 时 $\delta_j=0$ 直接赋值。降秩输入下 Smith 形在 $\mathbb F_p[t]$ 上的非零不变因子个数
   可能随 $p$ 变化，需与 $\rho$ 对齐后才能逐 $j$ 比较。

## 6. 结论

- 清分母、$\deg\delta_j\le jd$、$\operatorname{bitsize}(\delta_j)$ 的界与素数个数的多项式界
  都可以严格写出（§1–3）。
- 真正未闭合的是**确定性验证**与**降秩对齐**（§5）；这两点决定 §4 的表能否升级为完整的位复杂度定理。

## 7. 相关文件

- [PINNED_RANK_STRATIFICATION.md](PINNED_RANK_STRATIFICATION.md)（$\delta_j$ 分层与 Smith 路线）
- [PINNED_FIXED_SPLITTING.md](PINNED_FIXED_SPLITTING.md)（gcd 分支与位复杂度声明）
- [PINNED_MAIN_THEOREM.md](PINNED_MAIN_THEOREM.md) §5
