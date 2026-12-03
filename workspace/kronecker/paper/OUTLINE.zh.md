# 论文提纲（中文稿）

> **维护规则**：英文 `.tex` 定稿后是唯一事实源；本文件按同节序、同定理/公式编号维护。
> 英文改动必须在同一 commit 同步本文件，或在文件顶部标 `[stale]`；本文件不得声称比英文稿更强的结论。
> 当前阶段：**只有中文提纲**，`.tex` 尚未开始（见 [README](README.md)）。

## 0. 题目与定位（候选）

- 题目候选：
  - *Minimum-order functional observers in polynomial time: a Kronecker approach*
  - 中文：*最小阶函数观测器的多项式时间判定与构造：Kronecker 方法*
- 定位：算法/复杂度论文；回答 q1 的算法侧（候选 $q1\in P$）。
- 与 Paper I / Paper II / Paper V 的关系：沿用其行对模型与阶数约定；本文补"DEC/OPT/FIND 的确定性多项式位时间"。
  引用按参考文献处理（只写篇名，不写仓库路径）。

## 1. 引言

1.1 q1 问题：$(A,C,L_0)$、$\mathcal L=[L_0;R]$、$(5a)/(5b)$、最小阶 $q_{\min}$、NP-hard 问题。
1.2 已知：Paper I 的判定与上界、Paper II 的最小阶/谱下界/紧性、Paper V 的纤维结构。
1.3 本文贡献（候选）：
  - **定理 A（DEC）**：给定总阶 $q$，判定是否存在可行 $\mathcal L$；
  - **定理 B（OPT）**：求最小阶 $q_{\min}$；
  - **定理 C（FIND）**：输出最小阶与有理 $R$，并给出 $(5a)/(5b)$ 的验证证书；
  - 三者均为确定性多项式位时间（位长 $\mathcal L$ 的多项式）。
1.4 方法概览：压缩到右块 → 子丛列表示 → 固定型 Hall 判据 → DP → 拟阵交/缩列恢复见证。
1.5 组织。

## 2. 预备

2.1 记号：$A,C,L_0$、$M=[N\ AN]$、$\mathcal O$、$W_0$、$s_0,r_0,\kappa$、右块 $\mathcal O(a_i)$、
$\rho$、$a_\Sigma,b$、$E,F,\mathcal K$、$V_e$、$g,c,D_{\det}$。
  - 记号表只收全局符号；局部量在陈述处定义。
2.2 行对模型与三种阶数约定（行槽 / 行满秩 / 输出独立）；阶数单调性不跨约定使用。
2.3 压缩：$K_0=\ker[C;CA]$、$N$ 的列基、$M$、$W_0=\operatorname{row}(L_0M)$。
2.4 标准块与有理坐标（截断核链、$H/G$ 两条箭头、$ZS=L_0M$）。

## 3. 最大可行空间与右块（§2）

- 命题 3.1：每个可行 $W$ 都在右块中（Kronecker 投影论证）。
- 命题 3.2：$W_{\max}=\rho(\mathcal O)$；可行 $L$ 的行都在 $\mathcal O$ 中（直接从 $(5a)/(5b)$ 在 $V/\mathcal O$ 上的论证）。
- 命题 3.3：块重数 $m_a=d_{a+2}-d_{a+3}$；$\sum a m_a=\dim\mathcal O-\dim S_2$、$\sum(a+1)m_a=\dim\mathcal O-\dim S_2+d_3$。
- 证明位置：[PINNED_ORIGINAL_DEC](../PINNED_ORIGINAL_DEC.md)、[MAIN §2](../PINNED_MAIN_THEOREM.md)。
- 证据等级：已证（纸面）；Lean 未覆盖。

## 4. 子丛列表示（§3）

- 命题 4.1：可行 $W$ 的对偶给出 $\phi:E\to F$，$H^0(\phi)$、$H^0(\phi(-1))$ 满射。
- 命题 4.2：$F=\bigoplus_i\mathcal O(d_i)$，$d_i\ge0$ ⟹ $F$ 由全局截面生成 ⟹ $\phi$ 逐点满射。
- 命题 4.3：$\mathcal K=\ker\phi=\bigoplus_j\mathcal O(e_j)$，$e_j\ge0$；$H^1(\mathcal K)=H^1(\mathcal K(-1))=0$。
- 命题 4.4：$\dim W=a_\Sigma+b-\sum_j(e_j+1)$；逆向嵌入恢复可行 $W$。
- 证明位置：[MAIN §3](../PINNED_MAIN_THEOREM.md)、[GEOMETRY_CLOSURE](../PINNED_GEOMETRY_CLOSURE.md)。
- 证据等级：已证（纸面）；Lean 未覆盖（Mathlib 无 P¹ 丛上同调）。

## 5. 固定分裂型判据（§4）

- 定义：$V_e$、$g(J)$、Hall 条件、紧集合、最大紧集合 $B$。
- 定理 5.1（判据）：固定分裂型可行 ⟺ 逐点 Hall + $B$ 的固定列处处独立。
- 证明一（关联集维数）：支撑 $J'$ 的坏参数投影闭包余维 $\ge1$；有限并仍真闭；有理点。
- 证明二（超越次数）：$\mathbb Q(\mathbf u)$ 上的代数独立性。
- 边界例：单标签 $\langle X,Y\rangle$（H2 失败）；$\langle(X^2+Y^2,0),(0,X^2+Y^2)\rangle$（$[1:\pm i]$ 处 H1 失败）。
- 证明位置：[FIXED_SPLITTING](../PINNED_FIXED_SPLITTING.md)、[SELECTION_PROOF](../PINNED_SELECTION_PROOF.md)。
- Lean：`PinnedTightSets`、`PinnedRado.rado`、`PinnedRankSurplus`、`PinnedExceptional`（核心组件；充分性判据整体未 Lean）。

