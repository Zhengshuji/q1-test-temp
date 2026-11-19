# 389 Lean 现状盘点：本文（超平面层）、两篇姊妹稿、与 WSL 的 Q1Paper

> 触发：用户问"论文相关内容有没有 Lean 验证"，并指出 WSL 里 `Q1proof` 可能是与本项目/两篇论文配套、
> 更干净且上传 GitHub 的库。本文件把三处 Lean 的实际状态、约定、与本文的缺口盘清。

## 一、结论先说

| 库 | 位置 | 内容 | 与本文（超平面层）的关系 |
|---|---|---|---|
| 论文本体 | `paper/hyperplane/` | **无 Lean** | 论文的定理都是纸面证明 |
| 仓库内备份 | `tools/lean/MyProof/`（66 文件） | c=1 线做过的 **5 条**声明（PropC 3 + Quad 2） | **只有第 344 卷宗那条支线的内核** |
| **干净库（WSL）** | `~/WorkSpace/lean4/Q1Paper`（28 模块） | 按**论文引理编号**组织：Lemma A/B/C/D/F、G2–G5、阶界 | **不含本文的超平面层结果** |
| 老工程（WSL） | `~/WorkSpace/lean4/MyProof`（107 文件） | 历史混合库；Q1Paper 的 Mathlib 靠它 | 同上 |
| 空壳 | `~/qproof/QProof` | 只有 `Foundations.lean` | 早期未成形的尝试 |

**所以：`Q1Paper` 确实是"干净版"，但它对应的是两篇**姊妹稿（Paper I 决策、Paper II 最小阶），**不是本文**。本文的三条核心结果目前**没有 Lean**。

## 二、`Q1Paper` 是什么（已实测）

- **构建通过**：`bash scripts/check.sh` → `lake build Q1Paper` + `lake env lean Q1Paper/Audit.lean`，**exit=0**；
- **公理门**：`Audit.lean` 对每条主定理做 `#print axioms`，输出只有
  `propext`、`Classical.choice`、`Quot.sound`——**无 `sorryAx`**；
- 28 个模块的命名直接对应论文引理：
  `Compression`=Lemma A、`FreeRows`=Lemma B、`FixedOrder`/`RankConsistency`=Lemma C、
  `SpectralCertificate`=Lemma D、`FPT`=Lemma F、`G2Assembly`/`G3Adjugate`/`G3LeftInverse`/`G3Coeff`=G3 组、
  `G4RankIdentity`、`G5GramRank`、`DegreeBounds`、`HyperplaneAvoid`、`BezoutDeg`（度有界的 Bézout），
  `BoundLower`/`TightDim`=Paper II 的阶界 $\omega+1\le\dim W\le 2\omega$。
- 配置：`lakefile.toml`（`lean_lib Q1Paper`，Mathlib 走 `../MyProof/.lake/packages/mathlib`）、
  `lean-toolchain`=`leanprover/lean4:v4.35.0`。
- **约定**：① 一模块 = 一条论文引理，模块名用引理的字母标号；② 全部 `namespace Q1Paper`
  （Paper II 的阶界那部分用 `Q1Subspace`/`KappaObs` 等命名空间）；③ `Audit.lean` 汇总 + 公理审计；
  ④ `scripts/check.sh` 一条命令跑完"构建 + 审计"。
- **没有**：`.git`（本地无 git 元数据，因此**无法确认远端**）、README、CLAIMS 对照表。
  用户说的"上传到 GitHub"在本地没有痕迹；若要恢复，需要从远端 clone 或重新 `git init`。

## 三、本文（超平面层）目前的 Lean 覆盖

`tools/lean/MyProof/` 里、且已在 `STATEMENT_MAP.md` 登记的、与 c=1 线相关的只有 5 条（来自 attempts/344）：

| 声明 | 内容 | 对应论文里的哪一条 |
|---|---|---|
| `propC_rank_identity` | $\operatorname{finrank}(\operatorname{range}g)=\operatorname{finrank}(\operatorname{range}(f\circ g))+\operatorname{finrank}(\operatorname{range}g\sqcap\ker f)$ | 秩恒等式（工具，非本文定理） |
| `propC_consequence` | $\operatorname{range}g\sqcap\ker f\ne\bot$ ⟹ 秩至少降 1 | 零频障碍的抽象核（工具） |
| `rank_drop_of_mem_common` | $v\ne0\in\operatorname{range}g\cap\ker f$ ⟹ 秩降 | 同上（工具） |
| `exists_sq_eq_of_isAlgClosed` | 代数闭域上完全平方 | Theorem B 取根一步（工具） |
| `quadratic_has_root` | 代数闭域上非平凡二次必有根 | 同上（工具） |

**本文的四条核心结果没有一条有 Lean**：

| 论文结果 | 可否形式化 | 难度 | 需要什么 |
|---|---|---|---|
| 方向定理（$Mv=\mu v$ ⟺ 两泛函比例） | **可**，纯线性代数 | 低 | 正交投影、商空间、两个泛函的比例性（Mathlib 已有 `LinearMap` 与 `Submodule` 的框架） |
| 引理 4（$V_0\subseteq U_v^\perp$ 自动、$\delta$ 与 $v$ 无关） | **可** | 低 | 维数公式 |
| 引理 6（常秩 + 纤维 = Grassmann） | 部分可 | 中 | "相对 Grassmann 丛"在 Mathlib 里没有现成对象，需以"纤维的维数 + 非空条件"代替 |
| 满秩引理（$\rank H\equiv\omega$ ⟹ 每点某子式次数恰 $\omega$） | 部分可 | 中高 | 多项式次数与"首项系数"的矩阵层陈述；Mathlib 的 `MvPolynomial`/`Polynomial` 可支撑但工作量大 |
| 定理 7（参数化） | **不适合**直接形式化 | 高 | 需要 Grothendieck 式的相对丛概念，不值得 |
| 定理 24（位复杂度） | 不适合 | 极高 | 位复杂度模型不在 Mathlib 覆盖范围 |

**建议的 Lean 路线**（务实）：只做两条——**方向定理**与**引理 4**（都是纯线性代数，各 1 个模块），
以及把"满秩引理"的**代数内核**形式化成"若 $h$ 是 $q\times k$ 矩阵且 $\operatorname{rank}h=\omega$，
则存在 $\omega$ 阶子式非零"（这条其实 Mathlib 已有等价形式可复用）。参数化定理与复杂度定理只写纸面。

## 四、与 `Q1Paper` 的对接建议

若要把本文的 Lean 并入干净库，遵守它的约定即可：

1. 新模块 `HyperplaneDirection.lean`（方向定理）、`HyperplanePrescribed.lean`（引理 4）、
   `HyperplaneFullRank.lean`（满秩引理的代数内核）；
2. 全部 `namespace Q1Paper`；
3. 把三条声明加进 `Audit.lean` 的 `#print axioms` 列表；
4. `bash scripts/check.sh` 必须 exit=0；
5. 同步在 `tools/lean/STATEMENT_MAP.md` 登记（出处写"本文 Theorem 3 / Lemma 4"）。

## 五、状态

- 本文 Lean：**无核心结果**（只有 5 条工具引理）。
- `Q1Paper`：**干净、可构建、公理干净**，覆盖两篇姊妹稿；**无本文内容**。
- 用户所说"上传 GitHub"：**本地未发现 git 元数据**，需确认远端地址或重新初始化。
