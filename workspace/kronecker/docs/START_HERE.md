# Start here —— Kronecker / PINNED 线

本目录是 q1 的 **Kronecker 主线**：从原始行对铅笔的右块提取到 DEC / OPT / FIND 的确定性多项式位时间。
它面向两类读者：

* 读**结论**的人：想知道主定理陈述、证据等级、哪些已 Lean 化；
* 读**证明/代码**的人：想从命题定位到文档、Lean 声明或验证脚本。

> **状态（2026-12-04）**：定性证明链已闭合（DEC/OPT/FIND 的 $\operatorname{poly}(\mathcal L)$；
> FIND 见 [WITNESS §FIND ∈ FP](../PINNED_WITNESS.md)），内部复核通过；定量 $T\le Cn^{17}H_0^2$ 待补证；
> canonical 仓库（Minimal-Order）对应条目待合并复核。按项目口径，验收标准是
> **作者内部闭合审查**（外部独立审查是额外学术保障，不是定稿前提）。
> Lean 覆盖代数/组合核心（14 模块，`lake build MyProof` 9142 jobs exit 0），
> 不覆盖 §2 压缩、§3 丛论、§6 循环、§7 提升、位复杂度。

## 目录（当前，迁移就绪）

```
workspace/kronecker/
├── README.md                     ← 文件索引
├── docs/                         ← 本目录：项目管理层（仿 q1-functional-observer）
│   ├── START_HERE.md             ← 本文件
│   ├── CONVENTIONS.md            ← 验证分级、命名、状态口径
│   ├── architecture/             ← 研究地图 / 形式化范围 / 算法实现状态
│   └── paper_kron/               ← GUIDE / PROOF_MAP / CLAIMS / MODULE_MAP
├── PINNED_*.md                   ← 技术报告（主定理、判据、复杂度、审计）
├── lean/                         ← Lean 源码（lean/MyProof/Pinned*.lean，14 模块）+ build.sh
├── verification/                 ← 精确验证包（run_all.py、脚本、general_solver/）
├── check.py / check.sh            ← 验证 + 四道 hygiene 门（--lean 额外跑 Lean）
├── paper/                        ← 论文稿位置（待写）
├── archive/                      ← 2026-11-02 Workstream B 历史文档
├── attempts/  data/  proof/      ← 早期记录
```

## 阅读顺序

1. 本文件。
2. [RESEARCH_MAP](architecture/RESEARCH_MAP.md)：这条线在 q1 里解决什么、与 Paper I/II 的关系。
3. [FORMALIZATION_SCOPE](architecture/FORMALIZATION_SCOPE.md)：哪些是 Lean、哪些是纸面、哪些只是实验。
4. [ALGORITHM_IMPLEMENTATION_STATUS](architecture/ALGORITHM_IMPLEMENTATION_STATUS.md)：DEC/OPT/FIND 各由什么实现。
5. [paper/OUTLINE.zh.md](../paper/OUTLINE.zh.md)：**论文提纲（当前维护的中文论文级文档）**。
6. [PINNED_OVERVIEW](../PINNED_OVERVIEW.md)：主定理与 §2–§7 证明链的叙述版。
7. [PINNED_MAIN_THEOREM](../PINNED_MAIN_THEOREM.md)：主定理与逐节证明。
8. [paper_kron/PROOF_MAP](paper_kron/PROOF_MAP.md)：命题 ↔ 文档/Lean/脚本 的对照。
9. [paper_kron/CLAIMS](paper_kron/CLAIMS.md)：逐条结论与状态。
10. [CONVENTIONS](CONVENTIONS.md)：本仓库的验证与命名规则。
11. [PINNED_FINAL_AUDIT](../PINNED_FINAL_AUDIT.md)：终审清单与剩余缺口。

## 自己检查

```bash
# 精确验证（实例级；需要 sympy）
python workspace/kronecker/verification/verify_pinned_pipeline.py
python workspace/kronecker/verification/verify_pinned_invariants.py
python workspace/kronecker/verification/verify_pinned_direct_dec.py
python workspace/kronecker/verification/verify_pinned_original.py
python workspace/kronecker/verification/kronecker_paper_ii_example.py
python workspace/kronecker/verification/general_solver/q1_paper2_general.py --self-test

# Lean（WSL 内）
cd ~/WorkSpace/lean4/MyProof && lake build MyProof      # 当前 9142 jobs，exit 0
```

验证 ≠ 证明：脚本只覆盖具体实例/参数族，不能替代纸面或 Lean。
