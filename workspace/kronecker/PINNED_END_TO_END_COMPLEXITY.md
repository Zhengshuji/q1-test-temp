# 端到端复杂度账本：DEC / OPT / FIND

> 2026-11-30。本文不重复几何与判据的证明，只回答一个问题：
> 给定原始有理矩阵输入，整个算法需要多少次什么规模的精确运算，最终输出的有理见证有多少位？
> 依赖：[主定理](PINNED_MAIN_THEOREM.md)、[固定型判据](PINNED_FIXED_SPLITTING.md)、
> [分裂次数 DP](PINNED_SPLITTING_DP.md)、[秩分层](PINNED_RANK_STRATIFICATION.md)、
> [Smith 记账](PINNED_SMITH_BOUND.md)、[见证提取](PINNED_WITNESS.md)。
> 等级：**[纸面记账]**；本文把已有界组装成一条链，不声称已独立复核。

## 0. 约定

输入 $(A,C,L_0)$ 的有理矩阵，$n$ 为状态维数，$p=\operatorname{rank}C$，$r_0$ 为 $L_0$ 行数，
$\mathcal L$ 为输入位长。全部有理数在每次基变换后**清分母取整**；下文的"高度"指清分母后整数系数的
最大位长。所有界写成 $\operatorname{poly}(\mathcal L)$，显式常数见 §9。

六个模块与六个参数：

$$
(\text{行数},\ \text{列数},\ \text{次数},\ \text{高度},\ \text{调用次数},\ \text{单次位成本}).
$$

## 1. 模块 A：原始预处理

- 计算 $K_0=\ker[C;CA]$ 的有理基 $N$（$n\times k$，$k\le n$）；
- $M=[N\ AN]$（$n\times 2k$），$W_0=\operatorname{row}(L_0M)$（$r_0\times 2k$）。

界：矩阵尺寸 $O(n^2)$，元素为有理数、位长 $\operatorname{poly}(\mathcal L)$；有理消元
$O(n^3)$ 步，单步位成本 $\operatorname{poly}(\mathcal L)$。调用一次。

## 2. 模块 B：最大可行空间与 Kronecker 右块

- 对 $d=0..n$ 求截断核 $\mathscr N_d$（多项式向量，次数 $\le n$，长度 $\le n$）；
- 由 $\mathscr N_d/(\mathscr N_{d-1}+\lambda\mathscr N_{d-1})$ 恢复右块坐标，得 $b,a_1..a_b$，
  且 $b+a_\Sigma\le n$。

界：每个截断核是有理线性系统的解空间，尺寸 $O(n^2)$、次数 $\le n$；共 $O(n)$ 次，单次
$\operatorname{poly}(\mathcal L)$；输出坐标位长 $\operatorname{poly}(\mathcal L)$。

## 3. 模块 C：允许列空间 $V_e$

- $V_e\subseteq\bigoplus_i S_{a_i-e}$，由块结构与 $W_0$ 的线性方程组定义；
- $\dim V_e\le A+b\le n$；基向量由有理消元解出。

界：每个 $V_e$ 的线性系统未知数 $O(n^2)$，位长 $\operatorname{poly}(\mathcal L)$；
$e$ 取 $0..a_{\max}$ 共 $O(n)$ 个，总成本 $\operatorname{poly}(\mathcal L)$。

## 4. 模块 D：前缀 DP

- 状态 $(j,s,e)$：$j\le b$、$s\le a_\Sigma$、$e\le a_{\max}$，故状态数 $O(n^2)$；
- 转移数 $O(n^3)$，每次只查表 + 比较前缀条件。

