# Lean 内核 4：块判据（已通过）

> 2026-11-08。专家 55 §5.5 的优先级 4：块判据
> $$\text{bad}\iff\exists\,0\ne y\in\ker B_\perp,\ A_Wy\in\mathbb Cy.$$
> 本文件形式化其**核心**：块映射 $(\lambda I-A,\ B)$ 的核 = $\{y:Ay=\lambda y,\ By=0\}$。
> 状态：**[Lean 内核-独立编译]**（未加入 `lake build MyProof` 聚合图）。

## 命题

设 $W,W'$ 是 $\mathbb C$ 上的有限维空间，$A:W\to W$、$B:W\to W'$ 线性，$\lambda\in\mathbb C$。

1. `block_kernel_mem`：
   $$(\lambda I-A,\ B)y=0\iff Ay=\lambda y\ \text{且}\ By=0.$$
2. `block_criterion`：若 $\ker(\lambda I-A,\ B)\ne0$，则
   $$\exists\,y\ne0:\ Ay=\lambda y,\ By=0.$$
3. `block_criterion_finrank`：若 $\dim\ker(\lambda I-A,\ B)>0$，同上。

这正是“坏 ⟺ 存在 $y\in\ker B$ 是 $A_W$ 的特征向量”的核形式；配上
$\operatorname{rank}(\lambda H-H_A)<\omega\iff\ker(\lambda H-H_A)\ne0$，即得块判据。

## 文件

[BlockKernel.lean](BlockKernel.lean)。

## 验证

* WSL：`lake env lean MyProof/BlockKernelCheck.lean` — 无 error（只有 unused section variable 的 linter 警告）；
* `#print axioms` 三个声明均为 `[propext, Classical.choice, Quot.sound]`，**无 sorryAx**。

## 证明要点

* `prod` 的核：`(A - λ • 1).prod B y = 0 ↔ (A - λ•1) y = 0 ∧ B y = 0`；
* `(A - λ•1) y = 0 ↔ A y = λ • y`（`sub_eq_zero`）；
* 非零核取非零向量（`Submodule.exists_mem_ne_zero_of_ne_bot`）。

## 下一步

* 与 pencil rank 等价（$\operatorname{rank}(\lambda H-H_A)<\omega$）对接需要 $H=UV$ 的分解与
  $V$ 满射；这是块判据的剩余一半，下一轮做；
* 然后 Step 6 优先级 5（双曲秩恒等式）与 6（多项式证书）。

## 相关文件

* [attempts/113](../attempts/113_projective_theorem_corrected.md)（块判据的几何表述）
* [attempts/122](../attempts/122_invariant_eigenspace_obstruction.md)（Lean 内核 1）
* [attempts/114](../attempts/114_lifting_lemma.md)（Lean 内核 2）
* [attempts/130](../attempts/130_general_induction_map_type.md)（Lean 内核 3）

## 状态

* **[Lean 内核-独立编译]**；axioms 干净；未入 build graph。
* 与 pencil rank 的对接：**[未做]**。
