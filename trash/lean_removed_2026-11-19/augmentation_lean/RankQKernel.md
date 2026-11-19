# Lean 内核 5a：$\operatorname{rank}Q$ 的 $\operatorname{span}\cap\operatorname{range}$ 引理（已通过）

> 2026-11-08。Step 6 优先级 5（双曲秩恒等式）的第一步：
> $\operatorname{rank}Q=\delta-1$（$v\in D_A$）或 $\delta$（$v\notin D_A$）的维数核心。
> 状态：**[Lean 内核-独立编译]**（未加入 `lake build MyProof` 聚合图）。

## 命题

设 $Z:U\to W$ 线性、$v\in W$、$v\ne0$。则
$$\dim\big(\operatorname{span}\{v\}\cap\operatorname{range}Z\big)=
\begin{cases}1,&v\in\operatorname{range}Z,\\0,&v\notin\operatorname{range}Z.\end{cases}$$

拆成两个定理（避免 `if` 的 `Decidable` 问题）：
* `finrank_span_inf_range_of_mem`：$v\in\operatorname{range}Z\Rightarrow\dim=1$；
* `finrank_span_inf_range_of_not_mem`：$v\notin\operatorname{range}Z\Rightarrow\dim=0$。

## 为什么是 $\operatorname{rank}Q$ 的核心

$Q=q\circ Z_2$（$q:W\to W/\operatorname{span}v$ 商映射），$Z_2$ 单射。则
$$\ker Q=Z_2^{-1}(\operatorname{span}v)\cong \operatorname{span}v\cap\operatorname{range}Z_2,$$
故 $\operatorname{rank}Q=\delta-\dim(\operatorname{span}v\cap\operatorname{range}Z_2)
=\delta-1$（$v\in D_A$）或 $\delta$（$v\notin D_A$）。

## 验证

* WSL：`lake env lean MyProof/RankQKernelCheck.lean` — 无 error（只有 unused section variable 的 linter 警告）；
* `#print axioms` 两个声明均为 `[propext, Classical.choice, Quot.sound]`，**无 sorryAx**。

## 证明要点

* $v\in\operatorname{range}Z$：$\operatorname{span}\{v\}\le\operatorname{range}Z$，故交 = $\operatorname{span}\{v\}$，
  维数 1（$v\ne0$）；
* $v\notin\operatorname{range}Z$：交为 $\bot$——若 $c v\in\operatorname{range}Z$ 且 $c\ne0$，则
  $v=c^{-1}(cv)\in\operatorname{range}Z$，矛盾。

## 还差的一步

$\ker Q\cong\operatorname{span}v\cap\operatorname{range}Z_2$ 的**线性等价**（comap/map 的维数）未形式化；
这是把本引理接到 $\operatorname{rank}Q$ 公式的最后一步。下一轮做。

## 下一步

* 完成 $\ker Q$ 的 comap 维数 → $\operatorname{rank}Q$ 公式；
* 然后 $\operatorname{rank}[P;Q]=\delta-2+\operatorname{rank}[v,Av]$（核等价 $\ker[P;Q]\cong\ker[v,Av]$）；
* 最后 Step 6 优先级 6（多项式证书）。

## 相关文件

* [attempts/121](../attempts/121_hyperplane_vector_bundle.md)（双曲秩恒等式，纸面）
* [attempts/122](../attempts/122_invariant_eigenspace_obstruction.md)（Lean 内核 1）
* [attempts/114](../attempts/114_lifting_lemma.md)（Lean 内核 2）
* [attempts/130](../attempts/130_general_induction_map_type.md)（Lean 内核 3）
* [BlockKernel](BlockKernel.md)（Lean 内核 4）

## 状态

* **[Lean 内核-独立编译]**；axioms 干净；未入 build graph。
* $\operatorname{rank}Q$ 的 comap 等价：**[未做]**。
