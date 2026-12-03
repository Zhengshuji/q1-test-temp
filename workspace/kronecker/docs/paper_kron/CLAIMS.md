# Claims —— 逐条结论与状态

状态口径见 [CONVENTIONS](../CONVENTIONS.md)。"位置"指本仓库内的可核对处。
整体状态：**定性证明链已闭合（内部复核）；定量 $T\le Cn^{17}H_0^2$ 待补证**（外部独立审查不是定稿前提）。

| # | 结论 | 等级 | 位置 |
|---|---|---|---|
| C1 | 行对模型上 DEC / OPT / FIND 的**定性**版本均为确定性多项式位时间（$q1\in P$ 的定性证明；定量 $n^{17}$ 另列待补） | M3（内部），F2 | [MAIN](../../PINNED_MAIN_THEOREM.md) §1、§6、[END_TO_END](../../PINNED_END_TO_END_COMPLEXITY.md)、[WITNESS §FIND ∈ FP](../../PINNED_WITNESS.md) |
| C2 | 每个可行行对空间 $W$ 都在右块中；$W_{\max}=\rho(\mathcal O)$，可行 $L$ 的行都在 $\mathcal O$ 中 | 已证 | [ORIGINAL_DEC](../../PINNED_ORIGINAL_DEC.md) §"直接从原始两条秩条件复核最大性" |
| C3 | 子丛对应与维数公式 $\dim W=a_\Sigma+b-\sum(e_j+1)$ | 已证 | [MAIN](../../PINNED_MAIN_THEOREM.md) §3、[GEOMETRY_CLOSURE](../../PINNED_GEOMETRY_CLOSURE.md) |
| C4 | 固定分裂型可行 ⟺ 逐点 Hall + 最大紧集 $B$ 的固定列处处独立 | 已证（两条独立证明） | [FIXED_SPLITTING](../../PINNED_FIXED_SPLITTING.md)、[SELECTION_PROOF](../../PINNED_SELECTION_PROOF.md) |
| C5 | DP 前缀条件与最大末项压缩不漏精确可行阶，可回溯 | 已证 + Lean | [SPLITTING_DP](../../PINNED_SPLITTING_DP.md)、`PinnedPrefix*`、`PinnedDP` |
| C6 | 阶数区间 $r_0+w-s_0\le q\le w+\kappa$（行满秩；输出独立 $\kappa-p$） | 已证 + Lean | [MAIN](../../PINNED_MAIN_THEOREM.md) §7、`PinnedOrder` |
| C7 | Rado 定理：Hall ⇒ 独立代表 | Lean | [FORMALIZATION_SCOPE](../architecture/FORMALIZATION_SCOPE.md)、`PinnedRado.rado` |
| C8 | 饱和次数 $D(e)=\min_{p_I\ne0}(a_I-\deg(p_I/h))$ 及其 DP 接口 | 已证 + 精确验证 | [MAX_MINOR_GCD](../../PINNED_MAX_MINOR_GCD.md) |
| C9 | FIND 的定性位界（跨轮高度、异常根分支、调用计数） | 已证；定量 $T\le Cn^{17}H_0^2$ 待补 | [BIT_CLOSURE](../../PINNED_BIT_CLOSURE.md) §FIND 的复算 |
| C10 | Paper II 附录例：$q_{\min}=4$，原矩阵 $(5a)$ 秩 $7=7$，$(5b)$ Smith 因子全为单位 | 精确验证（单实例） | `verification/kronecker_paper_ii_example.py`、`verification/general_solver/paper_ii_general_result.json` |
| C11 | 通用求解器支持三种阶数约定、JSON 输入、Smith 验证，自测通过 | 精确验证（回归） | `verification/general_solver/q1_paper2_general.py --self-test` |

## 未闭合项（影响 C1、C9）

1. 定量 $T\le C\,n^{17}H_0^2$ 待补证（定性 $\mathrm{FIND}\in\mathrm{FP}$ 已证，见 WITNESS §FIND ∈ FP）；
2. §2/§3/§6 循环/§7 提升的 Lean 覆盖（不影响 C1 的纸面成立，影响 F 值）；
3. 内部闭合审查的逐节签核表尚未最终定稿（见 [FINAL_AUDIT](../../PINNED_FINAL_AUDIT.md)）。
