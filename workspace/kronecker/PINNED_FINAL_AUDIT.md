# PINNED 全链条终审清单

> 2026-11-30。用途：给外部审阅者一条**从原始有理矩阵到有理观测器**的完整走查路线，
> 标出每一环的陈述、证据等级、依赖与仍未闭合处。这不是新定理，只是审计索引。

## 本轮内部纸面复核结论（2026-12-01）

对版本 d4f87a02 的有理显式输入、全复频率、原始行满秩模型，内部复核通过。精确阶 DEC 属于 P；最小阶 OPT 与 FIND 的**定性**版本属于 FP（FIND 的四步证明见 [WITNESS §FIND ∈ FP](PINNED_WITNESS.md)；定量 $T\le Cn^{17}H_0^2$ 另列待补证）。以下是各接口得以合并的依据。

| 主稿 | 复核结论 |
|---|---|
| §1–2 输入与右块 | 原始两条秩条件直接给出最大空间的原像为可观测行空间；截断核代表的源、目标基在同长块上的对角变换均可逆。 |
| §3 指定行与子丛 | 两次截面满射给出同一对源、目标嵌入；逆向在商丛上乘任意非零一次形式为单射。固定行由其在标准源坐标中的湮灭方程逐列保留。 |
| §4 选列 | 固定最大紧集后，按实际非零支撑统计的严格秩余量排除移动坏频率；有限异常点与无穷远由逐点 Hall 处理。有理列在同一个非空开集中取得。 |
| §5 全部可达维数 | 两图对同一标架计算饱和次数。最大末项保留全部后缀，回溯保留可行列表；按维数再合并仅在全部转移结束后进行。 |
| §6 构造及位界 | 单块限缩每次均有可行斜率；固定型判定器可在任意限缩后使用。持久列高度、异常根分支、各次有理计算和最后提升都有原输入位长的固定多项式界。 |
| §7 原始精确阶 | 固定行独立时对全部可达维数取双边提升区间的并。这同时覆盖阶谱空档、最小阶及保留给定固定行的见证。 |

本次重跑原始坐标 Gröbner 对照（19 个输入的 61 个行满秩指定阶，另有 7 个其他约定指定阶），在原始增广矩阵上检查 35 个见证，并重跑饱和次数等不变量回归。普遍结论的依据为上述纸面链。复核范围为项目内部；Lean 及外部审阅状态单列。

## 1. 链条

$$
(A,C,L_0)\ \xrightarrow{\text{A}}\ (M,W_0)\ \xrightarrow{\text{B}}\ W_{\max},(b,a_i)
\ \xrightarrow{\text{C}}\ V_e\ \xrightarrow{\text{D}}\ \text{分裂型}\
\xrightarrow{\text{E}}\ \text{判定}\ \xrightarrow{\text{F}}\ R
$$

| 环 | 陈述 | 证据 | 指针 | 依赖 |
|---|---|---|---|---|
| A | 原始输入压缩：$K_0=\ker[C;CA]$、$M=[N\ AN]$、$W_0=\operatorname{row}(L_0M)$ | 纸面 + 精确算例 | [MAIN §2](PINNED_MAIN_THEOREM.md)、[ORIGINAL_DEC](PINNED_ORIGINAL_DEC.md) | 有理消元 |
| B | 最大可行空间 $W_{\max}$ 与右块 $(b,a_i)$，$b+a_\Sigma\le n$ | 纸面 | [MAIN §2](PINNED_MAIN_THEOREM.md) | 截断核 $\mathscr N_d$ |
| C | 允许列空间 $V_e\subseteq\bigoplus_i S_{a_i-e}$ | 纸面 | [FS](PINNED_FIXED_SPLITTING.md)、[DP](PINNED_SPLITTING_DP.md) | 线性系统 |
| D | 前缀条件 $c(e_j)\ge j$、$g(e_j)=j\Rightarrow s_j=D(e_j)$；DP 状态合并 | 纸面 + Lean + 回归 | [DP](PINNED_SPLITTING_DP.md)、`PinnedDP.lean` | $g,c,D$ 的计算 |
| E | 固定型判据：逐点 Hall + 最大紧集 $B$ 处处独立 | 纸面（两条独立证明）+ Lean（严格秩余量、取商独立）+ 回归 | [FS](PINNED_FIXED_SPLITTING.md)、[SELECTION](PINNED_SELECTION_PROOF.md) | 拟阵交 + 秩查询 |
| F | 有理见证提取：超平面收缩 | 纸面 + Lean（超平面因子计数）+ 回归 | [WITNESS](PINNED_WITNESS.md)、[HYPERPLANE](PINNED_HYPERPLANE_RESTRICTION.md) | E 的判定器 |

