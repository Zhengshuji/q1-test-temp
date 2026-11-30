import Mathlib
import MyProof.PinnedRankSurplus

/-!
# The order interval `dim W ≤ q ≤ dim W + κ`

`PINNED_MAIN_THEOREM.md` §7: for a row subspace `L` with `q` rows, the
reachable `W = ρ(L)` with `ρ(l) = lM` satisfies

  `dim W ≤ q ≤ dim W + κ`,   `κ = dim ker ρ`.

The lower bound is `finrank (L.map ρ) ≤ finrank L`.  The upper bound is
rank–nullity for `ρ` restricted to `L`, together with
`ker (ρ|_L) = L ⊓ ker ρ ≤ ker ρ`.
-/

namespace PinnedOrder

open Module

variable {K V W : Type*} [Field K]
  [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]
  [FiniteDimensional K V] [FiniteDimensional K W]

/-- The order upper bound: `dim L ≤ dim (L.map ρ) + dim (ker ρ)`. -/
theorem finrank_le_map_add_ker (ρ : V →ₗ[K] W) (L : Submodule K V) :
    finrank K ↥L ≤ finrank K ↥(L.map ρ) + finrank K ↥(LinearMap.ker ρ) := by
  have hrank := LinearMap.finrank_range_add_finrank_ker (ρ.comp L.subtype)
  have hrange : LinearMap.range (ρ.comp L.subtype) = L.map ρ := by
    ext x
    constructor
    · rintro ⟨l, rfl⟩
      exact Submodule.mem_map.mpr ⟨l, l.2, rfl⟩
    · rintro ⟨l, hl, rfl⟩
      exact ⟨⟨l, hl⟩, rfl⟩
  have hker : LinearMap.ker (ρ.comp L.subtype) = (L ⊓ LinearMap.ker ρ).comap L.subtype := by
    ext x
    constructor
    · intro hx
      have : ρ (x : V) = 0 := hx
      exact ⟨x.2, this⟩
    · intro hx
      exact hx.2
  have hfin : finrank K ↥(LinearMap.ker (ρ.comp L.subtype))
      = finrank K ↥(L ⊓ LinearMap.ker ρ) := by
    rw [hker]
    exact PinnedRankSurplus.finrank_comap_subtype_of_le inf_le_left
  rw [hrange, hfin] at hrank
  have hle : finrank K ↥(L ⊓ LinearMap.ker ρ) ≤ finrank K ↥(LinearMap.ker ρ) :=
    Submodule.finrank_mono inf_le_right
  omega

/-- The order lower bound: `dim (L.map ρ) ≤ dim L`. -/
theorem finrank_map_le (ρ : V →ₗ[K] W) (L : Submodule K V) :
    finrank K ↥(L.map ρ) ≤ finrank K ↥L := by
  have hrank := LinearMap.finrank_range_add_finrank_ker (ρ.comp L.subtype)
  have hrange : LinearMap.range (ρ.comp L.subtype) = L.map ρ := by
    ext x
    constructor
    · rintro ⟨l, rfl⟩
      exact Submodule.mem_map.mpr ⟨l, l.2, rfl⟩
    · rintro ⟨l, hl, rfl⟩
      exact ⟨⟨l, hl⟩, rfl⟩
  rw [hrange] at hrank
  omega

end PinnedOrder

#print axioms PinnedOrder.finrank_le_map_add_ker
#print axioms PinnedOrder.finrank_map_le
