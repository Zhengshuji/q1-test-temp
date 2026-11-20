# 论文重排与仓库建设计划

> 2026-11-10。目标：把现在的 13 页 `.tex` 重排成"评审可直接读"的版本，并把 Lean/验证代码
> 收成一个**可公开、可复现、可引用**的仓库；论文只保留一段 Reproducibility 与仓库链接。
> 约束：匿名、IEEEtran journal 两栏、约 11 页、`.tex` 为唯一事实来源（CLAUDE.md §5.6）。

---

## Phase 0 — 前置（≈30 分钟）

| 事项 | 现状 | 要做 |
|---|---|---|
| GitHub CLI | `winget list` 显示 **GitHub.cli 2.103.3 已安装**，但 `gh` 不在本会话 PATH，标准安装目录里也没找到 `gh.exe` | 先 `refreshenv`（或重开终端）；若仍不行，`winget install --id GitHub.cli --force` 重装到默认位置；确认 `gh auth status` 已登录 |
| git remote | 项目仓库**无远端**（本地历史 1600+ 提交） | 新建**独立的产物仓库**，不复用本项目仓库（见 Phase 1 的"不要发布什么"） |
| 许可证 | 无 | 代码 MIT；论文 CC BY 4.0（或与期刊政策一致，投稿前再定） |

**不要发布的东西**（重要）：整个研究仓库含 `archive/`、`literature/pdf/`（版权）、`trash/`、
会话日志与未整理的 attempt。公开仓库只含 Phase 1 列出的四块内容。

---

## Phase 1 — 仓库：以 Lean 工程为核心（≈2 小时）

### 1.1 目录树

```
q1-functional-observer/            # 建议名；也可 functional-observer-fpt
├── README.md                      # 这是什么、如何构建、如何复现表里的数字
├── LICENSE                        # MIT（代码）/ CC-BY-4.0（paper/）
├── CITATION.cff                   # 便于引用（可选）
├── lean-toolchain                 # leanprover/lean4:v4.35.0（沿用）
├── lakefile.toml                  # ← 必须改：mathlib 走 rev，不用本地路径
├── lake-manifest.json             # ← 重新生成
├── Q1Paper.lean                   # 聚合导入（沿用）
├── Q1Paper/                       # 13 个 .lean（沿用 paper/lean/Q1Paper 的镜像）
│   ├── Basic.lean  Compression.lean  FreeRows.lean  RankConsistency.lean
│   ├── SpectralCertificate.lean  FixedOrder.lean  FPT.lean  Audit.lean  Legacy.lean
│   └── Legacy/{Prelude,B24Phi,KappaObs}.lean
├── scripts/
│   ├── check.sh                   # lake build + Audit.lean + #print axioms
│   └── check_python.sh            # 跑 verification/ 下全部脚本
├── verification/                  # 论文引用的精确检验（c312–c319 + 依赖）
│   ├── README.md                  # 每个脚本对应论文哪一句
│   ├── c312_fixed_q_factor.py  c313_gram_indexing.py  c314_G_form.py
│   ├── c315_r0_left_inverse.py  c316_gram_certificate_random.py
│   ├── c317_cauchy_binet_random.py  c318_r0_linear_system.py
│   ├── c319_encoding_and_rowspace.py
│   └── spectral_gcd.py            # c31x 的公共依赖
├── paper/
│   ├── q1_parametric_algorithms.tex
│   └── q1_parametric_algorithms.pdf
└── .github/workflows/             # 可选，见 1.4
```

### 1.2 必须修的三处

1. **`lakefile.toml`**：现在是 `path = "../MyProof/.lake/packages/mathlib"`（本机绝对结构），
   公开后必然构建失败。改为标准依赖并固定版本：

   ```toml
   [[require]]
   name = "mathlib"
   scope = "leanprover-community"
   rev = "<与 lean-toolchain 匹配的 commit>"
   ```

   然后 `lake update` 重新生成 `lake-manifest.json`（把 manifest 一起提交，保证可复现）。
   注意：`lean-toolchain` 是 v4.35.0，`rev` 必须与之匹配；**在 WSL 的真实树上改**，再同步回仓库
   （CLAUDE.md §6：WSL 是 Lean 的源头，`tools/lean/MyProof` 只是部分备份）。
2. **`verification/` 的导入路径**：现在 `c31x` 用 `sys.path.insert(0, "tools/verification")`，
   仓库里要改成相对脚本目录（`Path(__file__).parent`），否则必须在仓库根跑。
3. **`.gitignore`**：`.lake/`、`*.aux`、`*.log`、`*.out`、`*.synctex.gz`、`__pycache__/`。

### 1.3 README 的最小内容

