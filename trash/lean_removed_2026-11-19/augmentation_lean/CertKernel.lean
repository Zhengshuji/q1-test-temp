import Mathlib.Basic.Complex.Basic
import Mathlib.Data.Matrix.Basic
import Mathlib.Data.Matrix.Mul

open Matrix

/-- Constant-matrix certificate identity (rectangular form): if `Ul` is a left inverse
of `U` and `Vr` a right inverse of `V`, then `Y = Vr Ul` is a 1-inverse of `P = U V`.

Compiled standalone in the WSL Lean tree (2026-11-08);
`#print axioms certificate_const` = [propext, Classical.choice, Quot.sound].
Not yet added to the `lake build MyProof` aggregation graph. -/
theorem certificate_const {q w k : Type*} [Fintype q] [Fintype w] [Fintype k]
    [DecidableEq q] [DecidableEq w] [DecidableEq k]
    (U : Matrix q w Complex) (V : Matrix w k Complex)
    (Ul : Matrix w q Complex) (Vr : Matrix k w Complex)
    (hUl : Ul * U = (1 : Matrix w w Complex)) (hVr : V * Vr = (1 : Matrix w w Complex)) :
    (U * V) * (Vr * Ul) * (U * V) = U * V := by
  have h1 : (U * V) * (Vr * Ul) * (U * V) = U * (V * Vr) * (Ul * U) * V := by
    simp only [Matrix.mul_assoc]
  rw [h1, hVr, hUl]
  simp
