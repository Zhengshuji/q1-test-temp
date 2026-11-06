# B.4 · $V=\mathbb C^n$ 的判据

> **对应 docs**：[docs/02](../../docs/02_theorems_proven.md) 的 `B.4` 条目（§0.1 归并表）。

## 命题

**B.4（$V=\mathbb C^n$ 可行性）** $\mathcal V=\mathbb C^n$ 满足 $(5b)$ $\iff$ $A^{\mathsf T}$ 没有落在 $K=\ker[C;CA]$ 里的特征向量。 **等级**：[已证] $+$ **[Lean]**（`B4FullSpace.b4_iff_no_eigenvector` = 本条陈述；`B4FullSpace.b4_finrank_iff` = 对偶维数判据 $\dim(ME+J)=n\iff\ker M^{\mathsf T}\cap J^{\perp}=0$）。归档：[proof/b4_full_space/](../b4_full_space/README.md)。

## 纸面证明

*证明*：$V=\mathbb C^n$ 时 $[\lambda I-A;CA;C]$ 行满秩 $\forall\lambda$；其核为 $\{v:\ v(\lambda I-A)=0,\ vC=vCA=0\}$，非空即得左特征向量在 $K$ 里。
位置：[proof/top_layer_observability/](../top_layer_observability/README.md)。

## Lean

* 无独立 Lean 内核（该条为纸面证明）。

## 精确验证

* 该条暂无独立精确验证脚本（纸面证明 + 支撑目录）。

## 状态与历史

**等级**：[已证]。
* 2026-11-06：按 docs/proof 分工契约，从 docs/02 迁入本卷宗（证明逐字保留）。





## 验证状态

| 维度 | 状态 |
|---|---|
| 纸面证明 | 完整（`## 纸面证明` 一节，可直接用于写论文）|
| 专家复核 | **未复核**（仅内部自检；待专家审阅） |
| Lean | `[Lean]` —— 声明名见 `## Lean` 一节 |
| 精确验证 | 无独立精确验证脚本（纸面证明已完整，见 `## 纸面证明`） |

## 支撑目录

[b4_full_space/](../b4_full_space/README.md)

（本卷宗只汇总证据；支撑目录里的脚本与文档保持原位。）
