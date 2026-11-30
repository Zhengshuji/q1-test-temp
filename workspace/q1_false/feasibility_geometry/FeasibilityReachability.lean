import Mathlib

/-!
# Reachability forces `E ⊆ R_T^∞`

Abstract form of the "good ⇒ E ⊆ R_T^∞" theorem
(`workspace/q1_false/feasibility_geometry/attempts/845_outer_parametrization.md`).

Let `N` be an `A_Q`-invariant subspace containing `R_T`, `Γ : E → E` the
closed-loop map with `Γ e - A_Q e ∈ R_T`, and `B : S → E` with `B(S) ⊆ R_T`.
If the pair `(Γ, B)` is controllable — every `Γ`-invariant subspace of `E`
containing `B(S)` is everything — then `E ⊆ N`.

The proof is the usual minimal-invariant-subspace argument: `E ∩ N` contains
`B(S)` and is `Γ`-invariant, hence equals `E`; controllability then forces
`E ⊆ N`.
-/

namespace FeasibilityReachability

variable {K : Type*} [Field K]
  {V : Type*} [AddCommGroup V] [Module K V]
  {S : Type*} [AddCommGroup S] [Module K S]

/-- Abstract reachability lemma: controllability of `(Γ, B)` forces the ambient
inclusion `E ⊆ N`, provided `N` is `A_Q`-invariant and contains `R_T`, and the
feedback difference `Γ e - A_Q e` and the input image `B(S)` lie in `R_T`. -/
theorem good_implies_le_of_invariant
    {AQ : V →ₗ[K] V} {N : Submodule K V}
    (hN : ∀ x ∈ N, AQ x ∈ N)
    {R_T : Submodule K V} (hRT : R_T ≤ N)
    {E : Type*} [AddCommGroup E] [Module K E]
    (ι : E →ₗ[K] V)
    (Γ : E →ₗ[K] E)
    (hFeedback : ∀ e : E, ι (Γ e) - AQ (ι e) ∈ R_T)
    (B : S →ₗ[K] E) (hB : ∀ s, ι (B s) ∈ R_T)
    (hctrl : ∀ M : Submodule K E,
      (∀ s, B s ∈ M) → (∀ m ∈ M, Γ m ∈ M) → M = ⊤) :
    ∀ e : E, ι e ∈ N := by
  let M : Submodule K E := N.comap ι
  have hBM : ∀ s, B s ∈ M := by
    intro s
    exact hRT (hB s)
  have hΓM : ∀ m ∈ M, Γ m ∈ M := by
    intro m hm
    have hdiff : ι (Γ m) - AQ (ι m) ∈ R_T := hFeedback m
    have hmem : AQ (ι m) ∈ N := hN (ι m) hm
    show ι (Γ m) ∈ N
    rw [show ι (Γ m) = (ι (Γ m) - AQ (ι m)) + AQ (ι m) by abel]
    exact N.add_mem (hRT hdiff) hmem
  have htop : M = ⊤ := hctrl M hBM hΓM
  intro e
  have : e ∈ M := by rw [htop]; exact Submodule.mem_top
  exact this

/-- Subspace form: for `E ≤ V`, controllability of `(Γ, B)` forces `E ≤ N`. -/
theorem good_implies_le
    {AQ : V →ₗ[K] V} {N : Submodule K V}
    (hN : ∀ x ∈ N, AQ x ∈ N)
    {R_T : Submodule K V} (hRT : R_T ≤ N)
    {E : Submodule K V}
    (Γ : E →ₗ[K] E)
    (hFeedback : ∀ e : E, (Γ e : V) - AQ (e : V) ∈ R_T)
    (B : S →ₗ[K] E) (hB : ∀ s, (B s : V) ∈ R_T)
    (hctrl : ∀ M : Submodule K E,
      (∀ s, B s ∈ M) → (∀ m ∈ M, Γ m ∈ M) → M = ⊤) :
    E ≤ N := by
  intro e he
  exact good_implies_le_of_invariant (AQ := AQ) (N := N) hN hRT
    E.subtype Γ (fun e => hFeedback e) B hB hctrl ⟨e, he⟩

end FeasibilityReachability

#print axioms FeasibilityReachability.good_implies_le_of_invariant
#print axioms FeasibilityReachability.good_implies_le
