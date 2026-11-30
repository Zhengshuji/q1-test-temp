import Mathlib
import MyProof.PinnedPrefix

/-!
# Tight sets of the evaluation rank function

`PINNED_FIXED_SPLITTING.md`: a set `J` of labels is *tight* when
`dim ∑_{j ∈ J} E_j = |J|`.  Under Hall's condition the tight sets are closed
under union and intersection (the key step for the existence of the maximal
tight set `B` used by the fixed-type criterion).  The proof is submodularity of
the rank function: `dim (U ⊔ V) + dim (U ⊓ V) = dim U + dim V`.
-/

namespace PinnedTightSets

open Module

variable {K V ι : Type*} [Field K]
  [AddCommGroup V] [Module K V] [FiniteDimensional K V] [DecidableEq ι]

/-- The union of two tight sets is tight, assuming Hall's condition. -/
theorem tight_union (E : ι → Submodule K V)
    (hHall : ∀ J : Finset ι, J.card ≤ finrank K ↥(J.sup E))
    {A B : Finset ι}
    (hA : finrank K ↥(A.sup E) = A.card)
    (hB : finrank K ↥(B.sup E) = B.card) :
    finrank K ↥((A ∪ B).sup E) = (A ∪ B).card := by
  have hsup : (A ∪ B).sup E = A.sup E ⊔ B.sup E := Finset.sup_union
  have hinf : (A ∩ B).sup E ≤ (A.sup E) ⊓ (B.sup E) := by
    apply le_inf
    · exact Finset.sup_mono (Finset.inter_subset_left)
    · exact Finset.sup_mono (Finset.inter_subset_right)
  have hmod := Submodule.finrank_sup_add_finrank_inf_eq (A.sup E) (B.sup E)
  have hmono : finrank K ↥((A ∩ B).sup E) ≤ finrank K ↥((A.sup E) ⊓ (B.sup E)) :=
    Submodule.finrank_mono hinf
  have hHallAB : (A ∪ B).card ≤ finrank K ↥(A.sup E ⊔ B.sup E) := by
    rw [← hsup]
    exact hHall (A ∪ B)
  have hHallI : (A ∩ B).card ≤ finrank K ↥((A ∩ B).sup E) := hHall (A ∩ B)
  have hcard : (A ∪ B).card + (A ∩ B).card = A.card + B.card :=
    Finset.card_union_add_card_inter A B
  rw [hsup]
  omega

/-- The intersection of two tight sets is tight, assuming Hall. -/
theorem tight_inter (E : ι → Submodule K V)
    (hHall : ∀ J : Finset ι, J.card ≤ finrank K ↥(J.sup E))
    {A B : Finset ι}
    (hA : finrank K ↥(A.sup E) = A.card)
    (hB : finrank K ↥(B.sup E) = B.card) :
    finrank K ↥((A ∩ B).sup E) = (A ∩ B).card := by
  have hsup : (A ∪ B).sup E = A.sup E ⊔ B.sup E := Finset.sup_union
  have hinf : (A ∩ B).sup E ≤ (A.sup E) ⊓ (B.sup E) := by
    apply le_inf
    · exact Finset.sup_mono (Finset.inter_subset_left)
    · exact Finset.sup_mono (Finset.inter_subset_right)
  have hmod := Submodule.finrank_sup_add_finrank_inf_eq (A.sup E) (B.sup E)
  have hmono : finrank K ↥((A ∩ B).sup E) ≤ finrank K ↥((A.sup E) ⊓ (B.sup E)) :=
    Submodule.finrank_mono hinf
  have hHallAB : (A ∪ B).card ≤ finrank K ↥(A.sup E ⊔ B.sup E) := by
    rw [← hsup]
    exact hHall (A ∪ B)
  have hHallI : (A ∩ B).card ≤ finrank K ↥((A ∩ B).sup E) := hHall (A ∩ B)
  have hcard : (A ∪ B).card + (A ∩ B).card = A.card + B.card :=
    Finset.card_union_add_card_inter A B
  omega

end PinnedTightSets

#print axioms PinnedTightSets.tight_union
#print axioms PinnedTightSets.tight_inter
