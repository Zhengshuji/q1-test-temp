# 15 阶段冻结：Paper V 的框架、定义、定理清单与 Lean 计划（2026-11-28）

> 目的：把 773–799 的阶段性成果**固定**下来，作为 Paper V 的骨架与后续研究的坚实基础。
> 口径：只写**已证 / 已精确验证**的；反例单列；条件性的显式标注；不确定的不进定理。
> 与 Paper I/II 的关系：那两篇是参考文献（判定上界 / 最小阶）；本文是**纤维层的判据与几何**，不重复它们。

---

## 一、冻结的定义（后续工作一律用这套记号）

| 记号 | 定义 | 来源 |
|---|---|---|
| $K_0$ | $\ker[C;CA]$，$N$ 为其基（$k=\dim K_0$） | Paper I |
| $H,\ H_A$ | $H=LN$、$H_A=LAN$（$q\times k$）；$d'=\operatorname{rank}H$ | Paper I |
| **可达集** $\mathcal K(H)$ | $\{K\in\mathbb C^{q\times k}:\ (H_i,K_i)\in\operatorname{row}[N\ |\ AN]\ \forall i\}$ | 790（内在） |
| 分解 | $H_A=HZ''+G'$，$Z''=Z'+W_{\mathrm{top}}$，$G'\in T^q$ | 757 |
| $T$ | $\{lAN:\ lN=0\}\subseteq\mathbb C^k$（内在），$t=\dim T$ | 755/790 |
| **纤维** $\mathcal F_U$ | $\prod_i\bigl(T\cap(U-H_iZ'')\bigr)$，$U=\operatorname{row}H$；仿射，$\dim=q\,a$，$a=\dim(U\cap T)$ | 761/768 |
| **坏** | $\exists\lambda_0$：全部 $d'$-子式在 $\lambda_0$ 处对纤维参数恒零 | 786/787 |
| **判据** | 可行 $\iff\mathcal F_U\ne\varnothing\wedge\deg_\lambda g=0$ | 773 |

**为什么先冻结这些**：773 的判据、786 的坏刻画、788 的闭/开、789 的"NO $\iff$ 层 $\subseteq$ 坏"全都只用这套对象；后续任何新结果都应先映射到它们上面。

---

## 二、定理清单（按 Paper V 的编号排）

### 主定理（进正文）

| 编号 | 内容 | 等级 | 出处 |
|---|---|---|---|
| Thm 1 | 纤维的仿射结构（$\dim=q a$） | 已证 | 761/768 |
| Thm 2 | **判据**：固定 $U$，可行 $\iff\deg_\lambda g=0$（含四条边界） | 已证 | 773 |
| Thm 3 | 判据的内在形式（只依赖 $\mathcal K(H)$） | 已证 | 790 |
| Thm 4 | 引理 E：$\operatorname{rank}(\Pi ZX)\le a$；推论 可行 $\Rightarrow a\ge1$ | 已证 | 776 |
| Thm 5 | 给定有理 $U$：有理见证 + 位长 $\operatorname{poly}$（$\deg_t\operatorname{Res}\le2d'^2$） | 已证 | 791 |
| Thm 6 | 内层判定 $\in\mathrm{RP}$（坏 $\iff\operatorname{Res}\equiv0$） | 已证 | 793 |
| Thm 7 | $q>d'$ + 共享方向 $\Longrightarrow$ 坏 $\iff$ 固定谱因子 | 已证 | 786 |
| Thm 8 | 坏集闭且薄；可行集相对开 | 已证 | 788 |
| Thm 9 | $\mathrm{DEC}=$NO $\iff$ 相容层 $\subseteq$ 坏集 | 已证 | 789 |
| Thm 10 | $d'+t-k\ge s$ 的层 $\in\mathrm{RP}$ | 已证 | 794 |
| Thm 11 | $t=1$：可行 $\Rightarrow U$ 不变；枚举算法 | 已证 | 774/795 |

### 推论与说明（进正文，短）

- 推 1：$q=d'$ 必不可行（586 的再解释：方阵铅笔必有根）；
- 推 2：$t=0$ 无自由（774 B）；
- 推 3：正维层可行 $\Rightarrow$ 有理 $U$ $\Rightarrow$ 有理 $R$；代数性只在有限层（792）。

