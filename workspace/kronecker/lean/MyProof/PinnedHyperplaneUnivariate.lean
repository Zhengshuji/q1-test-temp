import Mathlib

/-!
# Univariate shadow of the hyperplane factor-counting lemma

If a nonzero polynomial over a field has degree at most `B`, then among any
`B + 1` distinct evaluation points at least one evaluation is nonzero.  This is
the one-variable core of the factor-counting argument used in
`PINNED_HYPERPLANE_RESTRICTION.md`: the multivariate statement (a linear form
`X_s - c * X_{s-1}` divides `C` whenever the restriction vanishes) is reduced
to this lemma after slicing off the last variable.
-/

namespace PinnedHyperplaneUnivariate

open Polynomial

/-- A nonzero polynomial of degree at most `B` cannot vanish at `B + 1`
distinct points. -/
theorem exists_eval_ne_zero {K : Type*} [Field K] {C : K[X]} {B : ℕ}
    (hC : C ≠ 0) (hdeg : C.natDegree ≤ B) (c : Fin (B + 1) → K)
    (hinj : Function.Injective c) :
    ∃ i : Fin (B + 1), C.eval (c i) ≠ 0 := by
  by_contra h
  push_neg at h
  exact hC (Polynomial.eq_zero_of_natDegree_lt_card_of_eval_eq_zero C hinj h
    (by simpa using Nat.lt_succ_of_le hdeg))

/-- Contrapositive form: if `C` vanishes at all `B + 1` points, then `C = 0`. -/
theorem eq_zero_of_eval_eq_zero {K : Type*} [Field K] {C : K[X]} {B : ℕ}
    (hdeg : C.natDegree ≤ B) (c : Fin (B + 1) → K) (hinj : Function.Injective c)
    (h : ∀ i, C.eval (c i) = 0) : C = 0 :=
  Polynomial.eq_zero_of_natDegree_lt_card_of_eval_eq_zero C hinj h
    (by simpa using Nat.lt_succ_of_le hdeg)

end PinnedHyperplaneUnivariate

#print axioms PinnedHyperplaneUnivariate.exists_eval_ne_zero
#print axioms PinnedHyperplaneUnivariate.eq_zero_of_eval_eq_zero
