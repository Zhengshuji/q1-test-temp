# Lean 内核 6a：常数矩阵证书恒等式（已通过）

> 2026-11-08。优先级 6（多项式证书）的 Lean 化第一步：**常数矩阵**的 1-逆构造。
> 状态：**[Lean 内核-独立编译]**（未加入 `lake build MyProof` 聚合图）。

## 命题

设 $U\in\mathbb C^{q\times\omega}$、$V\in\mathbb C^{\omega\times k}$、
$U_l\in\mathbb C^{\omega\times q}$、$V_r\in\mathbb C^{k\times\omega}$，满足
$$U_lU=I_\omega,\qquad VV_r=I_\omega.$$
则 $P=UV$ 与 $Y=V_rU_l$ 满足
$$P\,Y\,P=P.$$

## 文件

[CertKernel.lean](CertKernel.lean)：`certificate_const`。

## 验证

* WSL：`lake env lean MyProof/CertKernel4Check.lean` — 无 error；
* `#print axioms certificate_const` = `[propext, Classical.choice, Quot.sound]`，**无 sorryAx**。

## 证明要点

$$(UV)(V_rU_l)(UV)=U(VV_r)(U_lU)V=U\,I\,I\,V=UV.$$

## 与多项式证书的关系

* 常数情形：$U_l,V_r$ 是左/右逆，$Y=V_rU_l$ 是 1-逆；
* 多项式情形（attempts/141）：用 Smith 形 + 子式 Bezout 构造 $Y$，$\deg Y\le2\omega-2$；
  Lean 化需要 $\mathbb C[\lambda]$ 上的子式/Bezout，未做。

## 下一步

* 若继续 Lean：把 $U_l,V_r$ 的存在性接上（$U$ 满列秩、$V$ 满行秩的秩条件）；
* 多项式次数界留在纸面（attempts/141）。

## 相关文件

* [attempts/141](../attempts/141_polynomial_certificate.md)（多项式证书，纸面）
* [docs/02](../../../docs/02_theorems_proven.md)（G.1 的 $\exists\mathbb R$ 编码）

## 状态

* **[Lean 内核-独立编译]**；axioms 干净；未入 build graph。
* 多项式情形：**[纸面]**。
