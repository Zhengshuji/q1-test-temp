# trash/ — 回收站

> **规则**：本项目的原则是"**不删除**"。任何看起来没用的文件，先移到 `trash/`，保留原文件名与一个说明；确认无人引用后再由人手动清理。
> 移动而不是删除，所以 `trash/` 里的东西随时可以拿回去。

## 记录

| 日期 | 文件 | 原位置 | 原因 |
|---|---|---|---|
| 2026-11-26 | `c_temp_2026-11-08/`（225 文件，1.0 MB）| `C:\Temp` | 旧探针 `.lean`、一次性补丁 `.py`、旧定理骨架（`theorems/`、`lean_sync/`、`pdftxt/`）。按 `workspace/CLAUDE.md` §4 这类文件应放 `workspace/_exchange/`；`C:\Temp` 已废弃。此处复制留档，`C:\Temp` 原目录由用户清理 |
| 2026-11-26 | `root_cleanup_2026-11-26/`（`ScratchBareiss.lean`、`.playwright-mcp/`）| 仓库根目录 | 一个 Paper I 时期的 Lean scratch（内容已由 q1-functional-observer 覆盖）、一份浏览器自动化缓存；根目录只允许 5 个 md，故移出。同目录的 `=311`、`=625`（0 字节 shell 重定向残留）已于同日删除 |
| 2026-11-30 | `835_outer_ca_ba_zneq0.md.20261130_185854.bak` | `workspace/q1_false/feasibility_geometry/attempts/835_outer_ca_ba_zneq0.md` | 改写为"Z''≠0 分量分类"版前的备份（`backup_before_edit`）|
| 2026-11-11 | `literature_dupes/Fernando_2026a_min_order.pdf`、`literature_dupes/Fernando_2026b_complete_characterization.pdf` | `literature/pdf/observer/` | 与 `literature/papers_2026/2609.33615.pdf`、`2609.37992.pdf` **字节相同**（SHA256 一致），去重 |
| 2026-11-11 | `88_genre_and_proof_detail-副本.md` | `workspace/for_expert/` | 写入 88 号文档时系统生成的同名副本，与 88 完全相同 |
| 2026-11-11 | `87_lean_coverage-副本.md` | `workspace/for_expert/` | 移动 87 号文档到 archive 时系统生成的副本，内容与 archive/87_lean_coverage.md 相同 |
| 2026-11-10 | `v2_test.bak.tex` | `paper/` | v2 行间→嵌入第一轮前的临时备份（内容与 paper_rewrite/v2_snapshot.tex 的前一版相同） |
| 2026-11-10 | `q1_parametric_algorithms.tex.20261110_210555.bak` | `paper/q1_parametric_algorithms.tex` | 改为 IEEE 罗马数字节号、修表格 caption、改写摘要与措辞前的备份 |
| 2026-11-10 | `q1_parametric_algorithms.md.20261110_204710.bak` | `paper/q1_parametric_algorithms.md` | 论文改为以 `.tex` 为唯一事实来源；迁入 IEEEtran 版前的 Markdown 全文备份 |
| 2026-11-10 | `md2tex.py` | `paper/build/md2tex.py` | Markdown→LaTeX 一次性转换器；`.md` 停用后不再需要 |
| 2026-11-10 | `STATUS.md.20261110_024415.bak` | `STATUS.md` | 重写为“现状+两条算法+尝试方向”精简版；旧的长表/重复项移入备份 |
| 2026-11-10 | `STATUS.md.20261110_002025.bak` | `STATUS.md` | 重写为“现状+尝试方向”一页纸；旧的长历史正文移入备份（历史内容已在 `HISTORY.md` 重建）|
| 2026-10-27 | `q1_true/README.md` 的旧正文（约 10 KB，含 **§2 的 20 条死路线清单**）| 根目录 `q1_true/README.md` | **被覆盖（不可恢复）**：重构时用 2 KB 的新方向 README 整体替换，未先备份。教训已写入 CLAUDE.md 纪律 1（任何覆盖前先复制到 `trash/`）。**内容已从下列档案重建**：`archive/handovers/STATUS_2026-10-25.md` §3、`STATUS_2026-10-26.md` §8、`archive/session_history/54_handoff.md`、`archive/attack_A2V0/TECHNICAL_QUESTIONS.md` §5、`OPEN_PROBLEM.md` §2.4、`THE_MISSING_PIECE.md` §3.3 → 新清单见 `archive/attempts_2026-10/q1_true/00_attempts_and_barriers.md` |
| 2026-10-27 | `archive/attempts_2026-10/q1_true/00_attempts_and_barriers.md` 的旧正文（7 KB："五次归约尝试与失败点"）| 同路径 | **再次被覆盖（不可恢复）**：我在重建清单时直接整体替换，未先备份——**同一会话第二次犯**。其 5 条路线已并入新清单的 A1/A3/A4/A6/A9（细节表述丢失）。已加纪律：**任何文件在整体替换前必须先 `Copy-Item` 到 `trash/` 并在本表登记**。|
| 2026-10-29 | `verify_s1_v1.py.bak` | `proof/rho1_layer/` | 抽象模型版验证器 v1（用错 (5a) 形式 $T(U)\subseteq U+B$），重写为 v2 前的备份 |
| 2026-10-29 | `verify_paper_only_claims_草稿.py.txt` | `proof/rho1_layer/` | 想批量核对"纸面结论"的草稿：写出来才发现引理 9、定理 8 的"等价"本身就是定义展开（循环），真正需要核对的是别的步骤；改用 `verify_checkpoint.py` |
| 2026-10-29 | `verify_mu0_criterion_未完成.py.txt` | `proof/rho1_layer/` | $\mu=0$ 通道的检验草稿：发现该通道**没有 τ 自由度**（$w=0$、第 4 行为零），所以 (5b) 就是一次 gcd，判据是平凡的；脚本因此无意义，未完成即归档 |
| 2026-10-29 | `PValStep_未完成.lean.txt` | `tools/lean/` | 一步递归等式的 Lean 尝试：卡在"$\pi x\in\pi U\Rightarrow x\in U+M$ 但不是 $x\in U$"，需要顺着已有的 `admissible_image`（用 `induced` 映射）来写；带 `sorry`，按纪律不入库 |
| 2026-10-29 | `PRecursionStepGe_未完成.lean.txt` | `tools/lean/` | 想给 (>=) 半写一个"不用 induced 映射"的简化版；写到一半发现 **`admissible_image` 已经覆盖了它** => 冗余。保留作草稿 |
| 2026-10-29 | `PRecursionSigmaLin_未完成.lean.txt` | `tools/lean/` | $\sigma$ 的**线性化** Lean 尝试：写成 $U'$ 上的映射时类型推断把输入钉死在 $\U'$，改成"先在整个商上定义再限制"需要重构全部陈述；本轮未完成，移出以保持"所有 Lean 文件都能编译"的不变式 |
| 2026-10-28 | `page_extracts/`（6 个 `x_*.txt`，每篇只抽了前 2 页）| `workspace/` | 一次性抽取的中间产物；全文抽取已正式放进 `literature/txt/` |
| 2026-10-27 | `self_bounded_2009.pdf`（229 B，实为 HTML 跳转页，原名保留）| `literature/pdf/` | 下载失败的空壳：内容 `<script>location.assign(...)</script>`。真正的 self-bounded 论文**仍缺**，见 `literature/README.md` 的待补清单 |
| 2026-10-27 | `bbox2.html`（121 KB）| `archive/data/` | 早期网页抓取的无关素材（bbox 字样，与论文无关）；无人引用 |
| 2026-10-27 | `p1.txt` `p2.txt` `p3.txt` `p3_p2.txt` `p3_raw.txt` | `archive/data/` | 同一批论文的**早期文本抽取版**，与 `literature/txt/` 重复（尺寸不同）；保留在 trash 可随时取回 |
| 2026-10-27 | `verify.py.20261027_191545.bak` | `proof/cyclic_vector_criterion/verify.py` | 自动备份（`backup_before_edit.py`）：重写脚本前留底，可删 |
| 2026-10-27 | `项目报告_最小阶功能观测器_2026-10-24.docx` | 根目录 | **已被删除，未进回收站**——当时按指令 "D4 docx 直接删了" 执行 `Remove-Item`，无法恢复。内容基于已推翻的 $\dim V+1$，若需要可从 `archive/paper_drafts/FINAL.md` 与 `archive/session_history/` 重建。|
| 2026-11-01 | `CLAUDE.md`、`README.md`、`STATUS.md`、`audit_layout.py` 的 `.bak` | 各自原位 | 交接归档 + CLAUDE 删除交接协议前的自动备份（`backup_before_edit.py`）；可留可删 |

