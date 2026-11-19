# Lean 内核 4：块判据（核形式 + 秩形式，已通过）

> 2026-11-08。专家 55 §5.5 的优先级 4：块判据
> $$\text{bad}\iff\exists\,0\ne y\in\ker B_\perp,\ A_Wy\in\mathbb Cy.$$
> 本文件形式化其核心：块映射 $(\lambda I-A,\ B)$ 的核/秩。
> 状态：**[Lean 内核-独立编译]**（未加入 `lake build MyProof` 聚合图）。

## 命题

设 $W,W'$ 是 $\mathbb C$ 上的有限维空间，$A:W\to W$、$B:W\to W'$ 线性，$\lambda\in\mathbb C$。

1. `block_kernel_mem`：$(\lambda I-A,\ B)y=0\iff Ay=\lambda y\ \text{且}\ By=0$。
2. `block_ker_eq`：$\ker(\lambda I-A,\ B)=\ker(\lambda I-A)\cap\ker B$。
3. `block_rank_eq`：
   $$\operatorname{rank}(\lambda I-A,\ B)=\dim W-\dim\big(\ker(\lambda I-A)\cap\ker B\big).$$
4. `block_criterion`：非零核 $\Rightarrow\exists y\ne0:\ Ay=\lambda y,\ By=0$。
5. `block_criterion_rank_lt`：$\operatorname{rank}(\lambda I-A,\ B)<\dim W\Rightarrow$ 同上。

## 文件

[BlockKernel.lean](BlockKernel.lean)。

## 验证

* WSL：`lake env lean MyProof/BlockKernel2Check.lean` — 无 error（只有 unused section variable 的 linter 警告）；
* `#print axioms` 五个声明均为 `[propext, Classical.choice, Quot.sound]`，**无 sorryAx**。

## 证明要点

* `prod` 的核：$(A-\lambda I,\ B)y=0\iff (A-\lambda I)y=0\wedge By=0$；
* $(A-\lambda I)y=0\iff Ay=\lambda y$（`sub_eq_zero`）；
* 秩形式 = 核形式 + 秩-零化度（`finrank_range_add_finrank_ker`）；
* 非零核取非零向量（`Submodule.exists_mem_ne_zero_of_ne_bot`）。

## 还差的一半

与铅笔秩 $\operatorname{rank}(\lambda H-H_A)<\omega$ 的对接需要 $H=UV$ 的分解（$V$ 满射）与
$H_A=GV$；这是块判据的剩余一步，下一轮做。

## 下一步

* 块判据的铅笔秩对接（$H=UV$）；
* 然后 Step 6 优先级 5（双曲秩恒等式 $\operatorname{rank}[P;Q]=\delta-2+\operatorname{rank}[v,Av]$）与
  6（多项式证书）。

## 相关文件

* [attempts/113](../attempts/113_projective_theorem_corrected.md)（块判据的几何表述）
* [attempts/122](../attempts/122_invariant_eigenspace_obstruction.md)（Lean 内核 1）
* [attempts/114](../attempts/114_lifting_lemma.md)（Lean 内核 2）
* [attempts/130](../attempts/130_general_induction_map_type.md)（Lean 内核 3）

## 状态

* **[Lean 内核-独立编译]**；axioms 干净；未入 build graph。
* 与 pencil rank 的对接：**[未做]**。
