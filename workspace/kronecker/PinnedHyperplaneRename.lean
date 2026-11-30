import MyProof.PinnedHyperplaneMultivariate

/-!
# Renumbering wrapper for the hyperplane theorem

The Lean theorem `PinnedHyperplaneMultivariate.exists_slope_restriction_ne_zero`
is stated in normalized coordinates: the eliminated variable is `0`, the
neighbour is `X j` with `j : Fin n`.  A permutation `σ` of the variable set
transports the statement: renaming `F` by `σ` moves the pair
`(σ.symm 0, σ.symm (j.succ))` to `(0, j.succ)`.

The final identification of the normalized restriction with the explicit
substitution `X_a ↦ c X_b` in the original numbering (`rename`-`aeval`
commutation) is not yet formalized.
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

end PinnedHyperplaneRename

#print axioms PinnedHyperplaneRename.exists_slope_restriction_ne_zero_rename
