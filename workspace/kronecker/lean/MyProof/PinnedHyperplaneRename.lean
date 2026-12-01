import MyProof.PinnedHyperplaneMultivariate

/-!
# Renumbering wrapper and slicing-evaluation correspondence

The hyperplane theorem is stated in normalized coordinates (`X 0`, `X j`).
A permutation of the variables transports it (`exists_slope_restriction_ne_zero_rename`).

`finSuccEquiv_eval_eq_aeval` identifies the normalized evaluation with the
explicit substitution `X 0 ↦ a`, `X (j.succ) ↦ X j`.
-/

namespace PinnedHyperplaneRename

/-- The hyperplane theorem after a permutation of the variables. -/
theorem exists_slope_restriction_ne_zero_rename
    {K : Type*} [Field K] [CharZero K] {n B : ℕ}
    (σ : Equiv.Perm (Fin (n + 1))) (j : Fin n)
    (F : MvPolynomial (Fin (n + 1)) K) (hF : F ≠ 0)
    (hdeg : MvPolynomial.degreeOf (σ.symm 0) F ≤ B) :
    ∃ c : Fin (B + 1),
      ((MvPolynomial.finSuccEquiv K n) (MvPolynomial.rename σ F)).eval
        (MvPolynomial.C (c.val : K) * MvPolynomial.X j) ≠ 0 := by
  have hinj : Function.Injective (MvPolynomial.rename σ) :=
    (MvPolynomial.renameEquiv K σ).injective
  have hF' : MvPolynomial.rename σ F ≠ 0 := fun h => hF (hinj (by simpa using h))
  have hdeg' : MvPolynomial.degreeOf 0 (MvPolynomial.rename σ F) ≤ B := by
    have hsymm : σ (σ.symm 0) = (0 : Fin (n + 1)) := Equiv.apply_symm_apply σ 0
    calc MvPolynomial.degreeOf 0 (MvPolynomial.rename σ F)
        = MvPolynomial.degreeOf (σ (σ.symm 0)) (MvPolynomial.rename σ F) := by rw [hsymm]
      _ = MvPolynomial.degreeOf (σ.symm 0) F :=
          MvPolynomial.degreeOf_rename_of_injective (Equiv.injective σ) (σ.symm 0)
      _ ≤ B := hdeg
  exact PinnedHyperplaneMultivariate.exists_slope_restriction_ne_zero j
    (MvPolynomial.rename σ F) hF' hdeg'

/-- Slicing then evaluating at `a` is the substitution `X 0 ↦ a`,
`X (j.succ) ↦ X j`. -/
theorem finSuccEquiv_eval_eq_aeval {K : Type*} [CommSemiring K] {n : ℕ}
    (a : MvPolynomial (Fin n) K) (F : MvPolynomial (Fin (n + 1)) K) :
    ((MvPolynomial.finSuccEquiv K n) F).eval a =
      MvPolynomial.aeval
        (fun i : Fin (n + 1) => Fin.cases a (fun j => MvPolynomial.X j) i) F := by
  let f : MvPolynomial (Fin (n + 1)) K →ₐ[K] MvPolynomial (Fin n) K :=
    (Polynomial.aeval a).restrictScalars K |>.comp (MvPolynomial.finSuccEquiv K n).toAlgHom
  let g : MvPolynomial (Fin (n + 1)) K →ₐ[K] MvPolynomial (Fin n) K :=
    MvPolynomial.aeval (fun i => Fin.cases a (fun j => MvPolynomial.X j) i)
  have h : f = g := by
    apply MvPolynomial.algHom_ext
    intro i
    induction i using Fin.cases with
    | zero => simp [f, g, MvPolynomial.finSuccEquiv_X_zero]
    | succ j => simp [f, g, MvPolynomial.finSuccEquiv_X_succ]
  exact AlgHom.congr_fun h F

