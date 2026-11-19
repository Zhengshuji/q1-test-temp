module

public import Mathlib

/-!
# 维数计数引理（本会话 §7.24.85 的形式化）

主结果 `ker_sup_ne_top_of_finrank_lt_range`：
若 `finrank V < finrank (range f)`，则 `ker f ⊔ V ≠ ⊤`。

这是 `ρ > obs` 情形的代数核心：它保证 `ker f ⊔ V` 是真子空间，
从而其零化子非平凡（§7.24.85 中 `U ∩ V^⊥ ≠ 0` 的来源）。
-/

open Module

namespace QProof

variable {K E : Type*} [Field K] [AddCommGroup E] [Module K E] [FiniteDimensional K E]

/-- 两个子空间并的维数不超过维数之和。 -/
public theorem sup_finrank_le (p q : Submodule K E) :
    finrank K ↥(p ⊔ q : Submodule K E) ≤ finrank K p + finrank K q := by
  have h := Submodule.finrank_sup_add_finrank_inf_eq p q
  omega

/-- 维数之和小于全空间维数 ⟹ 并是真子空间。 -/
public theorem sup_ne_top_of_finrank_lt (p q : Submodule K E)
    (h : finrank K p + finrank K q < finrank K E) : (p ⊔ q : Submodule K E) ≠ ⊤ := by
  intro htop
  have h1 : finrank K ↥(p ⊔ q : Submodule K E) = finrank K E := by
    rw [htop]
    exact finrank_top K E
  have h2 := sup_finrank_le p q
  omega

/-- **主引理**：`finrank V < finrank (range f)` ⟹ `ker f ⊔ V ≠ ⊤`。 -/
public theorem ker_sup_ne_top_of_finrank_lt_range (f : E →ₗ[K] E) (V : Submodule K E)
    (h : finrank K V < finrank K (LinearMap.range f)) :
    (LinearMap.ker f ⊔ V : Submodule K E) ≠ ⊤ := by
  intro htop
  have h1 : finrank K ↥(LinearMap.ker f ⊔ V : Submodule K E) = finrank K E := by
    rw [htop]
    exact finrank_top K E
  have h2 := Submodule.finrank_sup_add_finrank_inf_eq (LinearMap.ker f) V
  have hrn := LinearMap.finrank_range_add_finrank_ker f
  omega

/-- **推论（完整陈述）**：上述情形下存在**非零线性泛函**同时消去 `ker f` 与 `V`。
这是 §7.24.85 中 `U ∩ V^⊥ ≠ 0` 的形式化对应。 -/
public theorem exists_nonzero_functional_vanishing (f : E →ₗ[K] E) (V : Submodule K E)
    (h : finrank K V < finrank K (LinearMap.range f)) :
    ∃ φ : E →ₗ[K] K, φ ≠ 0 ∧ ∀ x ∈ (LinearMap.ker f ⊔ V : Submodule K E), φ x = 0 := by
  have hne : (LinearMap.ker f ⊔ V : Submodule K E) < ⊤ :=
    lt_top_iff_ne_top.mpr (ker_sup_ne_top_of_finrank_lt_range f V h)
  obtain ⟨φ, hφ0, hφker⟩ := Submodule.exists_le_ker_of_lt_top _ hne
  exact ⟨φ, hφ0, fun x hx => by
    have hxker : x ∈ LinearMap.ker φ := hφker hx
    simpa [LinearMap.mem_ker] using hxker⟩

end QProof
