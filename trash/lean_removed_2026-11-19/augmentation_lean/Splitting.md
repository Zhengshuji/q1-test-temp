# Lean 内核 4c：分裂引理（已通过）

> 2026-11-08。块判据铅笔秩对接的第二步：$U:W\hookrightarrow Q$ 单射、分裂 $Q\simeq W\oplus W'$ 后，
> $\operatorname{rank}(\lambda U-G)=\operatorname{rank}(\lambda I-A_W,\ -B_\perp)$。
> 状态：**[Lean 内核-独立编译]**（未加入 `lake build MyProof` 聚合图）。

## 命题

设 $U,G:W\to Q$，$e:Q\simeq W\times W'$，满足
$$e(Uw)=(w,0),\qquad e(Gw)=(A_Ww,\ B w).$$
则对任意 $\lambda$，
$$\operatorname{rank}(\lambda U-G)=\operatorname{rank}\big((\lambda I-A_W,\ -B)\big).$$

## 用途

配合内核 4（块判据的秩形式），得到
$$\operatorname{rank}(\lambda U-G)=\omega-\dim\big(\ker(\lambda I-A_W)\cap\ker B\big),$$
故 $\operatorname{rank}(\lambda U-G)<\omega\iff\exists y\ne0:\ A_Wy=\lambda y,\ By=0$。

## 文件

[Splitting.lean](Splitting.lean)：`splitting_rank`。

## 验证

* WSL：`lake env lean MyProof/SplittingCheck.lean` — 无 error（只有 unused section variable 的 linter 警告）；
* `#print axioms splitting_rank` = `[propext, Classical.choice, Quot.sound]`，**无 sorryAx**。

## 证明要点

* 由 $e$ 线性，$e((\lambda U-G)w)=\lambda e(Uw)-e(Gw)=(\lambda w-A_Ww,\ -Bw)$；
* 故 $e\circ(\lambda U-G)=(\lambda I-A_W,\ -B)$（`LinearMap.ext`）；
* $e$ 是线性等价，保持秩：$\operatorname{rank}(e\circ f)=\operatorname{rank}f$（`LinearEquiv.finrank_map_eq`）。

## 还差的一步

把 `splitting_rank` 与 `block_rank_eq`、`block_criterion_rank_lt` 组合成**完整块判据**：
$$\operatorname{rank}(\lambda U-G)<\omega\iff\exists y\ne0:\ A_Wy=\lambda y,\ By=0.$$
下一轮做（在一个文件里重复块判据的两个引理即可）。

## 下一步

* 完整块判据（组合 4c + 4）；
* 然后 $\operatorname{rank}[P;Q]$（优先级 5 收尾）；
* 最后优先级 6（多项式证书）。

## 相关文件

* [BlockKernel](BlockKernel.md)（内核 4：块判据核+秩）
* [PencilRank](PencilRank.md)（内核 4b：因子化）
* [attempts/121](../attempts/121_hyperplane_vector_bundle.md)（铅笔秩，纸面）

## 状态

* **[Lean 内核-独立编译]**；axioms 干净；未入 build graph。
* 完整块判据组合：**[未做]**。
