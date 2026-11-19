# Lean 内核 2：lifting 秩公式（已通过）

> 2026-11-08。专家 55 §5.3 的 lifting 秩公式，已作为独立 Lean 内核编译通过。
> 状态：**[Lean 内核-独立编译]**（未加入 `lake build MyProof` 聚合图）。

## 命题

$L_0:V\to W_1$ 满射、$R:V\to W_2$ 线性，则
$$\dim\operatorname{im}(L_0,R)=\dim W_1+\dim\operatorname{im}\big(R|_{\ker L_0}\big).$$
这是 $\operatorname{rank}[L_0;R]=r+\operatorname{rank}(\pi R)$ 的线性映射形式
（$\pi:\mathbb C^n\to\mathbb C^n/\operatorname{row}L_0$）。

## 文件

[LiftKernel.lean](LiftKernel.lean)：`theorem rank_prod_eq`。

## 验证

* WSL：`lake env lean MyProof/LiftKernelCheck.lean` — 无 error；
* `#print axioms rank_prod_eq` = `[propext, Classical.choice, Quot.sound]`，**无 sorryAx**；
* 证据：`/tmp/liftout.txt`（会话内）。

## 证明要点

1. $\ker(L_0,R)=\ker L_0\cap\ker R$；
2. $\dim\operatorname{range}(L_0,R)=\dim V-\dim(\ker L_0\cap\ker R)$；
3. $\dim\operatorname{range}(R|_{\ker L_0})=\dim\ker L_0-\dim(\ker L_0\cap\ker R)$；
4. $L_0$ 满射 $\Rightarrow\dim W_1=\dim V-\dim\ker L_0$；
5. 合并（用 `Submodule.finrank_map_subtype_eq` 处理 comap/inf 的类型差）。

## 下一步

* 加入 `lake build MyProof` 聚合图后升级为 `[Lean]`；
* 继续 Step 6 优先级 3：显式反例 $J_4(0)$、$V=\langle e_2,e_3\rangle$。

## 相关文件

* [attempts/114](../attempts/114_lifting_lemma.md)（lifting 引理，纸面）
* [attempts/122](../attempts/122_invariant_eigenspace_obstruction.md)（Lean 内核 1）

## 状态

* **[Lean 内核-独立编译]**；axioms 干净；未入 build graph。