- 一段话：这个仓库是什么（论文的 Lean 内核 + 精确检验 + 论文源文件）；
- **构建**：`lake exe cache get && lake build`；`bash scripts/check.sh`；
- **复现表**：脚本 → 论文中的哪条命题/哪个数字（与论文 §Reproducibility 的表一一对应）；
- **诚实声明**：Lean 覆盖哪些（压缩判据、自由行维数、秩一致性、两多项式 Bézout、左逆⟹单射），
  哪些是纸面（系数位长、编码、$r=0$ 线性系统的位复杂度）。

### 1.4 CI（可选，建议加）

- job 1：`leanprover/lean-action` 构建 `Q1Paper` 并跑 `Audit.lean`（axiom audit）；
- job 2：`xu-cheng/latex-action` 编译 `paper/*.tex`，产物上传为 artifact（不给 badge 也行）。
- 加 CI 的收益：审稿人点开就能看到"构建是绿的"，比一句"我们验证过"有力得多。

### 1.5 匿名与发布

- **审稿期**：仓库设为 private，另做匿名镜像（anonymous.4open.science 上传 zip，或 GitHub
  private + 匿名链接服务）。论文里写 "anonymized artifact available at …"，不写 GitHub 用户名。
- **接收后**：公开仓库 + tag（`v1.0-paper`）+ Zenodo DOI，论文改写成正式链接。

---

## Phase 2 — 论文结构重排（≈1 天，一次做完）

### 2.1 目标结构（9 节 + 1 附录）

| 节 | 标题 | 来源 | 体量（词/页） |
|---|---|---|---|
| I | Introduction | 旧 §1 | 550 / 0.6 |
| II | **Literature Review** | 新增（Phase 3） | 700 / 1.0 |
| III | The problem and the compression | 旧 §2 + §3 + A.1 并入 | 1300 / 1.5 |
| IV | The effective free-row dimension | 旧 §4（Lemma 2） | 800 / 0.9 |
| V | A finite certificate for the spectral condition | 旧 §5.4 + §6 + A.3/A.4 并入 | 1900 / 2.1 |
| VI | The fixed-order algorithm | 旧 §7 + §7.1 | 1300 / 1.5 |
| VII | The fixed-parameter algorithm | 旧 §8 + §8.1 + A.5 并入 | 1700 / 1.9 |
| VIII | Membership in $\exists\mathbb R$ | 旧 §9 | 600 / 0.7 |
| IX | Discussion | 旧 §10 + Reproducibility 段 | 700 / 0.8 |
| App. A | The existential-real encoding | 旧附录 B | 500 / 0.6 |

合计 ≈ 10k 词 / 11 页。**删除**旧附录 A（证明并入正文）与旧附录 C（内容进仓库）。

### 2.2 具体动作

1. **引理改数字编号**：`Lemma A/B/C/D1/D2/8.1`、`Proposition 3c` → `Lemma 1–6`、`Theorem 1–3`、
   `Proposition 1`；正文用 `\ref`，删掉所有"按旧编号"的引用。这是去掉"琐碎感"的关键一步。
2. **小节瘦身**：20 个编号小节 → 约 5 个；其余用 `\paragraph{...}`（段首斜体小标题，不编号）。
3. **证明并入正文**：定理后紧跟 `\begin{proof}`，删掉正文里的"梗概 + 见附录"两套写法。
4. **公式分类**（规则写进 CLAUDE.md §5.6）：
   - 行间仅当：被按编号引用 / 含矩阵或多行 / 是命名对象的首次定义；
   - 其余嵌入。目标 89 → ≈30 个行间，其中 12–15 个编号；
   - `(5a)(5b)(R0)(B.1)(B.2)` 用手写 `\tag` 的，改成正常编号 + `\label`，引用用 `\eqref`。
5. **算法框**：`algorithm` + `algpseudocode` 两个（固定 $q$ 的图卡枚举；FPT 的自由行参数化）。
6. **记号冲突**：秩因子 $B\to R$（或 $X R$，与 $H=XR$ 一致）、证书系数矩阵 $\to Z$；
   这是评审 87 的强烈建议，且和上面的改动同一批文本，一次改完。
7. **附录 C 位置**：§IX 末加一段 Reproducibility（5 句）+ 一张 6 行证据表 + 仓库链接。

---

## Phase 3 — Literature Review 的写作（≈半天）

三段，每段"他们建立了什么 → 由此可得什么 → **由此得不到什么**"：

- **A. Characterization of functional observers**：Fernando 2010、Darouach–Fernando 2025、
  Fernando 2026a/b。**必须写明**：两篇 2026 预印本给出可行阶谱与逐阶条件，但
  **不含任何复杂度结论**（条件是对图卡/参数的存在性陈述，没有判定过程、没有时间/位复杂度界）。
- **B. Complexity of adjacent design problems**：最小传感器集使功能可观测/结构功能可观测
  **NP-hard**（Zhang–Fernando–Darouach, TAC 2025；Dey et al., Automatica 2021）；
  静态输出反馈谱判定 **NP-hard**（Löfberg 2026）、其实数形式 **$\exists\mathbb R$-complete**
  （Liu 2026）；仿射秩最小化 $\exists\mathbb R$-hard（Majumdar 2026）。
  **必须写明不可搬运**：传感器选择量化 $C$ 的行子集，而这里 $C$ 固定、量化 $L$ 的行；
  谓词不同（Hurwitz vs $\forall\lambda$ 常秩）。