**Lean 覆盖（14 个模块，`lake build MyProof` 9142 jobs exit 0）**：
`PinnedLift`、`PinnedChains`、`PinnedDP`、`PinnedMaxLast`、`PinnedHyperplaneUnivariate`、
`PinnedHyperplaneMultivariate`、`PinnedRankSurplus`、`PinnedExceptional`、`PinnedHyperplaneRename`、
`PinnedPrefix`、`PinnedPrefixColumns`、`PinnedOrder`、`PinnedTightSets`、`PinnedRado`
（含 `rado`：Hall ⇒ 独立代表的完整强归纳）。
另 4 个模块（`FeasibilityReachability`、`Feedback`、`LinearLift`、`RelativeChart`）属于
845/`feasibility_geometry` 投影空间线，**不计入本主链**。
§4 的关联集维数与 §3 几何仍是纸面。

**局部工具**：秩分层（[RANK §1–3](PINNED_RANK_STRATIFICATION.md)）、Taylor 秩（§7）、
模 $f$ Schur 消元（§8）、最大子式 gcd 商环公式（[MAX_MINOR](PINNED_MAX_MINOR_GCD.md)）、
两种 Smith 记账（[SMITH_BOUND](PINNED_SMITH_BOUND.md)）。

## 2. 三处曾出错、现已修复

1. **§4/§5 的层次混用**：§4 以"紧列处处独立"为独立输入，§5 只在嵌套情形用零次数等式提供它；
   不能反过来用 §5 保证 §4。已在 MAIN §4 写明（[REVIEW §后续处理](archive/PINNED_REVIEW_2026-11-30.md)）。
2. **见证收缩的 $u_s=z u_{s-1}$ 代换**：核含 $2\times2$ 子式，旧论证失效；改为单块超平面
   $\ell_c(x)=x_s-c x_{s-1}$ + 因子计数（[HYPERPLANE](PINNED_HYPERPLANE_RESTRICTION.md)），
   并补 $D=0$ 的 $B=\max(1,2D)$ 边界。回归钉住反例。
3. **查询矩阵维数**：$N_0=A+b$ 是系数空间；逐点独立用纤维求值矩阵 $M_S\in\mathbb Q[t]^{b\times h}$
   （$h\le b$）。已在 [RANK §3.1](PINNED_RANK_STRATIFICATION.md) 区分，并给出"系数独立 ≠ 逐点独立"警告。

## 3. 成本口径与形式化边界

[纸面复核记录](PINNED_PAPER_REVIEW.md) 已走查主链并修正标架、平方自由模数及计费的表述。以下第 2 项只涉及备选的完整 Smith 计算。主算法用商环秩和模 Schur，完整 Smith 的中间次数界不进入主定理。