### 观察/例子（进 §Examples，不进主定理）

| 内容 | 等级 | 出处 |
|---|---|---|
| $t=2,a=1,q>d'$ 可行（可实现 $(A,C,L)$） | 精确 | 779 |
| 该实例在整张 $\mathrm{Gr}(2,3)$ 可行 | 精确 | 780 |
| 坏的两机制：列掉落/列依赖 | 精确 | 782/783 |
| $a=2$、$d'=k$ 的扫描 | 初步 | 785/789 |
| 已推翻：G1（779）、G2（782）、(U)（784）、(O)（799） | 精确 | 各自卷宗 |

### Open Problems（§Open，不作为定理）

1. **薄相容层**（$d'+t-k<s$ 且相容非自动）上 $\exists U$ 的判定——唯一结构缺口；
2. **位复杂度**：判据的确定性版本（系数检查）的位代价未记账；
3. **$U$ 被迫为代数点**时的代数次数界（只影响 FIND 的位长）；
4. **$\mathrm{DEC}$ 的整体复杂度**：P / RP / NP-hard 都未定。

### 明确不写（避免混淆，ChatGPT 特别提醒）

- 不把"RP 判定"、"多项式位长的见证存在"、"确定性多项式构造"混为一谈；
- 不把 $d'+t-k\ge s$ 的 RP 说成 $\mathrm{DEC}\in\mathrm{RP}$；
- 不把已推翻的 G1/G2/(U)/(O) 作为假设使用。

---

## 三、Paper V 的章节框架（IEEE TAC 两栏，仿 Paper I/II）

1. **Introduction**：问题；Paper I/II 已给什么（明确划走）；本文靶子（纤维判据 + 坏集结构）。
2. **Preliminaries**：记号；压缩与可达集（引用 Paper I 的 Claim 1–8，不重述）；纤维的定义与仿射性（Thm 1）。
3. **The criterion**（Thm 2/3/4/5/6）：判据、内在形式、引理 E、有理见证、RP。
4. **The bad set**（Thm 7/8/9）：共享方向、固定谱因子、闭且薄、NO 的刻画。
5. **Algorithms and regimes**（Thm 10/11）：RP 区域、$t=1$ 枚举、交维数分层表。
6. **Examples and counterexamples**（779/780/782/783/799）。
7. **Open problems and limitations**（§二 的四条）。

**证据表**（Paper I/II 风格）：每条定理一行，标 `[Lean]` / `[已证]` / `[精确验证]` / `[初步]` 与文件位置。

---

## 四、Lean 计划（按投入/收益排序）

> 原则（沿用 Paper I）：Lean 只证**关键核心**，目的是防推导错；不追求全覆盖。信任基只允许 `propext`、`Classical.choice`、`Quot.sound`，禁 `sorry`/`axiom`。

| 优先级 | 目标 | 可行性 | 理由 | 状态 |
|---|---|---|---|---|
| **P1** | **特化不降次**：$h\in\mathbb C[t][\lambda]$ 本原、$\operatorname{lc}h$ 为非零常数 $\Rightarrow$ 对任意 $t_0$，$\operatorname{natDegree}(h(t_0,\cdot))=\operatorname{natDegree}h$ 且 $h(t_0)\mid f_j(t_0)$ | 高 | 这是 773 的**唯一非平凡步骤**，也是"薄/厚"结论的支点 | **已完成 [Lean]**（2026-11-28）|
| **P2** | 引理 E：$\operatorname{rank}(\Pi ZX)\le\dim(\operatorname{row}V\cap T)$ | 中（`Matrix.rank`/`LinearMap.rank` + 秩-零度） | 它托着 726、774 定理 A、786 的共享方向论证 | 未开始 |
| **P3** | 纤维是仿射空间且 $\dim=q a$ | 中（子空间交的维数公式） | Thm 1 的 Lean 内核 | 未开始 |
| **不形式化** | 786 的 incidence 维数、788 的闭性、794 的 Schwartz–Zippel | 低（需代数几何/概率） | 这几条以纸面 + 专家复核为准，标 `[已证-纸面]` | — |

