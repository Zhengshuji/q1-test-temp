import Mathlib

/-!
# Lean kernel for the constrained all-bad stratum (attempts/103)

For the n = 5 instance, on each of the two admissible Grassmannian points,
every admissible pencil loses rank at a fixed lambda0:
at lambda0 = -1 (S1) or lambda0 = +1 (S2), all rows of lambda0 * H - H_A lie
in span{E3}.

This file formalises the algebraic core: a 3x3 matrix over a field whose rows
all have zero first and second coordinates has rank at most 1, and the special
row form used at lambda0.  The derivation of the row form from the
compatibility equations and the parametrisation is covered by the paper proof
and the exact verification in tools/verification/constrained_all_bad_check.py.

Status: Lean kernel only; the matrix/parametrisation instantiation is paper +
exact verification (see proof/STATEMENT_MAP entry).
-/

open Matrix

namespace LayerAllBad

variable {K : Type*} [Field K]

/-- A 3x3 matrix whose rows have zero first and second coordinates has rank at most 1. -/
theorem rank_le_one_of_rows_zero (P : Matrix (Fin 3) (Fin 3) K)
    (h0 : ∀ i, P i 0 = 0) (h1 : ∀ i, P i 1 = 0) : P.rank ≤ 1 := by
  rw [Matrix.rank_eq_finrank_span_row]
  have hle :
      Submodule.span K (Set.range P.row)
        ≤ Submodule.span K ({![0, 0, 1]} : Set (Fin 3 → K)) := by
    rw [Submodule.span_le]
    rintro _ ⟨i, rfl⟩
    have hrow : P.row i = (P i 2) • (![0, 0, 1] : Fin 3 → K) := by
      funext j
      fin_cases j <;> simp [Matrix.row, h0, h1]
    rw [hrow]
    exact Submodule.smul_mem _ _ (Submodule.subset_span (by simp))
  calc
    Module.finrank K (Submodule.span K (Set.range P.row))
        ≤ Module.finrank K (Submodule.span K ({![0, 0, 1]} : Set (Fin 3 → K))) :=
          Submodule.finrank_mono hle
    _ = 1 := finrank_span_singleton (by
      intro h
      have := congrFun h 2
      simp at this)

/-- The row form used at lambda0: only the third column can be nonzero. -/
def rowForm (c : Fin 3 → K) : Matrix (Fin 3) (Fin 3) K :=
  fun i j => if j = 2 then c i else 0

/-- The rank of the row form is at most 1. -/
theorem rowForm_rank_le (c : Fin 3 → K) : (rowForm c).rank ≤ 1 := by
  apply rank_le_one_of_rows_zero
  · intro i
    simp [rowForm]
  · intro i
    simp [rowForm]

end LayerAllBad
