# Lean 内核 5b：$\operatorname{rank}Q$ 公式（已通过）

> 2026-11-08。Step 6 优先级 5 的第二块：$\operatorname{rank}Q=\delta-1$（$v\in D_A$）或 $\delta$（$v\notin D_A$）。
> 状态：**[Lean 内核-独立编译]**（未加入 `lake build MyProof` 聚合图）。

## 命题

设 $Z:U\to W$ 单射、$v\in W$、$v\ne0$，$q:W\to W/\operatorname{span}\{v\}$ 为商映射，$Q=q\circ Z$。则

* `rank_mkQ_comp_of_mem`：若 $v\in\operatorname{range}Z$，则
  $$\operatorname{rank}Q=\dim U-1;$$
* `rank_mkQ_comp_of_not_mem`：若 $v\notin\operatorname{range}Z$，则
  $$\operatorname{rank}Q=\dim U.$$

在双曲情形 $U=\mathbb C^\delta$，$Z=Z_2$、$v=N\sigma^\top$，且 $v\in\operatorname{range}Z_2\iff v\in D_A$，
即得 $\operatorname{rank}Q=\delta-1$ 或 $\delta$。

## 文件

[RankQFormula.lean](RankQFormula.lean)：`finrank_comap_eq`、`rank_mkQ_comp_of_mem`、
`rank_mkQ_comp_of_not_mem`。

## 验证

* WSL：`lake env lean MyProof/RankQFormulaCheck.lean` — 无 error（只有 unused section variable 的 linter 警告）；
* `#print axioms` 三个声明均为 `[propext, Classical.choice, Quot.sound]`，**无 sorryAx**。

## 证明要点

* $\ker(q\circ Z)=\operatorname{comap}Z(\operatorname{span}v)$（`ker_comp` + `ker_mkQ`）；
* $Z$ 单射 ⇒ $\dim(\operatorname{comap}Z S)=\dim(S\cap\operatorname{range}Z)$（本文件的 `finrank_comap_eq`）；
* $\dim(\operatorname{span}v\cap\operatorname{range}Z)=1$ 或 $0$；
* 秩-零化度给出 $\operatorname{rank}Q=\dim U-1$ 或 $\dim U$。

## 还差的一步

$\operatorname{rank}[P;Q]=\delta-2+\operatorname{rank}[v,Av]$ 的核等价
$\ker[P;Q]\cong\ker[v,Av]$ 未做；完成它后优先级 5 完成。

## 下一步

* 核等价 $\ker[P;Q]\cong\ker[v,Av]$（用 $NZ_1+ANZ_2=0$、$Z_2$ 单射、$\ker T=\operatorname{im}[Z_1;Z_2]$）；
* 然后 Step 6 优先级 6（多项式证书）。

## 相关文件

* [RankQKernel](RankQKernel.md)（5a：span∩range 维数）
* [attempts/121](../attempts/121_hyperplane_vector_bundle.md)（双曲秩恒等式，纸面）
* [BlockKernel](BlockKernel.md)（Lean 内核 4）

## 状态

* **[Lean 内核-独立编译]**；axioms 干净；未入 build graph。
* $\operatorname{rank}[P;Q]$ 恒等式：**[未做]**。