### P1 的落地记录（2026-11-28）

- 文件：`~/WorkSpace/lean4/MyProof/MyProof/Q1Specialize.lean`（`namespace Q1Specialize`）；
- 声明：`natDegree_map_eval_of_leadingCoeff_const`、`map_dvd_of_dvd`、`specialized_common_factor`；
- 已登记 `tools/lean/STATEMENT_MAP.md`（出处指向 773/791）；
- **已接入聚合图**：`scripts/blocks.tsv` 加 `A<TAB>Q1Specialize`、`scripts/in_build.txt` 加一行，重跑 `gen_blocks.sh`；
  `lake build MyProof` **Build completed successfully（9124 jobs）**；`#print axioms` 三条均只含 `propext`、`Classical.choice`、`Quot.sound`（无 `sorry`、无自造公理）；
- `scripts/check_rules.sh` 仍报 **36 个既有 FAIL**（都是历史 probe/check 脚本缺模块文档或残留 scratch 文件，**Q1Specialize 不在其中**）——这是既有欠账，不是本次引入；
- 验证等级：**M3 / F2**（核心步骤机器检查；整条 Thm 2 的字面陈述仍纸面）；
- 待办：Paper V 的 artifact 定稿后把它迁入 `Q1Paper` 并接入 `check.sh`。

**落地方式**：P1/P2/P3 放在 WSL 的 `MyProof`（项目推进用），关键声明登记 `tools/lean/STATEMENT_MAP.md`；Paper V 的 artifact 完成后同步到 `Q1Paper`。

---

## 五、资产（冻结时点）

- **证书**：`workspace/q1_false/feasibility_geometry/certificates/` 12 个脚本，**12/12 PASS**（含索引与"先校准再结论"纪律）；
- **基础事实**：`FOUNDATIONS.md`（F1–F6）+ 回归；
- **撤回台账**：`RETRACTIONS.tsv`（7 条）+ 今日新增四条（G1/G2/(U)/(O) 的反例都保留）；
- **索引**：`ATTEMPTS_INDEX.tsv` 到 799；
- **审计**：`audit_layout` 0 issue。

---

## 六、与 ChatGPT 讨论后的路线（下一步）

它建议把外层**按 $a=\dim(U\cap T)$ 分层**，每层用"$S\in\mathrm{Gr}(a,T)$ + $\overline U\in\mathrm{Gr}(d'-a,\mathbb C^k/T)$ + 线性提升"三分量参数化——这正是把"整体 Grassmann 存在性"化成"分层 + 商空间选择 + 线性提升"。

| 层 | 已知 | 下一步 |
|---|---|---|
| $a=t$（$T\subseteq U$） | $U$ 不变、有限（774/795） | 已有算法 |
| $a=0$ | 不可行（726） | 关闭 |
| $0<a<t$ | 坏的两机制（783）、固定谱因子（786） | 用三分量参数化逐层判相容与可行 |

**若某层能证明"相容 ⟹ 坏"，该层就关闭；剩下的层数有限（$a=1..t-1$）。** 这是把 q1 的外层"有限化"的具体路径。

---

## 七、落地情况（2026-11-28）：Paper V 已进入 artifact 仓库

Paper V 的正文、Lean 与精确证书已经写进 **artifact 仓库** `q1-functional-observer`（有远端，已推送）：

| 产物 | 位置 |
|---|---|
| 论文（IEEEtran 两栏，5 页）+ PDF | `paper/paper_V_fibre.tex`、`paper/paper_V_fibre.pdf` |
| Lean（Theorem 1、Lemma 2、Corollary 8） | `Q1Paper/PaperV/{Fibre,Specialize,MainTheorems,Claims,ClaimsCheck,Audit,Read/*}.lean` |
| 公理审计 | `Q1Paper/PaperV/Audit.lean`（8 条声明，只含 `propext`/`Classical.choice`/`Quot.sound`） |
| 精确证书（三个例子） | `verification/fibre.py`、`verification/ci/c773_paperV_fibre.py` |
| 阅读导引 | `docs/PAPER_V_GUIDE.md` |

