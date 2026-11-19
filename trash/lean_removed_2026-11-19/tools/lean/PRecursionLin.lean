import MyProof.PRecursionSigma

/-!
# PRecursionLin

**Linearisation** of the correction map `σ` for the recursion
`P(A,B,S) = min { dim U | S ≤ U, A U ⊆ U + B }`.

Setup: `M ≤ V`, `π := M.mkQ`, `s` a linear section of `π`, `U' ≤ V ⧸ M` level-1 feasible,
`Cq ≤ V ⧸ M` a level-1 "input" subspace contained in `π(Φ M)`.

If every `π (Φ (s u))` (`u ∈ U'`) lies in `U' ⊔ Cq`, then there is a **linear** `σ : U' → M` with

  `π (Φ (s u + σ u)) ∈ U'`   for all `u ∈ U'`.

Strategy: build everything first on the whole quotient `V ⧸ M` and only then restrict to `U'`
(doing it the other way round makes Lean pin the input type to `↥U'`).
-/
namespace PRec

open Submodule

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- **Linear correction map `σ`.** -/
theorem exists_sigma
    (Φ : V →ₗ[K] V) (M : Submodule K V)
    (s : V ⧸ M →ₗ[K] V) (_hs : M.mkQ.comp s = LinearMap.id)
    (U' Cq : Submodule K (V ⧸ M))
    (hCq : Cq ≤ Submodule.map (M.mkQ.comp (Φ.comp M.subtype)) ⊤)
    (hU' : ∀ u : U', M.mkQ (Φ (s (u : V ⧸ M))) ∈ U' ⊔ Cq) :
    ∃ σ : U' →ₗ[K] M, ∀ u : U', M.mkQ (Φ (s (u : V ⧸ M) + (σ u : V))) ∈ U' := by
  classical
  -- (1) `γ : Cq → M` with `π (Φ (γ c)) = c`
  have hCq' : Cq.subtype.range ≤ (M.mkQ.comp (Φ.comp M.subtype)).range := by
    simpa [Submodule.range_subtype] using hCq
  obtain ⟨γ, hγ⟩ := exists_lift_of_range_le (K := K)
      (M.mkQ.comp (Φ.comp M.subtype)) Cq.subtype hCq'
  have hγ' : ∀ c : Cq, M.mkQ (Φ ((γ c : M) : V)) = (c : V ⧸ M) := by
    intro c
    have := congrArg (fun f => f c) hγ
    simpa [LinearMap.comp_apply] using this
  -- (2) maps on the whole quotient
  set g : (V ⧸ M) →ₗ[K] (V ⧸ M) := M.mkQ.comp (Φ.comp s) with hg
  set q : Cq →ₗ[K] (V ⧸ M) ⧸ U' := U'.mkQ.comp Cq.subtype with hq
  set τq : (V ⧸ M) →ₗ[K] (V ⧸ M) ⧸ U' := U'.mkQ.comp g with hτq
  set τ : U' →ₗ[K] (V ⧸ M) ⧸ U' := τq.comp U'.subtype with hτ
  -- (3) range inclusion
  have hrange : LinearMap.range τ ≤ LinearMap.range q := by
    rintro _ ⟨u, rfl⟩
    obtain ⟨a, ha, c, hc, hsum⟩ := Submodule.mem_sup.mp (hU' u)
    refine ⟨⟨c, hc⟩, ?_⟩
    have hsplit : M.mkQ (Φ (s ((u : U') : V ⧸ M))) = a + c := hsum.symm
    have hq : q ⟨c, hc⟩ = U'.mkQ c := rfl
    have hτu : τ u = U'.mkQ (M.mkQ (Φ (s ((u : U') : V ⧸ M)))) := by
      simp [hτ, hτq, hg, LinearMap.comp_apply]
    rw [hq, hτu, hsplit, map_add]
    have haz : U'.mkQ a = 0 := by
      rw [← LinearMap.mem_ker, Submodule.ker_mkQ]
      exact ha
    rw [haz, zero_add]
  -- (4) linear section `β : U' → Cq`
  obtain ⟨β, hβ⟩ := exists_lift_of_range_le (K := K) q τ hrange
  have hβu : ∀ u : U', U'.mkQ ((β u : Cq) : V ⧸ M) = U'.mkQ (M.mkQ (Φ (s ((u : U') : V ⧸ M)))) := by
    intro u
    have := congrArg (fun f => f u) hβ
    simpa [LinearMap.comp_apply, hq, hτ, hτq, hg] using this
  -- (5) the correction
  refine ⟨-(γ.comp β), ?_⟩
  intro u
  have hcov : ((-(γ.comp β)) u : M) = -(γ (β u)) := rfl
  have hmem : M.mkQ (Φ (s ((u : U') : V ⧸ M))) - ((β u : Cq) : V ⧸ M) ∈ U' := by
    have h0 : U'.mkQ (M.mkQ (Φ (s ((u : U') : V ⧸ M))) - ((β u : Cq) : V ⧸ M)) = 0 := by
      rw [map_sub, hβu u, sub_self]
    rw [← LinearMap.mem_ker, Submodule.ker_mkQ] at h0
    exact h0
  have key : M.mkQ (Φ ((-(γ.comp β)) u : V)) = -((β u : Cq) : V ⧸ M) := by
    have h1 : (((-(γ.comp β)) u : M) : V) = -(((γ (β u) : M) : V)) := by
      rw [hcov]
      rfl
    rw [h1, map_neg, map_neg, hγ' (β u)]
  have hsplit2 : M.mkQ (Φ (s ((u : U') : V ⧸ M) + ((-(γ.comp β)) u : V)))
      = M.mkQ (Φ (s ((u : U') : V ⧸ M))) + (-((β u : Cq) : V ⧸ M)) := by
    rw [map_add, map_add, key]
  rw [hsplit2]
  simpa [sub_eq_add_neg] using hmem

end PRec
