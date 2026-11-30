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

/-- The `[C;L]`-adjusted upper bound: if the row space `L` lies in the preimage
of `W'` and meets the fixed row space `C ≤ ker ρ` trivially, then
`dim L + dim C ≤ dim W' + dim ker ρ`. -/
theorem finrank_add_le_of_disjoint_ker (ρ : V →ₗ[K] W) (W' : Submodule K W)
    (hW' : W' ≤ LinearMap.range ρ) (C L : Submodule K V)
    (hC : C ≤ LinearMap.ker ρ) (hL : L ≤ W'.comap ρ)
    (hLC : L ⊓ C = ⊥) :
    finrank K ↥L + finrank K ↥C ≤ finrank K ↥W' + finrank K ↥(LinearMap.ker ρ) := by
  let P : Submodule K V := W'.comap ρ
  have hker_le_P : LinearMap.ker ρ ≤ P := fun x hx => by
    show ρ x ∈ W'
    rw [LinearMap.mem_ker.mp hx]
    exact W'.zero_mem
  have hCP : C ≤ P := fun x hx => hker_le_P (hC hx)
  have hLP : L ≤ P := hL
  have hP : finrank K ↥P = finrank K ↥W' + finrank K ↥(LinearMap.ker ρ) := by
    have hrank := LinearMap.finrank_range_add_finrank_ker (ρ.comp P.subtype)
    have hrange : LinearMap.range (ρ.comp P.subtype) = W' := by
      ext x
      constructor
      · rintro ⟨p, rfl⟩
        exact p.2
      · intro hx
        rcases hW' hx with ⟨v, rfl⟩
        exact ⟨⟨v, hx⟩, rfl⟩
    have hker : LinearMap.ker (ρ.comp P.subtype) = (LinearMap.ker ρ).comap P.subtype := by
      ext x
      constructor
      · intro hx
        exact hx
      · intro hx
        exact hx
    have hfin : finrank K ↥(LinearMap.ker (ρ.comp P.subtype))
        = finrank K ↥(LinearMap.ker ρ) := by
      rw [hker]
      exact PinnedRankSurplus.finrank_comap_subtype_of_le hker_le_P
    rw [hrange, hfin] at hrank
    exact hrank.symm
  have hsup_le : L ⊔ C ≤ P := sup_le hLP hCP
  have hfin_sup : finrank K ↥(L ⊔ C) = finrank K ↥L + finrank K ↥C := by
    have h := Submodule.finrank_sup_add_finrank_inf_eq L C
    rw [hLC] at h
    simpa using h
  calc finrank K ↥L + finrank K ↥C
      = finrank K ↥(L ⊔ C) := hfin_sup.symm
    _ ≤ finrank K ↥P := Submodule.finrank_mono hsup_le
    _ = finrank K ↥W' + finrank K ↥(LinearMap.ker ρ) := hP

/-- Dimension of the preimage `ρ⁻¹(W')` when `W'` lies in the range of `ρ`. -/
theorem finrank_comap_eq (ρ : V →ₗ[K] W) (W' : Submodule K W)
    (hW' : W' ≤ LinearMap.range ρ) :
    finrank K ↥(W'.comap ρ) = finrank K ↥W' + finrank K ↥(LinearMap.ker ρ) := by
  let P : Submodule K V := W'.comap ρ
  have hrank := LinearMap.finrank_range_add_finrank_ker (ρ.comp P.subtype)
  have hrange : LinearMap.range (ρ.comp P.subtype) = W' := by
    ext x
    constructor
    · rintro ⟨p, rfl⟩
      exact p.2
    · intro hx
      rcases hW' hx with ⟨v, rfl⟩
      exact ⟨⟨v, hx⟩, rfl⟩
  have hker : LinearMap.ker (ρ.comp P.subtype) = (LinearMap.ker ρ).comap P.subtype := by
    ext x
    constructor <;> intro hx <;> exact hx
  have hfin : finrank K ↥(LinearMap.ker (ρ.comp P.subtype))
      = finrank K ↥(LinearMap.ker ρ) := by
    rw [hker]
    exact PinnedRankSurplus.finrank_comap_subtype_of_le (fun x hx => by
      show ρ x ∈ W'
      rw [LinearMap.mem_ker.mp hx]
      exact W'.zero_mem)
  rw [hrange, hfin] at hrank
  exact hrank.symm

/-- **Upper endpoint realized**: `L = ρ⁻¹(W')` maps onto `W'` and has dimension
`dim W' + dim ker ρ`. -/
theorem exists_map_eq_finrank_add_ker (ρ : V →ₗ[K] W) (W' : Submodule K W)
    (hW' : W' ≤ LinearMap.range ρ) :
    ∃ L : Submodule K V, L.map ρ = W' ∧
      finrank K ↥L = finrank K ↥W' + finrank K ↥(LinearMap.ker ρ) :=
  ⟨W'.comap ρ, Submodule.map_comap_eq_of_le hW', finrank_comap_eq ρ W' hW'⟩

end PinnedOrder

#print axioms PinnedOrder.finrank_le_map_add_ker
#print axioms PinnedOrder.finrank_map_le
#print axioms PinnedOrder.finrank_add_le_of_disjoint_ker
#print axioms PinnedOrder.finrank_comap_eq
#print axioms PinnedOrder.exists_map_eq_finrank_add_ker
