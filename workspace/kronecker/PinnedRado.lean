import Mathlib
import MyProof.PinnedTightSets
import MyProof.PinnedRankSurplus

/-!
# Rado's independent-transversal theorem (linear matroid case)

`PINNED_FIXED_SPLITTING.md` uses Rado's criterion: a finite family of
subspaces `E i` has a linearly independent choice of representatives iff
Hall's condition `dim ∑_{i ∈ J} E i ≥ |J|` holds for every `J`.

Formalized here:
* the easy direction (independent representatives force Hall);
* the "no proper tight set" strictness used by the induction;
* existence of a nonzero representative when `{i0}` is not tight;
* Hall survives quotienting by `⟨v⟩` in the no-tight case.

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

/-- Hall survives quotienting by `⟨v⟩` in the "no proper tight set" case:
for `J` avoiding `i0`, the image of `∑_{i ∈ J} E i` in `V / ⟨v⟩` has dimension
at least `|J|`. -/
theorem hall_quotient_of_no_tight (E : ι → Submodule K V)
    (hHall : ∀ J : Finset ι, J.card ≤ finrank K ↥(J.sup E))
    (hno : ∀ S : Finset ι, S.Nonempty → S ≠ Finset.univ →
      finrank K ↥(S.sup E) ≠ S.card)
    {i0 : ι} {v : V} (hv0 : v ≠ 0)
    {J : Finset ι} (hi0 : i0 ∉ J) :
    J.card ≤ finrank K ↥((J.sup E).map (Submodule.mkQ (Submodule.span K ({v} : Set V)))) := by
  let P : Submodule K V := J.sup E
  let Q : Submodule K V := Submodule.span K ({v} : Set V)
  let q : V →ₗ[K] V ⧸ Q := Submodule.mkQ Q
  change J.card ≤ finrank K ↥(P.map q)
  have hrank := LinearMap.finrank_range_add_finrank_ker (q.comp P.subtype)
  have hrange : LinearMap.range (q.comp P.subtype) = P.map q := by
    ext x
    constructor
    · rintro ⟨l, rfl⟩
      exact Submodule.mem_map.mpr ⟨l, l.2, rfl⟩
    · rintro ⟨l, hl, rfl⟩
      exact ⟨⟨l, hl⟩, rfl⟩
  have hker : LinearMap.ker (q.comp P.subtype) = (P ⊓ Q).comap P.subtype := by
    ext x
    constructor
    · intro hx
      refine ⟨x.2, ?_⟩
      have h0 : (q.comp P.subtype) x = 0 := LinearMap.mem_ker.mpr hx
      have h1 : q (x : V) = 0 := h0
      rw [← Submodule.ker_mkQ Q]
      exact LinearMap.mem_ker.mp h1
    · intro hx
      apply LinearMap.mem_ker.mpr
      have h0 : (x : V) ∈ Q := hx.2
      rw [← Submodule.ker_mkQ Q] at h0
      exact LinearMap.mem_ker.mp h0
  have hfin : finrank K ↥(LinearMap.ker (q.comp P.subtype)) = finrank K ↥(P ⊓ Q) := by
    rw [hker]
    exact PinnedRankSurplus.finrank_comap_subtype_of_le inf_le_left
  rw [hrange, hfin] at hrank
  by_cases hmem : v ∈ P
  · have hQle : Q ≤ P := by
      rw [show Q = Submodule.span K ({v} : Set V) from rfl,
        Submodule.span_singleton_le_iff_mem]
      exact hmem
    have hPQ : P ⊓ Q = Q := inf_eq_right.mpr hQle
    have hQdim : finrank K ↥Q = 1 := by
      have := finrank_span_singleton (K := K) hv0
      simpa [Q] using this
    have hJne : J.Nonempty := by
      by_contra hJ
      have hJ0 : J = ∅ := Finset.not_nonempty_iff_eq_empty.mp hJ
      have hPbot : P = ⊥ := by
        show J.sup E = ⊥
        rw [hJ0]
        simp
      rw [hPbot] at hmem
      have : v = 0 := by simpa using hmem
      exact hv0 this
    have hJprop : J ≠ Finset.univ := by
      intro h
      rw [h] at hi0
      exact hi0 (Finset.mem_univ i0)
    have hstrict : J.card + 1 ≤ finrank K ↥P :=
      strict_of_not_tight E hHall hno hJne hJprop
    have hPQd : finrank K ↥(P ⊓ Q) = 1 := by
      rw [hPQ]
      exact hQdim
    omega
  · have hPQ : P ⊓ Q = ⊥ := by
      apply le_antisymm _ bot_le
      rintro x ⟨hxP, hxQ⟩
      rcases Submodule.mem_span_singleton.mp hxQ with ⟨c, hc⟩
      by_cases hc0 : c = 0
      · have hx0 : x = 0 := by
          rw [← hc, hc0, zero_smul]
        rw [hx0]
        exact Submodule.zero_mem ⊥
      · exfalso
        apply hmem
        have hvc : v = c⁻¹ • x := by
          rw [← hc]
          simp [hc0]
        rw [hvc]
        exact P.smul_mem _ hxP
    have hPQd : finrank K ↥(P ⊓ Q) = 0 := by
      rw [hPQ]
      simp
    have hHallJ : J.card ≤ finrank K ↥P := hHall J
    omega

