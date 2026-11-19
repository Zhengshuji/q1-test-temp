import Mathlib

/-!
# A2 命题 1 的 Lean 版本：核向量 ⟹ 商映射非单射

设 $T:V\to W$ 线性、$S\le V$、$Z\le W$，且 $T(S)\subseteq Z$（记 `h`）。
则 $T$ 诱导 $T/S:V/S\to W/Z$（`Submodule.mapQ`）。

**命题**：若 $v\notin S$ 且 $T v\in Z$，则诱导映射非单射。即：核向量（与 $Z$ 无关的）使任何 $Z$ 都失败。
-/

variable {K V W : Type*}

variable [Field K] [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]

/-- 命题 1：若 `v ∉ S` 且 `T v ∈ Z`，则 `mapQ` 非单射。 -/
theorem mapQ_not_injective (T : V →ₗ[K] W) (S : Submodule K V) (Z : Submodule K W)
    (h : S ≤ Submodule.comap T Z) (v : V) (hv : v ∉ S) (hvZ : T v ∈ Z) :
    ¬ Function.Injective (Submodule.mapQ S Z T h) := by
  intro hinj
  have h0 : Submodule.mapQ S Z T h (Submodule.Quotient.mk v) = 0 := by
    rw [Submodule.mapQ_apply]
    exact (Submodule.Quotient.mk_eq_zero Z).mpr hvZ
  have h1 : Submodule.mapQ S Z T h (Submodule.Quotient.mk v)
      = Submodule.mapQ S Z T h (0 : V ⧸ S) := by
    rw [h0]
    simp
  have h2 : (Submodule.Quotient.mk v : V ⧸ S) = 0 := hinj h1
  exact hv ((Submodule.Quotient.mk_eq_zero S).mp h2)
