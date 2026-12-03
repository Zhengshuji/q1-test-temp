# 端到端复杂度账本：DEC / OPT / FIND

> 2026-11-30。本文不重复几何与判据的证明，只回答一个问题：
> 给定原始有理矩阵输入，整个算法需要多少次什么规模的精确运算，最终输出的有理见证有多少位？
> 依赖：[主定理](PINNED_MAIN_THEOREM.md)、[固定型判据](PINNED_FIXED_SPLITTING.md)、
> [分裂次数 DP](PINNED_SPLITTING_DP.md)、[秩分层](PINNED_RANK_STRATIFICATION.md)、
> [Smith 记账](PINNED_SMITH_BOUND.md)、[见证提取](PINNED_WITNESS.md)。
> 等级：**[纸面记账]**；本文把已有界组装成一条链，不声称已完成内部闭合审查。

[位复杂度收尾](PINNED_BIT_CLOSURE.md)给出从原始行满秩模型到输出的统一记账，并用从初始矩阵重算加边子式的办法复核异常点复杂度。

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

- 状态槽位 $(j,s)$：$j\le b$、$s\le a_\Sigma$，仅保存最大可达末项 $e$，故槽位数 $O(n^2)$；
- 转移数 $O(n^3)$，每次只查表 + 比较前缀条件。