DP 数据 $g(e),c(e),D(e)$ 由 [秩分层 §4.1](PINNED_RANK_STRATIFICATION.md#41-与-dp-前缀条件的接口)
统一给出：每个 $e$ 一次秩分层，共 $O(n)$ 次，单次 $\operatorname{poly}(\mathcal L)$。

## 5. 模块 E：固定型判定

- 地面集 $\mathcal G$：各 $V_{e_j}$ 的基向量之并，$|\mathcal G|\le\sum_j\dim V_{e_j}\le O(n^2)$；
- 一次拟阵交：增广与独立性查询次数为多项式，查询数 $O(n^2)$；
- 一次查询：$M_S$ 为 $N_0\times h$，$N_0=A+b\le n$、$h\le N_0$，元素次数 $\le n$、高度
  $\operatorname{poly}(\mathcal L)$（[RANK §3.1](PINNED_RANK_STRATIFICATION.md#31-查询子矩阵-m_st-的规模与位长)）；
- 查询的模 $f$ Schur 分支：节点数 $O(n\deg f)\le O(n^2)$，单节点 $\operatorname{poly}(\mathcal L)$
  （[RANK §8](PINNED_RANK_STRATIFICATION.md#8-模平方自由因子的-schur-消元)）；
- 分支树叶子 $\le\deg p\le n^2$，故一次固定型判定为 $\operatorname{poly}(\mathcal L)$。

## 6. 模块 F：见证恢复

- 有界参数收缩：至多 $O(n^2)$ 轮，每轮 $O(n)$ 次固定型判定，共 $O(n^3)$ 次；
- 每次判定由 §5 给出 $\operatorname{poly}(\mathcal L)$；
- 最终有理见证的位长：每轮基变换只乘短整数（$\le 1+\max(1,2D_*)$），
  跨全部轮次只增加 $O(n^2\log(n+2))$ 位；输出 $R$ 的位长 $\operatorname{poly}(\mathcal L)$。

## 7. 三个独立定理

**定理 1（DEC ∈ P）.** 给定 $q$，用 §4 的 DP 算出 $w_{\min}$，比较
$q\ge r_0+w_{\min}-s_0$；总时间 $\operatorname{poly}(\mathcal L)$。

**定理 2（OPT ∈ P）.** 同一 DP 同时给出 $w_{\min}$，故 $q_{\min}=r_0+w_{\min}-s_0$ 可算；
总时间 $\operatorname{poly}(\mathcal L)$。

**定理 3（FIND ∈ FP）.** 由 §6 的收缩恢复 $R$，输出长度与时间均 $\operatorname{poly}(\mathcal L)$；
无解时输出 $\bot$。

三者的共同依赖是 §5 的固定型判定；**DEC/OPT 不需要见证恢复**，FIND 需要 §6 的额外
$O(n^3)$ 次判定。

## 8. 高度不变量（逐阶段）

| 阶段 | 不变量 | 界 |
|---|---|---|
| A | $N,M,W_0$ | $\operatorname{poly}(\mathcal L)$ |
| B | 截断核基、右块坐标 | $\operatorname{poly}(\mathcal L)$ |
| C | $V_e$ 基 | $\operatorname{poly}(\mathcal L)$ |
| D | $g,c,D$（整数/多项式） | $\deg\le n$，系数位长 $\operatorname{poly}(\mathcal L)$ |
| E | $M_S$、Schur 余式 | 次数 $\le n$，标准余式高度 $\operatorname{poly}(\mathcal L)$ |
| F | 见证 $R$ | 位长 $\operatorname{poly}(\mathcal L)$ |

关键点：每次子程序之间**清分母取整**，不把上一阶段的有理分母累乘到下一阶段；Schur 余式每步
归约到 $\mathbb Q[t]/(f)$ 的标准代表（[RANK §8](PINNED_RANK_STRATIFICATION.md#8-模平方自由因子的-schur-消元)）。

## 9. 显式常数与待核项

1. **显式常数**：本文只给 $\operatorname{poly}$ 阶；若要写成可引用的定量定理，需把 $K$、素数个数、
   Schur 节点数、拟阵交查询数写成显式多项式（下一步）。
2. **Storjohann 中间次数界**：[Smith §5](PINNED_SMITH_BOUND.md) 引用 Prop. 7.16 时，"中间矩阵次数
   $O(nd)$"须与原文操作模型逐项对齐。
3. **见证收缩的证书次数**：[PINNED_WITNESS](PINNED_WITNESS.md) 的 $2D_*$ 界依赖"代换
   $u_s=z u_{s-1}$ 保持证书非零"。该论断按字面一般不成立（核含 $2\times2$ 子式，见
   WITNESS 的"基变换后的证书非零性（待核）"节）；在修补前，§6 的 $B+1$ 次界只能算条件成立。

## 10. 后续（按优先级）

1. 不经完整 Smith 形，直接计算最大子式 gcd 的次数（候选：齐次商环公式）；
2. 多个秩查询共享一棵 Schur 分支树（缓存复用）；
3. 最大紧集合 ↔ 唯一最小饱和子丛的几何刻画。

## 11. 相关文件

- [PINNED_MAIN_THEOREM.md](PINNED_MAIN_THEOREM.md)、[PINNED_FIXED_SPLITTING.md](PINNED_FIXED_SPLITTING.md)
- [PINNED_RANK_STRATIFICATION.md](PINNED_RANK_STRATIFICATION.md)、[PINNED_SMITH_BOUND.md](PINNED_SMITH_BOUND.md)
- [PINNED_WITNESS.md](PINNED_WITNESS.md)、[PINNED_DEC_AUDIT.md](PINNED_DEC_AUDIT.md)