| 2026-11-02 | `workspace_inventory_README.md` | `workspace/inventory/README.md` | workspace 按"任务/目标"重构后，`inventory/` 的内容已分派：`claims.tsv`/`make_inventory.py` → `tools/hygiene/`，`5b_map.md` → `archive/project_reports/`，`inventory.tsv` → `archive/data/`，`AUDIT_2026-10-27.md` → `archive/process_logs/`；这份索引本身失效 |

| 2026-11-07 | `c_temp_2026-11.zip`（572 KB）| `C:\Temp`（Windows 临时目录）| **554 个**会话临时文件归档：探针 `.lean`、编译日志 `*.log`/`o*.txt`、`mk_*.py`/`patch_*.py` 生成与补丁脚本、`*.sh` WSL 驱动。这些是各会话"Windows 写 → WSL 编译 → 读回日志"的中间产物；已压成一个 zip 并存此处保留可查性，**C: 盘不再保留松散文件**。约定见下方"2026-11-07 临时文件约定" |
| 2026-11-07 | `30_report_self_copy.md` | `workspace/for_expert/` | 名为 `30_... - answer.md` 的文件，实际内容与 `30_conventions_and_open_questions.md` **逐字节相同**（MD5 一致，136 行），不含任何专家答复内容；移入以防误当答复归档 |
| 2026-11-07 | `paper_draft_DEGENERATE_CASES.md` | `workspace/paper_draft/` | 内容已并入 `docs/04_structure.md` §4.5（退化与边界情形）；按"docs 负责项目级整理"的规定移出 workspace |
| 2026-11-07 | `paper_draft_ARCHITECTURE.md` | `workspace/paper_draft/` | 内容已并入 `docs/05_open_questions.md` 的 Q7（论文架构/投稿条件/研究路线）；同上 |

