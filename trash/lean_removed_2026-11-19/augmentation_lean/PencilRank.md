# Lean 内核 4b：铅笔秩的因子化引理（已通过）

> 2026-11-08。块判据的铅笔秩对接的第一步：$H=UV$（$V$ 满射）时
> $\operatorname{rank}\big((\lambda U-G)V\big)=\operatorname{rank}(\lambda U-G)$。
> 状态：**[Lean 内核-独立编译]**（未加入 `lake build MyProof` 聚合图）。

## 命题

设 $f:W\to Q$、$g:U\to W$ 线性，$g$ 满射。则
$$\operatorname{rank}(f\circ g)=\operatorname{rank}f.$$

## 用途

$H=UV$、$H_A=GV$（$V:\mathbb C^k\to W$ 满射），则
$$\lambda H-H_A=(\lambda U-G)V,\qquad
\operatorname{rank}(\lambda H-H_A)=\operatorname{rank}(\lambda U-G).$$
所以"坏 $\iff\exists\lambda,\operatorname{rank}(\lambda H-H_A)<\omega$"可化成
"$\exists\lambda,\operatorname{rank}(\lambda U-G)<\omega$"，再与块判据（内核 4）对接。

## 文件

[PencilRank.lean](PencilRank.lean)。

## 验证

* WSL：`lake env lean MyProof/PencilRankCheck.lean` — 无 error（只有 unused section variable 的 linter 警告）；
* `#print axioms rank_comp_of_surjective` = `[propext, Classical.choice, Quot.sound]`，**无 sorryAx**。

## 还差的一步

$\operatorname{rank}(\lambda U-G)=\operatorname{rank}(\lambda I-A_W,\ -B_\perp)$ 需要
$U$ 单射与分裂 $\mathbb C^q=W\oplus W'$。这是块判据对接的剩余一步，下一轮做。

## 下一步

* 分裂 $\mathbb C^q=W\oplus W'$ 与 $\operatorname{rank}$ 等式；
* 然后 $\operatorname{rank}[P;Q]$ 的核等价（优先级 5 收尾）；
* 最后优先级 6（多项式证书）。

## 相关文件

* [BlockKernel](BlockKernel.md)（块判据）
* [attempts/121](../attempts/121_hyperplane_vector_bundle.md)（铅笔秩，纸面）
* [attempts/113](../attempts/113_projective_theorem_corrected.md)（块分解）

## 状态

* **[Lean 内核-独立编译]**；axioms 干净；未入 build graph。
* 分裂/\(\operatorname{rank}(\lambda U-G)\) 对接：**[未做]**。