1. **定量位界（待补证）**：[位复杂度收尾](PINNED_BIT_CLOSURE.md) 的复算给出 FIND 收缩阶段 $O(N^{12})$（$N=n+2$，每实例 $O(N^4)$ 次查询；每轮测试已选 $O(n)$ 列与地面集 $O(n^2)$ 个候选，至多 $O(n)$ 轮），插值版 $O(N^{13})$；[端到端账本](PINNED_END_TO_END_COMPLEXITY.md) 已同步采用同一口径，$O(n^6)$ 只作更松的旁注。显式常数 Level 1 的 $T\le C\,n^{17}H_0^2$ 目前是待核定的定量命题（模 Schur 全矩阵更新等未计入）；定性 $\operatorname{poly}(\mathcal L)$ 已由 [WITNESS §FIND ∈ FP](PINNED_WITNESS.md) 给出。
2. **Storjohann 中间次数界**：[SMITH §5](PINNED_SMITH_BOUND.md) 的 $O(nd)$ 需与 Prop. 7.16 的操作模型逐项对齐。
3. **内部闭合审查**：本次结论与逐节依据见文首。
4. **Lean**：剩余缺口是 §2 压缩/Kronecker 提取、§3 丛论与上同调、§6 多轮限缩循环、
   §7 见证提升、位复杂度成本模型；§4 判据与 §3 几何暂不形式化；
   最大子式 gcd 商环恒等式需要 Smith 形，Mathlib 无现成实现。

## 4. 审阅者的检查顺序（内部或外部）

先读 [方向总览](PINNED_OVERVIEW.md)（问题、主定理、证明链、证据分级与缺口的全局索引），再按下列顺序逐节检查。

1. [MAIN §3](PINNED_MAIN_THEOREM.md)：$H^1(K)=H^1(K(-1))=0$、$K=\bigoplus\mathcal O(e_j)$、$\dim W$ 公式、逆向嵌入；
2. [MAIN §4](PINNED_MAIN_THEOREM.md)：必要性（线丛平凡）、充分性（关联簇维数）、三条小引理、异常点与无穷远；
3. [DP](PINNED_SPLITTING_DP.md)：前缀条件、最大末项压缩、完备性；
4. [RANK §2](PINNED_RANK_STRATIFICATION.md)：$\delta_j$ 分层与望远镜乘积；
5. [RANK §7](PINNED_RANK_STRATIFICATION.md)：Taylor 秩公式 $z_h$ 与 $\operatorname{ord}\delta_j$；
6. [RANK §8](PINNED_RANK_STRATIFICATION.md)：Schur 循环不变量与统一高度界；
7. [MAX_MINOR](PINNED_MAX_MINOR_GCD.md)：全局 Smith 证明与无穷远局部截断；
8. [HYPERPLANE](PINNED_HYPERPLANE_RESTRICTION.md)：引理 1 与 $D=0$ 边界；
9. [账本](PINNED_END_TO_END_COMPLEXITY.md)：六模块规模、四层计数、三种 DEC 约定。

## 5. 相关文件

- [几何主链的展开证明](PINNED_GEOMETRY_CLOSURE.md)明确写出两个湮灭空间与箭头交换关系，给出核丛分裂的归纳，以及基于主元消元的全频率充分性复核。

- [位复杂度收尾](PINNED_BIT_CLOSURE.md)核对原始行满秩接口、有理原语、加边秩分支、调用次数及持续基的高度。

- [PINNED_MAIN_THEOREM.md](PINNED_MAIN_THEOREM.md)、[PINNED_FIXED_SPLITTING.md](PINNED_FIXED_SPLITTING.md)
- [PINNED_SPLITTING_DP.md](PINNED_SPLITTING_DP.md)、[PINNED_RANK_STRATIFICATION.md](PINNED_RANK_STRATIFICATION.md)
- [PINNED_WITNESS.md](PINNED_WITNESS.md)、[PINNED_HYPERPLANE_RESTRICTION.md](PINNED_HYPERPLANE_RESTRICTION.md)
- [PINNED_MAX_MINOR_GCD.md](PINNED_MAX_MINOR_GCD.md)、[PINNED_END_TO_END_COMPLEXITY.md](PINNED_END_TO_END_COMPLEXITY.md)
