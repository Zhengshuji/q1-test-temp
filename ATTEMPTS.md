# 尝试总表

## 2026-11-01 五分支（A-1…A-5 / B-1…B-5 / D-4…D-5 / E-1）

> 每条一行；细节在各文件。**验收标准（用户 2026-11-01）**：只有 Lean 算达标。

| 分支 | 方向 | 文件 | 状态 | 一句话结论 |
|---|---|---|---|---|
| 支1 | A-1→A-3 判据链验证 | [archive/workspace_notes/支1.md](archive/workspace_notes/支1.md) | 完成 | **$(A)$ 是独立约束**（c282 的 4 条"可行"直线只是 $(S)$-可行）；R17 上 $(A)\wedge(S)=12/26$；1 条 Lean（`R17A`）|
| 支2 | B-1→B-5 Bézout 编码 | [archive/workspace_notes/支2.md](archive/workspace_notes/支2.md) | 完成（纸面/精确）| $\gcd=1\iff\exists g_i:\sum g_i f_i=1$；首个非平凡证书（$N=4$）；可行 $S$ 集 = **构造集**（B-4 的 14/14 是 null result）|
| 支3 | D-5/D-4 Lean | [archive/workspace_notes/支3.md](archive/workspace_notes/支3.md) | 部分 | `finrank_map_mkQ_add`（$\ell$ 的语义形式）Lean ✓；完整恒等式卡在类型簿记 |
| 支4 | E-1 Smith/adapted basis | [archive/workspace_notes/支4.md](archive/workspace_notes/支4.md) | 完成 | 适用条件是 $q=t$（方阵）；$\det$ 恒等式 $r\le3$ 全过；$r=1$ 判据含 True 点 |
| 支5 | A-5 $D(K_S)$ vs $K_S$ | [archive/workspace_notes/支5.md](archive/workspace_notes/支5.md) | **仅 $q\ne t$ 域**（2026-11-01 更正）| 58 例全在 $q\ne t$、且用 $m$ 行截断对象；只能支持"截断对象上 $D\subsetneq K$" |
| E1 | 固定 $(A,C,L_0,q)$ 族内指标序列/$(5b)$ 变化 | [workspace/kronecker/attempts/02_family_sequences.md](workspace/kronecker/attempts/02_family_sequences.md) | 完成（实验）| 同族内 $(5b)$ 判定会变（3/23 组有显式证据）⟹ $\mathrm{DEC}(q)$ 是真存在性问题 |
| WP2-1 | P1 §V 最小增广族的实现 | [workspace/augmentation_family/attempts/01_p1_family.md](workspace/augmentation_family/attempts/01_p1_family.md) | 完成（实现）| 任意阶 $q$ 的族生成器；盲抽 $\Theta$ 命中 $(5a)$ 35/306（抽样效率）；$q_0$ 上未找到 $(5b)$ 点 |
| WP2-2 | $(5a)$ 可行集内的构造式抽样 | [workspace/augmentation_family/attempts/02_omega_construct.md](workspace/augmentation_family/attempts/02_omega_construct.md) | 完成（实验）| 12 实例/1172 合法样本/78 个 $(5b)$ 成立；精确 $q_{\min}=3$（5/1000）与 $5$（6/1001）；闭包维数可严格大于 $\Sigma\eta_j$（待核）|
| WP2-3 | 功能可观测性与 $q_{\min}$ 规律 | [workspace/augmentation_family/attempts/03_functional_observability.md](workspace/augmentation_family/attempts/03_functional_observability.md) | 完成（实验 + 更正）| 上轮"未找到"的真因：实例大多不功能可观测（观测器不存在）；可观测实例上 $q_{\min}=$ 闭包 $+1$（8/8，**猜想**；若真则 $q1\in P$）|
| WP2-4 | 闭包处 $(5b)$ 的可计算条件 | [workspace/augmentation_family/attempts/04_zero_left_indices.md](workspace/augmentation_family/attempts/04_zero_left_indices.md) | 完成（命题 B.9）| 零左指标 $=2p-r_1$、非零 $=q+r_1-h$ ⟹ $(5b)\Rightarrow h<q+r_1$；56 实例中 16 个失败全部被解释 |
| WP2-5 | 复现公开的两阶差例子 | [proof/fernando_2gap/README.md](proof/fernando_2gap/README.md) | 完成（复现）| $q_0=3$、$q_{\min}=5$；$\mathcal L_5$ 的 $h=8,s=5,r_1=4,\varepsilon=[5]$；暴露闭包不是精确最小（4 vs 3）⟹ C3 推翻 |
| WP2-6 | 专家三项任务：闭包更正 / 两阶差复现 / B.9 加强 | [workspace/augmentation_family/attempts/05_expert_followups.md](workspace/augmentation_family/attempts/05_expert_followups.md) | 完成 2/3 | 闭包不是最小值（公开例 4 vs q0=3）；两阶差复现（q0=3→q_min=5）；不等式 $q+r_1-s\le h<q+r_1$ 与 $d_{\rm fin}\le s-(q+r_1-h)$ 在 698 个铅笔上验证 |
| WP2-7 | Z-参数化：任意阶（含 $q_0$）候选生成 | [workspace/augmentation_family/attempts/06_z_generator.md](workspace/augmentation_family/attempts/06_z_generator.md) | 完成（工具 + 实验）| 公开例子：$q=4$ 的 40 个代数可行候选全谱不可行；$q=5$ 40/40 可行；$q=3$ 0/240 ⟹ $(A)$ 在 $q_0$ 是薄集 |
| WP2-8 | 最小阶上的正确统计 | [workspace/augmentation_family/attempts/07_q0_scan.md](workspace/augmentation_family/attempts/07_q0_scan.md) | 完成（实验）| Z-参数化在 $q_0$ 阶判定：56 个可观测实例中 **39 个 $q_{\min}=q_0$（精确）**、16 个 $>q_0$（其中 3 个 $(A)$ 满维但 $(5b)$ 全失败 = 几何型障碍）|
| WP2-9 | $q_0$ 阶失败的三分类 | [workspace/augmentation_family/attempts/08_failure_types.md](workspace/augmentation_family/attempts/08_failure_types.md) | 完成（实验 + 猜想 T）| 228 个 $q_0$ 阶样本中失败**全是 Type I（B.9）**，无 Type II/III；猜想：$q=q_0$ 处 $(5b)\iff h<q_0+r_1$ |
| WP2-10 | 猜想 T 的证明尝试 | [workspace/augmentation_family/attempts/09_T_proof_attempt.md](workspace/augmentation_family/attempts/09_T_proof_attempt.md) | 部分 | 得到等价改写 $(5b)\iff\operatorname{im}H\cap\ker D(\lambda)=0\ \forall\lambda$；把 T 化归为"有谱方向被杀 ⟹ 存在更小可行增广"，**未证** |
| WP2-11 | 专家第二轮建议收尾（§10.5 / Q1） | [workspace/augmentation_family/attempts/10_expert_round2_closeout.md](workspace/augmentation_family/attempts/10_expert_round2_closeout.md) | 完成（$q_0+1$ 阶）| 公开例子 $q=4$ 的可行族全在 $h=q+r_1=8$ 上（B.9 解释全部失败）；零空间判据与 Toeplitz 交叉核对 30/30 一致 |
| WP2-12 | 按专家 2026-11-03 答复推进 | [workspace/augmentation_family/attempts/11_type3_refutation.md](workspace/augmentation_family/attempts/11_type3_refutation.md) | 完成（T 被推翻）| 结构化 $A$（Jordan 块）下 $q_0$ 阶存在 $h<q_0+r_1$ 但 $d_{\rm fin}>0$；坏 $\lambda$ 精确定位（$5/3$、$3$）；技术注 1–4 已落实 |
| WP2-13 | 专家 §Q5 的数据表（结构化实例） | [workspace/augmentation_family/attempts/12_structured_gap_table.md](workspace/augmentation_family/attempts/12_structured_gap_table.md) | 完成（实验）| 22 个结构化实例：13 个 $q_{\min}=q_0$、7 个正阶差（其中 **2 个 Type III**）；阶差与"重特征值"或"族厚度"都无简单对应 |
| WP2-14 | 自有阶差 2 实例的细查 | [workspace/augmentation_family/attempts/13_gap2_case.md](workspace/augmentation_family/attempts/13_gap2_case.md) | 完成（实验）| 阶差 2 的两种机制：本实例 $q=2,3$ 全为 **Type I**（B.9），与文献的 Type III（谱）形成对照；$q=4$ 时 60/60 可行 |
| WP2-15 | $q_0+1$ 禁闭与 $q_0$ 薄性的大样本检验 | [workspace/augmentation_family/attempts/14_confinement_large_sample.md](workspace/augmentation_family/attempts/14_confinement_large_sample.md) | 完成（实验）| 公开例子 $q=4$：2000 抽样、1999 可行、**h=8 全部**；$q=3$：2000 抽样 **0 可行** ⟹ $(5a)$ 在 $q_0+1$ 开放、在 $q_0$ 是薄集 |
| WP2-16 | 公开例子 $q_0+1$ 失败的结构解释 | [workspace/augmentation_family/attempts/15_confinement_structural.md](workspace/augmentation_family/attempts/15_confinement_structural.md) | 完成（结构解释）| $\mathcal Z^{\perp}\cap W=\operatorname{row}C$（199/199）⟹ $h=q+r_1$ ⟹ B.9；本例子 $h=\min(q+r_1,n)$，故 $q_{\min}=n-r_1+1=5$ |
| WP2-17 | $h$ 的几何公式（B.11） | [proof/h_formula/README.md](proof/h_formula/README.md) | 完成（命题）| $h=\dim(\mathcal Z^{\perp}+W)=q+r_1-\delta$，$\delta=\dim(\mathcal Z^{\perp}\cap W)-p$；$(5b)\Rightarrow\delta\ge1$；240/240 验证 |
| WP2-18 | 阶差全景：三算例、两机制 | [workspace/augmentation_family/attempts/16_gap_landscape.md](workspace/augmentation_family/attempts/16_gap_landscape.md) | 完成（对照）| 公开例子（gap 2，Type I）、diag-distinct（gap 2，Type I）、C4 实例（**gap 1，Type III**）；"阶差大小"与"失败机制"是两个独立维度 |
| WP2-19 | 判定只依赖 $\mathcal Z$（Grassmannian 化） | [workspace/augmentation_family/attempts/17_z_determinacy.md](workspace/augmentation_family/attempts/17_z_determinacy.md) | 完成（检验）| 固定 $\mathcal Z$、换 200 个不同补 × 6 组：$(5a)$、$(5b)$、$h$ **全部不变**；$h$ 的确定性已由 B.11 证明 |
| WP2-20 | $(5a)$ 的 $\mathcal Z$-层判据 $G_{\mathcal Z}$ | [workspace/augmentation_family/attempts/18_gz_criterion.md](workspace/augmentation_family/attempts/18_gz_criterion.md) | 完成（判据 + 更正）| $(5a)\iff\operatorname{row}\mathcal L\subseteq G_{\mathcal Z}$（300/300）；$\dim G_{\mathcal Z}\ge q$ 必要；纠正上一轮"只依赖 $\mathcal Z$"的过度概括 |
| WP2-21 | 用 $G_{\mathcal Z}$ 判据重扫 $q_0$ 阶 | [workspace/augmentation_family/attempts/19_q0_rescan_gz.md](workspace/augmentation_family/attempts/19_q0_rescan_gz.md) | 完成（实验）| 89 实例：$q_{\min}=q_0$ 精确 **38**、$>q_0$ 29、无候选 22；过必要条件的 $\mathcal Z$ 数目在 2–79 间变化（族厚度是真实结构量）|
| WP2-22 | $G_{\mathcal Z}$ 的秩公式与 $h=n\Rightarrow(5a)$ 自动 | [workspace/augmentation_family/attempts/20_gz_rank_and_lemma.md](workspace/augmentation_family/attempts/20_gz_rank_and_lemma.md) | 完成（引理 + 更正）| 引理 A：$h=n\Rightarrow(5a)$ 自动（117/117）；引理 B：$\dim G_{\mathcal Z}=(p+q)-\operatorname{rank}\varphi$；`G_of` 只是子空间近似，商映射实现待修 |
| WP2-23 | 专家两条更正的核验与落实 | [workspace/augmentation_family/attempts/21_expert_corrections.md](workspace/augmentation_family/attempts/21_expert_corrections.md) | 完成（核验 + 更正）| Correction B：$(5a)\iff\operatorname{rank}\varphi=0$（974/974），故 $(5a)$ **确实只依赖 $\mathcal Z$**；Correction A：$q+r_1=n$ 只给 $\delta\ge0$，$\delta\ge1$ 是 Schubert 除子 |
| WP2-24 | 公开例子的失败类型（专家 §Q1 的对照） | [workspace/augmentation_family/attempts/22_fernando_failure_type.md](workspace/augmentation_family/attempts/22_fernando_failure_type.md) | 完成（判定）| $q_0=3$ 与 $q_0+1=4$ 都是 **Type I**（$h=q+r_1$）；$q_0$ 阶已证并给出显式 3 行可行 $\mathcal L$ ⟹ C4 反例是**不同机制** |
| WP2-25 | 失败类型由整数决定 | [workspace/augmentation_family/attempts/23_type_is_integer.md](workspace/augmentation_family/attempts/23_type_is_integer.md) | 完成（定理 + 验证）| $h=s_0+\dim\pi(V)$（$s_0=\dim(\operatorname{row}[C;L_0]+W)$）；Type I $\iff\dim\pi(V)\ge q+r_1-s_0$；$V\cap S=0$ 时退化为 $s_0\ge r_1+r$（与增广无关）；495/495 验证 |
| WP2-26 | 谱区统计：一般实例无 Type III | [workspace/augmentation_family/attempts/24_generic_no_type3.md](workspace/augmentation_family/attempts/24_generic_no_type3.md) | 完成（实验）| 89 实例中谱区 67 个、**1501 个 $(5a)$-可行样本全部 $(5b)$ 成立**（Type III = 0）；结构化族里 17/45 为 Type III ⟹ Type III 与谱退化相关、非一般现象 |
| WP2-27 | 更正：Type III 与 Jordan 结构无关 | [workspace/augmentation_family/attempts/25_type3_not_jordan.md](workspace/augmentation_family/attempts/25_type3_not_jordan.md) | 完成（实验 + 更正）| 扰动 $A$ 到互异特征值后 C4 仍 Type III（115/115）；枚举 C4 的 $q_0$ 族（68 条直线）**(5a) 自动、全部失败** ⟹ 坏集 = 全集 |
| WP2-28 | C4 实例 $q_0$ 阶整族不可行的证明 | [workspace/augmentation_family/attempts/26_c4_proof.md](workspace/augmentation_family/attempts/26_c4_proof.md) | 完成（命题）| $h=s_0+t=6=n$ ⟹ $(5a)$ 自动；映射 $x\mapsto\operatorname{span}z(x)$ 非常数 ⟹ 满射 ⟹ 每个 $\mathcal Z$ 掉秩 ⟹ **整族失败**（不依赖抽样）|
| WP2-29 | Type III 的坏点像与阻断判据 | [workspace/augmentation_family/attempts/27_bad_locus_blocking.md](workspace/augmentation_family/attempts/27_bad_locus_blocking.md) | 完成（框架 + 统计）| 某阶被整族排除 ⟸ 坏点像 $\Phi(\mathbb P(V))$ 阻断 $\operatorname{Gr}(d,K)$；$r_1>p+r$ ⟹ 必可行；C4 恰在阈值 $r_1=p+r$；谱区 36/36 可行 |
| WP2-30 | 更大实例里的 Type III：都恰在 $r_1=p+r$ | [workspace/augmentation_family/attempts/28_type3_at_boundary.md](workspace/augmentation_family/attempts/28_type3_at_boundary.md) | 完成（实验）| 谱区 37 实例：Type III 仅 3 个，**全部 $r_1=p+r$**（含 C4 共 4/4）；$r_1$ 与 $p+r$ 不等时从未出现阻断 |
| WP2-31 | 异常实例：功能可观测但所有阶无解 | [workspace/augmentation_family/attempts/29_anomaly_no_observer.md](workspace/augmentation_family/attempts/29_anomaly_no_observer.md) | 记录（待专家判）| $n=7,p=r=2$ 实例满足 $\operatorname{rank}\mathcal O_C=\operatorname{rank}[\mathcal O_C;L_0]=5$，但 $q=2..5$ 逐阶都无 $(5a)\wedge(5b)$；$q=5$ 处 gcd $=\lambda$（掉秩在 $\lambda=0$，$A$ 奇异）|
| WP2-32 | **撤回**：无解实例的异常不成立（专家给出 $q=3$ 见证） | [workspace/augmentation_family/attempts/29_anomaly_no_observer.md](workspace/augmentation_family/attempts/29_anomaly_no_observer.md) | 已撤回 | 专家给出 $\mathcal L_*$（第三行 $=CA_2$），两个非零常数极大子式 ⟹ $(5b)$ 成立 ⟹ **$q_{\min}=3$**；另修正 $q=2$ 的 $h=5$、$\gcd=\lambda-1$；阶区间应为 $[q_0,n_0-p]$；穷举 $\operatorname{Gr}(2,3)$：23 可行中 2 个成功 |
| WP2-33 | 遮蔽判据的修正（$h=n$、像维数） | [workspace/augmentation_family/attempts/30_occlusion_corrected.md](workspace/augmentation_family/attempts/30_occlusion_corrected.md) | 完成（更正）| 遮蔽定理须假设 $h=n$；充分条件改为 $\dim\overline{\Phi(\mathbb P(V))}\ge q-r$（不用满射）；有理映射延拓只在曲线情形；C4 证明不受影响（$h=n=6$、$q-r=1$、$\dim Y=1$）|
| WP2-34 | 逐阶判定升级为穷举版 | [workspace/augmentation_family/attempts/31_exhaustive_per_order.md](workspace/augmentation_family/attempts/31_exhaustive_per_order.md) | 完成（升级）| 阶区间 $[q_0,n_0-p]$；图卡枚举 + 整数障碍先筛；异常实例 $q_{\min}=3$（18 可行/2 成功，新见证）；公开例子 $q=4$ 整族 Type I（486/486）；网格不证明空集 |
| WP2-35 | 遮蔽判据的适用范围 | [workspace/augmentation_family/attempts/32_occlusion_applicability.md](workspace/augmentation_family/attempts/32_occlusion_applicability.md) | 完成（界定）| 判据（$\dim Y\ge q-r$）在 C4 上验证有效（$\dim Y=1$、$q-r=1$）；适用需 $z(x)\in K$ 的相容性（$r\ge2$ 时是 2 方程 1 未知数，通常不成立）；三基准实例覆盖"适用成功/适用性失败/映射不定义" |
| WP2-36 | $r=1$ 上检验遮蔽判据 | [workspace/augmentation_family/attempts/33_dimY_r1_test.md](workspace/augmentation_family/attempts/33_dimY_r1_test.md) | 完成（检验）| 22 个 $r=1$ 实例中判据可用 3 个，**3/3 判对**（2 个预测无解且确实无解、1 个预测有解）；$h=n$ 是强条件（仅 3/22 满足）⟹ 判据是充分条件、适用面窄 |
| WP2-37 | **Q1 闭合**：零空间铅笔判据 + 抽样 λ 的 bug | [workspace/augmentation_family/attempts/34_q1_closed.md](workspace/augmentation_family/attempts/34_q1_closed.md) | 完成（核验 + 修复）| 专家的 $(5b)\iff\operatorname{rank}[(\lambda I-A)V\ Z]=\operatorname{rank}[V\ Z]$ 用极大子式 gcd 精确实现，与 Toeplitz/$Q_{\mathcal L}$-gcd **6/6 一致**；抽出并修复"抽样 λ"误报；C4 的 $r=2$ 比例性已证；术语与阶区间按专家建议更新 |
| WP2-38 | 七条一致性检查落地（专家 §8.6）| [workspace/augmentation_family/attempts/35_consistency_checks.md](workspace/augmentation_family/attempts/35_consistency_checks.md) | 完成（工程）| `consistency_checks.py` 的 `check_candidate` 在 6 个基准候选（C4×2、$\mathcal L_*$、公开例子 $q_0$ 显式解、2 个随机）上全通过；并把"系数域=有理⟹实"与"谱域含 $\lambda=0$"变成断言 |
| WP2-39 | $r=1$ 的显式代数系统与结构实验 | [workspace/augmentation_family/attempts/36_r1_algebraic_system.md](workspace/augmentation_family/attempts/36_r1_algebraic_system.md) | 完成（表述 + 实验）| 写出 $\exists\Theta\exists u$ 的 Bézout 形式（变量/度数均多项式）⟹ $\mathrm{DEC}(q)$ 的规范 $\exists\mathbb R$ 表述；中点实验否定"$(5a)$ 解集仿射"（12/15、36/40）；好集薄（网格 0–1 点）⟹ $r=1$ 复杂度仍开放 |
| WP2-40 | 坐标行限制：结构数据（**更正**：不是归约靶子）| [workspace/augmentation_family/attempts/37_coordinate_rows.md](workspace/augmentation_family/attempts/37_coordinate_rows.md) | 完成（结构 + 靶子）| $\mathcal L=[L_0;\{e_i^{\mathsf T}\}_{i\in S}]$ 时判定退化为子集选择（$\binom{n}{q-r}$ 个子集）；68 组中 53 组有好子集；**跨阶单调性 59/95 失败** ⟹ 无拟阵/贪心结构。**更正**：收紧解集不传递困难性，'
     '历史档案（A1–A9 等）已记录同一陷阱，故该限制只是结构数据 |