## 约定

- 进 `trash/` 时**不要**改内容，只改位置；在 `trash/README.md` 的表格里登记。
- `trash/` 不参与链接检查，也不被 `docs/` 引用。

- lean_scratch/：2026-10-30 的 Lean 草稿（TheoremE.lean）；正式副本在 	ools/lean/MyProof/TheoremE.lean（已 Lean 验证）。
- lean_scratch/QuotientPencil2.lean：商铅笔恒等式第二步的**未完成** Lean 草稿（两个 API 名未找到：Submodule.map_mkQ_eq_bot、Submodule.finrank_submoduleOf_eq）。
- lean_scratch/Probe.lean：Mathlib API 探测文件（#check 批量）。
- lean_scratch/c244_realization_draft.py：路线 04（实现定理）的**未完成**数值验证草稿；定理本身是纸面证明（workspace/q1_true/attempts/04_realization.md），数值验证待补。
- lean_scratch/c248_A_equiv_tautology.py：想验证 (A) ⟺ A(Z·ker(CAZ)) ⊆ Z，但该式只是 (A) 的定义改写（AZR 就是 A K'），**同义反复**，无可验证内容；未运行。
- lean_scratch/c257_chartfree_wip.py：chart-free ExistsR 编码的**未完成**实现（专家 QA14 方案）。K/J 的左逆构造与 RQ_W 的秩检查未通过（应为 t=2，得 1），需下一轮调试。
- lean_scratch/GeomIdentity_wip.lean：望远镜恒等式（左逆次数界的核心）的 Lean 草稿；语法已修（∑ i ∈ range t），但 geom_sum_mul 的 Mathlib 名字未对上（Commute.geom_sum_mul 不是字段）。待下一轮查名。
- lean_scratch/ProbeGeom.lean：几何和 API 探测。结论：geom_sum_mul (x) (n) : (Σ i∈range n, x^i)*(x−1)=x^n−1 存在（单元素版）；**不存在** Commute.geom_sum_mul / Finset.geom_sum_mul / geom_sum_mul_left，故双元素（x=λI, y=B）版需手写归纳。
| 2026-10-31 | `fix_hbound.py` | `workspace/` | 一次性补丁脚本（给 proof/h_bound/README.md 加反斜杠转义），已执行完毕、无复用价值 |
| 2026-11-01 | `tmp_*.py.bak` / `tmp_*.txt.bak` / `tmp_ver.bin.bak`（20 个）| 根目录 | 本会话的一次性调试脚本：普查 A2 的转义损坏、修复 `\b/\t/\n` 被吞的宏、调试 `c301` 的枚举。结论已固化到 `proof/quotient_equivalence/`、`c301` 与 CLAUDE §10.1，脚本无复用价值（改 `.bak` 后缀以保持 `trash/` 根目录干净）|
| 2026-11-01 | `coeff_of_S.py.*.bak` 等 10 个自动备份 | 各自原位 | `backup_before_edit.py` 在"止血"重写前的留底（`tools/verification/coeff_of_S.py`、A2 README、支1/支4、`项目梳理`、`BRANCH4_SUMMARY`、`HANDOVER v2`、`ATTEMPTS`、`STATUS`、`c300`）；可留可删 |
| `tmp_fex.py` | 已删除的临时脚本 | 公开例子逐阶枚举的草稿，已被 `tools/verification/qmin_exact.py` 取代 |
| `for_expert_07_assessment_and_questions.md` | 对外简报（已被取代）| 与 `for_expert_06_corrections_integer_criterion_occlusion.md` 合并为
`workspace/for_expert/06_state_corrections_and_assessment.md`（用户要求合并后一次提交）|
| `for_expert_06_corrections_integer_criterion_occlusion.md` | 对外简报（已被取代）| 同上 |
| `certify_empty_2param_sketch.py` | 未完成的草稿 | 双参数图卡空集证书的骨架（结式路线），二元插值部分未写对；算法已记入 `workspace/augmentation_family/attempts/39_elimination_attempt.md` 的"未做" |

