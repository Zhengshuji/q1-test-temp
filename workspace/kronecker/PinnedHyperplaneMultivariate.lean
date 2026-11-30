import Mathlib

/-!
# Multivariate hyperplane factor counting via univariate slicing

`MvPolynomial.finSuccEquiv` views `F : MvPolynomial (Fin (n+1)) K` as a
polynomial in `X 0` with coefficients in `MvPolynomial (Fin n) K`.  Restricting
to the hyperplane `X 0 = c * X j` is `Polynomial.eval` at
`C c * X j`.  If all `B+1` restrictions vanish, the sliced polynomial has
`B+1` distinct roots, hence is zero, contradicting `F ≠ 0`.

The hypothesis `[CharZero K]` is necessary: over `F_p` with `B = p` the
polynomial `X^p - X * Y^(p-1)` vanishes on every slope.
-/

namespace PinnedHyperplaneMultivariate

/-- If `F ≠ 0` has `X 0`-degree at most `B`, then some integer slope
`c ∈ {0, …, B}` gives a nonzero restriction to `X 0 = c * X j`. -/
theorem exists_slope_restriction_ne_zero
    {K : Type*} [Field K] [CharZero K]
    {n B : ℕ} (j : Fin n)
    (F : MvPolynomial (Fin (n + 1)) K)
    (hF : F ≠ 0)
    (hdeg : MvPolynomial.degreeOf 0 F ≤ B) :
    ∃ c : Fin (B + 1),
      ((MvPolynomial.finSuccEquiv K n) F).eval
        (MvPolynomial.C (c.val : K) * MvPolynomial.X j) ≠ 0 := by
  let e := MvPolynomial.finSuccEquiv K n
  let a : Fin (B + 1) → MvPolynomial (Fin n) K :=
    fun c => MvPolynomial.C (c.val : K) * MvPolynomial.X j
  have ha : Function.Injective a := by
    intro c d h
    apply Fin.ext
    have hcast : (c.val : K) = (d.val : K) := by
      have h' := congrArg
        (fun p => MvPolynomial.eval (fun _ : Fin n => (1 : K)) p) h
      simpa [a, MvPolynomial.eval_mul, MvPolynomial.eval_C, MvPolynomial.eval_X] using h'
    exact_mod_cast hcast
  have hlt : (e F).natDegree < Fintype.card (Fin (B + 1)) := by
    rw [Fintype.card_fin]
    have hdeg' : (e F).natDegree ≤ B := by
      rw [MvPolynomial.natDegree_finSuccEquiv]
      exact hdeg
    exact Nat.lt_succ_of_le hdeg'
  change ∃ c : Fin (B + 1), (e F).eval (a c) ≠ 0
  by_contra hn
  push_neg at hn
  have hz : e F = 0 :=
    Polynomial.eq_zero_of_natDegree_lt_card_of_eval_eq_zero (e F) ha hn hlt
  exact hF (e.injective (by simpa using hz))

end PinnedHyperplaneMultivariate

#print axioms PinnedHyperplaneMultivariate.exists_slope_restriction_ne_zero