DP 数据 $g(e),c(e),D(e)$ 由 [秩分层 §4.1](PINNED_RANK_STRATIFICATION.md#41-与-dp-前缀条件的接口)
给出。每个 $e$ 用全矩阵算最低秩，用同一一般标架的两张图算饱和次数。共 $O(n)$ 层，每层位成本为 $\operatorname{poly}(\mathcal L)$。

## 5. 模块 E：固定型判定

- 地面集 $\mathcal G$：各 $V_{e_j}$ 的基向量之并，$|\mathcal G|\le\sum_j\dim V_{e_j}\le O(n^2)$；
- **拟阵交实例数**：一般频率测试、无穷远测试、$k$ 个复制标签的紧集合测试、有限异常频率的分支测试，
  共 $Q_{\rm MI}=O(k+\deg p+1)$ 个实例；
- **每个实例**：地面集 $N=|\mathcal G|=O(n^2)$；增广至多 $\operatorname{rank}\le n$ 轮，
  每轮在已选 $O(n)$ 列与 $O(n^2)$ 个候选之间做 $O(n^3)$ 次交换测试，故每实例
  $O(n^4)$ 次独立性查询（$O(N^3)=O(n^6)$ 只是更松的旁注，不再采用）；
- **每次查询**：求值矩阵 $M_S\in\mathbb Q[t]^{b\times h}$（$b=\operatorname{rank}E$、$h\le b$），
  元素次数 $\le n$、高度 $\operatorname{poly}(\mathcal L)$
  （[RANK §3.1](PINNED_RANK_STRATIFICATION.md#31-查询矩阵系数空间与纤维空间)）；
- **每查询的 Schur 分支**：节点数 $O(n\deg f)\le O(n^2)$，单节点 $\operatorname{poly}(\mathcal L)$
  （[RANK §8](PINNED_RANK_STRATIFICATION.md#8-模平方自由因子的-schur-消元)）。

层次化计数（不要把不同层混成一个"查询数"）：

| 层次 | 计数 |
|---|---|
| 拟阵交实例 | $O(k+\deg p)$ |
| 每实例独立性查询 | $O(n^4)$（增广 $\le n$ 轮 × 每轮 $O(n^3)$ 交换测试） |
| 每查询 Schur 节点 | $O(n\deg f)=O(n^2)$ |
| 每 Schur 节点 | $\operatorname{poly}(\mathcal L)$ 位 |

合计：$Q_{\rm ind}=O((k+\deg p)\,n^4)$。用粗界 $\deg p\le n^2$ 得 $O(n^6)$；
用结构化界 $\deg p\le A\le n$ 得 $O(n^5)$。一次固定型判定的位成本再乘每查询的
Schur 节点与单节点成本，仍为 $\operatorname{poly}(\mathcal L)$。

## 6. 模块 F：见证恢复

- 有界参数收缩：至多 $O(n^2)$ 轮，每轮 $O(n)$ 次固定型判定，共 $O(n^3)$ 次；
- 每次判定由 §5 给出 $\operatorname{poly}(\mathcal L)$；
- 最终有理见证的位长：每轮基变换只乘短整数（$\le 1+\max(1,2D_*)$），
  跨全部轮次只增加 $O(n^2\log(n+2))$ 位；输出 $R$ 的位长 $\operatorname{poly}(\mathcal L)$。

## 7. 三个独立定理

三种行数约定必须分开陈述（不能把行槽公式推广到原始行满秩模型）：

- **DEC$_{\rm slot}$**：行槽模型；给定 $q$，用 §4 的 DP 算 $w_{\min}$，比较
  $q\ge r_0+w_{\min}-s_0$；
- **DEC$_{\rm full\text{-}row}$**：原始行满秩；给定 $q$ 需检查
  $q-\kappa\le\dim W\le s_0+q-r_0$（只比较最小维数不够）；
- **DEC$_{\rm out\text{-}indep}$**：先查固定行模 $\operatorname{row}C$ 独立，然后在相同区间测试中把 $\kappa$ 换成 $\kappa-p$。

**定理 1（DEC$_{\rm slot}$/DEC$_{\rm full\text{-}row}$/DEC$_{\rm out\text{-}indep}$ ∈ P）.**
三种约定分别按上面的判据，总时间 $\operatorname{poly}(\mathcal L)$。

**定理 2（OPT ∈ PO）.** 同一 DP 给出 $w_{\min}$；三种约定各自的 $q_{\min}$ 可算，
总时间 $\operatorname{poly}(\mathcal L)$。

**定理 3（FIND ∈ FP，定性）.** 由 §6 的收缩恢复 $R$，输出长度与时间均 $\operatorname{poly}(\mathcal L)$；
无解时输出 $\bot$。完整四步（判定器、每轮多项式候选、位时间、恢复）见
[WITNESS §FIND ∈ FP](PINNED_WITNESS.md)；收缩的正确性依赖
[PINNED_HYPERPLANE_RESTRICTION](PINNED_HYPERPLANE_RESTRICTION.md) 的引理 1（超平面因子计数），
不再依赖已失效的 $u_s=z u_{s-1}$ 代换。定量 $T\le Cn^{17}H_0^2$ 不在此定理内。

三者共同使用几何对应与 §4 的 DP。DEC 和 OPT 计算前缀数据后即可通过提升区间给出结果。只有 FIND 的有理选列需要 §5 的一般固定型判定器，至多调用 $O(n^3)$ 次。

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

## 9. 固定型判定的粗调用界

1. **显式常数**：本文只给 $\operatorname{poly}$ 阶；若要写成可引用的定量定理，需把 $K$、素数个数、
   Schur 节点数、拟阵交查询数写成显式多项式（下一步）。当前能写出的粗界（结构化 $\deg p\le n$）：
   $$T_{\mathrm{Schur,\ fixed}}=O\left(\underbrace{n}_{\text{实例}}\cdot\underbrace{n^4}_{\text{每实例查询}}\cdot
   \underbrace{n^2}_{\text{每查询 Schur 节点}}\cdot C(\mathcal L)\right)
   =O\bigl(n^7\,C(\mathcal L)\bigr),$$
   其中 $C(\mathcal L)$ 是单节点（一元 gcd、模逆、余式）的位成本，$C(\mathcal L)=\operatorname{poly}(\mathcal L)$；
   用粗界 $\deg p\le n^2$ 则换成 $O(n^{8}C(\mathcal L))$。这两式估计一次固定型判定的 Schur 部分。FIND 的这一部分还要乘至多 $O(n^3)$ 次调用（$O(n^{10})$ / $O(n^{11})$），并另外计入预处理、DP、有理秩与最后恢复。
   **定量版本待补证**：$T\le Cn^{17}H_0^2$ 的逐项核算见 [位复杂度收尾](PINNED_BIT_CLOSURE.md#显式常数level-12026-12-01)，
   目前是待核定的定量命题（模 Schur 全矩阵更新等未计入）；定性 $\operatorname{poly}(\mathcal L)$ 已由
   [WITNESS §FIND ∈ FP](PINNED_WITNESS.md) 给出。
2. **完整 Smith 计算**属于备选实现。主路径的次数由商环秩取得，异常频率由加边子式或模 Schur 处理。主算法位界无需核对完整 Smith 算法的中间次数。
3. **见证收缩的证书次数**：已由 [PINNED_HYPERPLANE_RESTRICTION](PINNED_HYPERPLANE_RESTRICTION.md)
   的引理 1 修补（单块超平面 + 因子计数）。旧代换 $u_s=z u_{s-1}$ 的反例保留在
   [PINNED_WITNESS](PINNED_WITNESS.md) 作记录。

## 10. 可选实现改进

多个秩查询共享一棵 Schur 分支树可作为缓存改进。当前位界按每次查询独立计算。

## 11. 相关文件

- [PINNED_MAIN_THEOREM.md](PINNED_MAIN_THEOREM.md)、[PINNED_FIXED_SPLITTING.md](PINNED_FIXED_SPLITTING.md)
- [PINNED_RANK_STRATIFICATION.md](PINNED_RANK_STRATIFICATION.md)、[PINNED_SMITH_BOUND.md](PINNED_SMITH_BOUND.md)
- [PINNED_WITNESS.md](PINNED_WITNESS.md)、[PINNED_DEC_AUDIT.md](PINNED_DEC_AUDIT.md)