| WP2-41 | 带证书的逐阶判定 + 谱域参数化（专家 §8.1/§8.4/§8.6）| [workspace/augmentation_family/attempts/38_certificates_and_domain.md](workspace/augmentation_family/attempts/38_certificates_and_domain.md) | 完成（纪律 + 工具）| 结论改为带类型：`FEASIBLE`（见证+七条检查）/`INFEASIBLE_INTEGER`/`INFEASIBLE_SPECTRAL`/`INFEASIBLE_OCCLUSION`/`UNKNOWN`；谱域成显式参数并给"抽样会漏"诊断（C4 上 spec(A) 抽样确实会漏）；七条检查已接入回归测试。**仍缺**：$\dim\operatorname{Gr}\ge2$ 的精确消元 |
| WP2-42 | §8.1 的正面进攻：消元器 / 单参数完整判定（**已更正**）| [workspace/augmentation_family/attempts/39_elimination_attempt.md](workspace/augmentation_family/attempts/39_elimination_attempt.md) | 部分（有真发现）| Buchberger 已实现但**规模不可行**（$h_0+1$ 次子式、数十方程、2–4 变量）；单参数图卡（$\operatorname{Gr}(1,2)$）实现**精确**判定，4 例中 3 例与网格一致；第 4 例的"冲突"**是我新代码的转置 bug**（$(5a)$ 用 $A^{\mathsf T}$，我写成 $A$）；修正后 **4/4 与网格一致**，"
     "`L_from_Z`/`ker_cols` **无 bug**，此前网格计数不受影响 | 
