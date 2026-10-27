# CLAUDE.md — 项目规范（2026-10-27）

> 本文件是**唯一**的开发规范（也是给后续会话/协作者的"提示词"）。
> 开始工作前：读本文件 → `README.md` → `STATUS.md` → `ATTEMPTS.md`。
> 目标：让"有效的工作"沉淀下来，"无效的尝试"留下可查记录，且**永不把猜想写成定理**。

---

## 1. 项目是什么

**MIN-ROWS / q1**：给定 $(A,C,L_0)$，求最小 $q$ 使存在 $R$（$\mathcal L=[L_0;R]$，$q$ 行）满足

$$(5a)\ \operatorname{rank}[\mathcal LA;\mathcal L;CA;C]=\operatorname{rank}[\mathcal L;CA;C],\qquad
(5b)\ \operatorname{rank}[\lambda\mathcal L-\mathcal LA;CA;C]=\operatorname{rank}[\mathcal L;CA;C]\ \forall\lambda .$$

$q1$ 问：计算 $q_{\min}$ 是否 NP-hard？——**仍开放**。

---

## 2. 目录结构（按"是否有效"组织，不按新旧）

| 目录 | 放什么 | 判定标准 |
|---|---|---|
| `docs/` | 定义、**已证**命题（纸面证明或 Lean）、**引用**定理、结构定理、术语 | 只放**严谨**的：Python 实例复核不算证明，一律放 `proof/<claim>/verify.py` |
| `proof/<claim>/` | 按**要证的命题**组织：`README.md` + 证明 + 可选 `verify.py` | 每个 claim 必须有 README |
| `workspace/` | **临时**文件（草稿、试算、中间数据）**+ 两个工作方向** | 见下两行 |
| `workspace/q1_true/` | 方向：证 NP-hard。`attempts/` 每条路线一篇开发日志 | 路线死也要留日志 |
| `workspace/q1_false/` | 方向：证多项式。`attempts/` + `tests/` | 同上 |
| `tools/` | 按**类别**：`exact_linalg/ verification/ ledger/ layer_search/ p_algorithm/ certificates/ lean/ hygiene/`（`hygiene/` = `audit_layout.py` 布局审计 + `backup_before_edit.py` 覆盖前备份） | 脚本必须在类别目录里，不放 `tools/` 根 |
| `literature/` | **仅参考文献**：`pdf/ txt/ papers_2026/ notes/` | 不放本项目的结论 |
| `archive/` | 按**内容**归档：`attack_A2V0/ handovers/ expert_correspondence/ gap_analyses/ proof_audits/ proof_notes_dimV_line/ problem_statements/ paper_drafts/ process_logs/ project_reports/ session_history/ old_scripts/ data/ methodology/` | 只归档"对主线已无帮助"的 |
| `trash/` | **回收站**：不用的文件先移到这里，不删除 | 只有 `README.md` + 登记过的文件 |

**根目录只允许 4 个 md**：`README.md`、`STATUS.md`、`ATTEMPTS.md`、`CLAUDE.md`。别的进上面某个目录。

新方向 → 在 `workspace/` 下新建目录；**不要**建"新/旧"或日期目录。

---

## 3. 当前主线（写文档前先对齐）

$$\boxed{\ q_{\min}=\min\{(\rho+c):(\rho,c)\ \text{可达}\},\qquad \rho_{ci}=P(T,B,U_0)\ \text{已可算}\ (O(n^4))\ }$$

- **已解决**：算术侧 $\rho_{ci}=P(T,B,U_0)$（[proof/p_is_polynomial/](proof/p_is_polynomial/README.md)）。
- **开放**：$(5b)$ 决定的**可达集** $\{(\rho,c)\}$ ⟹ $q1$ 的唯一真问题（[docs/05](docs/05_open_questions.md) Q1）。
- **已死**：四个闭式（[proof/refuted/](proof/refuted/README.md)）、拟阵/TAP（[workspace/q1_true/attempts/01_matroid_tap.md](workspace/q1_true/attempts/01_matroid_tap.md)）。

---

## 4. 验证分级（**强制标注**）

| 等级 | 含义 | 写作 |
|---|---|---|
| **Lean** | 机器检查通过（`lake build` 0 error） | `[Lean]` + 模块名 |
| **已证** | 有完整纸面证明 | `[已证]` + 证明位置 |
| **精确验证** | 有理数/整数算术，有限实例，无舍入 | `[精确验证 n/N]` |
| **数值** | 浮点/随机 | `[数值]`（**不能**当证据）|
| **猜想** | 其余一切都是猜想 | `[猜想]` |

**硬规则**
1. 没有实例的断言等于零：公式/反例必须带**证书文件**或**可复现脚本**。
2. 不许把 `[精确验证]` 写成 `[已证]`；不许把 `[数值]` 写进 `docs/`。
3. 被推翻的命题进 `proof/refuted/`，**保留**陈述 + 反例 + 证书路径（不要删）。
4. 新公式先自查：是不是恒等式？是不是只在 $n\le4$ / $\mathbb F_p$ 上成立？
5. 小素数小规模实验**只能**筛掉假命题，不能确认公式。

---

## 5. 文档规范

