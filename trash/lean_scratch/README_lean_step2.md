# Lean 第二步：本轮探测记录（2026-10-30，第三批）

> 目标：商铅笔恒等式 $\operatorname{finrank}(\operatorname{range}T\sqcup Z)=\operatorname{finrank}Z+\operatorname{finrank}(\operatorname{range}(q_Z\circ T))$。
> 结论：**没有现成的"map/comap 保 finrank"引理**，需要手工构造线性等价；本会话暂缓，转回数学主线。

## 实测（`#check`，Mathlib of leanprover/lean4:v4.35.0）

**不存在**：
- `Submodule.finrank_map_mkQ`
- `Submodule.finrank_quotient_eq`
- `LinearMap.finrank_map_eq_of_injective` / `Submodule.finrank_map_eq_of_injective`
- `Submodule.finrank_eq_of_injective` / `Submodule.finrank_of_injective` / `Submodule.finrank_eq_finrank_of_injective`
- `LinearMap.finrank_map_eq` / `Submodule.finrank_congr` / `Submodule.finrank_comap_eq`
- `Submodule.map_subtype_eq_of_le` / `Submodule.subtype_map`
- `Submodule.finrank_submoduleOf` / `Submodule.finrank_submoduleOf_eq`

**存在**（可用）：
- `Submodule.finrank_sup_add_finrank_inf_eq : finrank (s ⊔ t) + finrank (s ⊓ t) = finrank s + finrank t`
- `Submodule.finrank_quotient_add_finrank (N) : finrank (M ⧸ N) + finrank N = finrank M`
- `LinearMap.finrank_range_add_finrank_ker f : finrank (range f) + finrank (ker f) = finrank V`
- `Submodule.map_sup`、`Submodule.map_comap_subtype`（`map p.subtype (comap p.subtype p') = p ⊓ p'`）
- `Submodule.map_subtype_le`、`Submodule.comap_subtype_self`
- `Submodule.mkQ_apply`、`Submodule.Quotient.mk_eq_zero`（`mk x = 0 ↔ x ∈ p`）

## 已知可行的两条绕法（留给下一轮）

1. **手工线性等价**：`(Z.submoduleOf (U ⊔ Z)) ≃ₗ[K] Z`，`x ↦ x.1.1`，逆 `z ↦ ⟨⟨z.1, le_sup_right z.2⟩, z.2⟩`，
   再用 `LinearEquiv.finrank_eq`（名字待确认）。
2. **第一同构定理路线**：`ker(q_Z∘T)/ker T ≅ range T ⊓ Z`，配合两次秩-零化度 + `finrank_sup_add_finrank_inf_eq`。

## 为什么暂缓

这两条都要手工构造 `LinearEquiv`/子空间等价，属于 Mathlib API 细节而非数学内容；
本项目当前更值得投入的是专家 QA10 的第 2 优先级（薄层结构 / 阶谱重刻画）。

## 状态

仓库里四个 Lean 文件（TheoremC/D/E、QuotientPencil 第一步）仍全部 `lake env lean` 退出码 0；
回归脚本 [tools/lean/check_lean.sh](../../tools/lean/check_lean.sh)。
