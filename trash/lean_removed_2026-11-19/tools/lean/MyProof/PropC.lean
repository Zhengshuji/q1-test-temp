import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-!
# Prop C：复合映射的秩恒等式（抽象版）

`finrank (range g) = finrank (range (f ∘ g)) + finrank (range g ⊓ ker f)`

论文形式：`rank(LAN) = dim(AK₀) − dim(AK₀ ∩ ker L)`
（`g = AN : K₀ → V`，`f = L : V → W`，故 `range g = AK₀`、`ker f = ker L`）。
-/

variable {K U V W : Type*}
variable [Field K] [AddCommGroup U] [AddCommGroup V] [AddCommGroup W]
variable [Module K U] [Module K V] [Module K W]
variable [FiniteDimensional K U] [FiniteDimensional K V]

/-- 复合 `f ∘ g` 的秩 + `range g ⊓ ker f` 的维数 = `range g` 的维数。 -/
theorem propC_rank_identity (g : U →ₗ[K] V) (f : V →ₗ[K] W) :
    Module.finrank K ↥(LinearMap.range g) =
      Module.finrank K ↥(LinearMap.range (f.comp g)) +
        Module.finrank K ↥(LinearMap.range g ⊓ LinearMap.ker f) := by
  let f' : ↥(LinearMap.range g) →ₗ[K] W := f.comp (LinearMap.range g).subtype
  -- 像：`range f' = range (f ∘ g)`
  have hrange : LinearMap.range f' = LinearMap.range (f.comp g) := by
    ext y
    constructor
    · rintro ⟨x, rfl⟩
      obtain ⟨u, hu⟩ := x.2
      exact ⟨u, by simp [f', hu]⟩
    · rintro ⟨u, rfl⟩
      exact ⟨⟨g u, ⟨u, rfl⟩⟩, by simp [f']⟩
  -- 核：`ker f' ≃ range g ⊓ ker f`
  have hker : Module.finrank K ↥(LinearMap.ker f') =
      Module.finrank K ↥(LinearMap.range g ⊓ LinearMap.ker f) := by
    have e : ↥(LinearMap.ker f') ≃ₗ[K] ↥(LinearMap.range g ⊓ LinearMap.ker f) :=
      { toFun := fun x => ⟨(x.1 : ↥(LinearMap.range g)).1,
          ⟨(x.1 : ↥(LinearMap.range g)).2, x.2⟩⟩
        invFun := fun y => ⟨⟨y.1, y.2.1⟩, y.2.2⟩
        left_inv := by intro x; rfl
        right_inv := by intro y; rfl
        map_add' := by intro x y; rfl
        map_smul' := by intro c x; rfl }
    exact LinearEquiv.finrank_eq e
  -- 秩-零化度
  have hrn := LinearMap.finrank_range_add_finrank_ker (f := f')
  rw [hrange, hker] at hrn
  omega

/-- 推论：若 `range g ⊓ ker f` 非零，则 `range (f ∘ g)` 比 `range g` 至少少一维。 -/
theorem propC_consequence (g : U →ₗ[K] V) (f : V →ₗ[K] W)
    (hne : LinearMap.range g ⊓ LinearMap.ker f ≠ ⊥) :
    Module.finrank K ↥(LinearMap.range (f.comp g)) + 1 ≤
      Module.finrank K ↥(LinearMap.range g) := by
  haveI : Nontrivial ↥(LinearMap.range g ⊓ LinearMap.ker f) :=
    Submodule.nontrivial_iff_ne_bot.mpr hne
  have hpos : 0 < Module.finrank K ↥(LinearMap.range g ⊓ LinearMap.ker f) := Module.finrank_pos
  have h := propC_rank_identity g f
  omega

/-- **Prop D 的核心（抽象版）**：若某个 `v ≠ 0` 同时落在 `range g` 与 `ker f` 里，
则复合的秩严格比 `range g` 的维数至少少一。

论文里 `g = AN`（`range g = AK₀`）、`f = L`（`ker f = V^⊥`）、`v` 是核方向且 `v ∈ AK₀`，
于是 `rank(LAN) + 1 ≤ dim(AK₀)`——这正是零频障碍（Prop C 的推论）的抽象形式。 -/
theorem rank_drop_of_mem_common (g : U →ₗ[K] V) (f : V →ₗ[K] W) (v : V)
    (hv : v ∈ LinearMap.range g) (hvker : v ∈ LinearMap.ker f) (hv0 : v ≠ 0) :
    Module.finrank K ↥(LinearMap.range (f.comp g)) + 1 ≤
      Module.finrank K ↥(LinearMap.range g) := by
  refine propC_consequence g f ?_
  intro hbot
  have hmem : v ∈ LinearMap.range g ⊓ LinearMap.ker f := ⟨hv, hvker⟩
  rw [hbot] at hmem
  have hzero : v = 0 := by simpa using hmem
  exact hv0 hzero
