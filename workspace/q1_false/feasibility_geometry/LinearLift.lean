/-
Copyright: 本项目内部使用。

# 线性提升引理（LinearLift）

设 `K` 是一个域，`H, X, Y` 是 `K`-向量空间；给定线性映射
`C : X →ₗ[K] Y` 与 `D : H →ₗ[K] Y`。

本文件证明三件事：

1. `LinearLift.exists_psi_iff`：存在线性映射 `ψ : H →ₗ[K] X` 使 `C ∘ₗ ψ = D`，
   当且仅当 `LinearMap.range D ≤ LinearMap.range C`。
2. `LinearLift.postcomp`：后复合线性映射 `ψ ↦ C ∘ₗ ψ`，
   `postcomp C : (H →ₗ[K] X) →ₗ[K] (H →ₗ[K] Y)`；
   以及 `LinearLift.ker_postcomp_equiv`：线性等价
   `ker (postcomp C) ≃ₗ[K] (H →ₗ[K] ker C)`。
3. `LinearLift.finrank_ker_postcomp`：维数等式
   `finrank K (ker (postcomp C)) = finrank K H * finrank K (ker C)`，
   需要 `[FiniteDimensional K H]` 与 `[FiniteDimensional K X]`。

本文件不含未完成的证明占位符，也不引入新公理；见文件末尾的 `#print axioms`。
-/

import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.FreeModule.Finite.Matrix

namespace LinearLift

open LinearMap
open Module

variable {K H X Y : Type*}
variable [Field K]
variable [AddCommGroup H] [Module K H]
variable [AddCommGroup X] [Module K X]
variable [AddCommGroup Y] [Module K Y]

/-! ### 1. 提升 `ψ` 存在的充要条件 -/

/-- **1.** 存在 `ψ : H →ₗ[K] X` 使 `C ∘ₗ ψ = D`，当且仅当 `range D ≤ range C`。

证明：必要性由 `LinearMap.range_comp_le_range` 得到；充分性取 `H` 的一组基，
把每个基向量映到 `D` 的像在 `C` 下的一个原像，再用 `Basis.constr` 延拓。 -/
theorem exists_psi_iff (C : X →ₗ[K] Y) (D : H →ₗ[K] Y) :
    (∃ ψ : H →ₗ[K] X, C ∘ₗ ψ = D) ↔ LinearMap.range D ≤ LinearMap.range C := by
  constructor
  · rintro ⟨ψ, rfl⟩
    exact LinearMap.range_comp_le_range ψ C
  · intro h
    classical
    -- 取 `H` 的一组基 `b`
    let b := Module.Free.chooseBasis K H
    -- 每个基向量的 `D`-像都在 `range C` 中
    have hpre : ∀ i, ∃ x : X, C x = D (b i) := by
      intro i
      exact LinearMap.mem_range.mp (h (LinearMap.mem_range.mpr ⟨b i, rfl⟩))
    choose x hx using hpre
    -- 用基上的值延拓成线性映射
    refine ⟨b.constr K x, ?_⟩
    apply b.ext
    intro i
    rw [LinearMap.comp_apply, b.constr_basis K x i]
    exact hx i

/-! ### 2. 后复合的核与 `H →ₗ[K] ker C` 线性等价 -/

/-- **2a.** 后复合线性映射 `ψ ↦ C ∘ₗ ψ`。 -/
def postcomp (C : X →ₗ[K] Y) : (H →ₗ[K] X) →ₗ[K] (H →ₗ[K] Y) where
  toFun ψ := C ∘ₗ ψ
  map_add' ψ₁ ψ₂ := by
    apply LinearMap.ext
    intro h
    simp
  map_smul' a ψ := by
    apply LinearMap.ext
    intro h
    simp

@[simp]
theorem postcomp_apply (C : X →ₗ[K] Y) (ψ : H →ₗ[K] X) :
    postcomp C ψ = C ∘ₗ ψ := rfl

/-- **2b.** 线性等价 `ker (postcomp C) ≃ₗ[K] (H →ₗ[K] ker C)`：
`ψ` 被 `C` 零化当且仅当它的像落在 `ker C` 里，此时 `ψ` 的值域可以看作 `ker C` 中的线性映射。 -/
noncomputable def ker_postcomp_equiv (C : X →ₗ[K] Y) :
    ↥(LinearMap.ker (postcomp (H := H) C)) ≃ₗ[K] (H →ₗ[K] ↥(LinearMap.ker C)) where
  toFun ψ :=
    LinearMap.codRestrict (LinearMap.ker C) ψ.1 fun h => by
      rw [LinearMap.mem_ker]
      have hψ : postcomp (H := H) C ψ.1 = 0 := LinearMap.mem_ker.mp ψ.2
      have h2 : (postcomp (H := H) C ψ.1) h = 0 := by
        rw [hψ]
        simp
      simpa only [postcomp_apply, LinearMap.comp_apply] using h2
  invFun φ :=
    ⟨(LinearMap.ker C).subtype ∘ₗ φ, by
      rw [LinearMap.mem_ker]
      apply LinearMap.ext
      intro h
      simp only [postcomp_apply, LinearMap.comp_apply, Submodule.coe_subtype]
      exact LinearMap.mem_ker.mp (φ h).2⟩
  left_inv ψ := by
    apply Subtype.ext
    apply LinearMap.ext
    intro h
    simp
  right_inv φ := by
    apply LinearMap.ext
    intro h
    apply Subtype.ext
    simp
  map_add' ψ₁ ψ₂ := by
    apply LinearMap.ext
    intro h
    apply Subtype.ext
    simp
  map_smul' a ψ := by
    apply LinearMap.ext
    intro h
    apply Subtype.ext
    simp

/-! ### 3. 维数等式 -/

/-- **3.** `finrank K (ker (postcomp C)) = finrank K H * finrank K (ker C)`。

由 2b 的线性等价（保持维数）与 `Module.finrank_linearMap` 直接得到。 -/
theorem finrank_ker_postcomp [FiniteDimensional K H] [FiniteDimensional K X]
    (C : X →ₗ[K] Y) :
    finrank K ↥(LinearMap.ker (postcomp C : (H →ₗ[K] X) →ₗ[K] (H →ₗ[K] Y)))
      = finrank K H * finrank K ↥(LinearMap.ker C) := by
  rw [LinearEquiv.finrank_eq (ker_postcomp_equiv C), Module.finrank_linearMap]

/-! ### 公理检查 -/

#print axioms LinearLift.exists_psi_iff
#print axioms LinearLift.postcomp
#print axioms LinearLift.ker_postcomp_equiv
#print axioms LinearLift.finrank_ker_postcomp