| WP2-43 | sympy 可用：§8.1 的精确消元落地 | [workspace/augmentation_family/attempts/40_sympy_elimination.md](workspace/augmentation_family/attempts/40_sympy_elimination.md) | 完成（工具 + 首个证书）| conda base 自带 sympy 1.13.2；用"分层 + Rabinowitsch"做 Gröbner：公开例子 $q=3$ 四图卡 **yes**（与显式 $\mathcal L$ 一致）；异常实例 $q=3$ 的图卡 `(1,2)` **certified 空集**；可靠性条件：见证子式不得截断（截断即降级 `unknown`）|
| WP2-44 | 逐图卡符号 gcd 分析（§8.1 谱层，无网格）| [workspace/augmentation_family/attempts/41_symbolic_chart_gcd.md](workspace/augmentation_family/attempts/41_symbolic_chart_gcd.md) | 完成（工具 + 第二种证明）| 对 $P_{\mathcal Z}(\lambda)$ 的极大子式在 $\mathbb Q(\theta)[\lambda]$ 上求 gcd：C4 两图卡一般点 $\deg=2$、例外点（$5/4$、$4/5$）$\deg=1$ ⟹ **所有 $\theta$ 都失败**（C4 的第二种独立证明）；公开例子 $q=5$ 四图卡 $\deg=0$ ⟹ 可行 ✓ |
| WP2-45 | 符号闭环：逐阶判定（见证 / gcd 证书）| [workspace/augmentation_family/attempts/42_symbolic_decision_closed.md](workspace/augmentation_family/attempts/42_symbolic_decision_closed.md) | 完成（对参数 ≤3 的图卡）| `decide_symbolic.py`：C4 $q_0$ → **INFEASIBLE**（gcd 证书）；公开例子 $q=5$ → **FEASIBLE**（$\theta=0$ 的 5 行见证，过七条检查）；全程无网格，约 265 s |
| WP2-46 | **更正**：`deg≥1` ≠ 处处失败；可行点在 gcd 掉落轨迹上 | [workspace/augmentation_family/attempts/43_drop_locus.md](workspace/augmentation_family/attempts/43_drop_locus.md) | 完成（更正 + 结构发现）| `decide_symbolic` 未核验例外点时只报 `UNKNOWN`（不再误报 `INFEASIBLE`）；6 个小图卡实例在 $q_0$ 阶**一般 $\theta$ 全失败**，而网格找到的见证正是 gcd 掉落到 0 的例外 $\theta$ ⟹ 解释了 $q_0$ 阶可行集的薄性；C4 的例外点 $\deg=1$（掉落轨迹为空）故其不可行性不受影响 |
| WP2-47 | 掉落轨迹的实现与可靠性边界 | [workspace/augmentation_family/attempts/44_drop_locus_impl.md](workspace/augmentation_family/attempts/44_drop_locus_impl.md) | 部分（骨架 + 边界）| `drop_locus.py` 取 gcd 的 $\lambda$ 首项系数与分母的零点作候选，逐点精确核验：C4 两例外点 $\deg=1$（与手工核验一致）；但候选集**不完备**（掉落还可能在子式自身首项系数零点）⟹ 工具默认只报 `UNKNOWN`，不误报 |
| WP2-48 | 专家的 $(*)$ 判据落地（Bézout 秩等式）| [workspace/augmentation_family/attempts/45_bezout_rank.md](workspace/augmentation_family/attempts/45_bezout_rank.md) | 完成（C4 第三证）| 逐图卡建 Bézout 系数矩阵 $M(\theta)$（$2D\times ND$）、取左零空间清分母 $C_j=y_j^{\mathsf T}e_0$；理想 $(C_j)=(1)$ ⟹ 无任何 $\theta$ 使 $e_0\in\operatorname{col}M$ ⟹ $(5b)$ 处处失败。C4 两图卡都 $(1)$ ⟹ **第三个独立证书**；适用条件：$\operatorname{rank}[V|Z]$ 恒定（否则需按秩析取）|
| WP2-49 | P1：$(*)$ 判据的全回归 | [workspace/augmentation_family/attempts/46_bezout_regression.md](workspace/augmentation_family/attempts/46_bezout_regression.md) | 完成（回归）| C4 $q_0$ **INFEASIBLE**（第三证书）；其余多为 `UNKNOWN`：主因是 $\operatorname{rank}[V|Z]$ 不恒定（需**按秩析取**）与实点求解缺失；预算：子式数×$D$ 增长快（公开例子 $q=4$ 达 $8\times224$，超预算）|
| WP2-50 | $X$ 与 $X_{\rm sp}$ 的结构（两类实例）| [workspace/augmentation_family/attempts/47_x_vs_xsp.md](workspace/augmentation_family/attempts/47_x_vs_xsp.md) | 完成（结构 + 更正）| 单参数图卡上直算 $(5a)$ 与 $e_0\in\operatorname{col}M$：seed 3023（$5/2/1$）与 seed 3027（$6/2/2$）在 $q_0$ 阶 $\rho=2D$ ⟹ **$X_{\rm sp}=X$（处处可行）**；C4 等为"一般失败"类（跌落轨迹，C4 上为空）⟹ **"薄"不是普遍现象**，docs/08 §4.8 已更正 |
| WP2-51 | 快速充分判据（满行秩 ⟹ 可行）及其边界 | [workspace/augmentation_family/attempts/48_rank_stratification_needed.md](workspace/augmentation_family/attempts/48_rank_stratification_needed.md) | 完成（判据 + 瓶颈诊断）| $\operatorname{rank}M(\theta)=2D$ ⟹ $e_0\in\operatorname{col}M$ ⟹ 该阶可行，但**触发率极低**（23/24 未触发）；根本障碍是 $\operatorname{rank}[V|Z]$ 在特殊 $\theta$ 处跌落、极大子式尺寸随之变化 ⟹ **必须做秩分层**（专家所说的"有限析取"）|
| WP2-52 | 秩分层落地（单参数图卡的可行方向）| [workspace/augmentation_family/attempts/49_rank_stratified_impl.md](workspace/augmentation_family/attempts/49_rank_stratified_impl.md) | 完成（单参数）| 按 $\rho=\operatorname{rank}[V|Z]$ 分层、层上用 $\rho$ 阶极大子式做 $(*)$：seed 3003/3005/3023/3027 在 $q_0$ 阶全部 **FEASIBLE**（见证过七条检查）；左零空间为空 ⟹ 层内处处可行；仍缺多参数图卡与不可行方向的通用证明 |
| WP2-53 | `decide_full`（分层 + $(*)$ 完整判定）：**未打通** | [workspace/augmentation_family/attempts/50_decide_full_defect.md](workspace/augmentation_family/attempts/50_decide_full_defect.md) | 失败（工程缺陷）| 两个模块对"极大子式集合 / 次数界"的处理不一致：C4 的 $\rho=3$ 层上 `decide_full` 得左零为空，而 `bezout_rank_test` 得左零维数 2、理想 $(1)$；另 `try_point` 在空约束时不搜索。总结：`decide_full` 不可用，可用的是 `bezout_rank_test`（C4 三证）与 `rank_stratified`（单参数可行方向）|
| WP2-54 | A 的收尾：工具覆盖表 | [workspace/augmentation_family/attempts/51_tool_coverage_table.md](workspace/augmentation_family/attempts/51_tool_coverage_table.md) | 完成（收尾）| 12 个逐个标明可用/部分/不可用：三条 $(5b)$ 判据 + 七条检查 + 证书式判定可用；`decide_full`（约定不一致）与 `decide_strata`（Gröbner 超时）标为不可用；净能力：固定增广可判、单参数图卡可行方向可判、秩恒定图卡不可行可判 |
| WP2-55 | B：编码规模指数增长（$\exists\mathbb R$ 这条路走不通）| [workspace/augmentation_family/attempts/52_encoding_size_exponential.md](workspace/augmentation_family/attempts/52_encoding_size_exponential.md) | 完成（测量）| 受控阶 $q=\lfloor n/2\rfloor$、$p=r=1$ 下：$N=\binom{1.5n-3}{n}$，$\log_2N/n$ 从 0.40 升到 1.09 ⟹ **指数**；图卡数 $\binom{n-2}{n/2-1}$ 也指数 ⟹ "$\mathrm{DEC}(q)\in\exists\mathbb R$"**不能**由此建立，需紧凑表示 |
| WP2-56 | 专家第三封的更正与行动清单 | [workspace/augmentation_family/attempts/53_expert3_corrections.md](workspace/augmentation_family/attempts/53_expert3_corrections.md) | 完成（更正）| (1) $h=n$ 只能找见证不能证不可行（$n=7$ 的 $h=5$ 见证即反例）；(2) "处处可行"过强 ⟹ 应为"一般可行"；可行集只是 constructible（专家反例 $\{\theta=0\}$ 闭）；(3) $(5a)$ 失败处不能宣称 $(5b)$，只能称辅助秩条件；(4) 新路线：饱和 + 列空间包含（一次饱和/一次分层）+ 隐式铅笔；(5) 优先级：**先写论文** |
| WP2-57 | $\theta$ 上的行列式消元：$(5a)+(5b)$ 并成一个系统 | [workspace/augmentation_family/attempts/54_theta_elimination.md](workspace/augmentation_family/attempts/54_theta_elimination.md) | 完成（可用）| $T,u$ 都线性 ⟹ 只在 $\mathbb Q(\theta)$ 上消元，得 $\theta$ 的行列式条件：C4 两图卡 Gröbner $=[1]$ ⟹ **第四证**（`INFEASIBLE_TYPICAL`）；$q_0$ 阶 26 实例 19 s：**15 FEASIBLE（带见证）+ 9 INFEASIBLE（常数图卡，完整）+ 2 UNKNOWN**；边界：一般图卡只到典型层，秩跌落点未覆盖 |
| WP2-58 | $q_{\min}$ 的证书化扫描（能出阶差，但太慢）| [workspace/augmentation_family/attempts/55_qmin_sweep_slow.md](workspace/augmentation_family/attempts/55_qmin_sweep_slow.md) | 部分（性能受限）| 4 个实例：$q_{\min}=3$（$q_0=2$，**真实阶差**，3.4 s）、$1$、$2$、$>2$；但一例两阶耗 **945 s**（$(5a)$ 的高阶子式 Gröbner）⟹ 不能批量跑 89 实例；瓶颈对应专家建议的 (D) 隐式铅笔路线 |
| WP2-59 | 见证优先的快速扫描（89 实例 48 s）| [workspace/augmentation_family/attempts/56_witness_scan.md](workspace/augmentation_family/attempts/56_witness_scan.md) | 完成（上界表 + 经验规律）| 74/89 得到 $q_{\min}$ **上界**（见证均过七条检查）；阶差分布 0:55、1:18、2:1；**新规律**：$r=2$ 几乎无阶差（平均 0.00–0.12），$r=1$ 平均 0.40–0.50；15 个无见证（`NO_WITNESS` 不是不可行证明）|
| WP2-60 | 阶差的算术判据（$\dim(\operatorname{row}L_0\cap W)\le p$）| [workspace/augmentation_family/attempts/57_gap_arithmetic.md](workspace/augmentation_family/attempts/57_gap_arithmetic.md) | 完成（73/74）| 由 B.9 + 整族一致：$s_0\ge r_1+r\iff p\ge\dim(\operatorname{row}L_0\cap W)$ $\Longrightarrow$ $q_0$ 阶不可行 $\Longrightarrow$ 有阶差；实测 18/18 **无假阳性**，反向 55/56（无证明）；唯一反例 $n=7,p=2,r=1$ seed 3001 未定性 |
| WP2-61 | 隐式多项式矩阵路线（结构化编码）+ 撤回"∃R 作废"的错误 | [workspace/augmentation_family/attempts/58_implicit_encoding.md](workspace/augmentation_family/attempts/58_implicit_encoding.md) | 完成（含更正）| 结构化左逆 $X(\lambda)P(\lambda)=I_t$ 是多项式规模（G.1 早已如此：$O(n^3)$ 变量、$\deg X\le t-1$、退化层用 $O(n)$ 项 $s$-析取）；指数 $N=\binom{1.5n-3}{n}$ 只属**非结构化** $\sum u_im_i=1$ 变体 ⟹ **$\mathrm{DEC}(q)\in\exists\mathbb R$ 成立**，先前"作废"结论已撤回 |
| WP2-62 | 核验专家的**可观性归约**（B.12）| [workspace/augmentation_family/attempts/59_observability_reduction.md](workspace/augmentation_family/attempts/59_observability_reduction.md) | 完成（44/44）| $(5b)\iff\mathcal L(\ker[C;CA])$ 不含 $\Lambda$ 的特征向量 $\iff(E,\Lambda)$ 可观测 $\iff\operatorname{rank}[E;E\Lambda;\dots]=q$；固定候选的谱检验降为 $q$ 维秩计算；与 Toeplitz **44/44** 一致（含掉秩样本）；仍不给出选择 $\mathcal L$ 的算法 |
| WP2-63 | G.2 紧凑可观性编码（专家 work package 2）| [workspace/augmentation_family/attempts/59_observability_reduction.md](workspace/augmentation_family/attempts/59_observability_reduction.md) | 完成（编码 + 两见证验证）| 用 $s=\operatorname{rank}\mathcal L(V)$ 分层 + 零化子 $E$ + 观测性矩阵左逆 $Y_O$ 编码谱条件：变量/约束 $O(q^3+qn)$、次数 $\le2$；两个已知见证上 16 条约束全部通过；比 G.1 的 Bézout 左逆更短（不需 NVD 次数界）|
| WP2-64 | B.13 incidence 维数 + 覆盖判据（专家 work package 4）| [workspace/augmentation_family/attempts/60_incidence_dimension.md](workspace/augmentation_family/attempts/60_incidence_dimension.md) | 完成（含更正）| $\mathfrak I$ 是 $\mathbb P(V)$ 上比例性轨迹的图 ⟹ $\dim\mathfrak I\le n-r_1-1$；**覆盖判据**：$\dim S\ge q-r$ ⟹ 该阶整族不可行（射影维数定理）；**更正**：$r_1=p+r$ 既非必要也不是边界（实测 $r_1=6>p+r=5$ 仍有 Type III 候选）|
| WP2-65 | 专家第十一轮：G.2 递推修正 + B.13 降级 + B.11d + 文献新颖性 | [workspace/for_expert/archive/11_next_steps-answer.md](workspace/for_expert/archive/11_next_steps-answer.md) | 完成 | $E\Lambda^k$ 次数问题用递推 $E_{j+1}=E_j\Lambda$ 修复（两见证仍全过）；覆盖判据降为**条件性**（像非闭 + 排除轨迹）；新增 B.11d（CSS 下可解性归约 + 多项式推论）；文献核对：铅笔判据属 P2 Thm 4，新颖性限于观测性检验与紧凑证书 |
| WP2-66 | II.4 审计：B1/B2 轨迹 + 非闭像 + B.13c 精确刻画 + G.2 规模记账 | [workspace/augmentation_family/attempts/61_ii4_audit.md](workspace/augmentation_family/attempts/61_ii4_audit.md) | 完成（Issue A 留未决）| $(5b)$ 失败 $\iff\exists x\in V\setminus\mathcal Z:\ (\lambda I-A)x\in\mathcal Z$（已证）；B1 ⟺ $q_{\min}=\infty$ 且在 $(C,A)$ 可观测下为空；B2 是普通情形；非闭像仍未修 ⟹ 覆盖判据保持条件性；G.2 单分支 $n{=}8$ 时 200 变量/208 约束、$n{=}12$ 时 570/515（$O(q^3+qn)$，次数 $\le2$）|
| WP2-67 | $\varepsilon=0$ 的三情形刻画（B.13d）+ 结构化搜索第二例 | [workspace/augmentation_family/attempts/62_structured_search.md](workspace/augmentation_family/attempts/62_structured_search.md) | 完成（含负结果）| $\varepsilon=0\iff$ 秩判据（$\operatorname{rank}U_0=0$；$=1$ 像包含；$\ge2$ 标量倍数），5983/5983 验证；筛选式搜索 1500 例中命中 173 例"$\varepsilon=0$+取等"，**整族失败全是 Type I**、无新 Type III；$n{=}6,p{=}2,r{=}2$ 随机族里 $\varepsilon=0$ 出现 0/6000 ⟹ C4 依赖非一般巧合 |
| WP2-68 | 第二个整族 Type III 反例（阶差 2）**完整证书** | [workspace/augmentation_family/attempts/63_reverse_construct.md](workspace/augmentation_family/attempts/63_reverse_construct.md)；[proof/type3_second_example/README.md](proof/type3_second_example/README.md) | 完成（已证）| 符号 gcd 在两张卡上都是 $\lambda+2$（首一、与 $\theta$ 无关）⟹ **跌落 locus 为空**；$q_0{=}2$ Type I、$q{=}3$ 整族 Type III、$q{=}4$ 可行 ⟹ $q_{\min}{=}4$、阶差 2；反向构造在 86/86 实例上同类 |
| WP2-69 | gadget 探针：整族不可行是**薄集**（扰动一点即失效）| [workspace/augmentation_family/attempts/64_gadget_probe.md](workspace/augmentation_family/attempts/64_gadget_probe.md) | 完成 | 把第二实例 $A_{00}$ 改为 $t$：$q_0{+}1$ 阶 26 候选中 $t{=}2$ 可行 0 个、其余 9 个整点均 23 个可行；沿该参数线 $\varepsilon{=}0$ 恒成立（$U_1{=}(-t-4)U_0$）⟹ $\varepsilon{=}0$ 不蕴含整族不可行；多变量分式域 gcd 不可信（sympy 返回 1，正确是 $\lambda{+}2$）|
| WP2-70 | 单-$\lambda$ 覆盖证书（B.13e）：整族不可行的可判充分条件 | [workspace/augmentation_family/attempts/65_single_lambda.md](workspace/augmentation_family/attempts/65_single_lambda.md) | 完成 | 若 $\dim V=\dim K$ 且 $\exists\lambda_0:(\lambda_0I-A)V=K$，则除有限个例外 $\mathcal Z$ 外整族在 $\lambda_0$ 处失败；$A_{00}{=}t$ 族上该条件**恰好**只对 $t{=}2$（唯一不可行点）成立 ⟹ 精确刻画了该族的薄集 |
| WP2-71 | 标量情形：不可行 $\iff$ 一个**二次方程**（gadget 构件，B.13f）| [workspace/augmentation_family/attempts/66_scalar_gadget.md](workspace/augmentation_family/attempts/66_scalar_gadget.md) | 完成（构件 1/2）| $\dim V=\dim K=1$ 时不可行 $\iff((Av)\times k)\times(v\times k)=0$ 且 $v\times k\ne0$；$n{=}3,p{=}r{=}1,q{=}1$ 上 2676/2676 一致，31 个 $V{=}K$ 退化样本全可行（与 B.13e 例外吻合）；剩余难点：让 $v,k$ 对变量的依赖是**仿射**的 |
| WP2-72 | 标量情形**退化**：B.13f 的二次方程无内容（构件 2 失败的结构原因）| [workspace/augmentation_family/attempts/67_scalar_degenerate.md](workspace/augmentation_family/attempts/67_scalar_degenerate.md) | 完成（否定结论）| $\dim V=\dim K=1$ 时 $v,Av,k\subseteq\ker C$ 且 $\dim\ker C=2$ ⟹ $\det[Av,v,k]\equiv0$；372 个实例逐点核验全部恒零；判据退化为 $V\ne K$；gadget 必须从 $\dim V=\dim K\ge2$ 起 |
| WP2-73 | gadget 底座的设计约束：$V\cap K=0\iff2p+r\ge n$ | [workspace/augmentation_family/attempts/68_dim2_boundary.md](workspace/augmentation_family/attempts/68_dim2_boundary.md) | 完成 | $\dim(V\cap K)\ge n-(2p+r)$ ⟹ 无例外证书需 $2p+r\ge n$；$n{=}4,p{=}r{=}1$ 的 $\dim2$ 配置必然退化；最小非退化底座正是 $n{=}6,p{=}r{=}2$（两反例所在）|
| WP2-74 | 构件 3：底座上不可行 ⟸ 一组**二次方程**（充分不必要）| [workspace/augmentation_family/attempts/69_base_quadrics.md](workspace/augmentation_family/attempts/69_base_quadrics.md) | 完成 | 底座 $n{=}6,p{=}r{=}2,q{=}3$：单-λ 证书 ⟺ $12{+}1$ 个二次式；2981/2983 充分成立，**2 例**整族不可行而证书不成立（逐 $\mathcal Z$ 用不同 $\lambda$）⟹ 非充要；性能：B.12 可观性检验比 Toeplitz 快两个数量级 |
| WP2-75 | 落实 13 号答复：两处收紧 + B.14 可解类 (T*) | [workspace/augmentation_family/attempts/70_t_star.md](workspace/augmentation_family/attempts/70_t_star.md) | 完成 | 证书两写法 3000/3000 等价；单-λ 判据是多项式时间（两向量比例）⟹ 非硬度源；新增 B.14：投影铅笔满列秩 (T*) 与候选无关，覆盖 56/595（9.4%）且 56/56 有显式见证；按专家要求把"薄集"改为"显式代数充分轨迹 + 沿线观测，余维开放" |
| WP2-76 | 两副本直和：阶差可加的第一个数据点 | [workspace/augmentation_family/attempts/71_two_copy.md](workspace/augmentation_family/attempts/71_two_copy.md) | 完成（证据）| 直和后 $q_0{=}4{=}2{+}2$、$q_{\min}{=}8$、阶差 $4{=}2{+}2$；$q{=}4..7$ 的 1820 个候选无可行点，$q{=}8$ 有块对角见证；Lemma B 已核，Lemma A 未证（需排除混合增广）|
| WP2-77 | Lemma A 第一轮：**同型副本直和的阶差可加已证**（B.15，阶差无界）| [workspace/augmentation_family/attempts/72_lemmaA.md](workspace/augmentation_family/attempts/72_lemmaA.md) | 完成（命题）| 副本共享**同一个** $\lambda_0$ ⟹ 直和仍满足单-$\lambda$ 证书 ⟹ 所有 $d\ge1$ 阶整族不可行；$q=kq_1$ 处块对角见证可行 ⟹ $q_{\min}(\text{copy}^{\oplus k})=k\,q_{\min}$、阶差 $=k\times$；混合增广（横截 $\mathcal Z$）被证书直接覆盖，不需单独排除 |
| WP2-78 | Lemma A/B 的 **Lean 内核**（两文件，0 error 0 warning）| [workspace/augmentation_family/attempts/73_lean_lemmaAB.md](workspace/augmentation_family/attempts/73_lean_lemmaAB.md) | 完成（L3 内核）| `LemmaA.exists_witness_not_mem`（避免性：满射+交集为零 ⟹ 见证存在）与 `LemmaB.finrank_range_prodMap`（直和映射秩可加）；STATEMENT_MAP 记"差异"：实例化/矩阵 `fromBlocks` 仍是纸面；Lean 163 声明 / 61 文件 / 0 问题 |
| WP2-79 | Q3 定型：AVOID = **带约束的 regular subpencil** | [workspace/augmentation_family/attempts/74_avoid.md](workspace/augmentation_family/attempts/74_avoid.md) | 完成（定型）| $\exists\mathcal Z\le K$ 使压缩 $\Pi_{\mathcal Z}(\lambda I-A)B_V$ 在 $\mathbb C[\lambda]$ 上满列秩；三种等价形式（B.13c / B.12 / gcd）；文献定位 regular subpencil + deflation；无约束版（Kronecker）多项式可解 ⟹ 硬度只能来自 $V,K$ 的约束 |
| WP2-80 | 专家评审落实：B.13c 为其建议的基础定理 + 覆盖完备性 + 术语对齐 | [workspace/augmentation_family/attempts/75_expert14.md](workspace/augmentation_family/attempts/75_expert14.md) | 完成 | 专家**独立导出** B.13c 并建议作为基础定理（交叉确认）；补"$\binom{k}{d}$ 标准图卡覆盖 $\operatorname{Gr}(d,K)$ + 符号计算不采样"⟹ 两个整族反例证明**完备**（回应其 Risk 1）；(T*) 的否定不蕴含失败已写明；术语 dimension/spectral obstruction 映射入术语表 |
| WP2-81 | 分层判据（B.16）：按 $\operatorname{rank}(J_{\mathcal Z}|_V)$ 分层，逐层给出谱判据 | [workspace/augmentation_family/attempts/76_stratum.md](workspace/augmentation_family/attempts/76_stratum.md) | 完成（第一步）| $s=\dim(V\cap\mathcal Z)$ 三层：(a) $V\subseteq\mathcal Z$ 永远可行；(b) $s=0$ 时失败 $\iff$ 铅笔有有限零点；(c) 一般 $\iff\exists\lambda:\ker N_{\mathcal Z}(\lambda)\not\subseteq S$；$s{=}0$ 层 402/402 核验；分层与编码里的 $s$-析取是同一分层 |
| — | 五分支合并 | [archive/workspace_notes/项目梳理_2026-11-01.md](archive/workspace_notes/项目梳理_2026-11-01.md) | — | 过去把 $(S)$-可行当成 $\mathrm{DEC}(q)$-可行 |

