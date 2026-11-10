/-
Q1Paper/DegreeBounds.lean

Degree estimates for determinants over `K[X]` (G3b of the formalization plan).

Currently formalized: an integer cast into `K[X]` has `natDegree ≤ 0`, the sign factor of
the Leibniz expansion.

Still open (see the project roadmap):
if every entry of an `n × n` matrix has `natDegree ≤ d`, then
`(det M).natDegree ≤ n * d`.  The proof is by `Matrix.det_apply` (Leibniz expansion) and
`Polynomial.natDegree_sum_le` + `natDegree_prod_le`; the remaining friction is the
elaboration of the signed sum over `Equiv.Perm (Fin n)` (heartbeat and metavariable
issues), not the mathematics.
-/

import Mathlib.LinearAlgebra.Matrix.Adjugate

open Matrix Polynomial

namespace Q1Paper

variable {K : Type*} [Field K]

/-- An integer cast into `K[X]` has degree at most zero. -/
theorem natDegree_intCast_le (c : ℤ) : ((c : K[X])).natDegree ≤ 0 := by
  have h : ((c : K[X])) = C ((c : K)) := by push_cast; rfl
  rw [h, natDegree_C]

end Q1Paper
