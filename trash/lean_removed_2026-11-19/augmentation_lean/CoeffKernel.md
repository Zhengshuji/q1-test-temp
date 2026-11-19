# Lean 内核 5c-1：系数唯一性（已通过）

> 2026-11-08。$\ker[P;Q]\cong\ker[v,Av]$ 的 Lean 化第一步：线 $\operatorname{span}\{\sigma\}$
> 上的系数唯一性。状态：**[Lean 内核-独立编译]**（未加入 `lake build MyProof` 聚合图）。

## 命题

设 $\sigma\ne0$、$x\in\operatorname{span}\{\sigma\}$。则存在唯一的 $a\in\mathbb C$ 使
$$x=a\sigma.$$

## 文件

[CoeffKernel.lean](CoeffKernel.lean)：`coeff_unique`。

## 验证

* WSL：`lake env lean MyProof/CoeffKernelCheck.lean` — 无 error；
* `#print axioms coeff_unique` = `[propext, Classical.choice, Quot.sound]`，**无 sorryAx**。

## 用途

在 $\ker[P;Q]\cong\ker[v,Av]$ 的构造中，对 $u\in\ker[P;Q]$ 有 $Z_1u,Z_2u\in\operatorname{span}\{\sigma\}$；
本引理给出唯一的 $a(u),b(u)$，且唯一性是 $\psi$ 线性性的基础。

## 还差的三步

1. 由 $P u=0$ 得 $Z_1u\in\operatorname{span}\{\sigma\}$（$\ker q=\operatorname{span}\{\sigma\}$）；
2. 构造 $a(u),b(u)$ 为线性映射（用本引理的唯一性）；
3. $\psi$ 落到 $\ker[v,Av]$、单射（$Z_2$ 单射）、满射（$\ker T=\operatorname{im}[Z_1;Z_2]$），
   再用 `LinearEquiv.ofBijective` 组装。

## 下一步

* 完成 $\psi$ 的线性性（$e:\operatorname{span}\{\sigma\}\simeq\mathbb C$ + 系数唯一）；
* 再证双射与同构，最后接 $\operatorname{rank}[P;Q]$。

## 相关文件

* [attempts/140](../attempts/140_hyperplane_rank_identity.md)（纸面证明与类型更正）
* [RankQFormula](RankQFormula.md)（$\operatorname{rank}Q$）

## 状态

* **[Lean 内核-独立编译]**；axioms 干净；未入 build graph。
* $\psi$ 的线性/双射：**[未做]**。