### 2026-11-01 第二轮（专家复核后）

| # | 路线 | 文件 | 状态 | 一句话结论 |
|---|---|---|---|---|
| Q | **商等价定理 + $d=0$ 边界** | [proof/quotient_equivalence](proof/quotient_equivalence/README.md) | **完成**（[已证-纸面]+精确）| 铅笔秩 $=r+t$（不是 $h-s$）；方阵 $\iff q=t$；$d=0$ 时 $(S)\iff V$ 无特征向量 |
| G3' | **$q=t,r=2$ 重做 G3** | [c301](archive/attempts_2026-10/A3_basefamily/scripts/c301_g3_square.py) | **完成**（精确，null）| R17 $q=2$：$\dim K=1$–$2$、$\dim D_{\rm adm}=0$ ⟹ $D\subsetneq K$ **在 $q=t$ 也发生**；但 $a_0|_K=0$ ⟹ 无假阳性 |
| A1 | **Smith 形/行列式因子**（固定 $U$ 的谱判据）| [poly_smith.py](tools/verification/poly_smith.py)、[verify_smith.py](tools/verification/verify_smith.py) | **完成** | 与枚举子式路径 84+86 例 0 不一致；$8\times8$ 0.06 s；判据矩阵进 docs/02 §I/§J |
| A2 | **$r=2$ 双向量问题**（可分解性）| [proof/bivector_r2](proof/bivector_r2/README.md)、[bivector.py](tools/verification/bivector.py) | **完成**（命题 + 算法）| $m=3$/$m=4,\ell\ge2$/$\ell\ge N-(2m-4)$ 恒有；$m\ge5,\ell\le3$ 有算法（可能"未决"）；可靠性核对 0 说谎 |
| A4 | **双向量硬度**（blueprint）| [11_bivector_hardness.md](workspace/q1_true/attempts/11_bivector_hardness.md) | **未启动**（只列必要条件）| 硬度必须 $m\ge5$ 且 $\ell$ 随 $n$ 增长；$m\le4$ 与 $\ell$ 大的区域恒真、无硬度空间 |
| G4 | $r=2$ 双向量问题（$\Lambda^2E$ 的线性截面） | — | **未开始** | 专家 §5.3 建议的第一个真正非线性靶子 |
| H | 硬度归约（ETR / 二次可行性） | — | **未开始** | 专家 §10.2：先钉死对象，再谈硬度 |

