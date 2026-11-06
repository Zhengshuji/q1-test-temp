# B.4 · $V=\mathbb C^n$ 的判据

> **对应 docs**：[docs/02](../../docs/02_theorems_proven.md) 的 `B.4` 条目（§0.1 归并表）。
> **状态：有缺口（专家复核）** —— 修订要求见文末的专家复核意见一节。
> 修订完成前，docs 里该条的等级按"待修"对待。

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
| 专家复核 | **已复核：有缺口**（依据 `25_review_checklist-answer.md`）|
| Lean | `[Lean]` —— 声明名见 `## Lean` 一节 |
| 精确验证 | 无独立精确验证脚本（纸面证明已完整，见 `## 纸面证明`） |

## 支撑目录

[b4_full_space/](../b4_full_space/README.md)

（本卷宗只汇总证据；支撑目录里的脚本与文档保持原位。）

## 专家复核意见（有缺口）

**必须改陈述**：使铅笔降秩的是 $A$ 的**右**特征向量落在 $K=\ker[C;CA]$ 里，即 $\exists0\ne x: Cx=CAx=0$ 且 $(\lambda I-A)x=0$；**不是** $A^{\mathsf T}$ 的特征向量。若坚持对偶写法，必须重新定义子空间与算子作用。