## 2026-11-07 临时文件约定（替代 `C:\Temp`）

跨"Windows 仓库 ↔ WSL Lean 工程"的临时文件一律放 **`workspace/_scratch/`**（见其 README；该目录默认不入 git）：

1. 探针 `.lean` / 驱动 `.sh` / 日志 `.log` / 一次性脚本只放该目录；
2. 探针若证明有价值，把**结论**写进对应卷宗，探针本身不算成果；
3. 会话结束清空该目录，仍有用的部分移进 `proof/<条目>/`。
- `06_glossary.md` — 2026-11-09 合并进 `docs/01_notation.md`（docs 精简）。
| 2026-11-18 | `texput.log` | 仓库根 | 一次 pdflatex 在根目录误运行产生的空日志（`**hyperplane_layer.tex` 未找到），无内容价值 |
| 2026-11-19 | `hyperplane_src/{appBCt,appBCv,sec3t,sec4s,sec4u,sec5s,sec5v}.tex` | `paper/hyperplane/src/` | 论文合并命题时的中间版本（合并后由 sec3w/sec4w/sec5w/appBCw 取代），保留以便回溯 |
| 2026-11-19 | `hyperplane_chk.pdf` | `paper/hyperplane/` | 子 agent 编译检查留下的临时 PDF（内容与 hyperplane_layer.pdf 相同，非交付物） |

## lean_removed_2026-11-19

Lean 副本收敛为两棵（均在 WSL）：\~/WorkSpace/lean4/Q1Paper\（论文用，唯一源）与
\~/WorkSpace/lean4/MyProof\（项目推进中的证明验证）。Windows 侧的重复副本按用户指示移入此处：

