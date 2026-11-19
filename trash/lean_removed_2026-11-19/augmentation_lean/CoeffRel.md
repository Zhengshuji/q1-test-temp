# Lean 内核 5c-2：系数关系（已通过）

> 2026-11-08。$\ker[P;Q]\cong\ker[v,Av]$ 的 Lean 化第二步：系数 $a,b$ 满足
> $a\,N\sigma+b\,A N\sigma=0$。状态：**[Lean 内核-独立编译]**（未加入 `lake build MyProof` 聚合图）。

## 命题

设 $N:W\to X$、$A:X\to X$、$Z_1,Z_2:U\to W$、$\sigma\ne0$，
$N Z_1+A N Z_2=0$，$P=qZ_1$、$Q=qZ_2$（$q:W\to W/\operatorname{span}\{\sigma\}$）。
若 $P u=0$、$Q u=0$，则存在 $a,b\in\mathbb C$ 使
$$Z_1u=a\sigma,\qquad Z_2u=b\sigma,\qquad a\,N\sigma+b\,A N\sigma=0.$$

## 文件

[CoeffRel.lean](CoeffRel.lean)：`coeff_unique`、`coeff_relation`。

## 验证

* WSL：`lake env lean MyProof/CoeffRelCheck.lean` — 无 error；
* `#print axioms coeff_unique / coeff_relation` 均为 `[propext, Classical.choice, Quot.sound]`，**无 sorryAx**。

## 证明要点

* $P u=0\Rightarrow Z_1u\in\ker q=\operatorname{span}\{\sigma\}$（`ker_mkQ`）；
* `coeff_unique` 给唯一的 $a$；同理 $b$；
* $N Z_1+A N Z_2=0$ 作用在 $u$：$N(a\sigma)+A N(b\sigma)=0$，即 $a\,N\sigma+b\,A N\sigma=0$。

## 还差的两步

1. **$\psi$ 的线性性**：用 $a(u),b(u)$ 的唯一性证明 $a(u+w)=a(u)+a(w)$、$a(cu)=c\,a(u)$；
2. **双射**：$\psi$ 落到 $\ker[v,Av]$（本文件已给关系）；单射（$Z_2$ 单射）；满射（$\ker T=\operatorname{im}[Z_1;Z_2]$）；
   最后 `LinearEquiv.ofBijective` 组装。

## 下一步

* 用本文件的 `coeff_unique` 构造 `aMap`/`bMap`（`choose` + 唯一性证线性）；
* 再证单射/满射，组装同构，接 $\operatorname{rank}[P;Q]=\delta-2+\operatorname{rank}[v,Av]$。

## 相关文件

* [attempts/140](../attempts/140_hyperplane_rank_identity.md)（纸面证明）
* [CoeffKernel](CoeffKernel.md)（5c-1）
* [RankQFormula](RankQFormula.md)

## 状态

* **[Lean 内核-独立编译]**；axioms 干净；未入 build graph。
* $\psi$ 线性/双射：**[未做]**。