## 当前研究方向（2026-10-28 定稿，取代此前的 T/F 并列结构）

> 依据：[docs/07_literature_review.md](docs/07_literature_review.md) 的文献核查 + [STRATEGY](workspace/q1_false/STRATEGY_2026-10-28.md)。
> **只有四条是活的**；其余全部归档到 `archive/attempts_2026-10/`。

| # | 研究方向 | 文件 | 状态 | 一句话 |
|---|---|---|---|---|
| **L1** | **S1：容器唯一区的判定**（$c\ge\rho-1$）| [STRATEGY](workspace/q1_false/STRATEGY_2026-10-28.md)、[theorem.md §21–§25](proof/rho1_layer/theorem.md) | **维数路线已死** | 判据 $\dim K\ge\rho$ 被反例反驳；更强的负结果：可行性**不由** $(\rho,c,\mu,\nu)$ 决定 ⟹ **没有维数捷径**。剩两条路：Q-C1（Grassmannian）或硬度 |
| **L2** | **$\tau$ 量词的消除**（T11）| [theorem.md §17–§19, §27](proof/rho1_layer/theorem.md) | **完成**（判据层面）| 定理 27.2 证明 $m\ge3$（归纳 + 单调性，界 $2d(m-1)$）；[精确验证 195/195]。$\tau$ 量词 = 系数比较（多项式）✓。**剩**：$\exists(\mathcal U,\mathcal H)$ 的 Grassmannian 量词 |
| **L3** | **算术侧收尾**：$P\in\mathbf P$ 的 Lean 补全（$\sigma$）+ Emre–Hautus 参数化备选 | [proof/p_is_polynomial/](proof/p_is_polynomial/README.md) | 收尾 | 文献未覆盖（Emre–Hautus 只做 supremal）|
| **L4** | **硬度候选**：Löfberg gadget 迁移（Betweenness）| [workspace/q1_true/attempts/08_sof_betweenness.md](workspace/q1_true/attempts/08_sof_betweenness.md) | 备用 | 风险高、收益大，等 L1/L2 有结论再动 |
| **L5** | **Phase III 硬度骨架**（专家 QA9 §6 的两段式）| [workspace/q1_true/attempts/02_hardness_skeleton.md](workspace/q1_true/attempts/02_hardness_skeleton.md) | **设计稿** | Stage 1：2 个子式给双线性消元多项式；Stage 2：$\lambda[V\mid0]+[B\mid Z]$ 恒可实现，但 $(C,L_0)$ 钉死 $V,Z$ 是缺口（随机普查：$Z\not\subseteq V$ 595/596）|

