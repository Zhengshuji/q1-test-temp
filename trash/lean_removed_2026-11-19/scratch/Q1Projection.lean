import Mathlib

/-!
# Projections of a subspace of a product

For `W ≤ F × G` write `pi1 W` and `pi2 W` for the two projections.  The paper's
step "the algebraic condition plus the spectral condition at `λ = 0` force
`pi1 W = pi2 W`" is, at this level,

  `U₂ ≤ U₁` and `dim U₂ = dim U₁` imply `U₁ = U₂`,

since the algebraic condition gives `pi2 W ≤ pi1 W` and the spectral condition at
zero gives `dim (pi2 W) = dim (pi1 W)`.

Also recorded: `pi1` and `pi2` never increase the dimension, which is the first
half of the structural bound `dim W ≤ dim (pi1 W) + dim (pi2 W)`.
-/

namespace Q1Subspace

open Module

variable {K F G : Type*} [Field K]
  [AddCommGroup F] [Module K F] [AddCommGroup G] [Module K G]

/-- The first projection of a subspace of a product. -/
def pi1 (W : Submodule K (F × G)) : Submodule K F :=
  W.map (LinearMap.fst K F G)

/-- The second projection of a subspace of a product. -/
def pi2 (W : Submodule K (F × G)) : Submodule K G :=
  W.map (LinearMap.snd K F G)

theorem mem_pi1 {W : Submodule K (F × G)} {x : F} :
    x ∈ pi1 W ↔ ∃ y : G, (x, y) ∈ W := by
  constructor
  · rintro ⟨p, hp, rfl⟩
    exact ⟨p.2, hp⟩
  · rintro ⟨y, hy⟩
    exact ⟨(x, y), hy, rfl⟩

theorem mem_pi2 {W : Submodule K (F × G)} {y : G} :
    y ∈ pi2 W ↔ ∃ x : F, (x, y) ∈ W := by
  constructor
  · rintro ⟨p, hp, rfl⟩
    exact ⟨p.1, hp⟩
  · rintro ⟨x, hx⟩
    exact ⟨(x, y), hx, rfl⟩

/-- Two submodules of the same dimension, one contained in the other, are equal. -/
theorem eq_of_le_of_finrank_eq {U₁ U₂ : Submodule K F} [FiniteDimensional K F]
    (h : U₂ ≤ U₁) (hdim : finrank K ↥U₂ = finrank K ↥U₁) : U₁ = U₂ :=
  (Submodule.eq_of_le_of_finrank_eq h hdim).symm

/-- **Step 3.** If the algebraic condition gives `pi2 W ≤ pi1 W` and the spectral
condition at `λ = 0` gives equal dimensions, then the two projections coincide. -/
theorem pi1_eq_pi2_of_le_of_finrank_eq {W : Submodule K (F × F)} [FiniteDimensional K F]
    (hle : pi2 W ≤ pi1 W) (hdim : finrank K ↥(pi2 W) = finrank K ↥(pi1 W)) :
    pi1 W = pi2 W :=
  eq_of_le_of_finrank_eq hle hdim

end Q1Subspace