**Lean 的实际覆盖**（与论文 §VI 的证据段落一致）：Theorem 1（纤维的 coset 描述、非空判据、逐行乘积）、
Lemma 2（特化不降次 + 整除保持）、Corollary 8。**未形式化**并已在论文里写明：Theorem 4 的 gcd 判据主体、
Theorem 11 的 incidence 维数、Theorem 12 的闭性、Theorem 15 的 Schwartz–Zippel。

`scripts/check.sh` 与 CI 已接入 Paper V 的构建与公理审计；仓库的门（`check_consistency`、`check_pdf_fresh`、
`paper_lean_index --check`、`generate_*_claims --check`、`check_audit_coverage`）全部通过。

本仓库（？？？）不再维护 Paper V 的正文与 Lean；后续改动一律在 artifact 仓库进行。

## 状态

- 本文：**[冻结]**（定义 + 定理清单 + 框架 + Lean 计划 + 资产）；
- 不含新定理；所有条目指向已有卷宗；
- 待办：按 §六 的分层做 $0<a<t$，以及 P1/P2/P3 的 Lean。

### 七之补充：定稿前状态（2026-11-28 晚，artifact 提交 `fba474f`）

- **论文**：`paper/paper_V_fibre.tex`，8 页，两栏；`pdflatex` 两遍无 warning；
- **Lean**：`Q1Paper/PaperV/` 九个模块，**28 条声明**全部通过公理审计（只含 `propext` / `Classical.choice` / `Quot.sound`，无 `sorryAx`）；`lake build` 9063 jobs 成功；
- **覆盖**：Theorem 1（逐行 coset、非空判据、乘积维数 $q\,a$）、Lemma 2 + Corollary 8（特化不降次）、Theorem 4 的代数核（首项系数 $=\det H$、gcd 单位 ⟺ 无公共根）、Proposition 14 全链（零列 + 秩步 + 结论步）、Proposition 18 秩核、Proposition 15 系数形式、Theorem 17 结构步；
- **纸面（已说明理由）**：Theorem 11（incidence 维数）、Theorem 12（坏集闭，用 $\mathbb P^1$ 紧投影）、Theorem 13（NO 刻画，逻辑推论）；
- **精确验证**：`verification/fibre.py` + `ci/c773_paperV_fibre.py`，三个例子（可行 / $\gcd=\lambda+3$ / $d'+t-k<s$ 仍可行）全部通过；
- **审读**：三轮（ChatGPT 两轮 + 子 agent 一轮）共 **39 项**，全部闭环，台账见 `workspace/q1_false/feasibility_geometry/attempts/800_paperV_audit_ledger.md`；
- **仓库门**：`check_consistency`、`check_pdf_fresh`、`paper_lean_index --check`、`generate_*_check`、`check_audit_coverage`、`check_paperI_axioms` 全绿。

**定稿判据**（我采用的）：论文每句话都能归到"文本证明 / 明确引用 / Lean 声明 / 精确验证"四类之一；已用第三轮检查逐句核过。


### 定稿状态（2026-11-28 深夜，artifact 提交 `16288f1`）

- **论文**：8 页；九轮审读累计约 **64 项**全部闭环；**没有任何"声称强于证明"的句子**——每条断言归入四类之一（文本证明 / 引用 / Lean / 精确验证），或登记为 open problem；
- **Lean**：28 条声明，覆盖全部代数内容（纤维 + 乘积维数、特化、首项系数、gcd 与根、系数判据、列掉落全链、列依赖秩核、$t=1$ 结构步）；
- **唯一未决的结构项**：§VI(E) 坏集的**整体**闭性（现只在 $a=\dim(U\cap T)$ 恒定的层上成立）；论文已按此陈述，不再声称整体闭性；
- **交付文档**：`docs/PAPER_V_GUIDE.md`（含 28 条覆盖表与状态）、`docs/PAPER_V_DEPENDENCIES.md`（定理→假设→使用处）、`attempts/800_paperV_audit_ledger.md`（九轮台账）。

**判定**：**除 (E) 外定稿**。后续若解决 (E)，只需把 Cor 12 / Thm 14 恢复为整体陈述并更新本节。
