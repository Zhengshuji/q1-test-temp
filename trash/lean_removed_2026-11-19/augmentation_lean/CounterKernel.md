# Lean 内核 3：显式反例（已通过）

> 2026-11-08。专家 55 §5.4 的优先级 3：显式反例 $J_3(0)$、$V=\langle e_1,e_2\rangle$，
> 机器检查"$t=1$ 但无不变线"。
> 状态：**[Lean 内核-独立编译]**（未加入 `lake build MyProof` 聚合图）。

## 命题

在 $\mathbb C^3$ 上取 $A=J_3(0)$（$e_0\mapsto0$、$e_1\mapsto e_0$、$e_2\mapsto e_1$），
$V=\operatorname{span}\{e_1,e_2\}$。则：

1. $\dim(V\cap A^{-1}V)=1$（即 $t=1$）；
2. $V$ 不含不变线：若 $v\in V$、$c\in\mathbb C$、$Av=cv$，则 $v=0$。

这直接反驳"$\mathcal D_3$ = 含不变线"的过度简化（130 的纸面反例的 Lean 版）。

## 文件

[CounterKernel.lean](CounterKernel.lean)：
* `counterexample_t1 : finrank ℂ (V3 ⊓ comap A3 V3) = 1`；
* `counterexample_no_invariant_line : v ∈ V3 → A3 v = c • v → v = 0`。

## 验证

* WSL：`lake env lean MyProof/CounterKernelCheck.lean` — 无 error；
* `#print axioms counterexample_t1` = `[propext, Classical.choice, Quot.sound]`；
* `#print axioms counterexample_no_invariant_line` = 同上；**无 sorryAx**。

## 证明要点

* $V=\ker(\mathrm{proj}_0)$，$A v=![v_1,v_2,0]$；
* $V\cap A^{-1}V=\{v:v_0=0,\ v_1=0\}=\operatorname{span}\{e_2\}$，维数 1；
* 无不变线：坐标 0 给 $v_1=c\,v_0=0$，坐标 1 给 $v_2=c\,v_1=0$，故 $v=0$。

## 下一步

* 加入 `lake build MyProof` 聚合图后升级为 `[Lean]`；
* 继续 Step 6 优先级 4：块判据（bad ⇔ ∃y∈ker B_⊥, A_W y∈Cy）。

## 相关文件

* [attempts/130](../attempts/130_general_induction_map_type.md)（反例；纸面）
* [attempts/122](../attempts/122_invariant_eigenspace_obstruction.md)（Lean 内核 1）
* [attempts/114](../attempts/114_lifting_lemma.md)（Lean 内核 2）

## 状态

* **[Lean 内核-独立编译]**；axioms 干净；未入 build graph。
