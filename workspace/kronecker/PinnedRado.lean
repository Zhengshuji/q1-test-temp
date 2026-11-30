import Mathlib
import MyProof.PinnedTightSets

/-!
# Rado's independent-transversal theorem (linear matroid case)

`PINNED_FIXED_SPLITTING.md` uses Rado's criterion: a finite family of
subspaces `E i` has a linearly independent choice of representatives iff
Hall's condition `dim ∑_{i ∈ J} E i ≥ |J|` holds for every `J`.

This file starts the formalization with the easy direction (independent
representatives force Hall); the converse is the content of Rado's theorem and
is left for the next step.
-/

namespace PinnedRado

open Module

variable {K V ι : Type*} [Field K]
  [AddCommGroup V] [Module K V] [FiniteDimensional K V]

/-- **Necessity**: independent representatives force Hall's condition. -/
theorem hall_of_independent (E : ι → Submodule K V) (v : ι → V)
    (hv : ∀ i, v i ∈ E i) (hind : LinearIndependent K v) :
    ∀ J : Finset ι, J.card ≤ finrank K ↥(J.sup E) := by
  intro J
  let vJ : {i // i ∈ J} → V := fun i => v i
  have hindJ : LinearIndependent K vJ := by
    have h := hind.comp (fun i : {i // i ∈ J} => (i : ι)) Subtype.val_injective
    simpa [vJ, Function.comp_def] using h
  have hcard : Fintype.card {i // i ∈ J} = J.card := Fintype.card_coe J
  have hfincard : finrank K ↥(Submodule.span K (Set.range vJ)) = Fintype.card {i // i ∈ J} :=
    finrank_span_eq_card hindJ
  have hspan : Submodule.span K (Set.range vJ) ≤ J.sup E := by
    rw [Submodule.span_le]
    rintro x ⟨i, rfl⟩
    exact Finset.le_sup (f := E) i.2 (hv i)
  calc J.card = finrank K ↥(Submodule.span K (Set.range vJ)) := by rw [hfincard, hcard]
    _ ≤ finrank K ↥(J.sup E) := Submodule.finrank_mono hspan

end PinnedRado

#print axioms PinnedRado.hall_of_independent