- **C. Polynomial-matrix and real-algebraic tools**：矩形铅笔左逆次数界（Fabiano–Struppa 1990）、
  铅笔补全（Dodig 2008）、Bézout/伴随、有理消元与 Hadamard、Renegar（复杂度用 Basu–Pollack–Roy）。
- **Table I**：三行对照（提供/未提供/本文取用），从 Introduction 迁来，替换原"分工表"。

---

## Phase 4 — 验收（每个 Phase 后都跑）

| 检查 | 通过标准 |
|---|---|
| 编译 | `pdflatex` 两遍：0 error、0 overfull hbox、0 undefined reference |
| 页数 | ≤ 11 页（目标）；> 12 页则先砍重复表述，不动证明 |
| 引用 | 全文搜 `\S`（应为 0）、`Lemma [A-Z]`（应为 0）、`Appendix C`（应为 0） |
| 数字一致性 | 每个常量（$2\omega-2$、$(2\omega-1)q\omega$、$2\omega^3$、$O(q^2)$）在摘要/正文/表中一致 |
| 目视 | 逐页看：表格 caption 在上、公式不越栏、定理环境完整、参考文献格式统一 |
| 仓库 | `lake build` 绿、`scripts/check.sh` 绿、`verification/` 全跑通 |

---

## Phase 5 — 提交与同步

1. 论文：一次 `命题` 提交（结构重排 + 综述 + 公式分类 + 算法框 + 记号），提交信息列出四类改动；
2. `paper/README.md`、`CLAUDE.md §5.6` 补"公式行间/嵌入规则"与"引理数字编号"；
3. `STATUS.md` 与 `ATTEMPTS.md` 加一行；
4. 仓库：`git init` → `gh repo create`（private）→ push → tag `v1.0-paper` → 匿名镜像；
5. 若加 CI，确认两个 job 绿后再把链接写进论文。

---

## 风险与回退

| 风险 | 概率 | 处理 |
|---|---|---|
| 重排时漏搬证明段 | 中 | 每次只搬一节，编译 + 目视；用 `git diff --stat` 核对行数变化符合预期 |
| 引理重编号后引用错位 | 中 | 全部改 `\ref`；编译日志 0 undefined；再全局搜旧标号 |
| 删附录 C 后"验证"无据 | 低 | 先落仓库 + 表，再删附录（顺序不能反） |
| mathlib 版本对不上 | 中 | 在 WSL 真实树里 `lake update`，把 manifest 一起提交；CI 里`lake exe cache get` |
| 页数超 11 | 中 | 先压缩 Discussion 与 Literature Review；证明不动 |
| `gh` 仍不可用 | 低 | 仓库先用本地 `git` + 远程 URL；`gh` 只用于建仓与设置 |

---

## 需要你拍板/操作的

1. **仓库名与许可证**（建议 `q1-functional-observer`，代码 MIT、论文 CC BY 4.0）；
2. **`gh auth login`**（我无法代你登录）；
3. 是否加 **CI**（我建议加：一条构建 + 一条编译）；
4. 重排期间是否**保持匿名作者块**（默认是）。

## 顺序建议

Phase 0 → 1（仓库先立起来，因为论文要引用它）→ 2 → 3 → 4 → 5。
Phase 2 与 3 可以并行：结构先搭好，综述文本随后填进去。

---

## 状态记录

### 2026-11-10 — Phase 0/1 已启动

- `gh` 位置：`D:\Program Files\GitHub CLI\gh.exe`（在机器 PATH 里，本会话需用全路径调用）；已登录 `Zhengshuji`（SSH）。
- 仓库已建（**private**）：<https://github.com/Zhengshuji/q1-functional-observer>
  - 内容：13 个 Lean 源文件 + `lakefile.toml`（mathlib 改为 `scope`+`rev`）+ `lake-manifest.json`
    （mathlib 固定到 tag `v4.35.0` 的 commit `56a00585…`）+ `verification/` 10 个脚本
    （已改成自包含、可独立跑通）+ `paper/`（.tex + PDF）+ README/LICENSE(MIT)/.gitignore + CI。
  - `verification/` 的 c319 第 4 项（外部例子的负对照）因依赖研究仓库的数据，在仓库版中跳过并在 README 注明。
- CI：`paper` job 通过（2 分钟）；`lean` job 首轮因缺 `lake-manifest.json` 失败，已补 manifest 并推送，
  第二轮在跑。若仍失败，需在 WSL 里 `lake update` 生成官方 manifest 再提交。
- 待办：匿名镜像（审稿期）、Zenodo DOI（接收后）、确认 Lean job 绿。

