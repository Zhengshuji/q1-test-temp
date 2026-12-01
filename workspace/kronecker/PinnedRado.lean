import Mathlib
import MyProof.PinnedTightSets

/-!
# Rado's independent-transversal theorem (linear matroid case)

`PINNED_FIXED_SPLITTING.md` uses Rado's criterion: a finite family of
subspaces `E i` has a linearly independent choice of representatives iff
Hall's condition `dim ∑_{i ∈ J} E i ≥ |J|` holds for every `J`.

Formalized here:
* the easy direction (independent representatives force Hall);
* the "no proper tight set" strictness used by the induction;
* existence of a nonzero representative when `{i0}` is not tight.

The full converse (Rado's theorem) is the remaining induction.
-/

namespace PinnedRado

open Module

variable {K V ι : Type*} [Field K]
  [AddCommGroup V] [Module K V] [FiniteDimensional K V]
  [Fintype ι] [DecidableEq ι]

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

/-- In the "no proper tight set" case, every proper nonempty `J` is strictly
non-tight: `|J| + 1 ≤ dim ∑_{i ∈ J} E i`. -/
theorem strict_of_not_tight (E : ι → Submodule K V)
    (hHall : ∀ J : Finset ι, J.card ≤ finrank K ↥(J.sup E))
    (hno : ∀ S : Finset ι, S.Nonempty → S ≠ Finset.univ →
      finrank K ↥(S.sup E) ≠ S.card)
    {J : Finset ι} (hJne : J.Nonempty) (hJprop : J ≠ Finset.univ) :
    J.card + 1 ≤ finrank K ↥(J.sup E) := by
  have hge : J.card ≤ finrank K ↥(J.sup E) := hHall J
  have hne : finrank K ↥(J.sup E) ≠ J.card := hno J hJne hJprop
  omega

/-- Hall at the singleton `{i0}` gives a nonzero element of `E i0`. -/
theorem exists_nonzero (E : ι → Submodule K V)
    (hHall : ∀ J : Finset ι, J.card ≤ finrank K ↥(J.sup E)) (i0 : ι) :
    ∃ v ∈ E i0, v ≠ 0 := by
  by_contra h
  push Not at h
  have hbot : E i0 = ⊥ := by
    ext v
    constructor
    · intro hv
      exact h v hv
    · intro hv
      have hv0 : v = 0 := by simpa using hv
      rw [hv0]
      exact (E i0).zero_mem
  have h1 : 1 ≤ finrank K ↥(E i0) := by
    have := hHall {i0}
    simpa using this
  rw [hbot] at h1
  simp at h1

end PinnedRado

#print axioms PinnedRado.hall_of_independent
#print axioms PinnedRado.strict_of_not_tight
#print axioms PinnedRado.exists_nonzero