| 原路径 | 内容 | 数量 |
|---|---|---|
| \paper/lean/\ | Q1Paper 的逐字节镜像（29 模块 + 聚合文件） | 30 |
| \rchive/old_scripts/lean/\ | Q1Paper 的旧快照 | 29 |
| \	ools/lean/**\ | 旧 MyProof 树的部分备份与探针（保留 \	ools/lean\ 下的 \.md\/\.sh\ 工具） | 99 |
| \proof/**/lean/**\ | 早期按命题组织的验证文件 | 18 |
| \workspace/augmentation_family/lean/\ | 增广族方向的实验 | 13 |
| \workspace/_scratch/**/*.lean\ | 一次性探针 | 42 |

各处 markdown 中指向这些文件的链接已改写为指向本目录。GitHub artifact 仓库根目录的
\Q1Paper/\ 不在清理范围内：它是论文 Lean 的对外交付副本。

## paper_root_2026-11-21

\paper/\ 根目录整理：合并版（16 页）时代的旧台账、旧草稿与编译产物移入此处。
现 \paper/\ 只保留 \README.md\、\LEAN_MAP.md\、\current/\（三篇论文源）与 \hyperplane/\（Paper III 的原始草稿与构建脚本）。

| 类别 | 文件 |
|---|---|
| 旧台账（已重编号，留此会误导） | \CLAIMS.md\、\COMPLEXITY_AUDIT.md\、\FREEZE_CHECKLIST.md\、\REVIEW_NOTES.md\、\REVISION_PLAN.md\、\erification_log.md\、\display_math_audit.md\ |
| 旧草稿 | \lgorithms_draft.tex\、\ront_matter_v3.tex\、\lit_review_draft.tex\、\2_test.tex\、\q1_parametric_algorithms.md\ |
| 编译产物 | \q1_parametric_algorithms.{aux,log,out,synctex.gz}\ |

## paper_build_2026-11-21（已删除）

原为 `paper/current/` 下 Paper I/II 的编译中间产物（`.aux`、`.log`、`.out`）。
**2026-11-26 删除**（Paper I/II 只在 q1-functional-observer；本仓库不再保留其任何源或产物）。

## 2026-11-22 Paper I 修订前备份（已删除）

`paper_I_dec.tex.2026{1122_162401,1122_164658,1122_165716,1122_175019}.bak` —— Paper I 四轮修订前的自动备份。
**2026-11-26 删除**（按用户要求：Paper I 只维护在 q1-functional-observer，本仓库不留任何副本）；git 历史仍可回溯。

- harness_artifacts_2026-11-27/：外部工具生成的 .agent/PROGRESS.md（非项目内容，2026-11-27 移入）| 2026-11-28 | `fibre_stray_20261128.py` | 仓库根目录 | 一次误在仓库根运行/复制产生的 `fibre.py` 副本（正本在 artifact 仓库 `verification/fibre.py`）；根目录只允许 5 个 md，故移出 |

## paperV_superseded_20261128（Paper V 的本地副本，已由 artifact 仓库接管）

按用户 2026-11-28 的要求：「？？？」中与 Paper V 相关的内容全部清理，以 Paper V 本身
（artifact 仓库 `q1-functional-observer`）为唯一可靠来源。三份描述 Paper V 的本地文档移入此处：

| 文件 | 原位置 | 内容 | 移动理由 |
|---|---|---|---|
| `14_paper_V_skeleton.md` | `workspace/support/project_management/` | Paper V 骨架：结果清单与缺口 | 缺口已闭合，正文与状态改由 `paper/paper_V_fibre.tex` 与 `docs/PAPER_V_GUIDE.md` 承担 |
| `15_stage_freeze_paperV.md` | 同上 | 阶段冻结：框架、定理清单、Lean 计划 | 其中的计数（8 页、28 条声明）已过时（现为 9 页、40 条） |
| `800_paperV_audit_ledger.md` | `workspace/q1_false/feasibility_geometry/attempts/` | 多轮审读台账（累计约 71 项） | 审读结论已并入 artifact 仓库的论文与 guide |

现行指针：`workspace/support/project_management/16_paperV_source_of_truth.md`。
研究日志 761–799 **不在此列**（那是推导过程档案，不是 Paper V 的副本）。
- lean_failed_2026-11-29/GenericCombination.lean：809 的线性型内核 Lean 尝试；MvPolynomial 系数/求值 API 摩擦未通过，纸面证明见 workspace/q1_false/feasibility_geometry/attempts/809_generic_combination.md