/-- `rename` after `aeval` is `aeval` of the renamed family:
`rename k (aeval g p) = aeval (fun i => rename k (g i)) p`. -/
theorem rename_aeval_comp {K : Type*} [CommSemiring K] {σ τ υ : Type*}
    (k : τ → υ) (g : σ → MvPolynomial τ K) (p : MvPolynomial σ K) :
    MvPolynomial.rename k (MvPolynomial.aeval g p) =
      MvPolynomial.aeval (fun i => MvPolynomial.rename k (g i)) p := by
  have h : (MvPolynomial.rename k).comp (MvPolynomial.aeval g) =
      MvPolynomial.aeval (fun i => MvPolynomial.rename k (g i)) := by
    apply MvPolynomial.algHom_ext
    intro i
    simp
  exact AlgHom.congr_fun h p

/-- **Original-coordinate form.**  For a variable permutation `σ`, a nonzero
`F` with `degreeOf (σ.symm 0) F ≤ B` admits `c` such that the explicit
substitution `X_i ↦ C c * X_{σ.symm (j.succ)}` at `i = σ.symm 0` and
`X_i ↦ X_i` elsewhere keeps `F` nonzero. -/
theorem exists_slope_subst_ne_zero
    {K : Type*} [Field K] [CharZero K] {n B : ℕ}
    (σ : Equiv.Perm (Fin (n + 1))) (j : Fin n)
    (F : MvPolynomial (Fin (n + 1)) K) (hF : F ≠ 0)
    (hdeg : MvPolynomial.degreeOf (σ.symm 0) F ≤ B) :
    ∃ c : Fin (B + 1),
      MvPolynomial.aeval
        (fun i : Fin (n + 1) =>
          MvPolynomial.rename (fun j' : Fin n => σ.symm (Fin.succ j'))
            (Fin.cases (MvPolynomial.C (c.val : K) * MvPolynomial.X j)
              (fun j' => MvPolynomial.X j') (σ i))) F ≠ 0 := by
  obtain ⟨c, hc⟩ := exists_slope_restriction_ne_zero_rename σ j F hF hdeg
  refine ⟨c, ?_⟩
  set φ : Fin (n + 1) → MvPolynomial (Fin n) K :=
    fun i => Fin.cases (MvPolynomial.C (c.val : K) * MvPolynomial.X j)
      (fun j' => MvPolynomial.X j') i with hφdef
  have hφ : MvPolynomial.aeval φ (MvPolynomial.rename σ F) ≠ 0 := by
    rw [finSuccEquiv_eval_eq_aeval] at hc
    exact hc
  have hk : Function.Injective (fun j' : Fin n => σ.symm (Fin.succ j')) := by
    intro a b hab
    exact Fin.succ_injective _ (σ.symm.injective hab)
  have hren : MvPolynomial.rename (fun j' : Fin n => σ.symm (Fin.succ j'))
      (MvPolynomial.aeval φ (MvPolynomial.rename σ F)) ≠ 0 := by
    intro h0
    apply hφ
    have h1 : MvPolynomial.rename (fun j' : Fin n => σ.symm (Fin.succ j'))
        (MvPolynomial.aeval φ (MvPolynomial.rename σ F))
        = MvPolynomial.rename (fun j' : Fin n => σ.symm (Fin.succ j')) 0 := by
      simpa using h0
    exact (MvPolynomial.rename_injective _ hk) h1
  have heq : MvPolynomial.rename (fun j' : Fin n => σ.symm (Fin.succ j'))
      (MvPolynomial.aeval φ (MvPolynomial.rename σ F))
      = MvPolynomial.aeval
          (fun i => MvPolynomial.rename (fun j' : Fin n => σ.symm (Fin.succ j')) (φ (σ i))) F := by
    rw [rename_aeval_comp]
    rw [MvPolynomial.aeval_rename]
    rfl
  rw [heq] at hren
  exact hren

end PinnedHyperplaneRename

#print axioms PinnedHyperplaneRename.exists_slope_restriction_ne_zero_rename
#print axioms PinnedHyperplaneRename.finSuccEquiv_eval_eq_aeval
#print axioms PinnedHyperplaneRename.rename_aeval_comp
#print axioms PinnedHyperplaneRename.exists_slope_subst_ne_zero
