import Mathlib

/-!
# Workstream A 的 Lean 内核：秩公式

专家 2026-11-05 §5 的形式化优先级第 1 项：
$$\\operatorname{rank}(PH)=\\operatorname{rank}H-\\dim(\\ker P\\cap\\operatorname{im}H),$$
等价地
$$\\dim\\operatorname{range}(P\\circ H)+\\dim(\\ker P\\sqcap\\operatorname{range}H)=\\dim\\operatorname{range}H .$$

差在哪里：$Q_{\\mathcal L}$、$H_0$、$K_1$、$K_2$ 的矩阵实例化、$\\lambda$-依赖的矩阵运算，
以及"$\\ker P(\\lambda)=\\ker(\\lambda I-K_1)\\oplus\\{0\\}$"这一步未形式化（纸面 + 精确验证覆盖）。
-/

open LinearMap

namespace WorkA

variable {K : Type*} [Field K]
variable {X Y Z : Type*}
variable [AddCommGroup X] [Module K X]
variable [AddCommGroup Y] [Module K Y]
variable [AddCommGroup Z] [Module K Z]
variable [FiniteDimensional K Y]

/-- 限制映射的核与交的**线性同构**：$\\ker(P|_S)\\simeq S\\cap\\ker P$。 -/
def kerRestrictEquiv (P : Y →ₗ[K] Z) (S : Submodule K Y) :
    ↥(LinearMap.ker (P.domRestrict S)) ≃ₗ[K] ↥(S ⊓ LinearMap.ker P) where
  toFun x := ⟨(x : ↥S).1, ⟨(x : ↥S).2, x.2⟩⟩
  invFun y := ⟨⟨y.1, y.2.1⟩, y.2.2⟩
  left_inv x := by
    ext
    rfl
  right_inv y := by
    ext
    rfl
  map_add' x y := by
    ext
    rfl
  map_smul' a x := by
    ext
    rfl

/-- **秩公式**：$\\dim\\operatorname{range}(P\\circ H)+\\dim(\\ker P\\cap\\operatorname{range}H)=\\dim\\operatorname{range}H$。 -/
theorem finrank_range_comp (H : X →ₗ[K] Y) (P : Y →ₗ[K] Z) :
    Module.finrank K ↥(LinearMap.range (P.comp H))
      + Module.finrank K ↥(LinearMap.ker P ⊓ LinearMap.range H)
      = Module.finrank K ↥(LinearMap.range H) := by
  set S : Submodule K Y := LinearMap.range H with hS
  have hmap : LinearMap.range (P.comp H) = Submodule.map P S := by
    rw [LinearMap.range_comp]
  have hdom : LinearMap.range (P.domRestrict S) = Submodule.map P S := by
    ext z
    constructor
    · rintro ⟨y, hy⟩
      exact ⟨(y : Y), y.2, hy⟩
    · rintro ⟨y, hyS, hyP⟩
      exact ⟨⟨y, hyS⟩, hyP⟩
  have hker : Module.finrank K ↥(LinearMap.ker (P.domRestrict S))
      = Module.finrank K ↥(S ⊓ LinearMap.ker P) :=
    LinearEquiv.finrank_eq (kerRestrictEquiv P S)
  have hrn := LinearMap.finrank_range_add_finrank_ker (P.domRestrict S)
  rw [hdom, hker] at hrn
  rw [hmap]
  rw [inf_comm]
  exact hrn

end WorkA
