# Lean WIP：lifting 秩公式（Step 6，优先级 2）

> 2026-11-08。专家 55 §5.3 的 lifting 秩公式：
> $$\operatorname{rank}\begin{bmatrix}L_0\\R\end{bmatrix}=r+\operatorname{rank}(\pi R),\qquad
> \pi:\mathbb C^n\to\mathbb C^n/\operatorname{row}L_0.$$
> 等价的线性映射形式（本文件采用）：
> $$\dim\operatorname{im}(L_0,R)=\dim W_1+\dim\operatorname{im}\big(R|_{\ker L_0}\big).$$
> 状态：**WIP，未编译通过**；失败点已定位，下一步修复。

## 目标

在 Mathlib 里证明：$L_0:V\to W_1$ 满射、$R:V\to W_2$ 线性，则
$$\operatorname{finrank}(\operatorname{range}(L_0.\mathrm{prod}\ R))
=\operatorname{finrank}W_1+\operatorname{finrank}(\operatorname{range}(R\circ\iota_{\ker L_0})).$$

## 做法（已写、编译失败）

证明分四步：
1. $\ker(L_0,R)=\ker L_0\cap\ker R$；
2. $\dim\operatorname{range}(L_0,R)=\dim V-\dim(\ker L_0\cap\ker R)$；
3. $\dim\operatorname{range}(R|_{\ker L_0})=\dim\ker L_0-\dim\ker(R|_{\ker L_0})$；
4. $L_0$ 满射 $\Rightarrow\dim W_1=\dim V-\dim\ker L_0$；代入即得。

## 失败点

第三步的核 $\ker(R\circ\iota_{\ker L_0})$ 是 **$\ker L_0$ 的子模**，而 $\ker L_0\cap\ker R$
是 **$V$ 的子模**；`Submodule.comap (ker L0).subtype (ker R)` 与 `ker L0 ⊓ ker R` **类型不同**
（前者是 `Submodule ℂ ↥(ker L0)`，后者是 `Submodule ℂ V`），直接 `rw` 造成类型不匹配。
`finrank` 相等还需要一条“子模经单射子类型映射后 finrank 不变”的引理。

**下一步**（下一轮）：
* 用 `Submodule.map`/`comap` 的 finrank 引理（查找 `Submodule.finrank_map`、`finrank_comap`）
  先证 `finrank (comap subtype (ker R)) = finrank (ker L0 ⊓ ker R)`；
* 或改用 `Submodule.finrank_sup`/对偶（row space）路线；
* 编译通过后加 `#print axioms`，并加入 `lake build MyProof` 聚合图（届时才记 `[Lean]`）。

## 相关文件

* [attempts/122](../attempts/122_invariant_eigenspace_obstruction.md)（Lean 内核 1：rank inequality，已过）
* [attempts/114](../attempts/114_lifting_lemma.md)（lifting 引理，纸面）

## 状态

* **[WIP，未过]**；失败点与下一步已写明。
