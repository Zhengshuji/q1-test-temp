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

## 专家复核意见（有缺口（已定位并给出正确形式））

## 约定与核验（2026-11-06）

**两种写法必须区分**（专家指出的正是这一点）：

* **(P) 行约定（本项目、正确）**：铅笔行空间 $=\{(x)(\lambda I-A)\}+\mathcal J$，故
  $[\lambda\mathcal L-\mathcal LA;CA;C]$ 列满秩 $\iff\ker(\lambda I-A)\cap J^{\perp}=\{0\}$，
  即 **$A$ 的右特征向量不在 $K=\ker[C;CA]$ 里**。
* **(D) 对偶写法**：$\ker(\lambda I-A)^{\mathsf T}\cap J^{\perp}=\{0\}$（$A^{\mathsf T}$ 的左特征向量）。
  这是**另一条**陈述；它与铅笔的秩降**不等价**。

**精确核验**（`tools/verification/b4_convention_test.py`，$n=3$、随机整数实例 3962 个）：

| 判据 | 与"铅笔降秩"一致 | 反例 |
|---|---|---|
| (P) 右特征向量 | **3962 / 3962** | 0 |
| (D) 对偶写法 | 3845 / 3962 | **117** |

（降秩样本 70 个；(D) 在另外 117 个样本上给出与降秩相反的结论。）

**对现有 Lean 的处置**：`B4FullSpace.b4_iff_no_eigenvector` 编码的是 **(D)**（它证的是
$\dim(M\top+J)=n\iff\ker M^{\mathsf T}\cap J^{\perp}=0$，数学上正确但对应的不是本命题）。
因此该条**不再算作 B.4 的内核**；按 (P) 重述的 Lean 内核列为待办。

