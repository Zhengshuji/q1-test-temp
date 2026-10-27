# tools/ — 工具

> 按**工具类别**组织。每个脚本都是自包含的 Python（无第三方依赖，精确算术用 `fractions.Fraction`）。

## 类别

| 目录 | 工具 | 用途 |
|---|---|---|
| [exact_linalg/](exact_linalg/) | `audit_independent.py` | 有理数精确线代 + 原始 $(5a)/(5b)$ 判据（**被其他脚本 import**）|
| | `linalg_q.py`、`linalg_exact.py` | 带维数断言/残差校验的精确线代层 |
| | `c188_fp.py` | $\mathbb F_p$ 上的多项式（子式 gcd 等）|
| [verification/](verification/) | `c164_trusted_baseline.py` | **可信基线**：$(5a)/(5b)$ 的有理数精确判定 |
| | `c162_dimV_formula.py` | 旧主验证器（$\dim V+1$ 时代；仍可用于 cond5a/5b）|
| | `c166_layer_audit.py`、`c167_probe_tightness.py` | 层公式审计 |
| | `c183_minAB.py` | 暴力求 $P$（$\mathbb F_p$ 全子空间），用于对拍 |
| [ledger/](ledger/) | `c189_ledger.py` | **唯一账本**：所有已知实例 + 公式判定 |
| [layer_search/](layer_search/) | `c192_reduced_search.py` | $d$ 维商空间里穷举 $(U,H,\tau)$，求可达 $(\rho,c)$ |
| | `c194_layer2.py` | $\rho=2$ 层：不变性 vs 可控性的定量实验 |
| [p_algorithm/](p_algorithm/) | `c195_P_q.py` | $P$ 的 $\mathbb Q$ 精确算法（值）|
| | `c197_P_witness.py` | $P$ 的算法 + **见证构造** |
| | `c196_f3_counterexample.py` | $F_3$ 反例证书（含 JSON 写出）|
| | `c198_graphic_matroid.py` | 图拟阵可实现性实验 |
| [certificates/](certificates/) | `c190_invariant_family.py` | $S=\mathcal J$ 闭包族（$q_{\min}=n$）|
| | `c191_pbh.py` | 顶层判据（可观测性）验证 |
| [lean/](lean/) | `PRecursion*.lean` + `README.md` | **Lean 4 备份** |

## Lean 4 + Mathlib 环境（在 WSL）

| 项 | 值 |
|---|---|
| 工程 | WSL 内 `~/WorkSpace/lean4/MyProof`（Windows 侧可见 `\\wsl$`）|
| 工具链 | `leanprover/lean4:v4.35.0` |
| Mathlib | 已预构建（约 7.1 GB olean）|
| 单文件 | `wsl -e bash -lc 'cd ~/WorkSpace/lean4/MyProof && export PATH="$HOME/.elan/bin:$PATH" && lake env lean MyProof/X.lean'` |
| 模块 | `lake build MyProof.X` |

Windows 侧备份在 [lean/](lean/)，**改完两边同步**。

## 现状 vs 遗留（2026-10-27 审计）

审计按"被文档引用、且主线还在用"划分：

| 类别 | 脚本 | 说明 |
|---|---|---|
| **主线在用** | `exact_linalg/audit_independent.py`、(可选) `c188_fp.py`；`ledger/c189`；`p_algorithm/c195 c197 c196 c198`；`certificates/c190 c191`；`layer_search/c192 c194 c199`；`hygiene/*` | 被 `docs/`、`proof/`、`workspace/*/attempts/` 引用 |
| **遗留（旧 dimV+1 线）** | `verification/c162 c164 c166 c167 c183`；`exact_linalg/linalg_exact.py linalg_q.py` | 只被 `archive/` 或旧日志引用；保留可复跑，但**不是主线工具** |
| **单件** | `lean/gen_lift.py`（生成 Lean 源码）、`lean/*.lean`（WSL 工程的 Windows 备份）、`lean/probes/*`（旧探针） | Lean 备份必须与 WSL 同步 |

重复内容（审计记录，未删）：
- `ABridge.lean`（3390 B）×3、`Factor.lean`（5811 B）×3、`DimCount.lean`（2492 B）×2、`Pencil.lean`（1721 B）×2、`UpperBound.lean`（5497 B）×2 —— 分别在 `archive/old_scripts/lean/`、`proof/5a_archive/lean/`、`proof/5b_upper_bound/lean/MyProof/Theorems/`；
- `archive/attack_A2V0/TECHNICAL_QUESTIONS.md` 与 `archive/expert_correspondence/expert_qa_2026-10-24/QUESTIONS.md` 内容相同。
