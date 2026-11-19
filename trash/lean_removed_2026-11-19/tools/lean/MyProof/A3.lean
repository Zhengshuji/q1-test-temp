import Mathlib

/-!
# A3 的 Lean 引理：$k\le s$ 与 $k\le r$

- 事实 4：$T_S\subseteq U$、$\dim U=r$ ⟹ $\dim T_S\le r$（`finrank_mono`）
- 事实 3 的一半：$\dim A(S)\le\dim S$（`finrank_map_le`），故 $k\le s$
-/

variable {K V W : Type*} [Field K] [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]

/-- 事实 4：子空间包含 ⟹ 维数不等。 -/
theorem finrank_le_of_le (T U : Submodule K W) [FiniteDimensional K W] (h : T ≤ U) :
    Module.finrank K ↥T ≤ Module.finrank K ↥U :=
  Submodule.finrank_mono h

/-- 事实 3 的一半：线性映射的像维数不超过定义域维数。 -/
theorem finrank_map_le_finrank (A : V →ₗ[K] W) (S : Submodule K V) [FiniteDimensional K ↥S] :
    Module.finrank K ↥(Submodule.map A S) ≤ Module.finrank K ↥S :=
  Submodule.finrank_map_le A S
