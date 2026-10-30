import Mathlib

/-!
# 商铅笔恒等式（Lean 化，完整）

$P(v,z)=Tv+z$：$\operatorname{finrank}(\operatorname{range}P)=\operatorname{finrank}Z+\operatorname{finrank}(\operatorname{range}(q_Z\circ T))$。

证明：设 $U=\operatorname{range}T$、$U'=U\sqcup Z$。把 $q_Z$ 限制到 $U'$：
- 它的像 $=\operatorname{map}q_Z\,U'=\operatorname{map}q_Z\,U$（因为 $q_Z$ 杀掉 $Z$）；
- 它的核 $=U'\sqcap Z=Z$（因为 $Z\subseteq U'$）。
秩-零化度给出 $\operatorname{finrank}U'=\operatorname{finrank}(\operatorname{map}q_Z U)+\operatorname{finrank}Z$。
-/

open Submodule

variable {K V W : Type*}

variable [Field K] [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]

/-- 第一步：`range [T | Z] = range T ⊔ Z`。 -/
theorem range_coprod_eq (T : V →ₗ[K] W) (Z : Submodule K W) :
    LinearMap.range (LinearMap.coprod T Z.subtype) = LinearMap.range T ⊔ Z := by
  ext w
  constructor
  · rintro ⟨⟨v, z⟩, rfl⟩
    exact Submodule.add_mem_sup (LinearMap.mem_range.mpr ⟨v, rfl⟩) z.2
  · intro hw
    rw [Submodule.mem_sup] at hw
    obtain ⟨y, hy, z, hz, rfl⟩ := hw
    obtain ⟨v, rfl⟩ := hy
    exact ⟨⟨v, ⟨z, hz⟩⟩, by simp⟩

/-- 第二步：商铅笔恒等式（维数形式）。 -/
theorem quotient_pencil_rank [FiniteDimensional K V] [FiniteDimensional K W]
    (T : V →ₗ[K] W) (Z : Submodule K W) :
    Module.finrank K (LinearMap.range (LinearMap.coprod T Z.subtype))
      = Module.finrank K Z + Module.finrank K (LinearMap.range (Z.mkQ.comp T)) := by
  rw [range_coprod_eq]
  set U : Submodule K W := LinearMap.range T with hU
  have hcomp : LinearMap.range (Z.mkQ.comp T) = Submodule.map Z.mkQ U := by
    ext x
    constructor
    · rintro ⟨v, rfl⟩
      exact ⟨T v, LinearMap.mem_range.mpr ⟨v, rfl⟩, rfl⟩
    · rintro ⟨y, ⟨v, rfl⟩, rfl⟩
      exact ⟨v, rfl⟩
  rw [hcomp]
  -- `map (mkQ Z) (U ⊔ Z) = map (mkQ Z) U`
  have hmap : Submodule.map Z.mkQ (U ⊔ Z) = Submodule.map Z.mkQ U := by
    rw [Submodule.map_sup, Submodule.map_mkQ_eq_bot]
    exact sup_eq_left.mpr (Submodule.map_mkQ_eq_bot Z)
  rw [← hmap]
  -- 秩-零化度用于 `mkQ` 在 `U ⊔ Z` 上的限制
  have hrn := LinearMap.finrank_range_add_finrank_ker ((Z.mkQ).domRestrict (U ⊔ Z))
  have hrange : LinearMap.range ((Z.mkQ).domRestrict (U ⊔ Z)) = Submodule.map Z.mkQ (U ⊔ Z) := by
    ext x
    constructor
    · rintro ⟨y, rfl⟩
      exact ⟨y.1, y.2, rfl⟩
    · rintro ⟨y, hy, rfl⟩
      exact ⟨⟨y, hy⟩, rfl⟩
  have hker : LinearMap.ker ((Z.mkQ).domRestrict (U ⊔ Z)) = Z.submoduleOf (U ⊔ Z) := by
    ext y
    constructor
    · intro hy
      have : Z.mkQ y.1 = 0 := hy
      have : y.1 ∈ Z := by
        simpa [Submodule.ker_mkQ] using this
      exact this
    · intro hy
      have : y.1 ∈ Z := hy
      show Z.mkQ y.1 = 0
      rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
      exact this
  rw [hrange, hker] at hrn
  -- `finrank Z = finrank (Z.submoduleOf (U ⊔ Z))`
  have hz : Module.finrank K (Z.submoduleOf (U ⊔ Z)) = Module.finrank K Z := by
    exact Submodule.finrank_submoduleOf_eq (le_sup_right)
  rw [hz] at hrn
  omega
