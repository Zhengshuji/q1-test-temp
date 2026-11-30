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

end PinnedHyperplaneRename

#print axioms PinnedHyperplaneRename.exists_slope_restriction_ne_zero_rename
#print axioms PinnedHyperplaneRename.finSuccEquiv_eval_eq_aeval
