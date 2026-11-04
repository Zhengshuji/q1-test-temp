# 项目现状（一页纸）

> ## 当前状态（2026-11-04，Type I/III 结构收尾）
>
> **本轮新增（全部已证 + 精确验证，闸门全绿）**：
> * **B.11c**（无条件）：$h=s_0+q-\dim(R\cap S)$ ⟹ $h\le s_0+q-r$；$\text{Type I}\iff R\cap W=0$；
>   $\text{Type I}\iff s_0=r_1+r\wedge R\cap S=\operatorname{row}L_0$；$s_0<r_1+r$ ⟹ 该实例任何阶都无 Type I。
>   取代了依赖未定义 $V'$ 的"整族一致"（后者已作废）。验证：35/35、54/54、56/56、33/33。
> * **B.12 可观性归约**（专家给出、本项目核验）：$(5b)\iff\mathcal L(V)$ 不含 $\Lambda$ 的非零特征向量
>   $\iff(E,\Lambda)$ 可观测 $\iff\operatorname{rank}[E;E\Lambda;\dots;E\Lambda^{q-1}]=q$。
>   **固定候选的谱检验 = 一个 $q$ 维秩计算**（44/44 与 Toeplitz 一致，含掉秩样本）。
> * **B.13/B.13b**：incidence variety 是比例性轨迹上的图 ⟹ $\dim S\le n-r_1-1-\varepsilon$；
>   覆盖判据 $\dim S\ge q-r$ 给出整族不可行的充分条件，必要条件 $q-r+\varepsilon\le n-r_1-1$。
>   **撤回"Type III 只在 $r_1=p+r$"**（实测 $r_1=6>p+r=5$ 仍有 Type III 候选）。
> * **B.10b**：谱失败轨迹在固定 $(\rho,h)$ 层内**闭**、可行集层内**开**；跨层只 constructible（专家 §10.2 的回答）。
> * **G.2**：用 B.12 重建的紧凑编码（$s$ 分层 + 零化子 + 观测性左逆）：变量/约束 $O(q^3+qn)$、次数 $\le2$，
>   在两个见证上显式构造全部辅助变量、16 条约束全过。
> * **C4 的 $q=4$ 显式见证**（专家要求）：$q_{\min}=4$ 有了上界证书（$h=6<q+r_1=8$，非计数型可行点）。
> * **8 处更正/撤回**（含 $\exists\mathbb R$ 路线"作废"这一我们自己造成的误判，已恢复）。
>
> **数字**：`docs/02` 命题 **41** 条（覆盖表 41 行、0 不一致）；Lean **159 声明 / 59 文件 / 148 条目 / 0 问题**，
> 24 条命题有 Lean（含"部分/内核"）；`attempts` 126 篇；`claims.tsv` 233 条；
> `audit_layout` / `audit_retractions`（104 处提及）/ `audit_lean_coverage` 均 0 issue。
>
> **$q1$ 定位（未变）**：上界 $\mathrm{DEC}(q)\in\exists\mathbb R$（多项式规模编码，两套）；
> 计数侧**完全算术化**；**困难完全在 Type III**（整族反例仍只有 C4 一例）。
> 对外文档：`for_expert/11_next_steps.md`（六问：下一步目标 / 可解类假设 / $\varepsilon$ 的计算 /
> 硬度源 / 归约新颖性 / 论文时机）。
>
> ## 上一版状态（2026-11-04 凌晨，Lean 收尾完成）
>
> **Lean 覆盖（本轮结论）**：`docs/02` 的 **35 条命题全部入表**，0 不一致（闸门
> `tools/hygiene/audit_lean_coverage.py`）；Lean 共 **159 个声明 / 59 个文件**（`audit_lean_statements` 0 问题）。
> 本轮新增 4 个文件（均 0 error 0 warning）：
> * `TypeII.lean`——B.9b（Type II 是空类），4 条；
> * `TypeIGeom.lean`——B.11b + B.11，4 条；
> * `RowSpace.lean`——**(α) 桥**：`rowSpace` / `rowSpace_fromRows`（行堆叠的行空间 = 两行空间之并）/
>   `rank_le_rank_fromRows(₂)`（矩阵级 $r_1\le h$）；
> * `A0Row.lean`——A.0 的行空间形式：$(5a)\iff\operatorname{row}(\mathcal LA)\le\operatorname{row}[\mathcal L;CA;C]$。
>
> **有 Lean 的命题（25/35）**：A.0（第一步）、A.1–A.3、B.1–B.7、B.9b、B.11、B.11b、C.1、C.1–C.5（部分）、
> D.1、D.2（部分）、D.4、F.1、G.1（部分）、H.1–H.3、K.2。
>
> **仍未 Lean（10 条，逐条写明阻塞）**：A.4（文献引用，不应算本项目定理）、B.8/B.9/J（Smith 形 / Kronecker 指标）、
> B.10（多项式矩阵的秩；(α) 已解决、仍缺 (β)）、D.3/E.2/K.4（算法正确性/复杂度，不是 Lean 对象）、
> E.1/F.2（依赖 $P$ 的恒等式）、I（汇总表）、K.1/K.3（外代数 / 射影几何）。
>
> ## 上一版状态（2026-11-04 凌晨）
>
> **本轮（Lean 收尾）**：新增 8 个 Lean 声明、3 条命题升级为 `[Lean]`——
> **B.9b**（Type II 是空类：`TypeII.typeII_vacuous` 等 4 条）、
> **B.11**（`TypeIGeom.B11_dim`）、**B.11b**（`TypeIGeom.mkQ_map_inf_eq` / `typeI_dim` / `typeI_geometric`）；
> 两个新文件 `TypeII.lean`、`TypeIGeom.lean` 均 **0 error 0 warning**，
> `audit_lean_statements` 报告 **154 声明 / 142 条目 / 0 问题**。
> 同时把 [proof/lean_coverage.md](proof/lean_coverage.md) 的陈旧行更正（B.1、B.2、B.3、B.5、H.2 其实**早已有 Lean**）。
> 仍无 Lean 的（附原因）：B.8、B.9、B.10（Smith/Kronecker/多项式矩阵秩）、J、K.4（算法）。
>
> ## 上一版状态（2026-11-03 晚）
>
> **目标未变**：$q1$（$q_{\min}$ 的计算复杂度）开放；$(5a)$ 已由文献解决、只作定义域；
> 本项目在 **$(5b)$ / 阶谱 / 阶差** 上工作。
>
> ### 已确定（可引用）
>
> | 结果 | 等级 | 位置 |
> |---|---|---|
> | **Toeplitz 判据**：$(5b)\iff\nu_s=(s+1)m-s$（$m=q+2p-h$）| [已证-纸面] + 66/66 | `proof/toeplitz_criterion/` |
> | **B.9** 零指标计数（$h<q+r_1$ 必要；$q+r_1-s\le h$）| 已证 + 698/698 | `proof/left_index_count/` |
> | **B.10** $(5b)$ 只需在 $\operatorname{spec}\Lambda$ 上查（坏 $\lambda$ 可为复根）| 已证 + 3/3 | `proof/eigenvalue_confinement/` |
> | **B.11** $h=\dim(\mathcal Z^{\perp}+W)=s_0+\dim\pi(V')$ | 已证 + 495/495 | `proof/h_formula/` |
> | **整数判据**：Type I $\iff\dim\pi(V')\ge q+r_1-s_0$；$V'\cap S=0$ 时 $\iff s_0\ge r_1+r$（整族类型一致）| 已证 + 495/495 | `proof/h_formula/` §推论 + `attempts/23` |
> | **C4 反例**：$q_0$ 阶 $h<q_0+r_1$ 但 $d_{\rm fin}>0$ | 反例（三路核验）| `proof/refuted/C4_type3_counterexample.md` |
> | **C4 整族不可行**：$h=6=n$ ⟹ $(5a)$ 自动；坏点映射 $\mathbb P^1\to\mathbb P^1$ 满射 ⟹ 整族排除 | [已证-纸面] + 证书 | 同上 + `verify_C4_whole_family.py` |
> | **公开例子两阶都是 Type I**（$h=q+r_1$）；$q_0$ 阶有显式可行 $\mathcal L$ | 已证 + 显式 | `proof/fernando_2gap/fernando_type.py` |
> | **遮蔽判据**（$h=n$ 且 $\dim Y\ge q-r$ ⟹ 该阶无解）| 已证 + C4 上 $\dim Y=1=q-r$ | `attempts/30,32,33` |
> | **逐阶穷举判定**（阶区间 $[q_0,n_0-p]$、图卡枚举、整数先筛）| 实现 + 回归 $\mathcal L_*$ | `tools/verification/qmin_exact.py`, `regression_Lstar.py` |
>
> ### 已撤回 / 更正（都在文件里留了痕迹）
>
> * 猜想 **T**（$q=q_0$ 时 $(5b)\iff h<q_0+r_1$）**被 C4 推翻**；
> * "该实例所有阶无解"**撤回**（$q_{\min}=3$，专家给出 $\mathcal L_*$）；
> * "$(5a)$ 只依赖 $\mathcal Z$" 曾两次更正中出错，最终结论**依赖 $\mathcal Z$**（$\operatorname{rank}\varphi=0$）；
> * 遮蔽判据原版（$\Phi$ 满射）**缺 $h=n$ 假设**、有理映射延拓只对曲线成立；
> * $q=2$ 的 $h$ 曾误报 6（应为 5，$\gcd=\lambda-1$）；
> * 阶区间曾误用 $n-p$（应为 $n_0-p$）。
>
> ### 专家 2026-11-03 的答复已落实（本轮）
>
> | 项 | 结论 |
> |---|---|
> | **Q1（$r\ge2$、$h<n$ 的判据）** | **闭合**：$(5b)\iff\operatorname{rank}[(\lambda I-A)V\ Z]=\operatorname{rank}[V\ Z]\ \forall\lambda$（零空间铅笔；= preprint Thm 4）。已用极大子式 gcd 精确实现，与 Toeplitz / $Q_{\mathcal L}$-gcd **6/6 一致**（`tools/verification/verify_Q1_nullspace.py`）|
> | 遮蔽判据的地位 | 降为**特例/充分条件**（incidence obstruction）；主判据改用零空间铅笔 |
> | 发现的自身 bug | 零空间判据若"只抽样有限个有理 $\lambda$"会**误报**（C4 的掉秩在非有理 $\lambda$）——与 §10.1 同一陷阱；已改精确 gcd |
> | C4 的 $r=2$ 比例性 | 已证：$2\times2$ 行列式在 $V$ 上恒零（基 + 基和 ⟹ 极化恒等式）|
> | 术语 | dimension obstruction / spectral obstruction / uniform spectral infeasibility / incidence obstruction |
> | 阶区间 | $[q_0,n_0-p]$ 由 preprint Thm 7 确认；$q_{\min}\le n_0-p$；代数可行无空隙、**谱可行可有空隙** |
> | 写作结构 | 专家 §6：Result 1 = 维数障碍 + 整族一致 + 公开例子；Result 2 = $n=6$ 整族谱反例（收紧射影证明）|
> | 边界统计 | 只作 exploratory evidence（专家 §6 末）|
>
> ### 开放（下一步）
>
> 1. **$r\ge2$ 的遮蔽判据**：把目标空间从 $K=\ker[C;L_0]$ 换成 $\ker\mathcal L$（专家 §Q1）——唯一不知怎么做的点；
> 2. "整数障碍是唯一障碍"是否普遍（目前只是小样本：$r=1$ 谱区全部可行）；
> 3. $\mathrm{DEC}(q)$ 的复杂度（下界或多项式算法），仍开放。
>
> ### 工程现状
>
> 三闸门 0（`audit_layout` / `audit_retractions` / `audit_lean_statements`）；`claims.tsv` **197** 条；
> 对外：`workspace/for_expert/06_...md`（更正版，待专家回复）。



> ## 专家答复（2026-11-02）与 WP1 落地
>
> - 答复原文：`archive/expert_correspondence/answer_2026-11-02_to_01.md`；摘要与行动项：
>   `archive/expert_correspondence/answer_2026-11-02_notes.md`。
> - 专家接受 B.6/B.7/B.8 与 descriptor 约化，并给出更干净的局部环证明（$v_\mu(\Delta_k)=\max\{0,k-\ell\}$）；
>   明确列出"可写进论文的 7 条"与"不要声称的 6 条"。
> - **新定理（专家 §9，WP1）已落地**：单 Toeplitz 矩阵判据
>   $$(5b)\iff\nu_s=(s+1)m-s,\qquad s=\operatorname{rank}\mathcal L,\ m=q+2p-h,$$
>   $\nu_s=\dim\ker T_s$（块 Toeplitz）。见 [proof/toeplitz_criterion](proof/toeplitz_criterion/README.md)
>   （[已证-纸面] + 与 Smith 路径 **66/66** 交叉验证）；实现
>   [tools/verification/toeplitz_criterion.py](tools/verification/toeplitz_criterion.py)。
> - 下一阶段按专家 WP1–WP4；**最优先的实验**是"同一固定 $(A,C,L_0,q)$ 内是否出现不同的指标序列"。
>
> > ## 按专家建议的推进（WP1–WP3，本轮）
>
> | 项 | 结果 | 等级 | 位置 |
> |---|---|---|---|
> | **WP1** Toeplitz 判据 | $(5b)\iff\nu_s=(s+1)m-s$；序列由 $\nu_d-2\nu_{d-1}+\nu_{d-2}$ 恢复 | [已证-纸面] + 精确验证 **66/66** | `proof/toeplitz_criterion/` |
> | **E1** 同族内 $(5b)$ 变化 | 同一 $(A,C,L_0,q)$ 内既有 $(5b)$ 成立也有失败的成员（3/23 组显式证据） | 精确验证 | `workspace/kronecker/attempts/02_family_sequences.md` |
> | **WP2-1** 增广族实现 | P1 §V 参数化，任意阶 $q$（$k=q-r$）；盲抽 $\Theta$ 命中 $(5a)$ 35/306（抽样效率，非 $(5a)$ 结论） | 实现 + 核验 | `tools/verification/p1_family.py` |
> | **G-2** 编码规模 | 常数比特长 $O(n^2(B+\log n))$，变量/方程 $O(n^3)$，次数 $\le n$ | [已证-纸面] + 精确验证 12/12（常数）| `proof/dec_q_existsR/bitsize.md` |
>
> **结论**：$\mathrm{DEC}(q)$ 是真正的存在性问题（不能由 $(A,C,L_0,q)$ 或聚合数据决定）；
> 族内盲抽 $\Theta$ 命中 $(5a)$ 只有 35/306（抽样效率，非 $(5a)$ 结论）。
> **晚间的更新**：随机实例大多**不功能可观测**（观测器不存在，$q_{\min}=\infty$），故旧的"未找到"无意义；
> 在 56 个可观测实例上 $q_{\min}\in\{\operatorname{cl},\operatorname{cl}+1\}$（40/14 分布）。
> **$q_{\min}=\operatorname{cl}+1$ 已被推翻**（[C1](proof/refuted/C1_closure_plus_one.md)）。
> 复杂度（下界或多项式算法）仍开放。
>
> ## 2026-11-03：猜想 T 被推翻；阶差的两种机制
>
> | 结果 | 等级 | 位置 |
> |---|---|---|
> | **C4**：$q_0$ 阶存在 $h<q_0+r_1$ 但 $d_{\rm fin}>0$ 的增广（Jordan 块 $A$，$n=6$）| 反例（三重核验）| `proof/refuted/C4_type3_counterexample.md` |
> | **B.10**：$(5b)$ 只需在 $\operatorname{spec}\Lambda$ 上检查（$\lambda\notin\operatorname{spec}\Lambda$ 时 $D$ 可逆）| 已证 + 3/3 | `proof/eigenvalue_confinement/` |
> | 阶差分布（结构化实例）| 精确/实验 | `workspace/augmentation_family/attempts/12,13` |
>
> **阶差的两种机制**：Type I（整数障碍，自有阶差 2 实例）与 Type III（谱障碍，文献例子与 C4）。
> 阶差分布：13 个 0、6 个 1、**1 个 2**（`diag-distinct-n7`，$p=2$、$r=1$、$q_0=2$）。
>
> **成果与工作清单（2026-11-03 新增）**：结果收敛版 [docs/08_results.md](docs/08_results.md)；
> 做过什么/别再重复 [docs/09_work_inventory.md](docs/09_work_inventory.md)。
>
> **完整命题清单**：`tools/hygiene/claims.tsv`（152 条，`python tools/hygiene/claim_index.py --grep <词>`）；
> $(5b)$ 工作总图：`archive/project_reports/5b_map.md`；重复研究复盘：`archive/process_logs/repeat_research_2026-11-02/repeat_research_postmortem_2026-11-02.md`。
>
> ## 框架更正（2026-11-02 晚·第三轮）：$(5a)$ 已由文献解决，DEC 在"完备增广族"上
>
> - 用户指出并核实：**$(5a)$ 不是硬度来源**。Fernando（arXiv:2609.33615 = [P1]）
>   给出 $q_0=\sum_j\eta_j$（functional observability indices）、**显式构造**满足 $(5a)$ 的增广（Thm 1）、
>   最小性（Thm 2）、以及**最小条件-(A) 增广的完备族**（Thm 3，§V）。
>   读后记：[literature/notes/FERNANDO_2026_BEYOND_DL.md](literature/notes/FERNANDO_2026_BEYOND_DL.md)。
> - 我们的 B.6/B.7 **不是在解 $(5a)$**：它们以 $(5a)$ 为假设，把谱条件变成**离散等式**
>   （**B.8**）：$(5b)\iff d_{\rm fin}=0\iff\sum_j\varepsilon_j=\operatorname{rank}L$
>   （左指标之和 $=$ 增广矩阵的秩；左指标 $=$ descriptor 可控性指标）。
> - ⟹ $q1$ 的精确形状：**在 P1 的完备增广族里，找 $\sum\varepsilon_j=\operatorname{rank}L$ 的成员**。
>   复杂度仍未知；今后应直接在完备族上工作，不再按图卡 $\Theta$ 枚举。
>
> ## 上一轮：T4-b **已证明**（2026-11-02 晚·第二轮）
>
> - **定理 B.7**：$(5a)$（不需要 $(5b)$）⟹ 观测器铅笔的**无穷初等因子全是 1 次** ⟹
>   $d_\infty=h-\operatorname{rank}L$；配合 B.6 得 $\sum_j\varepsilon_j=\operatorname{rank}L-d_{\rm fin}$，
>   **只有 $(5a)+(5b)$ 时**才 $=\operatorname{rank}L$（见下方 R21 与 [proof/refuted](proof/refuted/README.md)）。
>   证明见 [proof/t4b_infinite_divisors](proof/t4b_infinite_divisors/README.md)（六步：分解 → 严格等价 → 反转 → 局部等价 → 行列式因子 → 不变因子）。
> - **精确验证 151/151**（$n=6..10$，含 43 个不可行铅笔），反例 0。
> - **更正 R20**：$d_\infty$ 要用反转铅笔不变因子在 $\mu=0$ 的**阶**，不是多项式总次数
>   （旧数字是假反例）。工具已加 `d_infinity` 字段。
> - Workstream B 的 Kronecker 数据**聚合层面确定**：右指标全 0（B.6）、无穷因子全 1 次（B.7）、
>   左指标个数 $=q+2p-h$；**更正（R21）**：左指标的和是 $\operatorname{rank}L-d_{\rm fin}$，
>   只有 $(5a)+(5b)$ 时才 $=\operatorname{rank}L$。
> - 专家建议的"新必要条件" $\operatorname{rank}L\le q+2p-h$ **被我们的数据推翻**
>   （反例：$n=6$、seed 1001、$q=6$、$\operatorname{rank}L=6$、$s=2$、$\varepsilon=[5,1]$；单个左指标可以很大）。
>   正确的必要条件只有 $\#\varepsilon=q+2p-h$、$\sum\varepsilon=\operatorname{rank}L$（$(5b)$ 时）、$\varepsilon_j\ge0$。
> - **新增 Lean 内核**：[tools/lean/MyProof/KronFactor.lean](tools/lean/MyProof/KronFactor.lean)（`kron_block_factor`：B.7 第 1 步的分解恒等式；`descriptor_ker`：descriptor 约化的核等价），`check_lean.sh` 52/52 OK；`audit_lean_statements` 146 声明 / 134 条。
> - **文献对接（任务 4）**：左指标 = descriptor 系统 $(-E,-EX^{\mathsf T},B)$ 的**可控性指标**
>   （SLICOT AG08BZ；记录在 [literature/notes/DESCRIPTOR_CONTROLLABILITY_INDICES.md](literature/notes/DESCRIPTOR_CONTROLLABILITY_INDICES.md)）。
> - **下一阶段主攻**（专家 §4，已证 + 66/66）：约化 descriptor 铅笔
>   $R(\lambda)=[\lambda E-EX^{\mathsf T}\ B]$ 的**右**最小指标 $=$ $Q_L$ 的**左**最小指标
>   （[proof/descriptor_reduction](proof/descriptor_reduction/README.md)）——左指标划分问题化为 descriptor 右指标问题。
> - 三闸门全 0。
>
> ## 上一轮：B.6 出 Lean 内核 + T4-b 扫到 n=10（2026-11-02 晚）
>
> - **B.6 升级**：`[已证-纸面] + [Lean 内核] + [精确验证 150/150]`。Lean 文件
>   [tools/lean/MyProof/KronCoeff.lean](tools/lean/MyProof/KronCoeff.lean)（5 条声明，`check_lean.sh` 51/51 OK）。
> - **T4-b 压力测试**：`kron_t4b_search.py` 扫 $n=6..10$（每维 6 seed）⟹ 260 个合法铅笔、**188 个可行**、
>   **反例 0 个**（两种等价形式都核对）。仍是猜想。
> - 全部闸门 0：`audit_layout` / `audit_retractions` / `audit_lean_statements`（144 声明 / 132 条）。
>
> ## Workstream B 启动（2026-11-02）

> 专家指定：做**观测器诱导铅笔的 Kronecker 结构**（目标定理"受限 Kronecker 结构"）。
> 本轮建成三个精确工具（Kronecker 数据 / 观测器铅笔构造 / 五步扫描），自检通过；
> 4 个实例 37 个铅笔的小样本给出类型地图：可行铅笔的左最小指标非空，**没有**"只含右奇异块"的可行铅笔
> （独立确认了专家 2026-10-30 的更正）。记录：[workspace/kronecker/](workspace/kronecker/README.md)。

> ## 最新：专家复核（2026-11-01）与下一周期计划

> 专家对 [REPORT_2026-11-01_EN.md](workspace/for_expert/archive/REPORT_2026-11-01_EN.md) 给了完整回复，记录在
> [archive/expert_correspondence/expert_review_2026-11-01/README.md](archive/expert_correspondence/expert_review_2026-11-01/README.md)。要点：
>
> 1. **方向认可**；措辞改为"刻画由文献完成，剩余主要问题是**该刻画导出的固定阶可行性问题的复杂度**"。
> 2. **目标类 = $\exists\mathbb R$-completeness**（不是 NP-hardness 本身）。G.1 需补**编码规模三项**。
> 3. **停止无差别 Lean 化**：只形式化关键依赖（B.2、H.1/H.2、G.1 的代数引理）；
>    J/K.1/K.3 的 Lean **暂缓**（专家 Q4.3）。
> 4. **K.3 是复版本**（射影维数定理只给复交点）；实版本是独立缺口——已在 docs/02 与 bivector_r2 标注。
> 5. **$c_0\ne q_0$**：恒等式未证（$\min(f+g)\ne\min f+\min g$）——A.2 已标注为项目内参数。
> 6. **DEC vs MIN 分开**；不能假设阶单调、不能二分。
> 7. 下一周期三条工作线：**A 最小秩层（$\rho=\rho_{ci}$）**、**B 中间层 Kronecker 结构**、**C 硬度归约**；
>    优先级 A = B > C；Lean 只做维护。
> 8. 新文献入库：**Liu arXiv:2610.00390**（SOF 的 $\exists\mathbb R$-completeness）、
>    **Löfberg arXiv:2609.16886**（SOF NP-hard）。


> 最后更新：2026-11-01。规范见 [CLAUDE.md](CLAUDE.md)，入口见 [README.md](README.md)；**交接已归档，见 [HANDOVER_2026-11-01](archive/handovers/HANDOVER_2026-11-01.md)**。


> **2026-11-01 更新（A3 阶段）**：见 [archive/attempts_2026-10/A3_basefamily/README.md](archive/attempts_2026-10/A3_basefamily/README.md)。
> - **A3 主线**：`q1 = A2（固定 S）+ A3（∃S）`；A2 已基本收尾，A3 是唯一实质空白。
> - **唯一可信的 A3 结论**：第二实例在 $q\le4$ 上无可行 $S$ ⟹ $q_{\min}=5$（用**直接枚举 + spectral_gcd** 得到）。
> - **2026-11-01 撤回（专家 Q1 确认）**：上一条的 $q_{\min}=5$ **不成立**——该实例对任意 $\mathcal L$ 在 $\lambda=1$ 处 $(5b)$ 失败，$q_{\min}=\infty$。证书 [check_qmin5.py](archive/proof_audits/review_2026-11-01/check_qmin5.py)；证明与维度更正见 [v2 §4](archive/expert_correspondence/REPORT_FOR_EXPERT_2026-11-01_v2_EN.md)。
> - **已撤回**：系数判据 $a_0\notin\operatorname{span}\{a_j\}$（缺可分解性，即 G3）；"可行 $S$ 集是 Zariski 开"（只能主张 constructible）。
> - **中心问题**：在 $\mathrm{DEC}(q)$ 的 $K_S$ 上是否总有 $D(K_S)=K_S$（= G3 是否自动成立）。
> - **工作路径约定**（2026-11-01）：`workspace/` 是工作路径（WIP 脚本、任务笔记），`proof/` 等是归档（只在验证后写入）。

> **2026-11-01 第二轮（专家复核后的执行）** —— 本轮做完的四件事：
> 1. **止血完成**（HANDOVER v2 §7 第 0 项，六项全做）：`coeff_of_S.py` 去重 + 域断言 + 三个显式入口
>    （`coeff_forms_full` / `coeff_forms_balanced` / `feasible_by_minors`）；两处笔误 $r+t=w-q$、$r=w-v$ 在
>    A2 §40.1/§41.7/§41.8、支4、项目梳理、BRANCH4_SUMMARY 逐处更正；"固定 $S$ 可行"→"$(S)$-可行"
>    （A2 §34/§35，并降级"Zariski 开"为**构造集**）；支1 A-1 补 $q=t$ 域；ATTEMPTS 补五分支。
> 2. **商等价定理（Theorem Q）写成独立命题并证明**：[proof/quotient_equivalence](proof/quotient_equivalence/README.md)。
>    核心：铅笔秩是 $r+t$（**不是** $h-s$）；方阵 $\iff q=t$（$h-s=w_m\iff h=w$ 是另一件事）。
>    等级 [已证-纸面] + [精确验证 18 个 $Z$ / 27 例行列式恒等式]。
> 3. **$d=0$ 边界（命题 D0）**：$(A)$ 自动；$(S)\iff V\cap\ker(\lambda I-A)=0\ \forall\lambda$
>    $\iff A$ 在 $V$ 里无特征向量。**这是第二实例 $q_{\min}=\infty$ 的结构解释**。[精确验证 40/40]。
> 4. **G3 在 $q=t,r=2$ 域重做**（专家任务 3）：R17 $q=2$（$s=2$，12 个 $S$、60 个可容许 $U$）上
>    **$\dim K=1\text{–}2$ 而 $\dim D_{\rm adm}(K)=0$** ⟹ 均匀条件 $D(K)=K$ **在 $q=t$ 域也不成立**；
>    但 $a_0|_K=0$ 全部 12 例 ⟹ **无假阳性**；C1（系数路径）与直接 $\det$ 与 `check_Z` 三路**完全一致**
>    （60 个 $U$ / 24 个交叉核对）。脚本 [c301](archive/attempts_2026-10/A3_basefamily/scripts/c301_g3_square.py)。
>    ⟹ HANDOVER v2 §6 开放问题 2（"$q=t$ 且 $r\ge2$ 时 $D(K)=K$ 是否成立"）**答：否**（但不产生假阳性）。
>    **注**：handover 已归档，**不再修改**；该条只记在这里与 [TASKS](archive/workspace_notes/TASKS.md)，handover 里仍写"无证据"。
>
> **仍未做**：专家任务 4（$r=2$ 的双向量问题：$\Lambda^2E$ 的线性截面何时含可分解元）、任务 5（硬度归约）；
> `audit_escapes`（把 A2 的转义损坏做成闸门，见 §5 的说明）。
>
> **A1（2026-11-01 下午，已完成）**：固定 $U$ 的谱判据从"枚举全部极大子式"换成 **Smith 形/行列式因子**
> （[poly_smith.py](tools/verification/poly_smith.py)）：$\operatorname{rank}Q\equiv b\iff\Delta_b$ 为非零常数。
> 与旧枚举路径在 **84 个随机矩阵 + 86 个真实铅笔**（R17 $q=3,2$、c282 $q=4$、第二实例，含 $q\ne t$ 的矩形情形）上
> **0 不一致**（[verify_smith.py](tools/verification/verify_smith.py)）；$8\times8$ 用时 0.06 s。
> 判据矩阵与"行列式因子"命题已固化进 [docs/02 §I/§J](docs/02_theorems_proven.md)。
> **界线**：固定 $U$ 是多项式（精确算术模型），$\exists U$ 未知——$q1$ 的全部难度在后者。
>
> **A2（2026-11-01 下午，已完成）**：$r=2$ 的双向量问题（[proof/bivector_r2](proof/bivector_r2/README.md)）。
> 三段"自动"：$m=3$ 恒可分解；$m=4,\ell\ge2$ 恒有（二次型各向同性）；$\ell\ge N-(2m-4)$ 恒有（维数计数）。
> 剩下 $m\ge5,\ell\le3$ 有算法（$\ell=2$ 一元 gcd；$\ell=3$ 理想成员 + 有理点，可靠但可能"未决"）。
> **结论：可分解性在 $r=2$ 的大半情形里不构成障碍 ⟹ hardness 不可能来自它**。
> 实例层（$n=9,p=2,q=4,s=1$，$\dim K=6\to K'=2$）给出新观察：可分解点在**二次扩张**里，
> 720 个有理可容许 $U$ 一个都不命中 ⟹ 精确判定不能只靠有理搜索。
>
> **A3（2026-11-01，已完成）**：Theorem Q 的代数核心 **Lean 化**：
> `tools/lean/MyProof/QuotientEquivalence.lean`（`qe_colspace` / `qe_finrank` / `qe_well_defined`），
> `check_lean.sh` **17/17 OK**（退出码 0）。docs/02 H.1 的等级升为 [已证-纸面] + [精确验证] + **[Lean]**。
>
> **A4（2026-11-01，只写 blueprint）**：[11_bivector_hardness.md](workspace/q1_true/attempts/11_bivector_hardness.md)。
> 结论：硬度必须满足 (i) $m\ge5$、(ii) $\ell$ 随 $n$ 增长；$m\le4$ 与 $\ell$ 大的区域恒真、**没有**硬度空间。归约未启动。
>
> **第三轮（2026-11-01，证明复核 + Lean 扩展）**：清单见 [proof/lean_coverage.md](proof/lean_coverage.md)。
> - 新增 Lean：`RankBarrier.lean`（秩屏障内核 `rank_barrier`）、`D0Boundary.lean`（$d=0$ 内核 `d0_rank_nullity`/`d0_rank_iff`）；
>   `check_lean.sh` **19/19 OK**（退出码 0）。A.1 也确认为已有 Lean（`A3sem`）。
> - **主线的三个结构性命题现在都有 Lean**：H.1 商等价、F.1 秩屏障、H.3 $d=0$ 边界。
> - 其余全部写明"未 Lean 的具体原因"（α 矩阵行空间桥 / β 多项式 gcd / γ 特征值 / δ 代数几何 / ε ∃R / ζ 优化递归），
>   不再只写"纸面"两个字。**L2 精确验证的地位**：只能证伪，不能替代证明（见该文件 §0）。
>
> **第四轮（2026-11-01，陈述级 Lean + 一致性闸门）**：
> - 陈述级 Lean：`RankBarrier.rank_barrier_full`（F.1 本身）、`RankBarrier.five_a_iff`（$(5a)$ 的秩形式）、
>   `QuotientEquivalence.qe_full`（H.1 本身）、`D0Boundary.d0_forall`（H.3 的 $\forall\lambda$ 版）。
> - `check_lean.sh` 从 19 扩到 **31 个文件**（此前**不在闸门里**的 12 个 P 递归/$(3,1)$ 层文件全部纳入），**31/31 OK**。
> - 新增 [tools/lean/STATEMENT_MAP.md](tools/lean/STATEMENT_MAP.md)（每个 Lean 声明 ↔ 命题 ↔ **差异**）
>   + [audit_lean_statements.py](tools/hygiene/audit_lean_statements.py)（73 声明 / 54 条 / 0 问题）；
>   CLAUDE §4 硬规则 6：`[Lean]` 必须带**声明名**，且只能证"内核"时写 `[Lean 内核]`。
>
> **第五轮（2026-11-01，α 桥）**：新增 `tools/lean/MyProof/AlphaBridge.lean`（4 条）——
> `alpha_colspace`（$[T\mid Z]$ 的列空间 $=\operatorname{range}T\sqcup Z$）、
> `alpha_rank_dual`（**行秩 = 列秩**）、`alpha_row_mul`（$A^{\mathsf T}\ell=\ell\circ A$）、
> `alpha_five_a`（$(5a)$ 的秩形式）。`check_lean.sh` **32/32 OK**；STATEMENT_MAP **77 声明 / 58 条 / 0 问题**。
> **还缺**：把"矩阵当数据"（`Matrix m n K` → 行空间）建模——这步不影响已证定理，只影响"论文的 rank 记号"能否逐字搬进 Lean。
>
> **第六轮（2026-11-01，α 桥补完 + B.3）**：
> - α 桥补完：`AlphaBridge.alpha_matrix_rank_row` / `alpha_matrix_rank_col`（**真矩阵**的秩 = 行/列空间维数），
>   加上此前的 `alpha_colspace` / `alpha_rank_dual` / `alpha_row_mul` / `alpha_five_a`。
> - **B.3（$\rho=0$ 层）Lean 化**：`Rho0Layer.rho_zero_iff`（$\pi_J V=\bot\iff V\le J$）、
>   `five_a_of_le`（$V\le J$ 时 $(5a)\iff AV\le J$）、`five_b_auto`（$AV\le J$ ⟹ $(5b)$ 对每个 $\lambda$ 自动）。
> - `check_lean.sh` **33/33 OK**；STATEMENT_MAP **82 声明 / 63 条 / 0 问题**。
>
> **第七轮（2026-11-01，K.2 内核）**：新增 `tools/lean/MyProof/Isotropy.lean`（3 条）——
> `exists_root_quadratic`（$a\ne0$ 时 $at^2+bt+c$ 在代数闭域有根）、
> `exists_ne_zero_quadraticMap_eq_zero`（**$\dim\ge2$ 的二次型有非零零点**）、`K2_isotropic`（限制到 $\ge2$ 维子空间）。
> `check_lean.sh` **34/34 OK**；K.2 在 docs/02 标 **[Lean 内核]**——未形式化"Klein 二次型 $=0\iff$ 可分解"（需 $\Lambda^2$/Plücker 建模）。
>
> **第八轮（2026-11-01，B.1 商铅笔）**：新增 `tools/lean/MyProof/PencilEquivalence.lean`（4 条）——
> 核心恒等式 `finrank_sup_eq_add_quotient`（$\dim(W\sqcup J)=\dim J+\dim\pi_J(W)$），
> 以及 B.1 的逐 $\lambda$ 版 `pencil_rank_eq` 与 **$\forall\lambda$ 原句** `pencil_rank_forall`。
> `check_lean.sh` **35/35 OK**；docs/02 B.1 等级升为 [已证] + **[Lean]**。
> ⟹ **B 组里 B.1、B.3 已是 Lean**；B.2/B.4/B.5 仍纸面（都依赖特征值/PBH，γ 类）。
>
> **第九轮（2026-11-01，γ 桥 / A.2 内核）**：新增 `tools/lean/MyProof/Eigen.lean`——
> `exists_eigenvector`（代数闭域上端同态有特征向量）、
> `finrank_lt_of_eigenvector_mod`（$V\cap J=0$、$AV\le V+J$、$(\lambda I-A)v\in J$ ⟹ **$(5b)$ 在 $\lambda$ 处严格失败**，
> 两种情形各掉 1 维：核非平凡 / 像与 $J$ 交非平凡）。
> `check_lean.sh` **36/36 OK**；docs/02 A.2 标 **[Lean 内核]**——**缺**"$A$ 在 $V$ 上的诱导端同态"（$(V\sqcup J)/J\simeq V$ 的线性等价）这一步，串起来即可得 A.2 陈述。
>
> **第十轮（2026-11-01，A.2 升到陈述级）**：`Eigen.c_pos_of_five_b` ——
> $V\ne0$、$V\cap J=\bot$、$AV\le V\sqcup J$ 与"$(5b)$ 对所有 $\lambda$ 成立"**矛盾**（即 $c\ge1$）。
> 诱导端同态 $\varphi=e^{-1}\circ(\pi\circ A|_V)$ 已在该定理内构造（$e:V\simeq\pi(V\sqcup J)$）。
> docs/02 A.2 等级升为 **[已证] + [Lean]**；`check_lean.sh` **36/36 OK**。
>
> **第十一轮（2026-11-01，A.3 维数部分）**：新增 `tools/lean/MyProof/A3Bound.lean`——
> `a3_rows`（$q\ge r$）、`a3_epsilon`（$q\ge r+\varepsilon$，把"$L_0$ 非解"写成 $V_0\ne V$）、
> `a3_rho`（$c\ge1\Rightarrow q\ge\rho+1$）、`a3_lower_bound`（合取）。
> 配合 `Eigen.c_pos_of_five_b`（$(5b)\Rightarrow c\ge1$），**A.3 的维数部分闭环**；
> docs/02 A.3 标 [已证] + **[Lean]**，并注明**未覆盖 $c_0$**（属 A.4/$P$ 的语言）。
> `check_lean.sh` **37/37 OK**。
>
> **第十二轮（2026-11-01，结构清理 + C.1）**：
> - **去重**：维数引理抽到 `tools/lean/MyProof/Prelude.lean`（唯一一份证明），其余文件 `import MyProof.Prelude` + 一行别名；
>   `check_lean.sh` 先 `lake build MyProof.Prelude` 再逐文件编译。
> - **C.1 Lean 化**：`C1Closure.lean` —— $A$-不变闭包（所有含 $J$ 的 $A$-不变子空间的交）、
>   `c1_of_closure_top`（闭包 $=\top$ ⟹ $V=\top$）、`c1_finrank`（$q_{\min}=n$）。
> - **工作流**：WSL 的 `~/WorkSpace/lean4/MyProof` 是真正的 lake 工程（Windows `tools/lean/` 只是留档）；
>   现在可直接从 Windows 经 `\\wsl.localhost\...` 拷贝单文件并在 WSL 里 `lake env lean` 验证，不必跑全量回归。
>
> **第十三轮（2026-11-01，按约定重组 proof/）**：
> - `proof/<claim>/` 统一为 **01_描述与意义 / 02_证明 / 03_验证 / lean/**（参照 `proof/5b_upper_bound/`）。
>   本轮建成两个范例：[proof/quotient_equivalence/](proof/quotient_equivalence/README.md)（H.1）
>   与 [proof/d0_boundary/](proof/d0_boundary/README.md)（H.3），并把两个 `.lean` 源文件迁进各自的 `lean/MyProof/`。
> - `check_lean.sh` 现在同时收 `tools/lean/MyProof/` 与 `proof/*/lean/MyProof/`；
>   `audit_lean_statements.py` 同样扫两处。
> - **待迁**：RankBarrier(F.1)、PencilEquivalence(B.1)、Rho0Layer(B.3)、Eigen(A.2+γ)、A3Bound(A.3)、
>   A3sem(A.1)、AlphaBridge(α 桥)、Isotropy(K.2)、C1Closure(C.1)。
>
> **第十四轮（2026-11-01，B.4）**：新建 [proof/b4_full_space/](proof/b4_full_space/README.md)（按新约定：01/02/03 + lean/）——
>
> **第十五轮（2026-11-01，B.5 内核）**：新建 [proof/cyclic_vector_criterion/](proof/cyclic_vector_criterion/README.md) 的四件套 + `lean/MyProof/CyclicVector.lean`——
> `cyclicSpan`（循环子空间）、`isCyclic_iff`（$v$ 循环 $\iff$ 无含 $v$ 的真 $T$-不变子空间）、
> `ker_invariant_of_left_eigen`/`ker_ne_top_of_left_eigen`（左特征向量的核是真不变子空间）、
> `not_cyclic_of_left_eigen`（**$(5b)$ 失败 $\Rightarrow$ $v_W$ 不循环**）。
> B.5 标 **[Lean 内核]**：**缺**"反之"（不循环 $\Rightarrow$ 存在左特征向量，需要在商空间 $W/U$ 上取特征向量再拉回）。
> `B4FullSpace.b4_finrank_iff`（$\dim(ME+J)=n\iff\ker M^{\mathsf T}\cap J^{\perp}=0$）与
> `b4_iff_no_eigenvector`（**陈述本身**：$V=E$ 时 $(5b)\iff A^{\mathsf T}$ 在 $K$ 里无特征向量）。
> 全程只用对偶配对（`Submodule.dualAnnihilator_sup_eq`、`LinearMap.ker_dualMap_eq_dualAnnihilator_range`、
> `Subspace.finrank_add_finrank_dualAnnihilator_eq`）。`check_lean.sh` **41/41 OK**。
>
> **新暴露的问题**：`c299`（"修正后系数判据"的端到端）**一直**在报"4 次检验 / **3 次失败** / 6805 次跳过"——
> 我用**旧模块**复跑，三个数字完全相同 ⟹ 不是本轮改动引起的，是**一直存在**的失败，只是它不在 §9 的
> 一键检查清单里，所以没人看见。结论：A2 §37 的系数判据（"$K\not\subseteq G/S$ 且 $a_0|_K\ne0$"）
> 应视为**未通过**，不要再引用它的"一致"；6805 次跳过是"$S\not\subseteq V\cap H$"被 `setup` 的维数断言挡掉（旧代码同样的断言）。
>
> **第十六轮（2026-11-01，B.2 的 PBH 核心）**：新建 [proof/top_layer_observability/lean/MyProof/PBH.lean](proof/top_layer_observability/lean/MyProof/PBH.lean)——
> `Observable`（$\bigcap_n\ker(DT^n)=0$）、`pbh_iff`（**PBH**：可观测 $\iff$ 不存在 $\ker D$ 里的特征向量）、`pbh_exists_eigenvector`。
> 证明用循环子空间 + 各向同性式论证（$D$ 在 $\operatorname{span}\{T^nx\}$ 上为零，其上取特征向量得矛盾）。
> B.2 标 **[Lean 内核]**：**缺**分块形式 $Q_{\mathcal V}(\lambda)=\begin{pmatrix}-D_W^{\mathsf T}\\ \lambda I_d-T_W\end{pmatrix}$（需 $X\oplus W$ 分解）。
>
> **第十七轮（2026-11-01，$W\oplus J$ 工具 + H.2）**：
> - [proof/h2_dim_arithmetic/](proof/h2_dim_arithmetic/README.md)：H.2 升为 [已证]+[Lean]（`DimArithmetic.r_add_t`/`square_iff`/`m_iff_h`，ℤ 陈述 + `no_truncation` 兜 ℕ 截断）。
> - [proof/xw_decomposition/](proof/xw_decomposition/README.md)：新工具 `ProjW.lean`（投影 `projW`/`projJ`、压缩 `compression`、两条桥梁 `dualAnnihilator_apply_eq_projW`/`dualAnnihilator_compression`）——B.2 与 B.5 缺的是同一块，现已备齐。
> - `check_lean.sh` **45/45 OK**；STATEMENT_MAP **126 声明 / 111 条 / 0 问题**。

---

## 1. 结论一句话

$$\boxed{\ q1\ \textbf{仍开放};\qquad \text{但 }q_{\min}\ \text{的\textbf{刻画}已被 Fernando 2026 两篇完成（P1+P2）};\qquad \text{项目唯一站得住的靶子 = \textbf{复杂度}}\ }$$

> **2026-10-30 文献裁决**（详见 [docs/07 §5.2](docs/07_literature_review.md)、[literature/notes/FERNANDO_2026_TWO_PAPERS_vs_PROJECT.md](literature/notes/FERNANDO_2026_TWO_PAPERS_vs_PROJECT.md)）：
> [P1] arXiv:2609.33615 与 [P2] arXiv:2609.37992 已给出**逐阶完整刻画**（阶谱 $\Sigma_{FO}$、每阶充要、$\nu_{\min}=\min\Sigma_{FO}$、构造），
> 其中 Thm 5 的 $\exists Z$ 判据**就是**本项目的 $\exists(\mathcal U,\mathcal H)$（换坐标）。
> 两篇**都没有复杂度结论**（全文 `complexity`/`polynomial time`/`NP` 命中 0；$\exists\Theta$ 仍是半代数可行性，只在例子里精确求值）。
> ⟹ 本项目的"层程序/格判据/$\rho_{ci}$/$\tau$ 消除"应**降级为重新发现**并改为引用；**唯一新问题** = $(S)$-over-charts 的判定复杂度。

---

## 2. 已解决（有效成果）

| # | 成果 | 等级 | 位置 |
|---|---|---|---|
| 1 | **$P(A,B,S)$ 的递归定理**：$\mathcal P(Y,C,\Phi,T)=\dim T+\mathcal P(Y',C',\Phi')$ | [已证] 两方向 | [proof/p_is_polynomial/theorem.md](proof/p_is_polynomial/theorem.md) |
| 2 | **$O(n^4)$ 算法**（含终止性） | [已证] | [proof/p_is_polynomial/algorithm.md](proof/p_is_polynomial/algorithm.md) |
| 3 | **见证构造**：每个 $P$ 值附一个可行 $W$ | [精确验证 36/36]（$n{=}4,5,6$） | [tools/p_algorithm/c197_P_witness.py](tools/p_algorithm/c197_P_witness.py) |
| 4 | **Lean 形式化**：10 条（$({\ge})$ 半、可行性下降、$\Phi'$ 良定义、截面、构造、提升引理） | [Lean] `lake build` 0 error | [tools/lean/](tools/lean/README.md) |
| 5 | **下界** $q\ge\max(r+\varepsilon,\ \rho+\max(c_0,1))$ | [已证] | [proof/lower_bound/](proof/lower_bound/README.md) |
| 6 | **顶层判据**：$\rho=d$ 时 $(5b)\iff(D_W^{\mathsf T},T_W)$ 可观测 | [已证] + [精确验证 65/65] | [proof/top_layer_observability/](proof/top_layer_observability/README.md) |
| 7 | **$\rho=d_0{+}1$ 层判据**：二次型 $\det[b;S_\tau b]\not\equiv0$ | [精确验证 46/47] | [proof/rho1_layer/](proof/rho1_layer/README.md) |
| 8 | **$\rho=0$ 层**：$\mathcal V\subseteq\mathcal J$，$(5b)$ 自动 | [已证] | [proof/rho0_layer/](proof/rho0_layer/README.md) |
| 9 | **$\rho_{ci}=P(T,B,U_0)$**（算术侧可算） | 由 1–2 得 | [docs/04_structure.md](docs/04_structure.md) |
| 10 | **秩屏障**：层可行 $\Rightarrow\rho\le\min_\lambda r(\lambda)$（$r(\lambda)=\dim\pi(\mathbb C^n(\lambda I-A))$）；推论 $\min_\lambda r<\rho_{ci}\Rightarrow$ **无解** | [已证-纸面] + [精确验证 1484+113] | [proof/rank_barrier/](proof/rank_barrier/README.md) · [docs/02 F](docs/02_theorems_proven.md) |

---

## 3. 已推翻（保留记录）

| 命题 | 反例/证书 |
|---|---|
| $q_{\min}=\dim V+1$ | `counterexample_refute_dimV1.json`（$n{=}5$）|
| $q_{\min}=d+\max(c_0,1)$ | `counterexample_candidate.json`、`counterexample_d4.json`、`counterexample_p2.json` |
| $q_{\min}=\max(r+\varepsilon,\rho^*+1)$ | `counterexample_max_r_eps_rho_star_plus1_n5/n6_*.json`、`counterexample_refute_layer_formula_2026-10-25.json` |
| $q_{\min}=\max(r+\varepsilon,\rho^*+\max(c_0,1))$（$F_3$）| `counterexample_f3_n4_2026-10-27.json` |
| 拟阵/TAP 归约（"坐标层 NP-hard 传递"）| [archive/attempts_2026-10/q1_true/01_matroid_tap.md](archive/attempts_2026-10/q1_true/01_matroid_tap.md) §7.9 的显式反例 |

全部证书在 [proof/refuted/certificates/](proof/refuted/certificates/)。

---

## 4. 开放（唯一真问题）

$$\text{判定 }(\rho,c)\ \text{是否可达（即 }(5b)\text{ 是否可满足）的复杂度}$$

- 若多项式 ⟹ **$q1$ = 假**；
- 若 $\exists\mathbb R$-hard ⟹ **$q1$ 强 hard**。

笔记：[docs/05_open_questions.md](docs/05_open_questions.md)。

---

## 5. 待补的两件小事

1. $\sigma$ 存在性的 Lean 化（通用提升引理已进，[tools/lean/PRecursionSigma.lean](tools/lean/PRecursionSigma.lean)）；
2. ~~文献核查：**Emre–Hautus (SIAM JCO 18(4), 1980)** 必须读~~ —— **已读** ✓（`literature/notes/SURVEY_2026-10-28.md` §87：只给 supremal、不抢占、$P$ 的新颖性保住 ✓；STATUS 此条 2026-10-30 更正）。

---

## 6. 本轮新增（2026-10-27）

| 项 | 内容 | 位置 |
|---|---|---|
| 逐层判据 #2 | $c_0=1$、$\rho=d$：**循环向量判据**（可行 $\iff v_W$ 是 $T_W$ 的循环向量）| [proof/cyclic_vector_criterion/](proof/cyclic_vector_criterion/README.md)（[精确验证 35/35]，负侧待构造）|
| 路线总表 | **约 30 条**历史路线 + 三个降落点（重建版）| [archive/attempts_2026-10/q1_true/00_attempts_and_barriers.md](archive/attempts_2026-10/q1_true/00_attempts_and_barriers.md)|
| 地板测量 | $\rho^*$ 与 $\rho_{ci}$ 的 gap 分布 $\{0{:}7,1{:}8,2{:}1\}$（$d\le3$）| [archive/attempts_2026-10/q1_false/08_floor_gap.md](archive/attempts_2026-10/q1_false/08_floor_gap.md)|
| 全项目审计 | 885 文件的逐目录审计与清单 | [archive/process_logs/AUDIT_2026-10-27.md](archive/process_logs/AUDIT_2026-10-27.md)|
| $(2,1)$ 层 | 子式次数 $\le(2,2)$ [已证]；"有公根"的 $\tau$ 集闭 [已证]；**固定 $(\mathcal U,\mathcal H)$ 时该层已完全可判**（$w\ne0$：坏集仿射；$w=0$：恒不可行）；还需模 $B$ 的特征方向（定理 11.1-更正版）⟹ 该层稀有（随机 0/216）；必要条件之一；猜想 11.4 已被证伪（$\dim$ 比较是真判据） | [proof/rho1_layer/theorem.md](proof/rho1_layer/theorem.md) §9 |
| Q5 否决 | "可控性"刻画 $(5b)\iff$ 可控**是错的**（输入 $\beta(\mathcal H)\subseteq B$ 恒为零）；层判据只走铅笔形式 | [proof/controllability_equivalence/](proof/controllability_equivalence/theorem.md) §8 |
| $(k,1)$ 判定 | **Bézout 线性化**：层可行 $\iff$ 某个极大子式在 $\mathcal A$ 上不恒为零（系数比较）——引理 17.2 的 **m=2 已证**（rank = D+max deg +1）；m≥3 缺 syzygy 计算| [proof/rho1_layer/theorem.md](proof/rho1_layer/theorem.md) §17 |
| $(5b)$ 拆分 | $(\mathrm{b})$ 秩上界 = 系数比较 [已证]；$(\mathrm{a})$ 秩下界需 T11；充分判据（两子式互素）[已证] | [proof/rho1_layer/theorem.md](proof/rho1_layer/theorem.md) §20 |
| **S1 维数路线已死（加细版）** | 可行性**不由** $(\rho,c,\mu,\nu)$ 决定，也**不由** $(\rho,\mu,\nu,\kappa)$ 决定（4 组全部分歧）⟹ 秩型不变量都不够；只剩 constructible 集判定或硬度 | [workspace/q1_false/S1_dimension_route_dead.md](workspace/q1_false/S1_dimension_route_dead.md) |
| **S1 充要判据被推翻** | $\dim K\ge\rho$ 的"充要"形式被精确反例反驳（$n{=}4,\rho{=}2,c{=}1$）；只剩**充分方向**（定理 22.1 + 单调性）| [proof/refuted/S1_criterion_iff.md](proof/refuted/S1_criterion_iff.md) |
| $(\rho,c)$ 判据 | **$\dim\beta(\mathcal H)=\rho-1$ ⟹ 层判定 = 维数比较**（[已证] 定理 21.4/推论 21.5）；覆盖 $(2,1)$、$(3,2)$、$c\ge\rho-1$ | [proof/rho1_layer/theorem.md](proof/rho1_layer/theorem.md) §21 |
| $c=1$ 总览 | T1–T11、$(2,1)$ 完整可判、$(k\ge3,1)$ 只差一个 Hilbert 函数 | [proof/layer_program/](proof/layer_program/README.md) |
| 主线逻辑自省 | 层程序 ⟹ $q1$ 的二选一；$q1$ 的"结"= $\mathrm{Bad}$ 是投影时的包含判定（$\forall\exists$）；**与次数无关**，只与 $W_0$ 是否唯一有关（$(3,1)$）| [workspace/q1_false/mainline_logic.md](workspace/q1_false/mainline_logic.md) |
| **文献综述（docs）** | 最小阶功能观测器的进展：存在性 2026 已被完整刻画；**复杂度仍开放** | [docs/07_literature_review.md](docs/07_literature_review.md) |
| 文献综述 | 四条线（设计算法/几何/铅笔-Kronecker/复杂度）+ "不要重复做"索引 + 待读清单 | [literature/notes/SURVEY_2026-10-28.md](literature/notes/SURVEY_2026-10-28.md) |
| 新旧框架对照 | 旧 20 条定理的现状（多数已废）| [archive/framework_map/README.md](archive/framework_map/README.md)|

## 6.5 2026-10-30 接手者回合（文档与判据）

| 项 | 内容 | 位置 |
|---|---|---|
| **秩屏障（新命题）** | 层可行 $\Rightarrow\rho\le\min_\lambda r(\lambda)$；推论 $\min_\lambda r<\rho_{ci}\Rightarrow$ 无解；§82 反例即 $r(0)=1<3$ | [proof/rank_barrier/](proof/rank_barrier/README.md)、[docs/02 F](docs/02_theorems_proven.md) |
| **MIN-ROWS 不总有解** | 3 个写死的 $\operatorname{rank}(A)=1$ 实例：$\rho_{ci}>r(0)$ ⟹ **无解**（$q_{\min}=\infty$）；随机族 58/58 同样 | [no_solution_certificate.py](proof/rank_barrier/no_solution_certificate.py) |
| 账本屏障审计 | 30 个账本实例：无一被屏障否定；有见证者全满足 $\rho_{ci}\le\rho_{\rm wit}\le\min r$（对 $P$ 的独立交叉检查）| [c201_barrier_audit.py](tools/ledger/c201_barrier_audit.py) |
| **文献复核（q1 第一优先）** | 2026-10-30 又查到一篇 Fernando 2026：**arXiv:2609.33615**（"完整的最小 (A)-增广族" + 充要谱条件，与本项目 $(5a)/(5b)$ 逐项相同）；摘要**无复杂度声明** ⟹ **q1 仍开放** ✓。但它直接对着 $\exists(\mathcal U,\mathcal H)$，**必须读**：它对族上 $(S)$ 给的是"判定算法"还是"存在性刻画" | [docs/07 §5.1](docs/07_literature_review.md)、[literature/SEARCH_LOG.md §5](literature/SEARCH_LOG.md) |
| **新下界 $q_0$（q1 相关）** | $q_{\min}\ge q_0=\min\{\dim\mathcal V:(5a)\}$，且 $q_0$ **多项式可算**（全局秩保留，$\sum\eta_j$）；**6/20 个账本实例比 A.3 更紧**；所有见证 $q_{\rm wit}\ge q_0$ ✓ | [docs/02 A.4](docs/02_theorems_proven.md)、[c208_q0_lower_bound.py](tools/ledger/c208_q0_lower_bound.py)、[c206](proof/layer_program/c206_paper_example.py)、[c207](proof/layer_program/c207_q0_eta.py) |
| **互补障碍定理（已更正）** | **若 $\ker C=\mathcal V\oplus Z$（即 $N_c=h=n-p$）且 $\dim V\ge1$，则 $(S)$ 必失败**（唯一极大子式是 $\ker C$ 基下的行列式，$\lambda$-次数 $=\dim V\ge1$、首项 $=\det[V\mid Z]\ne0$）。只在 $q=n-r_1$ 时可能发生。宽矩阵**不保证**无此障碍（[R14](proof/refuted/README.md)：$Z\subseteq\mathcal V$ 且 $A|_Z$ 有结构时宽矩阵也失败）（[c218](proof/layer_program/c218_wide_case.py)：宽/$h=n-p$ 114/114 通过；方阵/$h=n-p$ 0/88）。"可行 $\Rightarrow h<n-p$" 已被 R13 推翻 | [proof/h_bound/](proof/h_bound/README.md)、[R13](proof/refuted/README.md)、[c218](proof/layer_program/c218_wide_case.py) |
| **Phase II（进行中）** | ① all-bad 是**真实机制**：P2 例子在 $q=4$ 上 24/24 精确 $(S)$ 全失败、$q=5$ 上 24/24 成立（与 $\nu_{\min}=5$ 一致）；② **引理 4**：$\operatorname{rank}(CAZ)=d$ 的顶层上 $(A)$ **自动成立**（P2 例子 486/486），all-bad 发生在整个顶层 ⟹ 结构解释；③ 新工具 [spectral_gcd.py](tools/verification/spectral_gcd.py)（极大子式 gcd，精确）；④ 禁区：有限实 $\lambda$ 采样会造假"通过"（已记 CLAUDE §10.1）| [spectral_locus §7–8](proof/spectral_locus/README.md)、[c212](proof/layer_program/c212_allbad_exact.py)、[c213](proof/layer_program/c213_strata.py)、[QA9](archive/expert_correspondence/QA9_2026-10-30.md) |
| **Phase I（专家路线图）** | ① 引理 1（$\lambda=\infty$ 处秩 $=h$，紧化无假失败）、引理 2（Bad 可构造、每层闭、Good 每层开，**修正版 O1**）、引理 3（Smith 证书）⟹ **$\mathrm{DEC}\text{-}\Theta\in\exists\mathbb R$**（用 $Z$-表述，不枚举图卡，$\forall\lambda$ 被恒等式消去）；② 点数旁证：P1 例子中 $L_{0,1}$ 处处满秩 $h=5$、$L_{0,0}$ 在 $\lambda=-5$ 降为 4 ✓；③ $L_0$ 的 $\operatorname{row}C$ 行可去掉（$q_{\min}$ 减 1，100/100）⟹ P2 的"$L$ 独立于 $C$"假设可用 | [proof/spectral_locus/](proof/spectral_locus/README.md)、[proof/l0_reduction/](proof/l0_reduction/README.md)、[QA9](archive/expert_correspondence/QA9_2026-10-30.md) |
| **$\mathrm{DEC}(q)\in\exists\mathbb R$（chart-free，2026-10-31 完成）** | 按 QA14/QA15 的 chart-free 方案：变量 $S,Q,Y,K,G_A,R,J,A_Q^W,X_0..X_{t-1}$、约束 7 条、规模 **$O(n^3)$**、次数 $\le n$、只有 $O(n)$ 个 $s$ 分支；两实例机器验证（R17 3 族点 7/7×3 + 左逆；第二实例 **10/10**）；边界用例（$t=0$、$V\cap H=0$、$s=0$、$Z=H$、$q=t$；**$q<t$ 已证为空**）；核心引理与"左逆⟹单射"**已 Lean 验证** | [proof/dec_q_existsR/](proof/dec_q_existsR/README.md)、[c259](proof/layer_program/c259_chartfree_full.py)、[c260](proof/layer_program/c260_encoding_check.py)、[c264](proof/layer_program/c264_general_check.py)、[c265](proof/layer_program/c265_boundary_cases.py)、[c266](proof/layer_program/c266_s0_case.py)、[QA15](archive/expert_correspondence/QA15_2026-10-31.md) |
| **$d=4$ 谱步（可判，批量已跑）** | ①"被覆盖"闭、②$\mu\ge1$ 轨迹 $=B^\perp\cong\mathbb P^2$、③**可行 $\varphi$ 至多 2 个**（转移映射 + 线性约束 ⟹ $\mathbb P^1$ 上三个二次型）⟹ 有限计算；④批量 12 个随机实例：**11 个无可行 $\varphi$（层不可行，已证）、1 个层可行**，没有中间情形 ✓；⑤陷阱：$f$ 不下降到 $X/B$。**仍缺**：二次域解、退化线的实现 | [SPECTRAL_STEP_DESIGN.md](proof/layer_program/SPECTRAL_STEP_DESIGN.md)、[c204](proof/layer_program/c204_d4_finite_phi.py)、[c205](proof/layer_program/c205_d4_batch.py)、[c202](proof/layer_program/c202_d4_spectral_scan.py)、[c203](proof/layer_program/c203_d4_generic_sweep.py) |
| §82 证书 | 原脚本有 bug（`lift` 被 `% 1` 清零）；原作者已采纳 λ=0 的三行证明（v2 + RCP §82.6）| [verify_counterexample_certificate_v2.py](proof/layer_program/verify_counterexample_certificate_v2.py) |
| E3 的等级 | 从 [已证] 降为 **[精确验证 1128/1128]**（纸面证明从未复核）| [docs/00 §0.3](docs/00_problem.md)、[verify_E3.py](proof/pencil_equivalence/verify_E3.py) |
| C.2 措辞 | 原"μ=1 实例"其实 **w=0**（$H=\langle e_5\rangle$、$w=\pi(e_6)=0$）⟹ 归 C.5；旧表里的 $T$ 是错的；修正后三组一致 ✓。**两个方向都补了真实实例**：被覆盖（gcd 次数 2 + 直接验 25/25）、不被覆盖（gcd 次数 0 + 见证 $\mathcal L=[e_1;e_2;e_3;e_6]$）✓ | [docs/02 §C](docs/02_theorems_proven.md)、[VERIFICATION_STATUS §5.3](proof/rho1_layer/VERIFICATION_STATUS.md)、[verify_mu1_w_ne_0_instance.py](proof/rho1_layer/verify_mu1_w_ne_0_instance.py)、[verify_mu1_w_ne_0_not_covered.py](proof/rho1_layer/verify_mu1_w_ne_0_not_covered.py) |
| 复杂度类/底域 | README 新增 §4.5：$\exists\mathbb R$-hard 与 NP-hard 的界线、$\mathbb C$ vs $\mathbb Q$ | [README.md](README.md) |
| 纪律 | CLAUDE §7 第 **21** 条：证书脚本先打印并 assert 不变量 | [CLAUDE.md](CLAUDE.md) |
| 闸门 | `audit_layout` 现在查 attempts 的 **8 个**小节 + 是否登记进 ATTEMPTS；T11 入表 | [tools/hygiene/audit_layout.py](tools/hygiene/audit_layout.py)、[ATTEMPTS.md](ATTEMPTS.md) |

---

## 7. 下一步（2026-10-28 重排）

思路整理见 [workspace/q1_false/STRATEGY_2026-10-28.md](workspace/q1_false/STRATEGY_2026-10-28.md)。
整个 $q1$ 塌成三个子问题，按此排序：

| 序 | 子问题 | 任务 | 为什么排这个位置 |
|---|---|---|---|
| **1** | **S1**（$c\ge\rho-1$）| 把 $P$ 的递归推广成"**带整数不等式约束的最小维数**"：$\exists(\mathcal U,\mathcal H)$ 使 $(5a)$、$\dim\beta(\mathcal H)=\rho-1$、$\dim\mathrm{Bad}<\dim\mathcal A$ | 这一区**全是线性+整数条件**，与已解决的 $P$ 同型；且从未被攻击过 |
| 2 | S2（$c<\rho-1$）| 补 T11（$m\ge3$ 的 syzygy Hilbert 函数）| $m=2$ 已证，工程量大但风险低 |
| 3 | S2（替代）| Kronecker 型条件（Dodig / Emre–Hautus）| 理论现成，但"子空间补全"版本要自己证 |
| 4 | S3 / 硬度 | T9：Löfberg gadget 归约 | 风险高收益大，等 1–3 有结论后再试 |

**里程碑（任务 1 的第一步）**：把 $\dim\mathrm{Bad}$、$\dim\mathcal A$ 写成 $(\mathcal U,\mathcal H)$ 的显式线性代数表达式，
判断"$\dim\mathrm{Bad}<\dim\mathcal A$"是否等价于关于 $\mathcal U$ 的**线性/秩不等式组**。

---

## 7.4 交接（已归档）

2026-11-01 的三步交接已完成（第 3 步确认见 `HANDOVER2` §10），两份文档已归档：

- [archive/handovers/HANDOVER_2026-11-01.md](archive/handovers/HANDOVER_2026-11-01.md) —— **最新交接**（五分支、三条更正、开放问题、下一步）。
- [archive/handovers/HANDOVER2_2026-11-01.md](archive/handovers/HANDOVER2_2026-11-01.md) —— 接手方的复核与三项异议。

更早的：[HANDOVER_2026-10-31_final.md](archive/handovers/HANDOVER_2026-10-31_final.md)、
[HANDOVER2_2026-10-30.md](archive/handovers/HANDOVER2_2026-10-30.md)、
[HANDOVER_2026-10-29.md](archive/handovers/HANDOVER_2026-10-29.md)、
[STATUS_2026-10-26.md](archive/handovers/STATUS_2026-10-26.md)。

## 7.5 技术报告

[archive/paper_drafts/TECHNICAL_REPORT_2026-10-29.md](archive/paper_drafts/TECHNICAL_REPORT_2026-10-29.md)：已证、已否定、剩余内容的一份自包含汇总（推荐先读）。

## 8. $q1$ 的**证明支撑状态**（2026-10-29 汇总，不含任何实验替代）

### 已证（可用于论文）

| # | 结论 | 位置 |
|---|---|---|
| 1 | **T11**：$\gcd=1\Rightarrow$ 存在 $D_0\le 2d(m-1)$ 使 $\Phi_D$ 行满秩（对 $m$ 归纳，$m{=}2$ 用 Sylvester）| [§27](proof/rho1_layer/theorem.md) [已证]；[精确验证 195/195](proof/rho1_layer/verify_t11.py) |
| 2 | **$\tau$ 量词可消**：固定 $(\mathcal U,\mathcal H)$ 时，层可行 $\iff$ 某极大子式在 $\mathcal A$ 上不恒零（**有限**代数判据；$\rho$ 固定时多项式，$\rho$ 随 $n$ 增长时规模指数级）| §17 + §27 [已证]；2026-10-29 更正 |
| 3 | $(5a)\iff T(\mathcal U)\subseteq\mathcal U$（商形式）| [docs/02 A.0](docs/02_theorems_proven.md) [已证] |
| 4 | 单调性：$\beta(\mathcal H_1)\subseteq\beta(\mathcal H_2)$ ⟹ $\mathcal H_2$ 可行 $\Leftarrow$ $\mathcal H_1$ 可行 | §25.1 [已证] |
| 5 | Lean：$\sigma$ 存在性的**区间包含**（一般形式，3 条）| [tools/lean/PRecursionSigmaRange.lean](tools/lean/PRecursionSigmaRange.lean) [Lean] 退出码 0 |
| 6 | 算术侧 $P\in\mathbf P$（$O(n^4)$）+ Lean 10 条 | [proof/p_is_polynomial/](proof/p_is_polynomial/README.md) [已证]/[Lean] |

### 已反驳（有证书，按规范保留）

| 结论 | 证书 |
|---|---|
| S1 充要判据 $\dim K\ge\rho$ | [proof/refuted/S1_criterion_iff.md](proof/refuted/S1_criterion_iff.md) |
| 任何只看 $(\rho,c,\mu,\nu)$ 的判据 | [workspace/q1_false/S1_dimension_route_dead.md](workspace/q1_false/S1_dimension_route_dead.md)（$(3,1,1,0)$：354 可行 / 160 不可行）|

### 仍开放（$q1$ 的两条候选路）

$$\text{(A) }\exists\mathcal V\ \text{的 Grassmannian 搜索是否多项式}\quad\text{(B) 硬度 gadget}$$

**现状**：A 的 $\tau$ 部分已完成 ✓、$\mathcal V$ 的验证是多项式 ✓，缺搜索 ✗；B 只有形状论证 ✗。

$$\boxed{\ q1\ \textbf{仍开放；本项目的贡献是把它精确化成上面两行}\ }$$

## 9. 一键检查（2026-10-29 复核通过）

| 检查 | 结果 |
|---|---|
| `python tools/hygiene/audit_layout.py` | **0 issue** ✓ |
| `proof/rho1_layer/verify_9_12.py` | 423/423 不可行 ✓ |
| `proof/rho1_layer/verify_t11.py` | 195/195 ✓ |
| `proof/rho1_layer/verify_bezout_affine.py` | 40/40 ✓ |
| `proof/rho1_layer/verify_29_1.py` | 200 例（110 可行 / 90 不可行 / 0 mix）✓ |
| `proof/rho1_layer/verify_bezout_equivalence.py` | 300/300 ✓ |
| Lean（9 个文件，23 条）| 全部 `lean` 退出码 0 ✓ |

## 10. 专家建议的四项待办（2026-10-29 晚，全部完成）

| # | 待办 | 产物 | 结论 |
|---|---|---|---|
| 1 | 复核 R4 的"多项式"说法 | 全项目 6 处更正 | 正确说法：**有限代数判据**；$\rho$ 固定时才多项式 ✗✓ |
| 2 | 显式化 $N,D_0,|M_D|$ 的规模 | [proof/layer_program/SCALE_tau_elimination.md](proof/layer_program/SCALE_tau_elimination.md) | $N=\binom{\rho+c}{\rho}\binom{d}{\rho}$、$D_0\le2\rho(N-1)$、$|M_D|=\Theta(\rho^2N^3)$；$\rho$ 增长时指数 ✗ |
| 3 | $(3,1)$ 固定 $(\mathcal U,\mathcal H)$ 的坏集测量 | [proof/layer_program/PROBE_31.md](proof/layer_program/PROBE_31.md) | 约 200 例中 $\mathrm{Bad}=\mathcal A$ 仅 4 例（≈2%）⟹ $(5b)$ 泛型成立、失败是例外；层级别仍开放 ✗ |
| 4 | 三篇文献的确切帮助 | [proof/layer_program/LIT_review_constant_rank.md](proof/layer_program/LIT_review_constant_rank.md) | Rubei 2022 / de Seguins Pazzis 2025 / Fuhrmann–Helmke 2001 都只提供结构或参数化，**不提供** $\exists\tau$ 的判定 ✗ |

问答复盘全文（含专家回复与我方更正记录）：[archive/expert_correspondence/QA_2026-10-29.md](archive/expert_correspondence/QA_2026-10-29.md)。

## 10.5 (3,1) 层阶段报告

[archive/paper_drafts/LAYER_31_REPORT_2026-10-29.md](archive/paper_drafts/LAYER_31_REPORT_2026-10-29.md) —— 四条格子级判据（C.1–C.5）、三层验证、四步路线的三个结构结果、两个缺口（=q1）、未形式化清单、复现命令。

## 11. 技术债（挡住所有层级别验证）

[proof/layer_program/TECH_DEBT_quotient.md](proof/layer_program/TECH_DEBT_quotient.md)：商空间 $X=\mathbb C^n/\mathcal J$ **已实现并通过 5 条自检** ✓（S4 最关键的堆叠判据对齐 **120/120** ✓）。

- 需要的对象：$\pi$ 的坐标、$B=\pi(\mathcal J A)$、$\bar T:X\to X/B$、$\overline{\mathcal U}$、格 $\mathfrak L$；
- 自检协议（必须先过）：5 条，其中**自检 4** 是最关键的 ——
  对随机 $\mathcal V$ 比较"$(5a)$ 堆叠判据"与"$\pi(\mathcal V A)\subseteq\pi(\mathcal V)$"，要求 **100% 一致** ✓（我曾得到 297/298 ✗）；
- 常见坑（我犯过 4 次）：把"差一个 $B$"的量当成良定义的量 ✗；
- 做对之后立刻解锁：~~定理 8/13 的重述与验证~~（**已撤回** ✗，见 §44）、~~引理 14/推论 15~~（**已撤回** ✗）、$(\rho,c)$ 扫描。

## 12. $(3,1)$ 层：**最终状态**（2026-10-29 深夜，权威入口）

> **冻结的定理包**：[proof/layer_31_theorems/](proof/layer_31_theorems/README.md)（C.1–C.5 全部假设 + 证明 + 等级 + 独立性 + 精确规格 A1–A7 + 验证矩阵）。

> **专家路线图的完成情况**：[archive/expert_correspondence/ROADMAP_STATUS_2026-10-30.md](archive/expert_correspondence/ROADMAP_STATUS_2026-10-30.md)（QA8 的 6 条 checklist 全部完成 ✓，附五个明确缺口 ✗ 与四步建议）。

> **给专家的最新单文档（反例）**：[archive/expert_correspondence/COUNTEREXAMPLE_2026-10-30_EN.md](archive/expert_correspondence/COUNTEREXAMPLE_2026-10-30_EN.md)（英文、自包含、130 行：不变形式的修正（命题 1、2）、反例实例与直接验证、能/不能settle什么、三处自我更正、四个问题）。

> **最新的进展与计划（给专家）**：[archive/expert_correspondence/PROGRESS_AND_PLAN_2026-10-30_EN.md](archive/expert_correspondence/PROGRESS_AND_PLAN_2026-10-30_EN.md)（英文、自包含、170 行：μ 的 bug 与影响、A1–A7 规格与归约定理、P2 的可判区域与两个完整判定（NO/YES）、三条结构引理、二分猜想的四次检验及"偏弱"说明、开放区域、三步计划、三个问题）。

> **给专家的单文档版**：[archive/expert_correspondence/REPORT_FOR_EXPERT_2026-10-29_EN.md](archive/expert_correspondence/REPORT_FOR_EXPERT_2026-10-29_EN.md)（英文、自包含、236 行：问题与记号、五条判据、四层验证、端到端与十条检查器、九条撤回、失败模式、两道闸门、三个问题）。

> 详细的逐条索引见 [RESTRICTED_COMPLETION_MODEL §44](proof/layer_program/RESTRICTED_COMPLETION_MODEL.md)
> （权威总表）与 [VERIFICATION_STATUS §5.3](proof/rho1_layer/VERIFICATION_STATUS.md)（验证矩阵）。

### 12.1 站得住 ✓

| 项 | 等级 |
|---|---|
| C.1–C.5（格子级五条判据）| 已证 ✓ + 抽象/真实实例验证 ✓ |
| **$\mu=2$ 通道** | **五重验证**：纸面 ✓ + Lean（扰动 + 二次式）✓ + 295/295 ✓ + 43/43 ✓ + **端到端 12/12（十项逐项全过 ✓）** |
| **$\mu=1$ 通道（"被覆盖"方向）** | 真实实例 ✓ + **独立论证**（铅笔 $r_0$ 阶子式次数 3、4 ⟹ 对所有 $\tau$ 失败 ✓）+ 判据一致 ✓ |
| $(N)$ = 经典条件不变性 | 已证 ✓ 28/28 |
| $\dim\mathfrak C=3(\dim B-\mu)$ | 已证 ✓ |
| 引理 36.1（2 维标量片 ⟹ 坏）| 已证 ✓ |
| $j=1\Rightarrow(5b)$ 必失败 | 已证 ✓（§52.16）|

### 12.1b **新结果（2026-10-30）**：层级别二分猜想的**反例** ✓

> $n=6$、$\operatorname{rank}(A)=2$、$j=3$、$d=3$、$\dim B=1$ 的实例：由 $d=3$，3 维 $\mathcal U$ **唯一**；
> $\mu=1$（P2 = YES ✓）；而 $\operatorname{rank}(f)=1\le2$ 且 $w\in\operatorname{im}f$（自动 ✓）
> ⟹ 该唯一格子**被覆盖** ✗ ⟹ **层不可行**。
> 实测 $\mathcal V$（4 维、$\mathrm{row}(L_0)\subseteq\mathcal V$、类型 $(3,1)$）：$(5a)$=True、$(5b)$=**False** ✓。
>
> $$\textbf{P2 = YES}\ \text{且无好格子}\ \Longrightarrow\ \text{专家 §5 的二分猜想为假}\ ✓$$
>
> 详见 RCP §80–§82；**证书** = `verify_counterexample_certificate_v2.py`：
> $\operatorname{rank}(A)=2$ 与 $\dim\pi(XA)=1$ 给 $\operatorname{rank}[-\mathcal LA;CA;C]\le4<6=r_0$，
> 故 $(5b)$ 在 $\lambda=0$ 处对**任意** 4 行 $\mathcal L$ 都失败 ✓（598/598 verified ✓）。
> **注**：§82 原脚本（28 子式）被 HANDOVER2 查出有 bug ✗，已由 v2 取代 ✓。

> ⚠️ **2026-10-30 接手者更正**：§82 的证书脚本有 bug（`lift` 里的 `% 1` 把 `e_i` 打成零 ⟹ 脚本中的 "V" 秩 1
> ⟹ `0/28` 平凡成立；打印的 `r0` 也是假值）。**反例结论仍然成立**，但证明应换成一行：
> `rank(A)=2 ⟹ dim π(C^n A)=1 ≤ ρ−1 ⟹ λ=0 处 rank[-LA;CA;C] ≤ 4 < 6 = rank[L;CA;C] ⟹ (5b) 全败`。
> 详见 [archive/handovers/HANDOVER2_2026-10-30.md](archive/handovers/HANDOVER2_2026-10-30.md) §3；
> 复核脚本 [archive/reviews_2026-10/review_2026-10-30/verify_handover2_checks.py](archive/reviews_2026-10/review_2026-10-30/verify_handover2_checks.py)。

### 12.2 撤回的 ✗（**不要引用**）

定理 8、13（层级别 iff）✗ · c.i. 交封闭/最小元/推论 15′ ✗ · 引理 37.1（可对角化 ⟹ 全坏）✗ ·
定理 37.2（$\dim B=1$ 可判）✗ · 无条件"提升自动"✗ · Krylov 空间总是不变 ✗ · §43 的 232/232 ✗ ·
旧的端到端 12/12、60/60、12/12 ✗。

**完整清单 + 每条的反例**：见 §44（RCP）与 [LAYER_ATTEMPTS_EN](archive/expert_correspondence/LAYER_ATTEMPTS_2026-10-29_EN.md)。

### 12.3 未完成 ✗

| 项 | 说明 |
|---|---|
| $\mu=1$ 的"**好**"方向 | 需要造一个 $(5b)$ 成立的 $\mu=1$ 实例（要求 $r_0$ 阶子式互素 ✓）|
| $\mu=3$ 的端到端 | 需要 $\dim B\ge3$ 且 $W_0\subseteq B$ 的实例 |
| 层级别的判定 | 9 条撤回、无结论 ✗ |
| $q1$ | **开放** ✗ |

### 12.4 两道自动闸门（提交前必须都过 ✓）

```bash
python tools/hygiene/audit_layout.py        # 0 issue
python tools/hygiene/audit_retractions.py   # 0 处（RC=0）
```

第二个是 2026-10-29 新增的 ✓：它保证**已撤回的结论不会被再次正面引用** ✓ —— 这是本会话反复犯的错（9 次撤回）✗ 的自动防护 ✓。

### 12.5 2026-10-30 晚间（Phase I–III，按专家 QA9 路线图）

| 项 | 内容 | 位置 |
|---|---|---|
| **Phase I 完成** | $\mathrm{DEC}\text{-}\Theta\in\exists\mathbb R$：Smith 证书（$UPV=\operatorname{diag}(I_h,0)$、$\det\ne0$）+ $Z$-表述（不枚举图卡）+ 谱量词消去 | [proof/spectral_locus/](proof/spectral_locus/README.md) |
| **互补障碍（定理）** | $\ker C=\mathcal V\oplus Z$ ⟹ 谱条件必失败；只在 $q=n-r_1$ 可能发生 | [proof/h_bound/](proof/h_bound/README.md) |
| **顶层定律（已修正）** | $\operatorname{rank}(CAZ)=d$ ⟹ $\mathcal V\cap Z=0$、$h=N_c$；由 **Theorem D**（$t=\dim\mathcal V=n-r_1$）⟹ **$q\le n-r_1$ 时必失败**，$q>n-r_1$ 才可能成立（原表述"失败 $\iff q=n-r_1$"不完整）| 同上、[Theorem D](proof/h_bound/README.md) |
| **Theorem D（维数障碍，专家 QA10）** | 商铅笔恒等式 $\operatorname{rank}P=d+\operatorname{rank}(\lambda\iota-\bar A)$；$(S)$ 成立 ⟹ **$q>t=\dim\mathcal V-\dim(\mathcal V\cap Z)$**；实例：$q\le t$ 的 40 点全失败、$q>t$ 的 36 点全成立；**Theorem D 两分支已 Lean 验证** | [proof/h_bound](proof/h_bound/README.md)、[c229](proof/layer_program/c229_quotient_pencil.py)、[c230](proof/layer_program/c230_dimension_obstruction.py)、[QA10](archive/expert_correspondence/QA10_2026-10-30.md)、[tools/lean/MyProof/TheoremD.lean](tools/lean/MyProof/TheoremD.lean) |
| **Lean 验证（2026-10-30）** | Theorem D 两分支、Theorem E、Theorem C 端同态核心、商铅笔恒等式第一步 全部 `lake env lean` **退出码 0**；回归脚本 [tools/lean/check_lean.sh](tools/lean/check_lean.sh)（四文件全 OK）；仍纸面：商铅笔恒等式第二步 | [tools/lean/](tools/lean/)、[HANDOVER §11.6b](archive/handovers/HANDOVER_2026-10-31_final.md) |
| **阶谱猜想**（**已被 R17 推翻**）| 原断言：可行阶 $=\{n_0-p\}\cup\{q: d\le p,\ q\ne n-r_1\}$。**R17 构造性反例**：$n=8,p=2,r_1=4$ 的实例在 $q=2$（$d=4$）与 $q=3$（$d=3$）上都有 $(A)\wedge(S)$ 点，且 $q<n_0-p=4$、$d>p$、$Z\not\subseteq\mathcal V$、功能可观测（[R17](proof/refuted/README.md)、[c235](proof/layer_program/c235_order_refute_v2.py)）。R16 的旧"反例"是方向 bug、已撤回 | [R17](proof/refuted/README.md)、[c235](proof/layer_program/c235_order_refute_v2.py) |
| **公根两型** | 结构型（$A$ 在 $\mathcal V$ 内的特征值）/ 耦合型（广义特征值；P2 $q=4$ 的 4 个根全是耦合型）| 同上、[c222](proof/layer_program/c222_root_origin.py) |
| **已推翻（登记）** | R13（$h<n-p$ 必要）、R14（唯一障碍）、R15（功能可观测版唯一障碍）| [proof/refuted/](proof/refuted/README.md) |
| **Phase III（进行中）** | 两段式骨架；Stage 2：$Z\subseteq\mathcal V\iff\operatorname{row}[C;CA]\subseteq\operatorname{row}[C;L_0]$（300/300）；薄层（$d>p$）是缺口 | [L5](workspace/q1_true/attempts/02_hardness_skeleton.md) |
| **精确工具** | [spectral_gcd.py](tools/verification/spectral_gcd.py)：极大子式 gcd（有理多项式）——所有谱条件判定必须用它 | 同左 |
| **纪律新增** | 有限实 $\lambda$ 采样会造假"通过"；det 论证先确认方阵/宽矩阵；薄集不许采样 | [CLAUDE §10.1](CLAUDE.md) |





