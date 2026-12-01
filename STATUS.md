# 项目现状（一页纸）

> **更新**：2026-11-29。**定位**：本文件只讲“现在在哪、手里有什么、下一步试什么”。
> **权威顺序**：本文件 = 现状；[README](README.md) = 问题与地图；[CLAUDE](CLAUDE.md) = 规范；
> [ATTEMPTS.md](ATTEMPTS.md) + [ATTEMPTS_INDEX](workspace/ATTEMPTS_INDEX.tsv) = 历史索引；
> [workspace/ROADMAP.md](workspace/ROADMAP.md) = 历史（2026-11-08），不作现状依据。
> 项目脉络与论文框架见 [HISTORY.md](HISTORY.md)；尝试总表见 [ATTEMPTS.md](ATTEMPTS.md)。
>
> **Kronecker 主线汇总**：2026-12-01 已完成原始行满秩固定阶问题到确定性多项式位算法的内部纸面复核；验收口径为**作者内部闭合审查**（外部独立审查是额外学术保障，非定稿前提），逐节签核表见 [FINAL_AUDIT](workspace/kronecker/PINNED_FINAL_AUDIT.md)。固定阶按原始矩阵恰有 $q$ 个独立行定义，不能直接套用补零模型的阶数单调性。
> [主定理审读稿](workspace/kronecker/PINNED_MAIN_THEOREM.md) 已按 Paper I／II 的记号收束候选证明与位复杂度表。已补全充分性的代数复核、动态规划不变量和异常分支位界，并对照 31 个符号分裂型。[PinnedDP.lean](workspace/kronecker/lean/MyProof/PinnedDP.lean) 已验证状态合并、回溯和可达维数。独立纸面审阅优先核对全频率充分性及总位界。[阶段审查与后续安排](workspace/kronecker/PINNED_DEC_AUDIT.md)
>
> - **输入压缩**：设环境铅笔正常秩为 $r$。任取 $r+1$ 个互异正常秩频率，核之和就是最大可行源空间。先检验指定空间是否包含于其中，再由有理核链恢复标准块坐标。已有独立纸面推导和精确交叉算例。[原始输入接口](workspace/kronecker/PINNED_ORIGINAL_DEC.md)
>   新的预解式证明给出 $\rho^{-1}(W_{\max})=\operatorname{row}[C;CA;\ldots;CA^{n-1}]$，可直接用可观测行空间压缩输入。若有解，行满秩模型最大阶为 $n_0$；额外要求与输出独立时最大阶为 $n_0-p$；Paper II 的行槽模型只使用提升区间的下界。
>   可观测秩增量 $d_j$ 还给出右块 $I_a$ 的重数 $d_{a+2}-d_{a+3}$，原型用它限定核链截断长度。模掉最大可行部分后，剩余正则铅笔为不可观测动态的对偶。
>   标准块坐标现在从一次最大次数截断核求解恢复。按自由坐标过滤核基，再用各层最高系数的商挑选链。逐阶求解保留为精确对照。
> - **一般分裂型搜索**：固定型以逐点独立代表和最大紧集合判定。允许列的求值像形成嵌套旗后，紧集合只能是前缀，动态规划只保存列数、末项与次数和。可达维数逐一接入双边行满秩提升区间，无需逐型枚举。全频率充分性另有超越次数证明，并由 28 个符号泛型 gcd 样本交叉检验。[固定型判据](workspace/kronecker/PINNED_FIXED_SPLITTING.md) · [动态规划](workspace/kronecker/PINNED_SPLITTING_DP.md)
>   原型进一步为每个列数与次数和只保留最大末项。表缩到 $O(n^2)$ 个槽位及 $O(n^3)$ 次前缀检查，三字段表的 Lean 验证仍作为基线。
> - **有理见证**：固定型判定已改用拟阵交和 gcd 分支，逐步缩小列空间后恢复指定阶或最小阶见证。精确回归覆盖 4 组原始输入、12 组动态规划对照和 24 组受限列空间对照。通用充分性和位复杂度仍依据纸面证明。[见证提取](workspace/kronecker/PINNED_WITNESS.md) · [精确原型](workspace/kronecker/verification/verify_pinned_pipeline.py)
> - **秩分层复核**：主定理的固定型判定走加边秩查询。另有截断 Taylor 秩的确定性多项式位算法恢复矩形秩亏铅笔的全部行列式因子，6 组与精确 Smith 一致。[推导](workspace/kronecker/PINNED_RANK_STRATIFICATION.md#7-用截断-taylor-秩恢复全部行列式因子)
>   原型已切换为模平方自由因子的 Schur 消元。原始子式比值给出每个标准余式的统一系数高度界。[模消元](workspace/kronecker/PINNED_RANK_STRATIFICATION.md#8-模平方自由因子的-schur-消元)
>   一般频率的线性拟阵现用一次整数特化取得，整点由所有子式的统一系数界给出。一般频率与复制标签的独立性查询复用同一整数矩阵。[位界](workspace/kronecker/PINNED_FIXED_SPLITTING.md#一个整数频率保留全部子式的零性)
> - **独立小实例对照**：原始坐标 Gröbner 判定与 Kronecker 原型在 61 项行满秩、4 项输出独立和 3 项行槽测试上全部一致。35 个有理见证均直接通过未压缩增广矩阵校验。单个长滑窗块给出固定行下任意长的阶数空档。[对照证明](workspace/kronecker/PINNED_DEC_AUDIT.md) · [原始输入接口](workspace/kronecker/PINNED_ORIGINAL_DEC.md)
> - **阶谱覆盖**：一个最小见证的核丛列可任意删除，得到压缩维数的子集和族。结合统一提升宽度 $\delta$，全局最长内部缺口不超过 $\max(0,D-\delta)$，并可用实际见证的各列次数精细化。一个原始例子复用同一最小见证覆盖了全部 $3$ 到 $12$ 阶。[推导与构造](workspace/kronecker/PINNED_ORIGINAL_DEC.md)
> - **固定纤维旁线**：Gram–Sylvester 从给定有理 $H=LN$ 出发，在承诺可行时给出期望多项式位的有理见证。17 个压缩特化与直接 gcd 一致。原始固定行约束从线性方程直接推导。此结果供核验固定纤维，整体复杂度以 Kronecker 主线为当前复核对象。[固定纤维笔记](workspace/kronecker/archive/FIXED_H_GRAM_SYLVESTER.md) · [讨论原稿](workspace/direct_Find/1.md)
>
> **2026-11-30**：PINNED DEC 的两个形式化接口——接口 1（行满秩提升的双边维数区间）已在 Lean 完成
> （`MyProof.PinnedLift` 的 `pinned_lift_iff`，`lake build MyProof` exit 0，公理仅三条标准公理）；
> 接口 2 的自然截断商同构 $K_d/(K_{d-1}+tK_{d-1})\cong\operatorname{im}\tau_d/\operatorname{im}\tau_{d-1}$
> 及其逐类公式已在 Lean 验证（`PinnedChains.quot_equiv`、`PinnedChains.quot_equiv_mk`）。
> 标准块下的坐标恢复仍采用纸面证明。
> 见 [workspace/kronecker/PINNED_FORMAL.md](workspace/kronecker/PINNED_FORMAL.md)。
>
> **2026-11-29 薄层历史节点（811–816，含一处更正）**：$a=d'-2$ 的"两条路线都判死"是**过度结论**，已收回。
> **硬度侧**：812（二阶子式是秩 $\le4$ 的二次型）只否定"一方程对一子式"的**朴素**编码；
> 813 只否定 rank-1 仿射子空间的**直接**嵌入；合取 + $\exists\lambda$ 的编码仍开放。
> **算法侧**：814–816 试图否定"分量枚举 + 一般点"，但其前提（$\mathcal B_a$ 非闭、分量数指数）与
> 803/804 的**逐层闭性**冲突，三条均已加更正（$\mathcal B_a$ 在固定层上闭；$\mathcal C_a$ 在 $Z''=0$ 时不可约；
> 805 的分支一般点判据仍成立）。真正的开放点回到**分量分解的成本**与不枚举分量的整体判据；
> **818** 进一步证：$Z''=0$ 时 $\mathcal C_a$ 不可约，该情形只需一次一般点检验（[已证-纸面]）。
> 当时 $a\le d'-2$ 仍无归约或可用判据，建议复查 Theorem 13 的代数独立性内核。当前优先级见上方 Kronecker 主线。
>
> **2026-11-29 进展**：GitHub CI 恢复绿色（Paper II Complexity/Appendix、Paper V 研究模块先 lake build；LEAN_MAP 在公共 artifact 中可选）；Paper V 审计 **79** 条（三条标准公理）；Theorem 13 证明补「清商分母 E0」步骤（开集 D E0≠0）；806/807/808 更正并收束薄层线
> （旧 $\rho$ 判据与幂等充要被反例否定；Theorem 13 审计补 $k\ge1$；余维 1 线性化）；
> 809/810 给 $D_c$ 非零见证与 $c$-次数界 [已证-纸面]。薄层线一度暂停（该"二选一"随后由
> 811–816 试过：两侧都试了，均未闭合；见上）；逐条现状见
> [feasibility_geometry/STATUS.md](workspace/q1_false/feasibility_geometry/STATUS.md)。
> **2026-11-27 进展**：算法侧主线迁到 `q1_false/feasibility_geometry`（545–662）：
> $K_\infty/T_\infty$ 秩界、实例级不可行反例（661，满足 651 必要条件）、仿射铅笔问题（659/660/662）；
> 硬度侧“自由行 gadget”路线关闭（627/628：自由行可任意满足门条件）。
> **2026-11-27 更正与现状**：$G$ 受 $(5a)$ 约束（$G_i\in S\cap(U-H_iZ')$），678/682 的表述已修正；
> 661 因 $T=0$ 对 $d>0$ 不可行（$q_{\min}=0$）；733 给出 $d'=2>s=t=1$ 的可行例（恢复 $\omega>s$）；734 给出方向性补偿秩引理；687 证明 $Z$ 的自由部分不影响铅笔；
> 677 证明 Sylvester 秩引理，故「一般 $d$：$(5b)\iff\operatorname{rank}M=2d$」成立；当前核心开放问题见 688。
> **当前裁决**：[83 号：q1 路线](workspace/for_expert/archive/83_project_consolidation_q1_roadmap.md) + [315 落实](workspace/q1_true/arm_reduction/attempts/315_83_verdict_roadmap.md)。
> **论文（2026-11-26 起）**：**Paper I / Paper II 只维护在 q1-functional-observer**
> （本地 `../q1-functional-observer`；引用约定见 [README §1.5](README.md)）。
> 本仓库不再保留这两篇的副本，也不复述其结果；需要时直接写 **Paper I** / **Paper II**。
> 本仓库 `paper/` 只保留 **Paper III（超平面层）** 与 **Paper IV（$c=2$）**；
> Paper I/II 的旧版、合并稿与拆分/Lean 计划已归档到 [archive/paper_drafts/](archive/paper_drafts/)。


> **2026-11-28 薄层阶段（801–804）**：薄层（$d'+t-k<a<d'$）的结构判据——**谱形式**（$\rho<d'$ ⟹ 坏；**仅充分**，806 反例否定必要性）、**核形式**（与特征空间平凡相交 ⟹ 可行）、**交数形式**（任意 $a$，803；由谱形式导出，必要性待重审）；整层坏与整层可行都有实例；难点集中在 THIN-FEAS 的复杂度。
> **804（反例）**：坏集在整条 $\mathrm{Gr}(d',k)$ 上**不闭**——$a=1$ 层整层坏、极限点 $U=T$ 可行；逐层闭成立（Paper V Cor. 12），全局闭为否。788 的全局断言已按 [proof/refuted R24](proof/refuted/README.md) 撤回。小结见 [workspace/q1_false/feasibility_geometry/THIN_STRATUM_SUMMARY.md](workspace/q1_false/feasibility_geometry/THIN_STRATUM_SUMMARY.md)。
> **2026-11-29 薄层判据**：803 的 `THIN-FEAS 属 XP` 论证撤回——它检验的是 S_a 的一般点，而问题是 C_a⊆B_a；C_a 真闭时该检验不提供信息（[805](workspace/q1_false/feasibility_geometry/attempts/805_thin_generic_point_gap.md)，证书 thin_generic_gap.py）。THIN-FEAS 仍可由量词消去判定，XP 未证；$C_a$ 可约且分支数无常数界（$T=0$ 时 $\binom{k}{d'}$ 个，805）；805 的两条核心事实已 Lean 化（artifact `ThinCounterexample.lean`）。**806** 进一步用严格薄层反例
> 否定 802/803 的 $\rho$ 判据必要性（$\rho<d'\Rightarrow$ 坏，反之不成立）；依赖"谱形式充要"的分类需重审。806 已 Lean 化（`RhoCounterexample.lean`）；同一反例也否定 803 的幂等充要条件；商空间最大秩判据（$\max_G rank=a+\operatorname{rank}(\pi_S P_0)$）[已证-纸面] + [Lean]（`QuotientRank.lean`，抽象形式；矩阵实例化待做）；**807** 审读 Theorem 13 并补 $k\ge1$；**808** 余维 1（$a=d'-1$）在 Theorem 13 下线性化；**809/810** $D_c$ 非零见证与 $c$-次数界 $\deg_c D_c\le d'$（[已证-纸面]）；$T=0$ 分支分类与 $\binom{k}{d'}$ 计数已 Lean 化（`DiagonalComponents.lean`）。
---

## 0. 一句话

**有理显式输入的 q1 已有通过内部纸面复核的多项式位算法。** 文献（Fernando 2026）已解决刻画、存在性、阶谱、逐阶充要、构造；
开放的是判定复杂度。83 号裁决：$\mathrm P$、$\exists\mathbb R$-完全、参数化中间三种都未被排除。

当前有两个**参数化算法结果**（固定 $q$ 的 XP、固定 $\ell=\operatorname{rank}(AN)$ 的 FPT），
都获专家 82/84/85 号审计；$r=0$ 的边界已由有限线性系统在多项式时间内判定（Prop 3c，c318 PASS）；
硬度方向没有 sound 乘法门，也没有归约。

---

## 1. 当前结果

### 1.1 算法侧（主线）

| 结果 | 依据 |
|---|---|
| 固定 $q$：$\mathrm{DEC}(q)\in\mathrm P$（XP，$\mathcal L^{O(q^2)}$）| **Paper I**, Theorem 1 |
| 固定 $\ell=\operatorname{rank}(AN)$：bit-model FPT（所有 $r\ge0$），$\exp(O(\ell^2\log(\ell+2)))\operatorname{poly}(\mathcal L)$，与 $r$ 无关；$r=0$ 为多项式 | **Paper I**, Theorem 2 + Proposition 4 |
| 固定 $(q,c)$ 有界维、左逆次数等局部推导 | 本项目独立结果（247/261/321）；Paper I 的 XP/FPT 与 Claim 16 覆盖更强版本，引用时优先论文 |

关键公式：
\[
G_H=H^{\mathsf T}H,\quad G_S=H^{\mathsf T}H+H_A^{\mathsf T}H_A,
\]
\[
(5a)\iff e_\omega(G_H)>0,\ e_{\omega+1}(G_S)=0;
\]
\[
(5b)\iff\exists x\in\mathbb R^{2\omega}:\ B^{\mathsf T}Bx=e_0,
\]
\[
K(\lambda,\mu)=\sum_{|J|=\omega}\det(P_J(\lambda)^{\mathsf T}P_J(\mu)).
\]

### 1.2 结构/复杂度

| 结果 | 依据 |
|---|---|
| 两次压缩、块判据 | **Paper I**, Claims 2 / 4 / 5 |
| $\mathrm{DEC}(q)\in\exists\mathbb R$ | **Paper I**, Theorem 5 |
| 全局刚性 $A(K_0)\subseteq K_0,\omega>0$ ⇒ 不可行 | 本地（203/205） |
| 提升判据 $(H_i,H_{A,i})\in\operatorname{row}[N\ AN]$ | 本地（288） |
| 低 $c$ 分类/求解器 | 本地（182–185、180） |

### 1.2b 子空间归约与 $\ell$-FPT（2026-11 新增，完整纸面证明）

把自由行从"有序向量组"改为"子空间"后，参数从 $\kappa_{\rm obs}=rd$ 降到
$\ell=\operatorname{rank}(AN)\le k$。这一支已是 **Paper II** 的内容（证明与 Lean 都在 Paper II）；
本仓库的过程材料（PROOF、PAPER_MAP、审计）已归档到
[archive/paper_drafts/workspace_2026-11/q1_subspace/](archive/paper_drafts/workspace_2026-11/q1_subspace/)。

| 结果 | 等级 | 位置 |
|---|---|---|
| 沙包 / 可实现性 / 条件只依赖 $W$ | M3（纸面）+ Lean | `Q1Subspace`、`Q1RowSpace`、`Q1Pencil` |
| 结构界 $\omega+1\le\dim W\le2\omega$ | M3（纸面，专家两次确认） | PROOF 引理 4 |
| $q_{\min}=r_0+t_{\min}$，$t_{\min}\le2\ell$ | M3（纸面）+ 精确验证 36/36 | PROOF 引理 6 + `c322` |
| $\mathrm{DEC}\in\mathrm{FPT}(\ell)$，$f=\exp(O(\ell^2\log(\ell+2)))$ | M3（纸面 + 专家 92 审计） | PROOF §6 |
| $\mathrm{OPT}\in\mathrm{FPT}(\ell)$（二分，$O(\log\ell)$ 次判定） | M3 | PROOF §7 |
| $\mathrm{FIND}$ **算术**复杂度 $f(\ell)$ + 输出位长界 | M3 | PROOF §8 引理 9（BPR 2006 Thm 13.11） |
| $\mathrm{FIND}$ **位**复杂度 | ❌ **未证**：需"位模型的采样点定理"，BPR 只给算术复杂度 | PROOF §8 |

**范围**：只对**行槽模型**（$q$ = $L$ 的行数，允许冗余/零行）成立；控制论文献的
约化阶 $\operatorname{rank}[C;L]-\operatorname{rank}C$ 是另一个问题，本文未解决。
**注意**：$q1$ 的主体定义（[docs/00 §0.1](docs/00_problem.md)）要求 $\mathcal L$ **行满秩**，
与行槽模型不可混用——前者的 $q_{\min}$ 不能直接取 Paper II 的 $r_0+t_{\min}$（见 docs/00 的模型口径注）。

**专家裁决链**：89（归约与结构界确认）→ 90（五处修正，含 $2^k\to2^\ell$）→ 92（三处客观错误 +
FIND 位复杂度缺口）。全部归档在 `workspace/for_expert/archive/`。

**Lean**：`Q1Subspace`、`Q1Compression`、`Q1RankInclusion`、`Q1RowSpace`、`Q1Pencil`、
`Q1Projection`、`Q1Step3` 七个模块入全图（9116 jobs，公理仅三条）。

### 1.2c 超平面层（$c=1$）的研究状态（新增，attempts 322–326）

| 环节 | 结论 | 位置 |
|---|---|---|
| 坏集闭 | 射影入射簇 + 紧合；**旧稿的"秩不等式 ⟹ 闭"已被专家 94 号的反例否定**（矩阵非包含不是闭条件） | [322](workspace/q1_false/c_stratification/attempts/322_hyperplane_determinism_components.md)、[323](workspace/q1_false/c_stratification/attempts/323_expert94_verdict.md) |
| 分量 | $Z=Z^\circ\cup\bigcup_\lambda F_\lambda$（一般闭包 + 各特征 locus 上的**满纤维**），$\#\le1+\delta$，每项显式参数化 | [324](workspace/q1_false/c_stratification/attempts/324_hyperplane_component_theorem.md) |
| 判据 | 分量可行 $\iff$ generic gcd $=1$（**代数闭域**；$\mathbb Q/\mathbb R$ 点未论） | [322](workspace/q1_false/c_stratification/attempts/322_hyperplane_determinism_components.md) |
| 成本（定理 C） | S1 分量 ✓、S2 Type I（精确除法）✓、**S3（移动根）= 唯一的 PIT** | [325](workspace/q1_false/c_stratification/attempts/325_theorem_c_cost_model.md) |
| 谱形式 | 坏 $\iff\exists\lambda,u\notin\operatorname{span}(v)$：$(\lambda I-A)u\in\operatorname{span}(v,Av)$（**非特征层自动 $V=U^\perp$，双向；特征层只充分**；初版的 $\ker L_0\cap U$ 形式已更正）。c334/c335 核对通过；$Z^\circ$ 上可用 $(n-2)\times k$ 铅笔替代 $q\times k$ | [326](workspace/q1_false/decision_algorithms/attempts/326_eigenvector_form_of_badness.md) |
| 商铅笔（328） | 非特征层：基取最后一列 $\propto v$ ⟹ $M=[\widetilde M\,0]$、$\widetilde M=\lambda X-G$、$\operatorname{rank}X=k-1$；坏 $\iff\exists\lambda:\operatorname{rank}\widetilde M<k-1$；处处满列秩 $\iff$ $(G_1,G_2)$ 可观测。**还要削 $p$ 行**：$\operatorname{rank}\widetilde M\le n-2-p$（$C$ 的行落在 $U^\perp$），故 $\operatorname{rank}[C;CA]=p$ 时该层自动不可行 | [328](workspace/q1_false/decision_algorithms/attempts/328_quotient_pencil_theorem.md)、[329](workspace/q1_false/c_stratification/attempts/329_forced_relations_quotient_pencil.md) |
| 三分（$\lambda$ 随 $v$） | **第 3 类存在**（c335：10 个 $v$ 给出 8 个不同 gcd、零点各异）⟹ **S2 不能闭合定理 C**；但 E3 的"次数恒 2"已由 329 解释为**维度巧合**（$n-2-p=k-1$），**不是** H1b 的证据；三分本身按 95 号改为 H2′（根入射簇投影结构） | [327](workspace/q1_false/c_stratification/attempts/327_lambda_movement_experiment.md)、[329](workspace/q1_false/c_stratification/attempts/329_forced_relations_quotient_pencil.md) |
| 层可行性的两支（新增） | 同一族里 $Z^\circ$ **结构性全坏**（329）、特征纤维 $F_\lambda$ **生成好**（330：一个好点即证，40 组里 33 好）⟹ **该族层可行**，证书是显式行组。判据：**可行性用点证书，全坏才需泛型（S3）** | [330](workspace/q1_false/c_stratification/attempts/330_eigen_fibre_feasibility.md) |
| $c=1$ 的正式结论（97 号审计后） | **Theorem A**：坏集闭 + 块可行 $\iff$ generic gcd $=1$（判据只需**有限不可约覆盖**，[343](workspace/q1_false/c_stratification/attempts/343_stratified_cover_fix.md)）。**Theorem B**：$p=1,q=n-2,r_0=0$ 时非特征层点全部违反 $(5b)$。**Prop C**：$\operatorname{rank}H_A=\dim(AK_0)-\dim(AK_0\cap V^\perp)$；$\lambda=0$ 给必要条件；$\lambda_0\ne0$ 特征向量 ⟹ 需 $\dim(AK_0)\ge k$。**Prop D**：$K_0$ 含特征向量但整条纤维全坏。**两级判据**：零频筛（c343：反例 0/40、好实例 36/40）→ generic gcd | [344](workspace/q1_false/c_stratification/attempts/344_three_theorems_and_two_level_criterion.md)、[342](workspace/q1_false/decision_algorithms/attempts/342_expert97_audit.md) |
| **$c=1$ 的关键结构（350/351）** | **可容许核方向 $v$ = 压缩 $M=(\pi\|_{K_0})\circ A\|_{K_0}$ 的特征向量**（$\operatorname{proj}_{K_0}(Av)\parallel v$）⟹ 层 = **有限个纤维** $\mathbb P^r$（$r=\dim U^\perp-\omega$），$v$ 不再连续。**判定流程**：分解 $M$ 的特征多项式 → 每个（代数）特征值取特征向量 → 各纤维 generic gcd → 有一个 $=1$ 即**可行**。**教训**：可容许 $v$ 是**代数数**特征向量，**有理采样会系统性错过**（349 就因此误判 4245 不可行）。已判：4242 可行（Bézout 证书）、4245 可行（$\mathbb Q(\sqrt2)$ 上 gcd $=1$）、4246 **未判定** | [350](workspace/q1_false/c_stratification/attempts/350_admissible_v_are_eigenvectors.md)、[351](workspace/q1_false/c_stratification/attempts/351_retract_instance_infeasibility.md) |

> **注意**：现在**不能**说"$c=1\in\mathrm P$"。94 号拆的三定理里只有 **A（分量判据）、B（有限归约）可声称**，
> **C（多项式时间）未证**——缺口恰是上表的 S3（[323](workspace/q1_false/c_stratification/attempts/323_expert94_verdict.md)）。

### 1.3 sound gadget（硬度侧）

| gadget | 状态 |
|---|---|
| 非零：$(5b)\iff f\ne0$ | **sound**，完整观测器（296）|
| 输入非零：$\exists R:(5a)\wedge(5b)\iff x\ne0$ | **sound**，完整观测器（303C）|
| 乘法 $z=xy$ | full-observer realization，**不 sound**（$R=0$ 反例，306）|
| 直和/压缩块（297/299/300）| unsound 或未分析 |
| wiring/port | 条件性 no-go，未解决（304–310）|

---

## 2. 可靠性说明

- “精确验证/PASS”只表示脚本对**所示矩阵**做了精确秩/gcd 检查，不是 Lean 证明，也不是一般定理。
- 固定 $q$ 与固定 $\ell$ 的算法均已闭合到论文级；剩余是**审计性**工作（系数高度逐项核对、$r=0$ 的位复杂度细则、FIND 的位复杂度）。
- 296 与 303C 是完整观测器且 sound；303B 只是 realization。
- 297/299/300 是压缩块；297 直和对 unrestricted $R$ 不 sound。

---

## 3. 当前尝试方向（历史：2026-10 的 Phase A/B/C）

> **历史注（2026-11-29）**：本节写于 2026-10；Phase A（两条算法成文）已完成（Paper I），
> Phase B/C 未启动。当前的执行计划见 §4 末尾的"2026-11-29 执行计划"与
> [feasibility_geometry/STATUS.md](workspace/q1_false/feasibility_geometry/STATUS.md)。

### 方向 1（主，Phase A）：把两条算法写成完整定理

- 固定 $q$：$H=XB$、$G=FX$、秩一致性消去、谱证书；补枢轴覆盖、$\omega=0$、比特复杂度。
- 固定 $\ell$：系数尺寸界（$f(\ell)\operatorname{poly}(\mathcal L)$ 的常数）、系数高度、Renegar 界的系数审计；
  $r=0$ 已关闭（85 号：$2\omega-2$ 次数界 ⟹ 有限线性系统，Prop 3c），剩余只是 Hadamard/消元界常数。
- 显式化 $q1\in\exists\mathbb R$ 的 polynomial left-inverse 证书。
- 目标：论文三定理 + 两推论（Theorem 1 固定 $q$、Theorem 2 固定 $\kappa_{\rm obs}$、Theorem 3 $\exists\mathbb R$；Corollary 2a real-RAM、Corollary 4 组合上界）。

### 方向 2（硬度，Phase B）：一个 ARM(3) 翻译实验

- 暂停局部 row-copy/gate；
- 读并验证 ARM(3) 的 gauge/composition；
- 尝试用固定行做 gauge、用 $\mathcal T$ 编码仿射约束；
- 里程碑是一个翻译引理，不是完整归约。

### 方向 3（参数化，Phase C）：只做 $q$ 的 W[1]-hard

- 固定 $q$ 是 XP；$q$-W[1]-hard 与 XP 相容；
- $\kappa_{\rm obs}$ 的 W[1]-hard 会与 FPT 冲突，不做；
- 源：Multicolored Clique，要求 $q=O(t)$、$\kappa_{\rm obs}$ 增长。

---

## 4. 下一步

1. **83 号送审**：请专家判断 q1 的可能复杂度与下一步路线；
2. 按 82 号的 submission checklist 补两条算法的完整证明；
3. 若专家建议硬度：只做全局 $\mathcal T$/matroid 方向，不再局部 gate；
4. 若专家建议算法：优先 FPT 定理，固定 $q$ 作为第二定理。

> **下一阶段方案（2026-11-28）**：见 [workspace/support/project_management/12_next_stage_plan.md](workspace/support/project_management/12_next_stage_plan.md)。
> **内层已闭合**：固定 $U$ 的可行性 $\iff$ $\gcd$（全部 $d'$-子式，在 $\mathbb C(t)[\lambda]$ 上）次数为 $0$——[773](archive/paperV_attempts_20261128/773_generic_gcd_dichotomy.md)，[已证-纸面]。
> 因此"薄可行"不存在，682 的随机化路线作废；**唯一剩下的是外层 $\exists U$（Grassmann）与位复杂度**。

> **2026-11-29 起两周计划（取代上面 1–4）**：
> 1. **核心数学：推广 818**——研究 $Z''\ne0$ 时相容切片 $\mathcal C_a$ 的分量数
>    （目标：$k,d',t$ 的多项式界，或一个反例）。验收：一条命题（界）或反例 + 精确证书；不新开分支。
> 2. **形式化：Theorem 13**——沿 [817](workspace/q1_false/feasibility_geometry/attempts/817_theorem13_formalization_plan.md)
>    的 trdeg + 代数相关性路线，把核心引理推进到可入 build graph。验收：`lake build` 0 error + `#print axioms` 干净，
>    或写清卡在哪一步。
> 3. **知识整理**：RESULTS / STATUS / ATTEMPTS_INDEX 三者对齐。验收：四道门 0 issue、索引与文件一一对应。
> 原则：**一个核心问题 + 一个形式化任务 + 一次整理**；不以新增 attempts 数量计进度。

---

## 5. 论文与 Lean

- **Paper I / Paper II**：见 q1-functional-observer（引用约定见 [README §1.5](README.md)）。
  该仓库自带 Lean、精确验证、证明地图与公理审计；**本仓库不再重复维护这些内容**。
- **本仓库的论文**：Paper III [paper/current/paper_III_hyperplane.tex](paper/current/paper_III_hyperplane.tex)、
  Paper IV [paper/current/paper_IV_c2.tex](paper/current/paper_IV_c2.tex)。两篇都是唯一 `.tex` 源。
- **Paper V（自由行纤维）**：维护在 q1-functional-observer 的 `paper/paper_V_fibre.tex`。
  2026-11-28 完成一轮收尾：§VI(E) 由"开放"改为**已答（否）**（804 反例 + Example 27），
  Lean 审计 54 → **79** 条声明（新增 `Necessity.lean` 的 Cor. 10 根步骤与 `Gauss.lean` 的
  Gauss 步骤、`Enumeration.lean` 的 Thm 22 枚举骨架、`Probability.lean` 的 Thm 8/19 概率计数核心、
  `ResultantBound.lean` 的 resultant 次数/非零/Bézout 内核、`ResultantSoundness.lean` 的单侧性内核）；Theorem 4 已收成单条矩阵形式 `rank_lt_of_gcd_pos`，
  Thm 13/14（incidence 维数、逐层闭）仍是纸面证明。计数由 `scripts/check_paperV_counts.py` 守住。
- 项目推进用的 Lean 验证树仍在 WSL `~/WorkSpace/lean4/MyProof`（不进论文）。
- 论文只含算法与结构；硬度 / gadget 不进入论文。

## 6. 验证状态

- `c296`：完整非零 gadget，PASS。
- `c278`：244 铅笔 Gram 证书，PASS。
- `c311`：秩一致性 200 例，PASS。
- `c312`：$H=XB$、$B_J=I$、$H_A=FH$，PASS。
- `c313`：索引公式、$e_0\in\operatorname{row}B$，PASS。
- `c314`：$G=FX$、$H_A=GB$、秩恒等式，PASS。
- `c318`：$r=0$ 线性系统 ⟺ 极大子式 gcd（135 例 + 反例对照 + 薄集构造 + 端到端 29/29），PASS。
- `c319`：Lemma D2 行空间 + $\exists\mathbb R$ 编码见证 + 数据约束必要性 + 负对照，PASS。
- 四道门全绿。

---

## 7. 资产入口

| 内容 | 位置 |
|---|---|
| 工作区结构（两个方向 + 子方向四件套） | [workspace/README.md](workspace/README.md)、[ATTEMPTS_INDEX.tsv](workspace/ATTEMPTS_INDEX.tsv) |
| 项目脉络/论文框架 | [HISTORY.md](HISTORY.md) |
| 尝试总表 | [ATTEMPTS.md](ATTEMPTS.md) |
| 最近送审/裁决 | [85 送审](workspace/for_expert/archive/85_r0_exact_kronecker.md) + [答复](workspace/for_expert/archive/85_r0_exact_kronecker-answer.md) |
| 可靠命题 | [docs/02](docs/02_theorems_proven.md) |
| 文献综述 | [docs/07](docs/07_literature_review.md) |
| 开放问题 | [docs/05](docs/05_open_questions.md) |
| 工作清单/路线 | [09](workspace/support/project_management/09_work_inventory.md)、[11](workspace/support/project_management/11_usable_and_route.md) |
