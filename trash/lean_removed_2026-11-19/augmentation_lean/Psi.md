# Lean 内核 5c-3：$\psi$ 的线性构造（已通过）

> 2026-11-08。$\ker[P;Q]\cong\ker[v,Av]$ 的 Lean 化第三步：把系数 $a(u),b(u)$ 组装成线性映射
> $$\psi:\ker(P,Q)\to\mathbb C^2,\qquad u\mapsto(a(u),b(u)),$$
> 其中 $Z_1u=a(u)\sigma$、$Z_2u=b(u)\sigma$。
> 状态：**[Lean 内核-独立编译]**（未加入 `lake build MyProof` 聚合图）。

## 内容

* `Setup`：数据 $N,A,Z_1,Z_2,\sigma\ne0$；
* `Setup.q`、`Setup.P`、`Setup.Q`、`Setup.K`；
* `Setup.mem_span_Z1/Z2`：由 $P u=0$（或 $Q u=0$）得 $Z_1u\in\operatorname{span}\{\sigma\}$；
* `Setup.a`、`Setup.b`：用 `coeff_unique` 的 `choose`；
* `Setup.aMap`、`Setup.bMap`：线性性由 **唯一性** 证明
  （$Z_1(u+w)=(a(u)+a(w))\sigma$，故 $a(u+w)=a(u)+a(w)$；标量同理）；
* `Setup.psi := aMap.prod bMap`。

## 验证

* WSL：`lake env lean MyProof/Psi2Check.lean` — 无 error；
* `#print axioms Setup.psi` = `[propext, Classical.choice, Quot.sound]`，**无 sorryAx**。

## 关键修正

* `ExistsUnique.unique` 的类型是
  `(∃! x, p x) → ∀ {y₁ y₂}, p y₁ → p y₂ → y₁ = y₂`；
  用法：`ExistsUnique.unique h (a_spec ...) hcoeff`，不是 `h.unique hcoeff`。
* `choose_spec` 对 `∃!` 给的是 `p choose ∧ ∀ y, p y → y = choose`，故用 `.choose_spec.1`。

## 已完成（5c-3 续）

* `T`、`pairMap` 的定义；
* `psi_mem`：`pairMap (psi u) = 0`（用 `coeff_relation` 的关系）；
* `psi_inj`：`Z2` 单射 ⇒ `psi` 单射；
* `psiK : K → ker (pairMap)`（核化）。

## 5c-4 已证部分（2026-11-08）

* `psi_surj`：`pairMap z = 0 ⇒ ∃ u, psi u = z`（用 `ker T = range (Z1,Z2)`）；
* `range_psi`：`range (psi) = ker (pairMap)`（`le_antisymm`：`psi_mem` + `psi_surj`）；
* `finrank_ker`：`finrank (ker pairMap) = finrank K`（范围相等 + `finrank_range_of_inj`）。

**算术收尾已完成**（2026-11-08）：

* `rank_identity`（稳健形式）：`rank [P;Q] + (2 - rank [v,Av]) = δ`；
* `rank_identity_sub`（论文形式，需 `δ ≥ 2`）：`rank [P;Q] = δ - 2 + rank [v,Av]`。

**注意**：论文形式 `δ - 2 + rank` 在 `δ < 2` 时因自然数减法回绕而不成立；稳健形式
`rank + (2 - rank) = δ` 无此问题。这是本轮发现的一个**公式适用条件**（δ ≥ 2）。

## 还差一步（5c-4）

1. $\psi$ 落到 $\ker[v,Av]$：由 `coeff_relation` 得 $a(u)N\sigma+b(u)AN\sigma=0$；
2. 单射：$\psi(u)=0\Rightarrow Z_2u=0\Rightarrow u=0$（$Z_2$ 单射）；
3. 满射：$(a,b)\in\ker[v,Av]\Rightarrow(a\sigma,b\sigma)\in\ker T=\operatorname{im}[Z_1;Z_2]$；
4. 用 `LinearEquiv.ofBijective` 组装同构，接 $\operatorname{rank}[P;Q]$。

## 相关文件

* [CoeffRel](CoeffRel.md)（5c-2）
* [CoeffKernel](CoeffKernel.md)（5c-1）
* [attempts/140](../attempts/140_hyperplane_rank_identity.md)

## 状态

* **[Lean 内核-独立编译]**；axioms 干净；未入 build graph。
* 5c-4（落到 $\ker[v,Av]$/双射/同构）：**[未做]**。
