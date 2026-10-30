import Mathlib

/-!
# Theorem E（横截 ⟹ 谱条件成立）

抽象形式：设 `ι : V →ₗ[K] W` 与 `A : V →ₗ[K] W`。若 `A` 单射且
`LinearMap.range A` 与 `LinearMap.range ι` 横截（`Disjoint`，即交为 `⊥`），
则对任意 `lam : K`，`lam • ι - A` 单射。

对应项目里的：`T_lam = lam ι - Ā`；若 `Ā` 单射且 `im Ā ∩ im ι = 0`，则 `(S)` 成立。
-/

variable {K V W : Type*}

section

variable [Field K]
variable [AddCommGroup V] [Module K V]
variable [AddCommGroup W] [Module K W]

/-- Theorem E：`A` 单射 + `range A` 与 `range ι` 横截 ⟹ 对一切 `lam`，`lam • ι - A` 单射。 -/
theorem theoremE (ι : V →ₗ[K] W) (A : V →ₗ[K] W)
    (hA : Function.Injective A)
    (hdisj : Disjoint (LinearMap.range A) (LinearMap.range ι)) :
    ∀ lam : K, Function.Injective ((lam • ι : V →ₗ[K] W) - A) := by
  intro lam x y hxy
  -- 线性性：`(lam • ι - A) (x - y) = 0`
  have h1 : ((lam • ι : V →ₗ[K] W) - A) (x - y) = 0 := by
    rw [map_sub, hxy, sub_self]
  -- 于是 `lam • ι (x - y) = A (x - y)`
  have h : (lam • ι) (x - y) = A (x - y) := by
    have h' : (lam • ι) (x - y) - A (x - y) = 0 := by
      simpa using h1
    exact sub_eq_zero.mp h'
  -- 右端同时落在两个像空间里
  have hx1 : A (x - y) ∈ LinearMap.range A := LinearMap.mem_range.mpr ⟨x - y, rfl⟩
  have hx2 : A (x - y) ∈ LinearMap.range ι := by
    rw [← h]
    exact LinearMap.mem_range.mpr ⟨lam • (x - y), by simp⟩
  -- 横截 ⟹ `A (x - y) = 0`
  have hbot : A (x - y) ∈ (⊥ : Submodule K W) := by
    rw [← hdisj.eq_bot]
    exact Submodule.mem_inf.mpr ⟨hx1, hx2⟩
  have hAz : A (x - y) = 0 := by simpa using hbot
  -- `A` 单射 ⟹ `x - y = 0` ⟹ `x = y`
  have hzero : x - y = 0 := hA (by simpa using hAz)
  exact sub_eq_zero.mp hzero

end
