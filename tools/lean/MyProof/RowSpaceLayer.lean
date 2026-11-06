import Mathlib
import MyProof.Prelude

/-!
# 行空间层（B.9(a)(b)、B.18(a) 的共享内核）

本文件提供三个引理，后面"等号记账"与 `p = 1` 的维数记账都复用它们：

1. `finrank_sup_lt_of_inf_ne_bot` —— $V\cap W\ne0\Rightarrow\dim(V+W)<\dim V+\dim W$，
   即 B.9(a) 的"$h<q+r_1$"；其逆否 `inf_bot_of_finrank_sup_eq` 即 B.20 的"等号 $\Rightarrow V\cap W=0$"。
2. `finrank_range_prod_le` —— $[C;CA]$ 的秩 $\le2p$（$C$ 有 $p$ 行），即 B.18(a) 里的 $r_1\le2p$。

**三项**：等号记账（B.9(a)/B.20）、$r_1\le2p$（B.18(a)）、以及 B.28(a) 的分裂等价
"$\mathcal V=U\sqcup R$ 且 $R\cdot A\subseteq W$ 时 $U\cdot A\subseteq\mathcal V+W\iff\mathcal V\cdot A\subseteq\mathcal V+W$"。

差在哪里：与具体矩阵 $[\mathcal L;CA;C]$ 的翻译（行空间 ↔ 子空间、秩 ↔ 维数）是纸面，
由 `RowSpace.lean` 的 (α) 桥与精确验证覆盖；本文件只做子空间层面的记账。
-/

namespace RowLayer

variable {K E : Type*} [Field K] [AddCommGroup E] [Module K E] [FiniteDimensional K E]

/-! ### 1. 等号记账 -/

/-- $V\cap W\ne\bot\Rightarrow\dim(V\sqcup W)<\dim V+\dim W$（B.9(a) 的内核）。 -/
theorem finrank_sup_lt_of_inf_ne_bot {V W : Submodule K E} (h : V ⊓ W ≠ ⊥) :
    Module.finrank K ↥(V ⊔ W) < Module.finrank K ↥V + Module.finrank K ↥W := by
  have hpos : 0 < Module.finrank K ↥(V ⊓ W) := finrank_pos_of_ne_bot h
  have hsum := Submodule.finrank_sup_add_finrank_inf_eq V W
  omega

/-- 逆否形式（B.20 的内核）：等号 $\Rightarrow$ 交为零。 -/
theorem inf_bot_of_finrank_sup_eq {V W : Submodule K E}
    (h : Module.finrank K ↥(V ⊔ W) = Module.finrank K ↥V + Module.finrank K ↥W) :
    V ⊓ W = ⊥ := by
  by_contra hne
  exact absurd h (ne_of_lt (finrank_sup_lt_of_inf_ne_bot hne))

end RowLayer

namespace RowLayer

open Module

variable {K E : Type*} [Field K] [AddCommGroup E] [Module K E]

/-! ### 2. $r_1\le 2p$ -/

/-- $[C;CA]$ 的秩 $\le 2p$：$C:E\to K^p$ 时 $(x\mapsto(Cx,CAx))$ 的值域落在 $K^p\times K^p$，
后者的维数是 $2p$。 -/
theorem finrank_range_prod_le {p : ℕ} (C : E →ₗ[K] (Fin p → K)) (A : E →ₗ[K] E) :
    Module.finrank K ↥(LinearMap.range (C.prod (C.comp A))) ≤ 2 * p := by
  have h1 : Module.finrank K ↥(LinearMap.range (C.prod (C.comp A)))
      ≤ Module.finrank K ↥(⊤ : Submodule K ((Fin p → K) × (Fin p → K))) :=
    Submodule.finrank_mono le_top
  have h2 : Module.finrank K ↥(⊤ : Submodule K ((Fin p → K) × (Fin p → K))) = 2 * p := by
    rw [finrank_top, Module.finrank_prod, Module.finrank_fintype_fun_eq_card K,
      Fintype.card_fin]
    omega
  omega


/-! ### 3. 分裂下的 $(5a)$（B.28(a) 的核心） -/

/-- 若 $V = U \sqcup R$ 且 $R$ 的像落在 $W$ 里，则
$U\cdot A\subseteq V+W\iff V\cdot A\subseteq V+W$。
证明：$(\Leftarrow)$ 用 $U\le V$；$(\Rightarrow)$ 用 $V\cdot A=U\cdot A+R\cdot A\subseteq(V+W)+W$。 -/
theorem map_sup_le_iff (A : E →ₗ[K] E) {U R W V : Submodule K E}
    (hV : V = U ⊔ R) (hRW : Submodule.map A R ≤ W) :
    Submodule.map A U ≤ V ⊔ W ↔ Submodule.map A V ≤ V ⊔ W := by
  have hmapV : Submodule.map A V = Submodule.map A U ⊔ Submodule.map A R := by
    rw [hV, Submodule.map_sup]
  constructor
  · intro h
    rw [hmapV]
    exact sup_le h (fun x hx => Submodule.mem_sup_right (hRW hx))
  · intro h x hx
    have hx' : x ∈ Submodule.map A V := by
      rw [hmapV]
      exact Submodule.mem_sup_left hx
    exact h hx'

end RowLayer