### 参考（不主攻，但文献依据已备）

| # | 内容 | 文件 |
|---|---|---|
| R1 | 矩阵铅笔完成问题（Kronecker 型条件；Dodig 2008）| [F12](workspace/q1_false/attempts/09_pencil_completion.md) |
| R2 | 已死的 17 条路线（T1–T7、F1–F8、F10）| [archive/attempts_2026-10/](archive/attempts_2026-10/) |

---

# 方向总表

> 只列 方向 / 文件 / 最后更新 / 状态 / 一句话结论。细节在各自文件里。

## q1_true（目标：证 NP-hard）

| # | 路线 | 文件 | 最后更新 | 状态 | 一句话结论 |
|---|---|---|---|---|---|
| T1 | 拟阵 / TAP（树增广） | [archive/attempts_2026-10/q1_true/01_matroid_tap.md](archive/attempts_2026-10/q1_true/01_matroid_tap.md) | 2026-10-27 | **死** | 坐标层 $(5b)$ = 拟阵"无 coloop"，但 $(T)$ 有显式反例，且圈空间不可实现 |
| T2 | min-rank / 覆盖 / 反馈设计 | [archive/attempts_2026-10/q1_true/02_minrank_cover.md](archive/attempts_2026-10/q1_true/02_minrank_cover.md) | 2026-10-27 | 死/受阻 | 20 条路线全部落在公开的 min-rank $k{=}1$ 或 Lovitz 型 |
| T3 | Z 形式（最大化子空间维数） | [archive/attempts_2026-10/q1_true/03_z_formulation.md](archive/attempts_2026-10/q1_true/03_z_formulation.md) | 2026-10-27 | 未完成 | 形状对，但 (8c) 缺项、无归约 |
| T4 | 谱切割 / 块结构 | [archive/attempts_2026-10/q1_true/04_speccut.md](archive/attempts_2026-10/q1_true/04_speccut.md) | 2026-10-27 | 死 | 小素数枚举得到的是域伪影，非结构 |
| T5 | 图/超图归约（CYCLIC-COVER） | [archive/attempts_2026-10/q1_true/05_graph_reduction.md](archive/attempts_2026-10/q1_true/05_graph_reduction.md) | 2026-10-27 | 死 | 与 T1 同源，TAP 特化不可实现 |
| T6 | 混合情形（代数⊗谱）分离 | [archive/attempts_2026-10/q1_true/06_mixed_case.md](archive/attempts_2026-10/q1_true/06_mixed_case.md) | 2026-10-27 | 死 | 混合情形无额外组合结构 |
| T7 | 线性截面秩一（Lovitz 型） | [archive/attempts_2026-10/q1_true/07_linear_section.md](archive/attempts_2026-10/q1_true/07_linear_section.md) | 2026-10-27 | 受阻 | 落在公开问题（线性截面是否含秩一矩阵）|
| T8 | 五次归约尝试总结 | [archive/attempts_2026-10/q1_true/00_attempts_and_barriers.md](archive/attempts_2026-10/q1_true/00_attempts_and_barriers.md) | 2026-10-27 | 记录 | 五个具体失败点 |
| T9 | 静态输出反馈的 NP-hardness 传递（Löfberg 2026，Betweenness）| [workspace/q1_true/attempts/08_sof_betweenness.md](workspace/q1_true/attempts/08_sof_betweenness.md) | 2026-10-28 | **提出，未做** | 形状匹配（∃参数+根条件+开条件）；有一套可迁移归约模板 |
| T10 | 硬度归约的**精确目标**（blueprint：形式 A/B/C + Löfberg gadget 对照 + 三大障碍）| [workspace/q1_true/attempts/09_hardness_blueprint.md](workspace/q1_true/attempts/09_hardness_blueprint.md) | 2026-10-29 | **蓝图**，未做 | 障碍：自由度不匹配、Bad 不可设计、$\exists(\mathcal U,\mathcal H)$ 第二层量词 |
| T11 | 层判定 NP/$\exists\mathbb R$-难的**具体归约尝试**（路线 11c）| [workspace/q1_true/attempts/10_hardness_attempt.md](workspace/q1_true/attempts/10_hardness_attempt.md) | 2026-10-30 | **失败**（有记录）| 用"两个型层成员编码一位布尔变量"；四个卡点：型层非乘积集、$(5b)$ 是闭集命中、正维数族要统一覆盖、$\mathbb F_p$ 构造不可提升到 $\mathbb Q/\mathbb C$ |