/-- If `q v = 0`, `v ≠ 0`, the `w i` are independent and `q (v' i) = w i`, then
`{v} ∪ {v' i}` is independent. -/
theorem linearIndependent_option_of_quotient
    {Q : Type*} [AddCommGroup Q] [Module K Q]
    (q : V →ₗ[K] Q) {v : V} (hv : q v = 0) (hv0 : v ≠ 0)
    {ι' : Type*} [Fintype ι'] {w : ι' → Q} (hw : LinearIndependent K w)
    {v' : ι' → V} (hv' : ∀ i, q (v' i) = w i) :
    LinearIndependent K (fun o : Option ι' => match o with | none => v | some i => v' i) := by
  rw [Fintype.linearIndependent_iff]
  intro g hsum
  have hq : (∑ i : ι', g (some i) • w i) = 0 := by
    have h := congrArg q hsum
    rw [map_sum] at h
    simp only [map_smul, map_zero] at h
    rw [Fintype.sum_option] at h
    simpa [hv, hv'] using h
  have hw' : ∀ i, g (some i) = 0 := by
    rw [Fintype.linearIndependent_iff] at hw
    exact hw (fun i => g (some i)) hq
  intro o
  cases o with
  | none =>
      have hsum' : g none • v = 0 := by
        rw [Fintype.sum_option] at hsum
        simpa [hw'] using hsum
      rcases smul_eq_zero.mp hsum' with h | h
      · exact h
      · exact absurd h hv0
  | some i => exact hw' i

/-- **Gluing lemma.**  If `u` is independent and killed by `q`, `w` is independent
in the target of `q`, and the `v' b` lift `w b`, then
`Sum.elim u v'` is independent.  Both branches of Rado's induction reduce to this. -/
theorem linearIndependent_sum_of_quotient
    {Q : Type*} [AddCommGroup Q] [Module K Q]
    (q : V →ₗ[K] Q) {α β : Type*} [Fintype α] [Fintype β]
    {u : α → V} (hu : LinearIndependent K u) (huq : ∀ a, q (u a) = 0)
    {w : β → Q} (hw : LinearIndependent K w)
    {v' : β → V} (hv' : ∀ b, q (v' b) = w b) :
    LinearIndependent K (fun o : α ⊕ β => Sum.elim u v' o) := by
  rw [Fintype.linearIndependent_iff]
  intro g hsum
  have hq : (∑ b : β, g (Sum.inr b) • w b) = 0 := by
    have h := congrArg q hsum
    rw [map_sum] at h
    simp only [map_smul, map_zero] at h
    rw [Fintype.sum_sum_type] at h
    simpa [huq, hv'] using h
  have hw' : ∀ b, g (Sum.inr b) = 0 := by
    rw [Fintype.linearIndependent_iff] at hw
    exact hw (fun b => g (Sum.inr b)) hq
  intro o
  cases o with
  | inl a =>
      have hsum' : (∑ a : α, g (Sum.inl a) • u a) = 0 := by
        rw [Fintype.sum_sum_type] at hsum
        simpa [hw'] using hsum
      rw [Fintype.linearIndependent_iff] at hu
      exact hu (fun a => g (Sum.inl a)) hsum' a
  | inr b => exact hw' b

/-- Dimension formula for a quotient restricted to a superspace:
`dim (W.map (mkQ P)) + dim P = dim W` when `P ≤ W`. -/
theorem finrank_map_mkQ_add (P W : Submodule K V) (h : P ≤ W) :
    finrank K ↥(W.map (Submodule.mkQ P)) + finrank K ↥P = finrank K ↥W := by
  have hrank := LinearMap.finrank_range_add_finrank_ker
    ((Submodule.mkQ P).comp W.subtype)
  have hrange : LinearMap.range ((Submodule.mkQ P).comp W.subtype)
      = W.map (Submodule.mkQ P) := by
    ext x
    constructor
    · rintro ⟨w, rfl⟩
      exact Submodule.mem_map.mpr ⟨w, w.2, rfl⟩
    · rintro ⟨w, hw, rfl⟩
      exact ⟨⟨w, hw⟩, rfl⟩
  have hker : LinearMap.ker ((Submodule.mkQ P).comp W.subtype) = P.comap W.subtype := by
    ext x
    constructor
    · intro hx
      have h0 : (Submodule.mkQ P) (x : V) = 0 := hx
      rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero] at h0
      exact h0
    · intro hx
      have h0 : (x : V) ∈ P := hx
      show (Submodule.mkQ P) (x : V) = 0
      rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
      exact h0
  have hfin : finrank K ↥(LinearMap.ker ((Submodule.mkQ P).comp W.subtype))
      = finrank K ↥P := by
    rw [hker]
    exact PinnedRankSurplus.finrank_comap_subtype_of_le h
  rw [hrange, hfin] at hrank
  exact hrank

/-- Hall survives quotienting by a tight set: for `J` disjoint from the tight `S`,
the image of `∑_{i ∈ J} E i` in `V / ∑_{i ∈ S} E i` has dimension at least `|J|`. -/
theorem hall_quotient_of_tight (E : ι → Submodule K V)
    (hHall : ∀ J : Finset ι, J.card ≤ finrank K ↥(J.sup E))
    {S J : Finset ι} (hS : finrank K ↥(S.sup E) = S.card) (hdisj : Disjoint S J) :
    J.card ≤ finrank K ↥((J.sup E).map (Submodule.mkQ (S.sup E))) := by
  let P : Submodule K V := S.sup E
  let W : Submodule K V := (S ∪ J).sup E
  have hPle : P ≤ W := Finset.sup_mono (Finset.subset_union_left)
  have hmap : (J.sup E).map (Submodule.mkQ P) = W.map (Submodule.mkQ P) := by
    show (J.sup E).map (Submodule.mkQ P) = ((S ∪ J).sup E).map (Submodule.mkQ P)
    rw [Finset.sup_union]
    rw [Submodule.map_sup]
    have hbot : P.map (Submodule.mkQ P) = ⊥ := by
      apply le_antisymm
      · rw [Submodule.map_le_iff_le_comap, Submodule.comap_bot, Submodule.ker_mkQ]
      · exact bot_le
    rw [hbot, bot_sup_eq]
  have hdim := finrank_map_mkQ_add P W hPle
  have hstrict := PinnedTightSets.hall_sup_of_tight E hHall hS hdisj
  have hstrict' : finrank K ↥P + J.card ≤ finrank K ↥W := by
    simpa [P, W] using hstrict
  rw [hmap]
  change J.card ≤ finrank K ↥(W.map (Submodule.mkQ P))
  have h3 : J.card + finrank K ↥P ≤ finrank K ↥(W.map (Submodule.mkQ P)) + finrank K ↥P := by
    rw [hdim]
    omega
  exact Nat.le_of_add_le_add_right h3

/-- The bijection `Option {i // i ≠ i0} ≃ ι`: `none ↦ i0`, `some j ↦ j.val`. -/
def optionEquiv (i0 : ι) : Option {i : ι // i ≠ i0} ≃ ι where
  toFun o := match o with
    | none => i0
    | some j => j.val
  invFun i := if h : i = i0 then none else some ⟨i, h⟩
  left_inv o := by
    cases o with
    | none => simp
    | some j =>
        have h : j.val ≠ i0 := j.2
        simp only [dif_neg h]
  right_inv i := by
    by_cases h : i = i0
    · simp [h]
    · simp [h]

@[simp]
theorem optionEquiv_apply_none (i0 : ι) : optionEquiv i0 none = i0 := rfl

@[simp]
theorem optionEquiv_apply_some (i0 : ι) (j : {i : ι // i ≠ i0}) :
    optionEquiv i0 (some j) = j.val := rfl

end PinnedRado

#print axioms PinnedRado.hall_of_independent
#print axioms PinnedRado.strict_of_not_tight
#print axioms PinnedRado.exists_nonzero
#print axioms PinnedRado.hall_quotient_of_no_tight
#print axioms PinnedRado.linearIndependent_option_of_quotient
#print axioms PinnedRado.linearIndependent_sum_of_quotient
#print axioms PinnedRado.finrank_map_mkQ_add
#print axioms PinnedRado.hall_quotient_of_tight
#print axioms PinnedRado.optionEquiv