## 6. 动态规划（§5）

- 命题 6.1：嵌套 $V_e$ 的点值像成旗，子集和 = 最大标签的像 ⟹ 紧集合只能是前缀。
- 命题 6.2：前缀条件 $c(e_j)\ge j$；$g(e_j)=j\Rightarrow\sum_{i\le j}e_i=D_{\det}(e_j)$。
- 命题 6.3：状态 $(j,s)$ 只保留最大末项 $e$；回溯父槽 $(j-1,s-e)$，末项 $\ge e$。
- 命题 6.4：输出时不同终态同 $j+s$ 映到同一 $w$，每个 $w$ 一个见证足够。
- $D_{\det}$ 计算：最大子式 gcd 的商环恒等式、单图公式 $D(e)=\min_{p_I\ne0}(a_I-\deg(p_I/h))$、Gram 形式。
- 证明位置：[SPLITTING_DP](../PINNED_SPLITTING_DP.md)、[MAX_MINOR_GCD](../PINNED_MAX_MINOR_GCD.md)、[RANK_STRATIFICATION](../PINNED_RANK_STRATIFICATION.md)。
- Lean：`PinnedPrefix*`、`PinnedDP`、`PinnedMaxLast`。

## 7. 算法与位复杂度（§6）

7.1 选列：拟阵交（线性拟阵 × 分割拟阵）、gcd 分支、模 Schur 消元、超平面限缩。
7.2 见证恢复：回溯最小状态 → 分裂型 → 逐列缩到直线 → 有理基向量 → 湮灭子空间 → 提升 $W/W_0$。
7.3 三个定理（DEC/OPT/FIND）的证明结构。
7.4 位复杂度：
  - DEC/OPT：DP 状态 $O(n^2)$、转移 $O(n^3)$；
  - FIND：判定次数 $O(n^3)$、每判定实例/查询/Schur 节点/加边候选的逐层计数；
  - 跨轮高度：持久列统一界 $H=H_0+n\lceil\log_2(1+2N)\rceil+1$（$N=n+2$）；
  - 输出端：湮灭方程 $\le n$ 行、串行深度常数。
- 证明位置：[MAIN §6](../PINNED_MAIN_THEOREM.md)、[BIT_CLOSURE](../PINNED_BIT_CLOSURE.md)、[END_TO_END](../PINNED_END_TO_END_COMPLEXITY.md)、[WITNESS](../PINNED_WITNESS.md)、[HYPERPLANE](../PINNED_HYPERPLANE_RESTRICTION.md)。
- 未闭合：定量 $T\le Cn^{17}H_0^2$ 待补证（定性 $\mathrm{FIND}\in\mathrm{FP}$ 已证，见 [WITNESS](../PINNED_WITNESS.md)）。

## 8. 阶数（§7）

- 命题 8.1（行满秩）：$r_0+\dim W-s_0\le q\le\dim W+\kappa$，区间内每个 $q$ 可达。
- 命题 8.2（输出独立）：上端换成 $\kappa-p$。
- 命题 8.3（补零行槽）：$w\le s_0+q-r_0$。
- 空档例子：$n=4$ 单右块族只有 $q=1,4$ 可行；仅比较 $q_{\min}\le2$ 会误判。
- 证明位置：[MAIN §7](../PINNED_MAIN_THEOREM.md)、[ORIGINAL_DEC](../PINNED_ORIGINAL_DEC.md)。
- Lean：`PinnedOrder`。

## 9. 验证

9.1 Lean 覆盖：14 模块、`lake build MyProof` 9142 jobs、公理三条；模块与声明见
  [MODULE_MAP](../docs/paper_kron/MODULE_MAP.md)、[FORMALIZATION_SCOPE](../docs/architecture/FORMALIZATION_SCOPE.md)。
9.2 精确验证：`verify_pinned_*.py`、`kronecker_paper_ii_example.py`、`general_solver`；
  实例级，不替代证明。
9.3 位复杂度账本：纸面推导 + 一处指数口径待统一。
9.4 复现命令：[START_HERE](../docs/START_HERE.md) §自己检查。

## 10. 局限与开放问题

- q1 的硬度侧不在本文范围；
- §2/§3/位复杂度的 Lean 化未做（以纸面为准）；
- §6 多轮限缩循环与 §7 提升的 Lean 未做；
- 位复杂度指数口径；
- 与 Paper I/II 的引用边界（哪些是本文新结果）。

## 附录

- A. 记号表（全局符号）；
- B. Lean 声明 ↔ 命题对照（引 `tools/lean/STATEMENT_MAP.md` 与 [PROOF_MAP](../docs/paper_kron/PROOF_MAP.md)）；
- C. 验证脚本与实例清单；
- D. 反例与边界例（H2/H1、$D_{\det}(0)=4$、$n=4$ 空档）。

## 写作计划

1. 先把本提纲的每节补成"结论 + 证明要点 + 证据位置"（中文）；
2. 提纲稳定后再转英文 `.tex`（同节序、同编号），英文为唯一事实源；
3. 每次英文改动同步本文件（或标 `[stale]`）；
4. 中文稿不得声称比英文更强的结论。
