# Lean 内核 4d：块判据的完整秩形式（已通过）

> 2026-11-08。块判据的**完整**秩形式（块映射层面）：
> $$\operatorname{rank}(\lambda I-A,\ -B)<\omega\iff\exists\,0\ne y:\ Ay=\lambda y,\ By=0.$$
> 配合内核 4c（分裂引理），即得铅笔形式 $\operatorname{rank}(\lambda U-G)<\omega$。
> 状态：**[Lean 内核-独立编译]**（未加入 `lake build MyProof` 聚合图）。

## 命题

设 $W,W'$ 有限维、$A:W\to W$、$B:W\to W'$、$\lambda\in\mathbb C$。则
$$\operatorname{rank}\big((\lambda I-A,\ -B)\big)<\dim W
\iff
\exists\,y\ne0:\ Ay=\lambda y,\ By=0.$$

## 文件

[BlockIff.lean](BlockIff.lean)：`block_kernel_mem`、`block_ker_eq`、`block_rank_eq`、
`block_criterion_iff`。

## 验证

* WSL：`lake env lean MyProof/BlockIffCheck.lean` — 无 error（只有 linter 警告）；
* `#print axioms block_ker_eq / block_rank_eq / block_criterion_iff` 均为
  `[propext, Classical.choice, Quot.sound]`，**无 sorryAx**。

## 证明要点

* 块映射的核 = $\ker(\lambda I-A)\cap\ker B$；
* 秩 $=\dim W-\dim(\ker(\lambda I-A)\cap\ker B)$（秩-零化度）；
* 秩 $<\dim W\iff$ 交的维数 $>0\iff\exists y\ne0$ 在交里；
* 交里的 $y$ 满足 $Ay=\lambda y$、$By=0$。

## 与铅笔形式的连接

内核 4c（`splitting_rank`）给出
$$\operatorname{rank}(\lambda U-G)=\operatorname{rank}(\lambda I-A_W,\ -B),$$
故 `block_criterion_iff` 直接给出
$$\operatorname{rank}(\lambda U-G)<\omega\iff\exists y\ne0:\ A_Wy=\lambda y,\ B_\perp y=0.$$

## 下一步

* $\operatorname{rank}[P;Q]=\delta-2+\operatorname{rank}[v,Av]$（优先级 5 收尾）；
* 优先级 6（多项式证书）。

## 相关文件

* [BlockKernel](BlockKernel.md)（内核 4：核+秩形式）
* [Splitting](Splitting.md)（内核 4c：分裂）
* [PencilRank](PencilRank.md)（内核 4b：因子化）

## 状态

* **[Lean 内核-独立编译]**；axioms 干净；未入 build graph。
* $\operatorname{rank}[P;Q]$：**[未做]**。
