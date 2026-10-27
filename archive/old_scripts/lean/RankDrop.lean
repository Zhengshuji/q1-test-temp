module

public import Mathlib

/-!
# 秩下降引理（T2 的核心）

[proof/S](../../proof/S_维数下界定理_2026-10-21.md) §5.1d 的抽象形式：

若线性映射 `f` 保持子空间 `A`（`x ∈ A ⟹ f x ∈ A`），且 `f` 在 `A` 上有非零零点，
则 `f` 在 `A` 上的像的维数**严格小于** `dim A`。

取 `f = λ₀ • 1 - Λ`、`A` = 铅笔的行空间，即得"特征向量落在 `A` 里 ⟹ 铅笔降秩"。
-/

namespace QProof

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V] [FiniteDimensional K V]

/-- **秩下降引理**。 -/
public theorem finrank_range_comp_lt
    (f : V →ₗ[K] V) (A : Submodule K V)
    (hA : ∀ x ∈ A, f x ∈ A)
    (hker : ∃ v ∈ A, v ≠ 0 ∧ f v = 0) :
    Module.finrank K (LinearMap.range (f.comp A.subtype)) < Module.finrank K A := by
  classical
  set g : A →ₗ[K] V := f.comp A.subtype with hg
  -- 核非平凡
  obtain ⟨v, hvA, hv0, hfv⟩ := hker
  have hmem : (⟨v, hvA⟩ : A) ∈ LinearMap.ker g := by
    rw [LinearMap.mem_ker]
    simpa [hg] using hfv
  have hne : (⟨v, hvA⟩ : A) ≠ 0 := by
    intro h
    exact hv0 (Subtype.ext_iff.mp h)
  have hkerbot : LinearMap.ker g ≠ ⊥ := by
    intro h
    have h2 : (⟨v, hvA⟩ : A) ∈ (⊥ : Submodule K A) := by rw [← h]; exact hmem
    exact hne (by simpa using h2)
  haveI : Nontrivial (LinearMap.ker g) := Submodule.nontrivial_iff_ne_bot.mpr hkerbot
  have hpos : 0 < Module.finrank K (LinearMap.ker g) := Module.finrank_pos
  have hrk := LinearMap.finrank_range_add_finrank_ker g
  omega

end QProof