## q1_false（目标：证多项式）

| # | 路线 | 文件 | 最后更新 | 状态 | 一句话结论 |
|---|---|---|---|---|---|
| F1 | $\dim V+1$ | [archive/attempts_2026-10/q1_false/01_dimV_plus_1.md](archive/attempts_2026-10/q1_false/01_dimV_plus_1.md) | 2026-10-27 | **推翻** | $n{=}5$ 反例；差 $A^2V_0\subseteq V_0$ 未证 |
| F2 | 层公式（$q(\rho)$ 表） | [archive/attempts_2026-10/q1_false/02_layer_formula.md](archive/attempts_2026-10/q1_false/02_layer_formula.md) | 2026-10-27 | 部分有效 | 分层正确，紧性 70 对中 69 紧、1 例外已解释 |
| F3 | 中间层 | [archive/attempts_2026-10/q1_false/03_middle_layer.md](archive/attempts_2026-10/q1_false/03_middle_layer.md) | 2026-10-27 | 有证书 | 中间层存在且不可非平凡放大 |
| F4 | $\rho_{ci}$ 闭式 | [archive/attempts_2026-10/q1_false/04_rho_ci.md](archive/attempts_2026-10/q1_false/04_rho_ci.md) | 2026-10-27 | 推翻 | 极小 ci 元素上 $\rho$ 不恒定（$\mathbb Q$ 反例）|
| F5 | 贪心闭包 | [archive/attempts_2026-10/q1_false/05_greedy_closure.md](archive/attempts_2026-10/q1_false/05_greedy_closure.md) | 2026-10-27 | 死 | 20/24，且不可修复（需要非贪心选择）|
| F6 | 两值假设 $\rho^*\in\{\rho_0,\dim V\}$ | [archive/attempts_2026-10/q1_false/06_two_values.md](archive/attempts_2026-10/q1_false/06_two_values.md) | 2026-10-27 | 推翻 | 三值、甚至更多（F3 反例）|
| F7 | $\rho=d_0{+}1$ 二次型判据 | [archive/attempts_2026-10/q1_false/07_quadratic_criterion.md](archive/attempts_2026-10/q1_false/07_quadratic_criterion.md) | 2026-10-27 | **有效** | 46/47，可多项式判定该层 |
| F8 | 层紧性引理（THE_LEMMA） | [archive/attempts_2026-10/q1_false/00_the_lemma.md](archive/attempts_2026-10/q1_false/00_the_lemma.md) | 2026-10-27 | 部分有效 | $\rho=1$ 层有完整刻画（D46/D47） |
| F9 | $P$ 定理（算术侧） | [proof/p_is_polynomial/README.md](proof/p_is_polynomial/README.md) | 2026-10-27 | **成功** | $P\in\mathbf P$，$O(n^4)$ |
| F10 | (5a) 地板 $\rho_{ci}$ vs 真实 $\rho^*$ | [archive/attempts_2026-10/q1_false/08_floor_gap.md](archive/attempts_2026-10/q1_false/08_floor_gap.md) | 2026-10-27 | 测量完成 | 地板不紧（gap 分布 $\{0{:}7,1{:}8,2{:}1\}$）；地板层失败有线性/二次型判据 |
| F11 | "可控性"刻画 $(5b)\iff(S_\tau,\beta|_H)$ 可控（Q5）| [proof/controllability_equivalence/](proof/controllability_equivalence/README.md) | 2026-10-27 | **否决** | $\beta(\mathcal H)\subseteq B$ 恒成立，输入算子为零 |
| F12 | 矩阵铅笔完成问题（Kronecker 型判据）| [workspace/q1_false/attempts/09_pencil_completion.md](workspace/q1_false/attempts/09_pencil_completion.md) | 2026-10-28 | **提出，未做** | $(5b)$ 是 Kronecker 型条件；完成问题有经典多项式解 |
| F13 | **P 的扩展**：带整数不等式约束的最小维数（S1 区，$c\ge\rho-1$）| [workspace/q1_false/STRATEGY_2026-10-28.md](workspace/q1_false/STRATEGY_2026-10-28.md) | 2026-10-28 | **确定为主攻**，未做 | S1 只有线性+整数条件，与 $P$ 同型 |

