import Mathlib

/-!
# 三条核心判据的 Lean 内核

1. `Criterion.b16b_mapsTo` —— B.16b：$(5a)$（行空间形式）⟹ $A(V\cap\mathcal Z)\subseteq\mathcal Z$；
2. `Criterion.permanent_kernel` —— B.17 永久核：$S\subseteq\ker J$、$S\subseteq\ker T$ ⟹ $S\subseteq\ker(T-cJ)$；
3. `Criterion.ker_eq_iff` —— B.17 商判据的核形式：$\ker N=S$ ⟺ 每个核向量都落在 $S$ 里；
4. `Criterion.b13c_factor` —— B.13c 的因子化：$F\circ(cI-A)=(cI-\Lambda)\circ F$。

差异：这里是**线性映射/子空间层面**的抽象版本；"矩阵行堆叠的秩 ↔ 行空间包含"由 `RowSpace.lean` 提供；
$A,C,\mathcal L$ 的具体矩阵实例化不在本文件内；第 3 条的"诱导映射 $W/S\to W$ 单射"这一商空间表述
与核形式等价，但商空间版本的 Lean 表述未在此文件内（Mathlib 商空间 API 的记账）。
-/

open LinearMap

variable {Φ V W Y₁ Y₂ : Type*}
variable [Field Φ]
variable [AddCommGroup V] [Module Φ V]
variable [AddCommGroup W] [Module Φ W]
variable [AddCommGroup Y₁] [Module Φ Y₁]
variable [AddCommGroup Y₂] [Module Φ Y₂]

namespace Criterion

/-- $V=\ker C\cap\ker(CA)$。 -/
def Vsub (A : V →ₗ[Φ] V) (C : V →ₗ[Φ] Y₁) : Submodule Φ V :=
  LinearMap.ker C ⊓ LinearMap.ker (C.comp A)

/-- $\mathcal Z=\ker C\cap\ker L$。 -/
def Zsub (C : V →ₗ[Φ] Y₁) (L : V →ₗ[Φ] Y₂) : Submodule Φ V :=
  LinearMap.ker C ⊓ LinearMap.ker L

/-- **(5a) 的行空间形式（抽象版）**：`stack L C A x = (L x, (C (A x), C x))`。 -/
def stack (L : V →ₗ[Φ] Y₂) (C : V →ₗ[Φ] Y₁) (A : V →ₗ[Φ] V) : V →ₗ[Φ] Y₂ × (Y₁ × Y₁) where
  toFun x := (L x, (C (A x), C x))
  map_add' x y := by simp
  map_smul' a x := by simp

/-- **B.16b**：若存在 `T` 使 `L ∘ A = T ∘ stack`（即 $(5a)$），则 $A(V\cap\mathcal Z)\subseteq\mathcal Z$。 -/
theorem b16b_mapsTo (A : V →ₗ[Φ] V) (C : V →ₗ[Φ] Y₁) (L : V →ₗ[Φ] Y₂)
    (T : Y₂ × (Y₁ × Y₁) →ₗ[Φ] Y₂) (h5a : L.comp A = T.comp (stack L C A)) :
    Set.MapsTo A (Vsub A C ⊓ Zsub C L) (Zsub C L) := by
  intro x hx
  obtain ⟨hxV, hxZ⟩ := Submodule.mem_inf.mp hx
  obtain ⟨hxC, hxCA⟩ := Submodule.mem_inf.mp hxV
  obtain ⟨_, hxL⟩ := Submodule.mem_inf.mp hxZ
  rw [LinearMap.mem_ker] at hxC hxCA hxL
  simp only [LinearMap.comp_apply] at hxCA
  refine Submodule.mem_inf.mpr ⟨hxCA, ?_⟩
  rw [LinearMap.mem_ker]
  have h := LinearMap.congr_fun h5a x
  simp only [LinearMap.comp_apply] at h
  have hz : stack L C A x = (0, (0, 0)) := by
    show (L x, (C (A x), C x)) = (0, (0, 0))
    rw [hxC, hxCA, hxL]
  rw [hz] at h
  have h0 : ((0 : Y₂), (0 : Y₁), (0 : Y₁)) = 0 := rfl
  rw [h0, map_zero] at h
  exact h

/-- **B.17 永久核**：`S ⊆ ker J` 且 `S ⊆ ker T` ⟹ `S ⊆ ker (T - c • J)`（对一切 `c`）。 -/
theorem permanent_kernel (J T : W →ₗ[Φ] W) (S : Submodule Φ W)
    (hJ : S ≤ LinearMap.ker J) (hT : S ≤ LinearMap.ker T) (c : Φ) :
    S ≤ LinearMap.ker (T - c • J) := by
  intro x hx
  rw [LinearMap.mem_ker, LinearMap.sub_apply, LinearMap.smul_apply,
    LinearMap.mem_ker.mp (hJ hx), LinearMap.mem_ker.mp (hT hx), smul_zero, sub_zero]

/-- **B.17 商判据（核形式）**：若 `S ⊆ ker N`，则 `ker N = S` ⟺ 每个核向量都落在 `S` 里。 -/
theorem ker_eq_iff (N : W →ₗ[Φ] W) (S : Submodule Φ W) (hS : S ≤ LinearMap.ker N) :
    LinearMap.ker N = S ↔ ∀ x, N x = 0 → x ∈ S := by
  constructor
  · intro h x hx
    rw [← h, LinearMap.mem_ker]
    exact hx
  · intro h
    refine le_antisymm ?_ hS
    intro x hx
    rw [LinearMap.mem_ker] at hx
    exact h x hx

/-- **B.13c 的因子化内核**：`F ∘ (cI - A) = (cI - Λ) ∘ F`（当 `F ∘ A = Λ ∘ F`）。 -/
theorem b13c_factor (F : V →ₗ[Φ] W) (A : V →ₗ[Φ] V) (Λ : W →ₗ[Φ] W)
    (h : F.comp A = Λ.comp F) (c : Φ) :
    F.comp (c • LinearMap.id - A) = (c • LinearMap.id - Λ).comp F := by
  ext x
  have hx := LinearMap.congr_fun h x
  simp only [LinearMap.comp_apply] at hx
  simp only [LinearMap.comp_apply, LinearMap.sub_apply, LinearMap.smul_apply,
    LinearMap.id_apply, map_sub, map_smul, hx]

end Criterion