### 5.1 `docs/`（严谨内容）
`00_problem` 问题与等价形式 · `01_notation` 记号 · `02_theorems_proven` 已证命题 · `03_theorems_cited` 引用定理 · `04_structure` 结构 · `05_open_questions` 开放问题 · `06_glossary` 术语。
每条命题：**陈述 → 证明（或指针）→ 等级 → 位置**。经验数据、python 复核、未证等价**都不放这里**。

### 5.2 `proof/<claim>/`
- 必须 `README.md`：陈述、状态（已证/部分/推翻）、文件清单、复现命令。
- 长证明拆 `theorem.md`（陈述+证明）/ `algorithm.md` / `verification.md`。
- 精确算术复核写 `verify.py`，**标明"验证不是证明"**。

### 5.3 `attempts/`（每方向每条路线一篇开发日志）
固定小节（缺一不可；`tools/hygiene/audit_layout.py` 会检查）：
```
# 路线名
## 目标
## 设想与理由
## 做法
## 进展
## 最终结论
## 放弃原因（若失败：具体到哪一步过不去）
## 残留价值
## 相关文件
```
编号约定：`00_` 放该方向的索引/总结，`01_`… 放具体路线。

### 5.4 总表
`ATTEMPTS.md`：只列 方向 | 文件 | 最后更新 | 状态 | 一句话结论。不放细节。

---

## 6. 工具与环境

- Python：`python <path>`（Windows 侧，无第三方依赖；精确算术用 `fractions.Fraction`）。
- **Lean 4 + Mathlib 在 WSL**：WSL 内 `~/WorkSpace/lean4/MyProof`；Windows 备份在 `tools/lean/`（改完两边同步）。
  - 工具链 `leanprover/lean4:v4.35.0`，Mathlib 已预构建。
  - 单文件：`wsl -e bash -lc 'cd ~/WorkSpace/lean4/MyProof && export PATH="$HOME/.elan/bin:$PATH" && lake env lean MyProof/X.lean'`
  - 模块：`lake build MyProof.X`
- **Unicode 陷阱**：`⧸`/`⊔`/`⊆` 经 PowerShell 重定向或管道可能被替换；Lean 文件一律用 `write` 工具写，或先写到 `workspace/` 再 `cp` 进 WSL。
- **卫生检查**：`python tools/hygiene/audit_layout.py`（布局、attempts 小节、docs 严谨性、trash、断链；0 issue 才算干净）。

---

## 7. 纪律

1. **不删除、不覆盖**。要"删"的移进 `trash/` 并在 `trash/README.md` 登记；**整体替换任何文件前先跑** `python tools/hygiene/backup_before_edit.py <path>`（自动存到 `trash/*.bak`）。真删除必须先问人。
2. 秩判据写清"行堆叠"还是"列拼接"（踩过 4 次）。
3. 完整堆叠 $\ker[L;CA;C]\neq\ker L\cap\ker C$。
4. "开集非空" ≠ "处处成立"；薄解集用采样必错过。
5. 搜索必须显式检查 $\operatorname{row}(L_0)\subseteq\operatorname{row}(\mathcal L)$。
6. 历史工具 bug 的共同模式：**约束写漏、结论看起来对**——脚本先打印所有约束检查。
7. 反例优先：先花 10 分钟造反例，再造公式。
8. 别用"数据支持"当结论；最多写 `[精确验证 n/N]`。
9. 文档里的每条断言都要能点到一个文件；点不到的删掉（先移 `trash/`）。
10. 一个会话只推进**一个**命题；跨命题的发现先记 `workspace/`，随后归类。
11. **拿不准就问**：目录归类、是否算定理、是否与已有结论冲突——先问再做。

---

## 8. 会话协议

**开始**：读 `CLAUDE.md` → `README.md` → `STATUS.md` → `ATTEMPTS.md`；不要凭记忆开工。

**结束**（每次有结论的会话）：
1. 有证明的 → `proof/<claim>/` + `docs/02` 登记；
2. 有尝试的 → `workspace/<dir>/attempts/NN_xxx.md`（§5.3 格式）+ `ATTEMPTS.md` 一行；
3. 有反例/证书的 → `proof/refuted/certificates/` + `docs/02` 或 `proof/refuted/README.md`；
4. 更新 `STATUS.md`；
5. 跑 `python tools/hygiene/audit_layout.py`，0 issue 收工。

---

## 9. 常用命令

```bash
python tools/hygiene/audit_layout.py                 # 布局/一致性审计（0 issue 才算干净）
python tools/hygiene/backup_before_edit.py <path>     # 覆盖前备份到 trash/
python tools/ledger/c189_ledger.py                   # 账本：所有实例的公式判定
python tools/p_algorithm/c195_P_q.py                 # P 的值
python tools/p_algorithm/c197_P_witness.py --n 5      # P 的值 + 见证
python tools/layer_search/c192_reduced_search.py --n 6 --k 3   # 可达集
python proof/lower_bound/verify.py                   # A.1-A.3
python proof/pencil_equivalence/verify.py            # B.1
python proof/rho0_layer/verify.py                    # B.3
python proof/top_layer_observability/verify.py       # B.4
```
