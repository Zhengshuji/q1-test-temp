# paper/ —— 论文稿位置（待写）

当前状态：**只有中文提纲** [OUTLINE.zh.md](OUTLINE.zh.md)，`.tex` 尚未开始。

约定：

* 中文提纲是当前唯一维护的论文级文档；英文 `.tex` 定稿后成为唯一事实源，
  中文稿按同节序、同定理/公式编号维护，英文改动须同步或标 `[stale]`；
* 唯一事实源是 `.tex`（`.pdf` 为派生物），文件名暂定 `paper_VI_*.tex`（编号待与 Paper I/II/V 协调）；
* 中文汇报稿放 `zh/`，须与英文同节序、同编号（见 `docs/CONVENTIONS.md`）；
  当前 [OUTLINE.zh.md](OUTLINE.zh.md) 是**工作提纲**，定稿后的中文报告放 `zh/`；
* 论文定稿前，技术报告在上级目录的 `PINNED_*.md`；`docs/paper_kron/` 存 GUIDE/PROOF_MAP/CLAIMS/MODULE_MAP；
* 迁移到 `q1-functional-observer` 时，本目录整体对应其 `paper/`。

## 提纲

见 [OUTLINE.zh.md](OUTLINE.zh.md)：题目候选、§1–§10 结构、每节结论与证明位置、证据等级、
未闭合项、写作计划。

## 建议的论文骨架（待确认）

1. 引言：q1 与行对模型；Paper I/II 已解决什么；本条线补什么（DEC/OPT/FIND 的多项式位时间）。
2. 压缩与右块（§2）。
3. 子丛对应（§3）。
4. 固定型判据（§4：Hall、紧集、两条充分性）。
5. DP（§5：前缀条件、$D_{\det}$、最大末项压缩）。
6. 算法与复杂度（§6：拟阵交、gcd 分支、模 Schur、限缩；DEC/OPT/FIND）。
7. 阶数（§7：三种约定、区间、空档）。
8. 验证：Lean 覆盖范围、精确验证实例、位复杂度账本。
9. 局限与开放问题（§2/§3/位复杂度的形式化、指数口径）。