## 文献

| # | 主题 | 文件 | 最后更新 |
|---|---|---|---|
| L1 | Fernando 2010（问题真身） | [literature/notes/LITERATURE_2026.md](literature/notes/LITERATURE_2026.md) | 2026-10-24 |
| L2 | 相邻问题的 NP-hardness | [literature/notes/LITERATURE_COMPLEXITY.md](literature/notes/LITERATURE_COMPLEXITY.md) | 2026-10-24 |
| L3 | cover 问题 | [literature/notes/LITERATURE_COVER.md](literature/notes/LITERATURE_COVER.md) | 2026-10-24 |
| L4 | 待补：Emre–Hautus 1980 | — | 待读 |
| q1_true | [03_hardness_pencil.md](workspace/q1_true/attempts/03_hardness_pencil.md) | 2026-10-30 | 已放弃 | 抽象矩形铅笔 rank-drop 多项式可判，不能作为硬度中间问题；硬度须来自实现约束 |
| q1_true | [04_realization.md](workspace/q1_true/attempts/04_realization.md) | 2026-10-31 | 已完成 | 实现定理：给定 (V,Z,Ā) 总能实现（V⊆ker C、codim≤p），实现不限制 ⟹ 硬度不来自实现 |
| L2 | **最小秩层 $\rho=\rho_{ci}$ 的判定**（能否化为 PIT）| [attempts/10](workspace/q1_false/attempts/10_minimal_rank_layer.md) | **进行中**（专家指定的第一目标）| 目标定理：$\mathrm{DEC}_{\rho_{ci}}(q)\iff F\|_{\mathcal A_{\min}}\not\equiv0$；缺"$\mathcal A_{\min}$ 显式参数化"与"$F$ 的构造"两步 |
| L3 | **方阵情形（$q=t$）的硬度编码**：系数映射的表达力 | [attempts/12](workspace/q1_true/attempts/12_square_case_encoding.md) | **进行中**（专家 §5 指定）| 设计约束：$D_U$ 对 $U$ 的列多重线性 ⟹ 可编码方程次数 $\le r$（$r=\dim U$）；编码 $z=xy$ 需 $r\ge2$（符号计算验证 4×4 例）|
| L4 | **Kronecker 结构**：观测器诱导铅笔能有哪些型 | [attempts/01](workspace/kronecker/attempts/01_kronecker_structure.md) | 2026-11-02 | **工具已建 + 小样本地图** | 精确 Kronecker 工具（初等因子 + 左右最小指标）与观测器铅笔构造已就绪；37 个铅笔的样本里，可行铅笔的左最小指标非空（"只有右奇异块"的旧说法被独立确认是错的）|
| B.6 | **$(5a)$ ⟹ 观测器铅笔右最小指标全为 0** | [proof/kron_null_module](proof/kron_null_module/README.md) | 2026-11-02 | **[已证-纸面] + [精确验证 150/150]** | 按 $\lambda$ 的幂展开 + $(5a')$ + 归纳；不需 $(5b)$；与一般铅笔的反例 $[\lambda\ 1]$ 不矛盾 |
