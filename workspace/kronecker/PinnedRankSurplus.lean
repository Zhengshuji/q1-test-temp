import Mathlib

/-!
# Strict rank surplus at the maximal tight set

Finite-dimensional linear algebra behind the first half of the fixed-type
sufficiency proof (`PINNED_MAIN_THEOREM.md` §4, `PINNED_NEXT_STEPS.md`).

Let `E : ι → Submodule K V` be finitely many subspaces of a finite-dimensional
vector space, `S J = ∑_{i∈J} E i`.  Assume Hall's condition `dim S J ≥ |J|` for
every finite `J`, and let `B` be a maximal tight set: `dim S B = |B|`, and every
tight `J` is contained in `B`.  Then for every nonempty `J` disjoint from `B`,

  `|B| + |J| + 1 ≤ dim S (B ∪ J)`,

the strict surplus used to prove `dim (q_B (S J)) ≥ |J| + 1` after quotienting
by `S B` (the quotient–dimension identity is the next Lean step).
-/

namespace PinnedRankSurplus

open Module

variable {K V ι : Type*} [Field K] [AddCommGroup V] [Module K V]
  [Fintype ι] [DecidableEq ι] [FiniteDimensional K V]

/-- Sum of the subspaces indexed by `J`. -/
def S (E : ι → Submodule K V) (J : Finset ι) : Submodule K V := J.sup E

/-- Hall's condition: every finite index set has dimension at least its size. -/
def Hall (E : ι → Submodule K V) : Prop :=
  ∀ J : Finset ι, J.card ≤ finrank K (S E J)

/-- `B` is a maximal tight set: tight, and every tight set is contained in it. -/
def MaxTight (E : ι → Submodule K V) (B : Finset ι) : Prop :=
  finrank K (S E B) = B.card ∧
    ∀ J : Finset ι, finrank K (S E J) = J.card → J ⊆ B

theorem union_sup (E : ι → Submodule K V) (B J : Finset ι) :
    S E (B ∪ J) = S E B ⊔ S E J := by
  simp [S, Finset.sup_union]

/-- Strict Hall inequality for a nonempty `J` disjoint from the maximal tight
set `B`: `|B ∪ J| < dim S (B ∪ J)`. -/
theorem strict_of_maximal {E : ι → Submodule K V} {B J : Finset ι}
    (hHall : Hall E) (hB : MaxTight E B)
    (hne : J.Nonempty) (hdisj : Disjoint J B) :
    (B ∪ J).card < finrank K (S E (B ∪ J)) := by
  have hHallBJ : (B ∪ J).card ≤ finrank K (S E (B ∪ J)) := hHall (B ∪ J)
  rcases lt_or_eq_of_le hHallBJ with h | h
  · exact h
  · exfalso
    have htight : finrank K (S E (B ∪ J)) = (B ∪ J).card := h.symm
    have hsub : B ∪ J ⊆ B := hB.2 (B ∪ J) htight
    obtain ⟨x, hx⟩ := hne
    have hxBJ : x ∈ B ∪ J := Finset.mem_union_right _ hx
    have hxB : x ∈ B := hsub hxBJ
    exact Finset.disjoint_left.mp hdisj hx hxB

/-- The cardinality form of the strict surplus: `|J| + 1 ≤ dim S (B ∪ J) - |B|`. -/
theorem strict_surplus_card {E : ι → Submodule K V} {B J : Finset ι}
    (hHall : Hall E) (hB : MaxTight E B)
    (hne : J.Nonempty) (hdisj : Disjoint J B) :
    J.card + 1 ≤ finrank K (S E (B ∪ J)) - B.card := by
  have hstrict := strict_of_maximal hHall hB hne hdisj
  have hcard : (B ∪ J).card = B.card + J.card := by
    exact Finset.card_union_of_disjoint hdisj.symm
  have hBtight : finrank K (S E B) = B.card := hB.1
  omega

end PinnedRankSurplus

#print axioms PinnedRankSurplus.union_sup
#print axioms PinnedRankSurplus.strict_of_maximal
#print axioms PinnedRankSurplus.strict_surplus_card
